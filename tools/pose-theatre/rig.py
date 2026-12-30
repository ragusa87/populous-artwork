import numpy as np
from scipy.spatial.transform import Rotation as R, Slerp
from scipy.interpolate import PchipInterpolator
from src import *
FPS=24
J=['hips','spine','chest','neck','head','armL','foreL','handL','armR','foreR','handR','thighL','shinL','footL','thighR','shinR','footR']
I={n:i for i,n in enumerate(J)}
PAR=[-1,0,1,2,3, 2,5,6, 2,8,9, 0,11,12, 0,14,15]
REST=np.array([[0,.80,0],[0,.92,0],[0,1.06,0],[0,1.27,0],[0,1.33,0],[.19,1.21,0],[.475,1.21,0],[.738,1.21,0],[-.19,1.21,0],[-.475,1.21,0],[-.738,1.21,0],
 [.10,.76,0],[.10,.43,0],[.10,.09,0],[-.10,.76,0],[-.10,.43,0],[-.10,.09,0]],float)
OFF=np.array([REST[i]-(REST[PAR[i]] if PAR[i]>=0 else 0) for i in range(17)])
# points (joint, offset, radius) used for ground contact
PTS=[('footL',(0,-.06,-.05),.03),('footL',(0,-.065,.13),.025),('footR',(0,-.06,-.05),.03),('footR',(0,-.065,.13),.025),
 ('shinL',(0,0,.02),.06),('shinR',(0,0,.02),.06),('hips',(0,.0,-.04),.13),('chest',(0,.1,0),.15),('head',(0,.15,0),.17),
 ('handL',(.07,0,0),.04),('handR',(-.07,0,0),.04),('foreL',(0,0,0),.05),('foreR',(0,0,0),.05)]
def fk(W,hip):
    """W: (T,17,4) world rot quats, hip (T,3) -> joint positions"""
    T=len(hip); P=np.zeros((T,17,3)); P[:,0]=hip
    for i in range(1,17): P[:,i]=P[:,PAR[i]]+R.from_quat(W[:,PAR[i]]).apply(np.tile(OFF[i],(T,1)))
    return P
def low(W,P,pts=PTS):
    return np.min([P[:,I[j]][:,1]+R.from_quat(W[:,I[j]]).apply(np.tile(np.array(o,float),(len(P),1)))[:,1]-r for j,o,r in pts],0)
def ground(W,hip,lift=0.):
    hip=hip.copy(); hip[:,1]+=lift-low(W,fk(W,hip)); return hip
KK={'hips':'hips','spine':'spine','chest':'chest','head':'head','armL':'upperarm.l','foreL':'lowerarm.l','handL':'hand.l','armR':'upperarm.r','foreR':'lowerarm.r','handR':'hand.r','thighL':'upperleg.l','shinL':'lowerleg.l','footL':'foot.l','thighR':'upperleg.r','shinR':'lowerleg.r','footR':'foot.r'}
UU={'hips':'DEF-hips','spine':'DEF-spine.001','chest':'DEF-spine.003','neck':'DEF-neck','head':'DEF-head'}
for s in 'LR': UU.update({'arm'+s:'DEF-upper_arm.'+s,'fore'+s:'DEF-forearm.'+s,'hand'+s:'DEF-hand.'+s,'thigh'+s:'DEF-thigh.'+s,'shin'+s:'DEF-shin.'+s,'foot'+s:'DEF-foot.'+s})
CH={'armL':'foreL','foreL':'handL','armR':'foreR','foreR':'handR','thighL':'shinL','shinL':'footL','thighR':'shinR','shinR':'footR'}
_c={}
def lib(k):
    if k not in _c: _c[k]=G(UAL if k=='UAL' else f'{KAYKIT}/rig-medium-{k}.glb')
    return _c[k]
def between(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); c=np.cross(a,b); s=np.linalg.norm(c)
    return R.identity() if s<1e-8 else R.from_rotvec(c/s*np.arctan2(s,a@b))
class Clip:
    def __init__(s,W,hip,loop=True,fps=FPS): s.W=W; s.hip=hip; s.loop=loop; s.fps=fps
    def copy(s): return Clip(s.W.copy(),s.hip.copy(),s.loop)
    @property
    def T(s): return len(s.hip)
    @property
    def dur(s): return (s.T-1)/FPS
def retarget(k,name,speed=1.,loop=True,cut=None,travel=False):
    g=lib(k); m=UU if k=='UAL' else KK; d=g.dur(name); a,b=cut or (0,d); n=max(2,int(round((b-a)/speed*FPS))+1); ts=np.linspace(a,b,n)
    P,Q=g.world(name,ts); r=lib('UAL') if k=='UAL' else lib('general'); P0,Q0=r.world('A_TPose' if k=='UAL' else 'T-Pose',np.array([0.]))
    W=np.zeros((n,17,4)); W[...,3]=1
    for j,bn in m.items():
        i=g.name[bn]; i0=r.name[bn]; C=R.identity()
        if j in CH: C=between(REST[I[CH[j]]]-REST[I[j]], P0[0,r.name[m[CH[j]]]]-P0[0,i0])
        W[:,I[j]]=(R.from_quat(Q[:,i])*R.from_quat(Q0[0,i0]).inv()*C).as_quat()
    if 'neck' not in m: W[:,3]=np.array([Slerp([0,1],R.from_quat([W[t,2],W[t,4]]))(.5).as_quat() for t in range(n)])
    h=P[:,g.name[m['hips']]]; h0=P0[0,r.name[m['hips']]]; leg=.69/(.9 if k=='UAL' else .5)
    hip=(h-h0)*leg; y=h[:,1]/h0[1]*.8; hip[:,1]=np.where(h[:,1]<h0[1],y,.8+(h[:,1]-h0[1])*leg)
    if not travel: # keep in place: remove linear drift
        for ax in (0,2): hip[:,ax]-=np.linspace(0,hip[-1,ax]-hip[0,ax],n) if loop else 0
    f=[g.name[x] for x in (('DEF-foot.L','DEF-foot.R','DEF-toe.L','DEF-toe.R') if k=='UAL' else ('foot.l','foot.r','toes.l','toes.r'))]
    f0=[r.name[x] for x in (('DEF-foot.L','DEF-foot.R','DEF-toe.L','DEF-toe.R') if k=='UAL' else ('foot.l','foot.r','toes.l','toes.r'))]
    up=np.min([P[:,i][:,1]-P0[0,q,1] for i,q in zip(f,f0)],0); oth=np.min([P[:,g.name[m[j]]][:,1]-(.1 if j in('hips','chest','head') else .04) for j in ('hips','chest','head','handL','handR','shinL','shinR')],0)
    lift=np.clip(np.minimum(up,oth)-.012,0,None)*leg
    return Clip(W,ground(W,hip,lift),loop)
E=lambda p=0,y=0,r=0: R.from_euler('YXZ',[y,p,r],degrees=True)   # pitch(+ = lean forward), yaw(+ = turn to its left), roll
def basis(d,p):
    d=d/np.linalg.norm(d,axis=-1,keepdims=True); p=p-(p*d).sum(-1,keepdims=True)*d; n=np.linalg.norm(p,axis=-1,keepdims=True); p=p/np.maximum(n,1e-6); return np.stack([d,p,np.cross(d,p)],-1)
def ik(root,tgt,l1,l2,pole,d0,p0):
    v=tgt-root; L=np.linalg.norm(v,axis=1,keepdims=True); u=v/np.maximum(L,1e-6); L=np.clip(L,abs(l1-l2)+.02,(l1+l2)*.998)
    p=pole-(pole*u).sum(1,keepdims=True)*u; p/=np.maximum(np.linalg.norm(p,axis=1,keepdims=True),1e-6)
    c=(l1**2+L**2-l2**2)/(2*l1*L); s=np.sqrt(np.clip(1-c**2,0,1)); a=u*c+p*s; b=(u*L-a*l1)/l2
    B0=basis(np.tile(d0,(len(v),1)),np.tile(p0,(len(v),1))); f=lambda d:R.from_matrix(basis(d,p+1e-4*u)@np.swapaxes(B0,1,2))
    # hinge axis must be common: use plane normal
    return f(a),f(b)
AX={'L':np.array([1.,0,0]),'R':np.array([-1.,0,0])}
def set_arm(c,s,tgt,elbow=None,wrist=None,space='c',mix=1.):
    """tgt: (T,3) hand position; space c = relative to chest joint in the chest frame, w = world, h = relative to the head"""
    T=c.T; P=fk(c.W,c.hip); tgt=np.broadcast_to(np.asarray(tgt,float),(T,3)); fr={'c':'chest','h':'head'}.get(space)
    fw=R.from_quat(c.W[:,I[fr]]) if fr else None; t=P[:,I[fr]]+fw.apply(tgt) if fr else tgt
    if space=='c': # targets were written for a .46 arm: a stretched arm must stay stretched
        d=t-P[:,I['arm'+s]]; L=np.linalg.norm(d,axis=1,keepdims=True); t=P[:,I['arm'+s]]+d*(1+.19*np.clip((L-.33)/.1,0,1))
    e=np.broadcast_to(np.asarray(elbow if elbow is not None else (.5 if s=='L' else -.5,-.7,-.6),float),(T,3)); e=(fw or R.from_quat(c.W[:,2])).apply(e)
    a=I['arm'+s]; u,f=ik(P[:,a],t,.285,.263,e,AX[s],np.array([0,0,-1.]))
    h=f if wrist is None else f*(R.from_euler('YXZ',np.broadcast_to(np.asarray(wrist,float),(T,3))[:,[1,0,2]],degrees=True))
    for i,q in zip((a,a+1,a+2),(u,f,h)):
        c.W[:,i]=q.as_quat() if np.all(mix==1) else np.array([Slerp([0,1],R.from_quat([c.W[k,i],q.as_quat()[k]]))(np.broadcast_to(mix,T)[k]).as_quat() for k in range(T)])
    return c
def set_leg(c,s,ankle,rot,knee=None):
    T=c.T; P=fk(c.W,c.hip); a=I['thigh'+s]; F=R.from_euler('YXZ',np.broadcast_to(np.asarray(rot,float),(T,3))[:,[1,0,2]],degrees=True)
    k=F.apply([0,0,1]) if knee is None else np.broadcast_to(np.asarray(knee,float),(T,3)).astype(float)
    u,f=ik(P[:,a],np.broadcast_to(np.asarray(ankle,float),(T,3)),.33,.34,k,np.array([0,-1.,0]),np.array([0,0,1.]))
    for i,q in zip((a,a+1,a+2),(u,f,F)): c.W[:,i]=q.as_quat()
    return c
DEF=dict(hp=(0,.775,0),hr=(0,0,0),sr=(3,0,0),cr=(3,0,0),nr=(0,0,0),hL=(.27,-.27,.07),hR=(-.27,-.27,.07),eL=(.5,-.5,-.7),eR=(-.5,-.5,-.7),wL=(0,0,0),wR=(0,0,0),
  fL=(.12,.09,0),fR=(-.12,.09,0),aL=(0,8,0),aR=(0,-8,0),kL=None,kR=None,up=0.)
def author(keys,loop=True,ground_it=True,world=(),head=()):
    """keys: list of (time, {field:value}); missing fields keep the previous value. Fields: hp hips position, hr/sr/cr/nr rotations of hips, spine, chest, head
    (pitch,yaw,roll), hL/hR hand targets, eL/eR elbow directions, wL/wR wrists, fL/fR ankles (world), aL/aR foot angles, kL/kR knee directions, up = height above ground"""
    st=dict(DEF); st['kL']=(.15,0,1); st['kR']=(-.15,0,1); full=[]
    for t,k in keys: st={**st,**k}; full.append((t,dict(st)))
    if loop and any(np.any(np.asarray(full[0][1][f],float)!=np.asarray(full[-1][1][f],float)) for f in st): raise ValueError('loop keys do not close')
    ts=np.array([t for t,_ in full],float); T=int(round(ts[-1]*FPS))+1; x=np.linspace(0,ts[-1],T); v={}
    for f in st:
        A=np.array([np.atleast_1d(np.asarray(k[f],float)) for _,k in full]); 
        if loop and len(ts)>2: tt=np.concatenate([[ts[-2]-ts[-1]],ts,[ts[-1]+ts[1]]]); A=np.concatenate([A[-2:-1],A,A[1:2]])
        else: tt=ts
        v[f]=PchipInterpolator(tt,A,axis=0)(x)
    eu=lambda a:R.from_euler('YXZ',a[:,[1,0,2]],degrees=True); W=np.zeros((T,17,4)); W[...,3]=1
    h=eu(v['hr']); s=h*eu(v['sr']); c=s*eu(v['cr']); n=c*eu(v['nr']*.4); hd=n*eu(v['nr']*.6)
    for i,q in enumerate((h,s,c,n,hd)): W[:,i]=q.as_quat()
    cl=Clip(W,v['hp'].copy(),loop)
    for S in 'LR':
        set_leg(cl,S,v['f'+S],v['a'+S],v['k'+S]); 
    if ground_it: cl.hip=ground(cl.W,cl.hip,np.maximum(v['up'][:,0],0))
    for S in 'LR':
        sp='w' if 'h'+S in world else 'h' if 'h'+S in head else 'c'; set_arm(cl,S,v['h'+S],v['e'+S],v['w'+S],sp)
    return cl
def spin(c,pitch=None,yaw=None,roll=None,cy=.0):
    """rotate the whole body about the hips"""
    q=R.from_euler('YXZ',np.stack([np.broadcast_to(0. if a is None else a,c.T) for a in (yaw,pitch,roll)],1),degrees=True)
    for i in range(17): c.W[:,i]=(q*R.from_quat(c.W[:,i])).as_quat()
    return c
def seq(*cs,blend=.12):
    """join clips with a crossfade"""
    o=cs[0].copy(); n=max(1,int(blend*FPS))
    for c in cs[1:]:
        W=np.concatenate([o.W[:-n],np.zeros((n,17,4)),c.W[n:]]); H=np.concatenate([o.hip[:-n],np.zeros((n,3)),c.hip[n:]]); k=o.T-n
        for a in range(n):
            u=(a+1)/(n+1); H[k+a]=o.hip[-n+a]*(1-u)+c.hip[a]*u
            for i in range(17): W[k+a,i]=Slerp([0,1],R.from_quat([o.W[-n+a,i],c.W[a,i]]))(u).as_quat()
        o=Clip(W,H,cs[-1].loop)
    return o
def loopfix(c,blend=.2):
    """make a clip loop by fading its end into its start"""
    n=int(blend*FPS); 
    for a in range(n):
        u=(a+1)/n; k=c.T-n+a; c.hip[k]=c.hip[k]*(1-u)+c.hip[0]*u
        for i in range(17): c.W[k,i]=Slerp([0,1],R.from_quat([c.W[k,i],c.W[0,i]]))(u).as_quat()
    c.loop=True; return c
