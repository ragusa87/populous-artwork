"""Put shoes on a unit's body: python3 shoes.py <kind> [<kind> ...]     (fit_model.py add does it by itself); then run export.py
units/<kind>.json, "shoes": {model: number of the shoe (a_prop_shoes_v01_pieces); colour, sole: its colours; wide, long: how much
larger than the foot (1.2, 1.08); high: its height next to its length (1: as drawn)}.
Each shoe is sized and turned to its foot. The foot inside is taken away, so that no toe comes through, and the leg gets thin enough for
the opening. The shoe follows the foot; above the ankle it follows the shin more and more."""
import sys,json,base64,io,struct
import numpy as np
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from rig import I
AT='../../concept/universes/universe-a/generated/models/a_prop_shoes_v01_pieces/shoe_%02d.glb'
def read(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); B=b[28+n:]; o=[]
    for a,v in zip(g['accessors'],g['bufferViews']): k=3 if a['type']=='VEC3' else 1; o.append(np.frombuffer(B,'<f4' if a['componentType']==5126 else '<u4',a['count']*k,v['byteOffset']).reshape(-1,k))
    return o[0].astype(float),o[1].astype(float),o[2].reshape(-1,3).astype(int)
def pieces(P,T): # the bands and soles it is made of
    _,b=np.unique(np.round(P,5),axis=0,return_inverse=True); b=b.ravel(); q=b[T]; return connected_components(coo_matrix((np.ones(len(q)*2),(np.r_[q[:,0],q[:,1]],np.r_[q[:,1],q[:,2]])),shape=(b.max()+1,)*2))[1][b]
def put(b,q):
    assert 'shoes' not in b,'this body has shoes already: run fit_model.py add first'
    d=lambda a,t,c:np.frombuffer(base64.b64decode(b[a]),t).reshape(-1,c); P=d('pos','<i2',3)/1e4; N=d('nor','i1',3)/127.; Q=d('uv','<u2',2)/65535.; K=d('ji','u1',4).astype(int); W=d('jw','u1',4).astype(int); T=d('idx','<u2',3).astype(int); F=d('tri','u1',1)[:,0]; R=np.array(b['rest'])
    p0,n0,t0=read(AT%q['model']); c0=pieces(p0,t0); H=np.ptp(p0[:,1]); sole=p0[:,1]<.2*H; c0h=np.array([p0[c0==i,1].max() for i in range(c0.max()+1)])
    wl=lambda js:(W*np.isin(K,js)).sum(1)/255; new=[]; P=P.copy(); gone=np.zeros(len(T),bool)
    for s,m in(('L',1),('R',-1)):
        a=R[I['foot'+s]]; leg=wl([I['foot'+s],I['shin'+s]])>.6; near=leg&(np.hypot(P[:,0]-a[0],P[:,2]-a[2])<.3)
        f=P[near&(P[:,1]<.06)][:,[0,2]]; c=f.mean(0); v=np.linalg.eigh((f-c).T@(f-c))[1][:,1]; v*=np.sign(v[1]); u=np.array([v[1],-v[0]]) # along the foot, across
        l=(f-c)@v; w=(f-c)@u; L=np.ptp(l); wd=np.ptp(w); k=L*q.get('long',1.08)/np.ptp(p0[sole,2]); kx=wd*q.get('wide',1.2)/np.ptp(p0[sole,0]); ky=k*q.get('high',1); x=p0*[kx*m,ky,k]
        mid=(l.min()+l.max())/2; wm=(w.min()+w.max())/2; put=lambda y:np.stack([c[0]+y[:,0]*u[0]+(y[:,2]+mid)*v[0]+wm*u[0],y[:,1],c[1]+y[:,0]*u[1]+(y[:,2]+mid)*v[1]+wm*u[1]],1); X=put(x)
        n=n0/[kx*m,ky,k]; n/=np.linalg.norm(n,axis=1,keepdims=True); n=np.stack([n[:,0]*u[0]+n[:,2]*v[0],n[:,1],n[:,0]*u[1]+n[:,2]*v[1]],1)
        # the opening: its rim around the leg
        top=X[:,1].max(); back=X[(x[:,2]<np.quantile(x[:,2],.45))]; rim=np.quantile(back[:,1],.97); r=back[(back[:,1]>rim*.8)]; oc=(r[:,[0,2]].min(0)+r[:,[0,2]].max(0))/2
        leg_c=P[near&(np.abs(P[:,1]-rim)<.03)][:,[0,2]]; lc=(leg_c.min(0)+leg_c.max(0))/2 if len(leg_c) else a[[0,2]]
        g=np.clip(X[:,1]/rim,0,1)**1.5; X[:,[0,2]]+=(lc-oc)*g[:,None]*np.clip(1-(x[:,2]-np.quantile(x[:,2],.45))/(.4*np.ptp(x[:,2])),0,1)[:,None] # the shaft leans to the leg
        cut=rim*.55; low=near&(P[:,1]<cut); gone|=low[T].all(1)|(near[T].all(1)&(P[T][:,:,1].mean(1)<cut))
        rr=np.ptp(r[:,[0,2]],axis=0)/2*.8; e=near&(P[:,1]<rim*1.0); dx=(P[e][:,[0,2]]-lc)/rr; z=np.maximum(np.linalg.norm(dx,axis=1),1); P[np.ix_(e,[0,2])]=lc+(P[e][:,[0,2]]-lc)/z[:,None]; P[e,1]=np.maximum(P[e,1],cut*.6)
        h=np.clip((X[:,1]-a[1]*.75)/.09,0,1); h=np.round(h*h*(3-2*h)*.9*255).astype(int); kk=np.zeros((len(X),4),int); ww=kk.copy(); kk[:,0]=I['foot'+s]; kk[:,1]=I['shin'+s]; ww[:,0]=255-h; ww[:,1]=h
        new.append((X,n,kk,ww,t0 if m>0 else t0[:,::-1])); print(s,'foot %.3f x %.3f m, shoe up to %.3f, opening at %.3f'%(L,wd,top,rim))
    # its colours: a row of plain squares under the unit's picture
    im=Image.open(io.BytesIO(base64.b64decode(b['tex'].split(',')[1]))).convert('RGB'); A,E=im.size; z=32; hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)]); base,so=hx(q['colour']),hx(q.get('sole',q['colour'])); pal=[base,base*.8,base*1.22,base*.9,so]
    out=Image.new('RGB',(A,E+z)); out.paste(im,(0,0)); [out.paste(tuple(np.clip(c,0,255).astype(int)),(i*z,E,i*z+z,E+z)) for i,c in enumerate(pal)]; Q=Q*[1,E/(E+z)]
    big=np.bincount(c0).argmax(); w=np.where(c0h[c0]<.3*H,4,np.where(c0==big,0,1+c0%3)); uv=np.stack([(w+.5)*z/A,np.full(len(w),(E+z/2)/(E+z))],1)
    T=T[~gone]; F=F[~gone]; used=np.unique(T); re=np.zeros(len(P),int); re[used]=np.arange(len(used)); o=len(used); PP=[P[used]];NN=[N[used]];QQ=[Q[used]];KK=[K[used]];WW=[W[used]];TT=[re[T]]
    for X,n,k,ww,t in new: PP.append(X);NN.append(n);QQ.append(uv);KK.append(k);WW.append(ww);TT.append(t+o);o+=len(X)
    P,N,Q,K,W,T=map(np.concatenate,(PP,NN,QQ,KK,WW,TT)); assert len(P)<65536; f=io.BytesIO(); out.save(f,'JPEG',quality=90); e=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); F=np.r_[F,np.zeros(len(T)-len(F),int)]
    b.update(n=len(P),tris=len(T),pos=e(np.round(P*1e4),'<i2'),nor=e(np.round(np.clip(N,-1,1)*127),'i1'),uv=e(np.round(Q*65535),'<u2'),ji=e(K,'u1'),jw=e(W,'u1'),idx=e(T,'<u2'),tri=e(F,'u1'),tex='data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode(),shoes=q['model']); print(b['name'],'shoe',q['model'],':',int(gone.sum()),'triangles of the feet taken away,',len(T),'in all'); return b
if __name__=='__main__':
    B=json.load(open('page/data/bodies.json'))
    for k in sys.argv[1:]: put(B[k],json.load(open(f'units/{k}.json'))['shoes'])
    json.dump(B,open('page/data/bodies.json','w'))
