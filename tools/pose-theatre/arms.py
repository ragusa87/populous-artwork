from rig import *
from scipy.ndimage import gaussian_filter1d as gf
def split(q):
    a=q.as_quat(); t=a.copy(); t[:,1:3]=0; n=np.linalg.norm(t,axis=1,keepdims=True); t=np.where(n>1e-6,t/np.maximum(n,1e-9),[0,0,0,1.]); t*=np.where(t[:,3:]<0,-1,1); tw=R.from_quat(t); return q*tw.inv(),tw
ang=lambda tw:np.degrees(2*np.arctan2(tw.as_quat()[:,0],tw.as_quat()[:,3]))
rx=lambda d:R.from_rotvec(np.outer(d,[1.,0,0]),degrees=True)
soft=lambda x,l:l*np.tanh(x/l)
def unw(x):
    x=np.degrees(np.unwrap(np.radians(x))); return x-360*np.round(np.median(x)/360)
Q=lambda c,j:R.from_quat(c.W[:,I[j]])
def stats(c):
    o=[]
    for S in 'LR':
        ch,u,f,h=[Q(c,j) for j in('chest','arm'+S,'fore'+S,'hand'+S)]; P=fk(c.W,c.hip); el=P[:,I['fore'+S]]-P[:,I['arm'+S]]; wr=P[:,I['hand'+S]]-P[:,I['arm'+S]]
        tw=[np.abs(ang(split(a.inv()*b)[1])).max() for a,b in((ch,u),(u,f),(f,h))]; bend=np.degrees(split(f.inv()*h)[0].magnitude()).max()
        flip=np.linalg.norm(np.diff(el,axis=0),axis=1).max()-np.linalg.norm(np.diff(wr,axis=0),axis=1).max()
        o.append((bend,max(tw),max(np.degrees((a[:-1].inv()*a[1:]).magnitude()).max() for a in(u,f,h)),flip))
    return np.array(o).max(0)
def mrot(a,b):
    """smallest rotation taking direction a to b"""
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); n=np.linalg.norm(v)
    return R.identity() if n<1e-7 else R.from_rotvec(v/n*np.arctan2(n,a@b))
def flow(q,lim,loop):
    """follow the limb without sudden rolls: carry last frame's roll along, then ease toward the wanted one"""
    X=np.array([1.,0,0]); T=len(q); o=q.as_quat().copy(); cur=q[0]
    for p in range(2 if loop else 1):
        for t in range(T):
            m=mrot(cur.apply(X),q[t].apply(X))*cur; d=(m.inv()*q[t]).as_rotvec(degrees=True)[0]; cur=m*R.from_rotvec([np.clip(d,-lim,lim),0,0],degrees=True); o[t]=cur.as_quat()
    return R.from_quat(o)
def elbows(c,S):
    P=fk(c.W,c.hip); a,f,h=[P[:,I[j+S]] for j in('arm','fore','hand')]; wr=np.linalg.norm(np.diff(h-a,axis=0),axis=1).max(); el=np.linalg.norm(np.diff(f-a,axis=0),axis=1).max()
    if el-wr<.02: return
    ax=h-a; L=np.linalg.norm(ax,axis=1,keepdims=True); ax/=L; e=f-a; al=(e*ax).sum(1,keepdims=True); p=e-al*ax; r=np.linalg.norm(p,axis=1,keepdims=True)
    ch=Q(c,'chest'); p=ch.apply(gf(ch.inv().apply(p),3.2,axis=0,mode='wrap' if c.loop else 'nearest')); p-=(p*ax).sum(1,keepdims=True)*ax; p/=np.maximum(np.linalg.norm(p,axis=1,keepdims=True),1e-6)
    E=al*ax+p*r; X=np.array([1. if S=='L' else -1.,0,0]); hq=Q(c,'hand'+S); rel=Q(c,'fore'+S).inv()*hq
    for j,d in(('arm',E),('fore',h-a-E)):
        q=Q(c,j+S); c.W[:,I[j+S]]=np.array([(mrot(q[t].apply(X),d[t])*q[t]).as_quat() for t in range(c.T)])
def fix(c,held='',ours=False):
    """rebuild the roll of each arm from the shoulder down, so no joint is wrung; positions of elbow and wrist do not change"""
    c=c.copy(); lp=c.loop
    for S in 'LR':
        elbows(c,S)
        ch,u,f,h=[Q(c,j) for j in('chest','arm'+S,'fore'+S,'hand'+S)]
        u0=ch*split(ch.inv()*u)[0]; f0=u0*split(u0.inv()*f)[0]; s,t=split(f0.inv()*h); w=unw(ang(t))
        if S in held: nh=ch*flow(ch.inv()*h,26,lp) if ours else h; r=soft(unw(ang(split(f0.inv()*nh)[1])),110)
        else:
            v=split(f.inv()*h)[0].as_rotvec(degrees=True); v=v  # bend is kept in the hand's own frame below
            v=s.as_rotvec(degrees=True); m=np.linalg.norm(v,axis=1); s=R.from_rotvec(v*(np.where(m>30,30+18*np.tanh((m-30)/40),m)/np.maximum(m,1e-6))[:,None],degrees=True)
            r=gf(soft(w,80),1.2,mode='nearest'); nh=f0*s*rx(r)
        c.W[:,I['arm'+S]]=(ch*flow(ch.inv()*(u0*rx(r*.2)),20,lp)).as_quat(); c.W[:,I['fore'+S]]=(ch*flow(ch.inv()*(f0*rx(r*.6)),26,lp)).as_quat(); c.W[:,I['hand'+S]]=nh.as_quat() if S in held else (ch*flow(ch.inv()*nh,32,lp)).as_quat()
    return c
