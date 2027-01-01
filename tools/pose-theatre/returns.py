"""Back to guard: one short clip from the end of each fight move to the guard. The game shows ready-made pictures and cannot
blend, so these are drawn too. A foot that has to move steps; the other one stays put. Moves that already end on guard need none."""
from rig import *
PIC=12                                  # pictures a second of a return
MOVES=('strike','trade','kick','reel','shoved','throw')
ss=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
def far(c,G):
    """how far the last picture is from the guard: the whole body, then each foot along the ground"""
    a=fk(c.W[-1:],c.hip[-1:])[0]; b=fk(G.W[:1],G.hip[:1])[0]
    return np.linalg.norm(a-b,axis=1).max(),[np.linalg.norm((a-b)[i,[0,2]]) for i in (13,16)]
def back(c,G):
    """the clip that brings c home, or None"""
    d,ft=far(c,G)
    if d<.15: return None
    a=fk(c.W[-1:],c.hip[-1:])[0]; b=fk(G.W[:1],G.hip[:1])[0]
    big=max(ft)>.2; pics=5 if min(ft)>.2 else 3 if big else 2     # pictures between the two poses
    T=(pics+1)*FPS//PIC+1; x=np.linspace(0,1,T); W=np.zeros((T,17,4)); W[...,3]=1
    # the foot furthest from its place goes first
    order=[13,16] if ft[0]>=ft[1] else [16,13]; win={order[0]:(0,.55),order[1]:(.45,1)} if min(ft)>.08 else {i:(0,1) for i in order}
    e=ss(x); la=c.W[-1]; lb=G.W[0]; sl=lambda i,u:Slerp([0,1],R.from_quat([la[i],lb[i]*(1 if la[i]@lb[i]>=0 else -1)]))(u)
    loc=lambda Q,i:R.from_quat(Q[PAR[i]]).inv()*R.from_quat(Q[i])
    for i in range(5): W[:,i]=sl(i,e).as_quat()
    for i in range(5,11): # arms: turn at the joints, so that they keep their length and their hold
        p,q=loc(la,i).as_quat(),loc(lb,i).as_quat(); q=q if p@q>=0 else -q
        W[:,i]=(R.from_quat(W[:,PAR[i]])*Slerp([0,1],R.from_quat([p,q]))(e)).as_quat()
    hip=c.hip[-1]*(1-e[:,None])+G.hip[0]*e[:,None]; o=Clip(W,hip,False)
    for S,i in (('L',13),('R',16)):
        s0,s1=win[i]; u=ss((x-s0)/(s1-s0)); L=np.linalg.norm((b-a)[i,[0,2]]); f=a[i]*(1-u[:,None])+b[i]*u[:,None]
        if L>.05: f[:,1]+=np.sin(np.pi*np.clip((x-s0)/(s1-s0),0,1))*min(.09,.035+L*.16)
        kn=lambda P,w:R.from_quat(w[i-2]).apply([0,0,1.])
        k=kn(a,la)*(1-u[:,None])+kn(b,lb)*u[:,None]; rot=sl(i,u); j=i-2
        # legs too short for the step: the hips come down
        A=hip+R.from_quat(W[:,0]).apply(OFF[j]); hz=np.linalg.norm((A-f)[:,[0,2]],axis=1); hip[:,1]-=np.clip(A[:,1]-f[:,1]-np.sqrt(np.maximum(.01,.667**2-hz**2)),0,.12)
        win[i]=(f,k,rot)
    P=fk(o.W,hip)
    for S,i in (('L',13),('R',16)):
        f,k,rot=win[i]; q1,q2=ik(P[:,i-2],f,.33,.34,k,np.array([0,-1.,0]),np.array([0,0,1.])); W[:,i-2]=q1.as_quat(); W[:,i-1]=q2.as_quat(); W[:,i]=rot.as_quat()
    W[0]=la; W[-1]=lb; hip[0]=c.hip[-1]; hip[-1]=G.hip[0]
    return o,pics
def make(out):
    """OUT entries for every fight move that needs one"""
    G={o['label']:o['clip'] for o in out if o['pose']=='_guard'}; r=[]
    for o in out: # the steps, with the weapon held as on guard
        if o['pose'] in('_step','_back'):
            c=o['clip'].copy(); w=G['Weapon ready'].W[0]; d=R.from_quat(o['clip'].W[:,0])*R.from_quat(o['clip'].W[0,0]).inv()
            for i in range(1,11): c.W[:,i]=(d*R.from_quat(w[i])).as_quat()
            r.append({**{k:v for k,v in o.items() if k!='clip'},'label':o['label']+', armed','who':'warrior','prop':'arm','clip':c})
    for o in out:
        if o['pose'] not in MOVES: continue
        arm=o.get('prop') in('arm','club')
        for w in ((1,) if arm else (0,1) if o['pose'] in('reel','shoved') or o['label'] in('Two-hand shove','Heavy punch','Push kick to the belly') else (0,)): # anyone can be hit, shove, punch or kick: fists or weapon to go back to
            b=back(o['clip'],G['Weapon ready' if w else 'Fists up'])
            if b: r.append({'who':'warrior' if w else o.get('who'),**({'prop':'arm'} if w else {}),'pose':'_return','label':'After: '+o['label']+(', armed' if w and not arm else ''),'of':o['pose']+':'+o['label'],'armed':w,
              'pics':b[1],'clip':b[0],'kind':'made','src':'Made for this project','by':'Computed, by Claude','lic':'Yours: no third-party material'})
    return r
