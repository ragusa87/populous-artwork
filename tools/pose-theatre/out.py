from poses import OUT
from rig import *
import json,base64
from arms import fix
from concurrent.futures import ProcessPoolExecutor
HELD={'club':'R','arm':'R','axe':'R','hammer':'R','staff':'R','torch':'R','fruit':'R','book':'L','fireball':'LR'}
def _fx(o): return fix(o['clip'],HELD.get(o.get('prop'),''),o['kind']=='made')
with ProcessPoolExecutor() as _e:
    for o,c in zip(OUT,_e.map(_fx,OUT,chunksize=6)): o['clip']=c
import returns; OUT+=returns.make(OUT)
def tip(o,which):
    c=o['clip']; P=fk(c.W,c.hip)
    if which=='W': # middle of the blade: .55 along the grip axis (+z of the hand)
        return P[:,10]+R.from_quat(c.W[:,10]).apply([-.07,0,.42])
    if which=='F': a=P[:,16]+R.from_quat(c.W[:,16]).apply([0,-.03,.10]); b=P[:,13]+R.from_quat(c.W[:,13]).apply([0,-.03,.10]); return a if a[:,2].max()>b[:,2].max() else b
    h=[P[:,7]+R.from_quat(c.W[:,7]).apply([.08,0,0]),P[:,10]+R.from_quat(c.W[:,10]).apply([-.08,0,0])]; return h[0] if h[0][:,2].max()>h[1][:,2].max() else h[1]
R_=[];BIN=[];off=0
for n,o in enumerate(OUT):
    c=o['clip'];
    if o.get('prop')=='fireball':
        P=fk(c.W,c.hip); o['hand']='L' if P[:,7,2].max()>P[:,10,2].max()+.05 else 'R'; print(o['label'],o['hand'],np.argmax(P[:,7 if o['hand']=='L' else 10,2])/c.T)
    W=c.W; L=W.copy()
    for i in range(1,17): L[:,i]=(R.from_quat(W[:,PAR[i]]).inv()*R.from_quat(W[:,i])).as_quat()
    for t in range(1,c.T): s=np.sign((L[t]*L[t-1]).sum(1)); s[s==0]=1; L[t]*=s[:,None]
    a=np.concatenate([np.round(L.reshape(c.T,-1)*32767),np.round(c.hip*8000)],1).astype('<i2'); BIN.append(a.tobytes())
    m={k:v for k,v in o.items() if k!='clip' and v not in(None,'')}; m.update(id=n,off=off,T=c.T,loop=int(c.loop and not('atk' in o or 'react' in o or 'guard' in o))); off+=c.T
    if 'atk' in o:
        p=tip(o,o['atk']); z=p[:,2].copy(); z[(p[:,1]<.15)|(p[:,1]>1.6)]=-9; 
        if o['atk']=='W': # first frame where the blade is well forward at body height while moving fast
            v=np.linalg.norm(np.gradient(p,axis=0),axis=1)*FPS; ok=(p[:,2]>.45)&(p[:,1]<1.38)&(p[:,1]>.6); sc=np.where(ok,v*p[:,2]**2*(1-np.minimum(np.abs(p[:,0]),1)*.6),-9); k=int(sc.argmax()) if ok.any() else int(z.argmax())
        else: k=int(np.argmax(z>=z.max()-.015))
        m.update(hit=round(k/FPS,3),reach=round(float(p[k,2]),3),hy=round(float(p[k,1]),2)); print(o['pose'],o['label'],m['hit'],m['reach'],m['hy'],c.dur.__round__(2))
    R_.append(m)
json.dump(dict(fps=FPS,joints=J,parents=PAR,clips=R_,data=base64.b64encode(b''.join(BIN)).decode()),open('page/data/clips.json','w'),ensure_ascii=False); import os; print(off,'frames',os.path.getsize('page/data/clips.json'))
