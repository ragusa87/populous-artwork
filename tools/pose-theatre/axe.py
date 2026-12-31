"""The Brave's axe, for chopping and building: python3 axe.py <scratch>/axe.json, then python3 prop.py <scratch>/axe.json props/axe.json
The model is Quaternius' camp axe (CC0), its three materials as three parts, so that props/axe.json can give each a colour.
export.py calls hold(): the Brave's hands follow the axe, so that the blade goes into the tree or the post in front of them, and never through their body."""
import json,sys,os
import numpy as np
from adapt import *
from scipy.spatial.transform import Slerp
# for a body 1.6 m high: second, place of the right hand's grip, where the handle points, where the blade points (+X its left, +Z ahead)
HOLD={'chop__side_swing_at_the_trunk':dict(left=True,keys=[(0,(-.27,1.10,.10),(-.25,.85,-.35),(-1,0,.45)),(.42,(-.33,1.20,.02),(-.25,.62,-.72),(-1,.15,.1)),(.50,(-.24,1.10,.28),(-.80,.12,.45),(.4,-.1,1)),(.58,(.06,.98,.37),(.10,-.10,1),(1,-.18,0)),(.84,(.06,.98,.36),(.13,-.09,1),(1,-.18,0)),(1.02,(-.12,1.02,.30),(-.45,.45,.75),(.6,0,.6)),(1.292,(-.27,1.10,.10),(-.25,.85,-.35),(-1,0,.45))]),
 'hammer__kneeling_at_a_post':dict(left=False,keys=[(0,(-.21,1.00,.16),(-.12,.90,-.35),(0,.3,1)),(.30,(-.22,1.04,.13),(-.12,.78,-.60),(0,.5,1)),(.42,(-.10,.66,.38),(.10,.02,1),(.05,-1,0)),(.56,(-.10,.67,.38),(.10,.06,1),(.05,-1,0)),(.958,(-.21,1.00,.16),(-.12,.90,-.35),(0,.3,1))])}
def hold(n,L,hip,rest):
    H=HOLD[n]; t=np.arange(len(L))/24; K=H['keys']; kt=np.array([k[0] for k in K]); u=lambda v:np.array(v,float)/np.linalg.norm(v); M=[]
    for _,_,d,e in K: d=u(d); e=np.array(e,float); e=u(e-(e@d)*d); M.append(np.stack([-e,np.cross(d,-e),d],1)) # the blade is where the fingers point, the handle where the thumb is
    t=np.minimum(t,kt[-1]); i=np.clip(np.searchsorted(kt,t,'right')-1,0,len(kt)-2); f=(t-kt[i])/(kt[i+1]-kt[i]); f=f*f*(3-2*f) if len(kt)<3 else f+.55*(f*f*(3-2*f)-f); q=Slerp(np.arange(len(kt)),R.from_matrix(np.array(M)))(i+f)
    g=np.array([k[1] for k in K]); g=(g[i]*(1-f[:,None])+g[i+1]*f[:,None])*rest[4,1]/1.36; W=world(L)
    def put(W,j,q,g,o): V=W.copy(); V[:,j+2]=q.as_quat(); V=limb(V,hip,rest,j,g-q.apply(o)); V[:,j+2]=q.as_quat(); return V
    W=put(W,8,q,g,(-.07,-.028,.01))
    if H['left']: W=put(W,5,q*R.from_euler('z',180,degrees=True),g+q.apply([0,0,-.085]),(.07,-.028,.01)) # the other hand below, facing the first
    return local(W)
if __name__=='__main__':
    b=open('props/quaternius/axe.glb','rb').read(); n=int.from_bytes(b[12:16],'little'); g=json.loads(b[20:20+n]); b=b[28+n:]
    def A(i):
        a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; t={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']]; k=dict(SCALAR=1,VEC2=2,VEC3=3)[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride',0) or np.dtype(t).itemsize*k
        return np.stack([np.frombuffer(b,t,k,o+s*j) for j in range(a['count'])])
    P=[(g['materials'][p['material']]['name'],A(p['attributes']['POSITION']),A(p['attributes']['NORMAL']),A(p['indices'])) for m in g['meshes'] for p in m['primitives']]
    json.dump(dict(parts=[dict(name=n,img=None,p=p.ravel().tolist(),n=q.ravel().tolist(),u=[0,0]*len(p),i=i.ravel().tolist()) for n,p,q,i in P],images=[]),open(sys.argv[1],'w'))
