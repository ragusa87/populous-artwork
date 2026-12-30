"""Fit the movements, made on the shared body, to a body of other proportions with the same 17 joints (rig.J).
Turns alone would let the feet float or sink and part the hands; so:
- the hips follow the length of the legs; feet are put back where they belong, at the scaled place;
- hands that meet, touch the ground or the head keep doing so, as far as the new arms reach;
- a body that lies or sits rests on the ground."""
import numpy as np, base64
from scipy.spatial.transform import Rotation as R
PAR=[-1,0,1,2,3, 2,5,6, 2,8,9, 0,11,12, 0,14,15]
b64=lambda s,t:np.frombuffer(base64.b64decode(s),t)
def fkr(W,hip,rest):
    P=np.zeros((len(hip),17,3)); P[:,0]=hip
    for i in range(1,17): P[:,i]=P[:,PAR[i]]+R.from_quat(W[:,PAR[i]]).apply(rest[i]-rest[PAR[i]])
    return P
def world(L):
    W=np.array(L,float)
    for i in range(1,17): W[:,i]=(R.from_quat(W[:,PAR[i]])*R.from_quat(W[:,i])).as_quat()
    return W
def local(W):
    L=W.copy()
    for i in range(1,17): L[:,i]=(R.from_quat(W[:,PAR[i]]).inv()*R.from_quat(W[:,i])).as_quat()
    for t in range(1,len(L)): s=np.sign((L[t]*L[t-1]).sum(1)); s[s==0]=1; L[t]*=s[:,None]
    return L
def aim(a,b):
    """smallest turn taking each direction a to b"""
    a=a/np.linalg.norm(a,axis=1,keepdims=True); b=b/np.linalg.norm(b,axis=1,keepdims=True); v=np.cross(a,b); n=np.linalg.norm(v,axis=1,keepdims=True)
    return R.from_rotvec(np.where(n>1e-7,v/np.maximum(n,1e-9),0)*np.arctan2(n,(a*b).sum(1,keepdims=True)))
def limb(W,hip,rest,i,tgt):
    """bend the limb whose joints are i, i+1, i+2 so that i+2 comes to tgt; the end keeps its own direction"""
    P=fkr(W,hip,rest); A,B,C=P[:,i],P[:,i+1],P[:,i+2]; l1=np.linalg.norm(rest[i+1]-rest[i]); l2=np.linalg.norm(rest[i+2]-rest[i+1])
    v=tgt-A; d=np.linalg.norm(v,axis=1,keepdims=True); u=v/np.maximum(d,1e-9); d=np.clip(d,abs(l1-l2)+.01,(l1+l2)*.999)
    q=aim(C-A,u); b=q.apply(B-A); b-=(b*u).sum(1,keepdims=True)*u; n=np.linalg.norm(b,axis=1,keepdims=True); f=R.from_quat(W[:,i]).apply([0,0,1. if i>=11 else -1.]); f-=(f*u).sum(1,keepdims=True)*u
    b=np.where(n>.004,b,f); b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),1e-9); x=(l1*l1-l2*l2+d*d)/(2*d); B2=A+u*x+b*np.sqrt(np.maximum(0,l1*l1-x*x)); C2=A+u*d
    W=W.copy(); W[:,i]=(aim(B-A,B2-A)*R.from_quat(W[:,i])).as_quat(); W[:,i+1]=(aim(C-B,C2-B2)*R.from_quat(W[:,i+1])).as_quat(); return W
class Skin:
    """points of a body, to know what touches the ground: skirts and hanging hair are left out"""
    def __init__(s,body,n=700):
        V=b64(body['pos'],'<i2').reshape(-1,3)/1e4; J=b64(body['ji'],'u1').reshape(-1,4); w=b64(body['jw'],'u1').reshape(-1,4)/255; m=J[:,0]; s.g={}; s.rest=np.array(body['rest'])
        for k,js in dict(body=(0,1,2,3,4),arms=(6,7,9,10)).items():
            ok=np.isin(m,js)&(w[:,0]>.9)
            if k=='body': ok&=(V[:,1]>s.rest[0,1]*.97)&((m==4)|(np.hypot(V[:,0],V[:,2])<.17*s.rest[0,1]/.8))
            i=np.flatnonzero(ok); i=i[np.linspace(0,len(i)-1,min(n,len(i))).astype(int)]; s.g[k]=[(j,V[i[m[i]==j]]-s.rest[j]) for j in js if (m[i]==j).any()]
    def low(s,k,W,P): return np.min([np.min([P[:,j,1]+R.from_quat(W[:,j]).apply(np.tile(p,(len(P),1)))[:,1] for p in pts],0) for j,pts in s.g[k]],0)
step=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def adapt(L,hip,src,dst,floor=True):
    """L (T,17,4) turns relative to the parent, hip (T,3): from the body src to the body dst (Skin). floor=False: a clip off the ground"""
    r0,r1=src.rest,dst.rest; leg=lambda r:np.linalg.norm(r[12]-r[11])+np.linalg.norm(r[13]-r[12]); arm=lambda r:np.linalg.norm(r[6]-r[5])+np.linalg.norm(r[7]-r[6])
    W=world(L); P=fkr(W,hip,r0); k=leg(r1)/leg(r0); ka=arm(r1)/arm(r0); H=hip*k; H[:,1]=(hip[:,1]-r0[0,1])*k+r1[0,1]
    # low hips: from standing height to sitting height
    lo0=src.low('body',W,P); W1=W.copy(); foot=[]
    for i in(11,14):
        t=P[:,i+2]*k; t[:,1]=(P[:,i+2,1]-r0[i+2,1])*k+r1[i+2,1]; foot.append((i,t))
    def legs(H):
        w=W1
        for i,t in foot: w=limb(w,H,r1,i,t)
        return w
    W2=legs(H)
    for _ in range(3): # what lay on the ground still does
        g=dst.low('body',W2,fkr(W2,H,r1))-lo0*k; near=1-step(.05,.25,lo0); H=H.copy(); H[:,1]-=np.where(floor,g*near,0); W2=legs(H)
    Q=fkr(W2,H,r1); tg=[Q[:,7].copy(),Q[:,10].copy()]
    # hands: together, on the head, on the ground
    d=np.linalg.norm(P[:,7]-P[:,10],axis=1); w=(1-step(.2,.34,d))[:,None]; mid=(Q[:,7]+Q[:,10])/2
    for n,j,s in((0,7,1),(1,10,-1)): tg[n]=tg[n]*(1-w)+(mid+(P[:,j]-(P[:,7]+P[:,10])/2)*(k+ka)/2)*w
    for n,j in((0,7),(1,10)):
        c0=R.from_quat(W[:,4]).inv().apply(P[:,j]-P[:,4]); hd=np.linalg.norm(c0-[0,.15,.03],axis=1); w=(1-step(.2,.34,hd))[:,None]; tg[n]=tg[n]*(1-w)+(Q[:,4]+R.from_quat(W2[:,4]).apply(c0*1.12))*w
        w=1-step(.1,.24,P[:,j,1]); tg[n][:,1]=tg[n][:,1]*(1-w)+P[:,j,1]*w if floor else tg[n][:,1]
    for n,i in((0,5),(1,8)): W2=limb(W2,H,r1,i,tg[n])
    return local(W2),H
