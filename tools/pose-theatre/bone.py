"""The Warrior's bone club: how far apart the two must stand for it to land, and when. python3 bone.py: the table, image by image.
The blows come from movements where the weapon passes beside the enemy: aim() turns his chest into the blow, feet in place.
export.py keeps the distances in clips.json (units.warrior.reach) and in moves.json (warrior_distance)."""
import json,numpy as np
from scipy.spatial.transform import Rotation as R
from staff import b64,N,world,fkr,points,skin,local,ease,OFF
def shape():
    """the bone as balls along its length: where they are in the hand, how thick"""
    b=json.load(open('page/data/props.json'))['bone']; p=b64(b['pos'],'<i2').reshape(-1,3)/1e4; z=np.linspace(p[:,2].min()+.03,p[:,2].max()-.045,16); o=[]
    for a in z: q=p[np.abs(p[:,2]-a)<.045]; c=(q.min(0)+q.max(0))/2; o.append((c[0],c[1],a,(q[:,:2].max(0)-q[:,:2].min(0)).min()/2))
    return np.array(o)
def aim(c,L,hip,rest):
    """his chest turns into the blow, so that the bone's head is straight ahead at the moment of contact; hips, legs and eyes stay as they were"""
    W=world(L); k=int(round(c['hit']*24)); T=len(L); t=np.arange(T); e=ease((t-k+6)/5)*ease((T-1-t)/max(1,T-1-k-3)); a=0.
    for _ in range(6): # a little too much or too little at first: the shoulders do not turn around the hips
        V=W.copy()
        for i,s in((1,.5),*((i,1) for i in(2,3,5,6,7,8,9,10))): V[:,i]=(R.from_rotvec(np.outer(e*a*s,(0,1,0)))*R.from_quat(W[:,i])).as_quat()
        V[:,3]=(R.from_rotvec(np.outer(e*a*.5,(0,1,0)))*R.from_quat(W[:,3])).as_quat()
        P=fkr(V[k:k+1],hip[k:k+1],rest)[0]; h=R.from_quat(V[k,10]); p=P[10]+h.apply(OFF['R'])+h.apply((0,0,.45)); a-=np.arctan2(p[0],p[2]-P[0,2])
    return local(V),hip,float(np.degrees(a))
def touch(L,hip,body,foe,fL,fh,turn=None):
    """for each image: the farthest distance at which the bone goes 2 cm in, on a foe on guard (arms left out), the height, and where on the bone (m from the hand)"""
    B=shape(); W=world(L); P=fkr(W,hip,np.array(body['rest'])); h=R.from_quat(W[:,10]); g=P[:,10]+h.apply(OFF['R']); q=R.identity() if not turn else R.from_rotvec(np.radians(turn[0])*np.array((np.cos(np.radians(turn[1])),np.sin(np.radians(turn[1])),0)))
    r=np.array(foe['rest']); V,J,w=points(foe,.03); k=~np.isin(J[:,0],(6,7,9,10)); F=world(fL[:1]); X=skin(V[k],J[k],w[k],F,fkr(F,fh[:1],r),r)[0]*[-1,1,-1]; out=[]
    for t in range(len(L)):
        A=g[t]+h[t].apply(q.apply(B[:,:3])); d=X[:,None]-A[None]; s=(B[:,3]-.02)**2-(d[...,:2]**2).sum(2) # he stands at distance D along Z: touches when |dz + D| < root(s)
        D=np.where(s>0,-d[...,2]+np.sqrt(np.maximum(s,0)),-9); a,b=np.unravel_index(D.argmax(),D.shape); out.append((D[a,b],X[a,1],B[b,2]) if D[a,b]>0 else (0,0,0))
    return np.array(out)
if __name__=='__main__':
    D=json.load(open('page/data/clips.json')); B=json.load(open('page/data/bodies.json')); cl={(c['pose'],c['label']):c for c in D['clips']}
    def mv(u,c): U=D['units'].get(u) or dict(data=D['data'],off={str(x['id']):x['off'] for x in D['clips']}); a=b64(U['data'],'<i2').reshape(-1,71).astype(float)[U['off'][str(c['id'])]:][:c['T']]; return N(a[:,:68].reshape(-1,17,4)),a[:,68:]/8000
    for c in D['clips']:
        if c.get('atk')!='W' or str(c['id']) not in D['units']['warrior']['off']: continue
        for u,gd in(('brave','Fists up'),('warrior','Weapon ready')):
            f=mv(u,cl[('_guard',gd)]); t=touch(*mv('warrior',c),B['warrior'],B[u],*f); k=round(c['hit']*24); print(c['label'],'on',u,'| lands at image',k,'from',round(t[k,0],2),'m, at a height of',round(t[k,1],2),'m; would touch earlier' if t[:k,0].max()>t[k,0]+.03 else 'm; not before'); print('   ',' '.join(f'{i}:{a:.2f}/{h:.1f}' for i,(a,h,z) in enumerate(t)))
