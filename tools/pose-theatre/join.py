"""Make one skin out of limbs that Tripo delivered in several pieces: no joins at the knees, ankles and elbows.
    python3 join.py light.json units/<kind>.json joined.json      then give joined.json to fit_model.py add
units/<kind>.json, "join": {step: size of the grid in the model's own units, seam: how far around a cut the surface and the colour are
smoothed, colour: the skin's red, green, blue, even: 0 to 1, how much of the painted light and shadow goes, limbs: {new name: {parts,
faces, wrap: [from, to] distances from the middle between which the arm wears a cloth band, wrapcolour}}}.
Needs: pip install libigl xatlas scikit-image fast-simplification"""
import sys,json,base64,io,re
import numpy as np,igl,xatlas,fast_simplification
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as cc
from skimage.measure import marching_cubes
D=json.load(open(sys.argv[1])); U=json.load(open(sys.argv[2])); Q=U['join']; h,r=Q['step'],Q['seam']; mid=U['joints']['hips'][0]
def near(P,V,F): d,i,c=igl.point_mesh_squared_distance(P,V,F); return np.sqrt(d),i,c
def normals(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); v=np.zeros_like(V)
    for k in range(3): np.add.at(v,F[:,k],n)
    f=lambda a:a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-12); return f(n),f(v)
def smooth(P,ref,val,s,k=48,w=None):
    d,i=cKDTree(ref).query(P,k=min(k,len(ref))); e=np.exp(-(d/s)**2)+1e-9
    if w is not None: e=e*w[i]
    return (val[i]*e[...,None]).sum(1)/e.sum(1,keepdims=True)
def shut_ends(p,f,u): # a lid on every open end, or an open tube has no inside
    _,b=np.unique(np.round(p,6),axis=0,return_inverse=True); b=b.ravel(); e={}
    for t in f:
        for i in range(3): e[(b[t[i]],b[t[(i+1)%3]])]=(t[i],t[(i+1)%3])
    nx={j:(i,v) for (i,j),v in e.items() if (j,i) not in e}; F=[f]; P=[p]; W=[u]; n=len(p)
    while nx:
        s=c=next(iter(nx)); r=[]
        while c in nx: c,v=nx.pop(c); r.append(v)
        if c!=s or len(r)<3: continue
        k=[v[0] for v in r]; P.append(p[k].mean(0)[None]); W.append(u[k].mean(0)[None]); F.append(np.array([[v[1],v[0],n] for v in r])); n+=1
    P,F,W=map(np.concatenate,(P,F,W)); q=(P-P.mean(0))[F]
    if (q[:,0]*np.cross(q[:,1],q[:,2])).sum()<0: F=F[:,::-1] # a piece delivered inside out
    return P,F,W
for name,L in Q['limbs'].items():
    M=[m for m in D['parts'] if m['i'] and re.fullmatch(L['parts'],m['name'])]; assert M,name; S=[]
    for m in M:
        p=np.array(m['p'],float).reshape(-1,3); f=np.array(m['i']).reshape(-1,3); p,f,mu=shut_ends(p,f,np.array(m['u'],float).reshape(-1,2)); _,a,b=np.unique(np.round(p,6),axis=0,return_index=True,return_inverse=True); g=b.ravel()[f]
        S.append(dict(p=p,f=f,u=mu,V=np.ascontiguousarray(p[a]),F=np.ascontiguousarray(g.astype(np.int64)),im=np.asarray(Image.open(io.BytesIO(base64.b64decode(D['images'][m['img']]['data']))).convert('RGB')).astype(float)))
    lo=np.min([s['p'].min(0) for s in S],0)-6*h; hi=np.max([s['p'].max(0) for s in S],0)+6*h; ax=[np.arange(a,b,h) for a,b in zip(lo,hi)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=G.shape[:3]; G=G.reshape(-1,3)
    inside=np.max([igl.fast_winding_number(s['V'],s['F'],G) for s in S],0)>.5
    # the faces one can see: not those that close a piece where it meets the next
    V=np.concatenate([s['p'] for s in S]); o=np.cumsum([0]+[len(s['p']) for s in S]); F=np.concatenate([s['f']+a for s,a in zip(S,o)]); who=np.repeat(range(len(S)),[len(s['f']) for s in S]); fn,_=normals(V,F); c=V[F].mean(1)
    hid=np.zeros(len(F),bool)
    for k,s in enumerate(S): hid|=(who!=k)&(igl.fast_winding_number(s['V'],s['F'],c+fn*h*1.2)>.5)
    V=np.ascontiguousarray(V); E=np.ascontiguousarray(F[~hid].astype(np.int64)); ew=who[~hid]; d,_,_=near(G,V,E); f=np.where(inside,-d,d).reshape(sh)
    close=np.sort(np.stack([near(G,V,np.ascontiguousarray(E[ew==k]))[0] for k in range(len(S))]),0)[1] if len(S)>1 else np.full(len(G),9.); w=np.clip(1.6-close/r,0,1).reshape(sh); w=w*w*(3-2*w)
    b=max(1,int(round(r/h/2))); shut=nd.grey_closing(-f,size=2*b+1); f=f*(1-w)+w*-nd.gaussian_filter(shut,r/h/2.5); f=nd.gaussian_filter(f,.45)
    X,T,_,_=marching_cubes(f,0,spacing=(h,)*3); X+=lo; T=T[:,::-1]; n=(X[T[:,0]]*np.cross(X[T[:,1]],X[T[:,2]])).sum(); T=T if n>0 else T[:,::-1]
    _,l=cc(coo_matrix((np.ones(len(T)*2),(np.r_[T[:,0],T[:,1]],np.r_[T[:,1],T[:,2]])),shape=(len(X),)*2)); T=T[l[T[:,0]]==np.bincount(l).argmax()]
    _,full=normals(X,T); keep=cKDTree(X[np.unique(T)]); ids=np.unique(T); X2,T2=fast_simplification.simplify(X.astype('f4'),T.astype('i4'),target_count=L['faces']); nn=full[ids][keep.query(X2)[1]]
    vm,ix,uv=xatlas.parametrize(X2,T2.astype('u4')); P=X2[vm].astype(float); N=nn[vm]; z=512; pos=np.zeros((z,z,3)); nor=np.zeros((z,z,3)); cov=np.zeros((z,z),bool)
    for t in ix:
        q=uv[t]*z-.5; x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-2,0); x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+3,z); gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); A=np.array([q[1]-q[0],q[2]-q[0]]).T
        if abs(np.linalg.det(A))<1e-9: continue
        k=np.stack([gx-q[0,0],gy-q[0,1]],-1)@np.linalg.inv(A).T; k=np.concatenate([1-k.sum(-1,keepdims=True),k],-1); g=k.min(-1)>-.15; pos[gy[g],gx[g]]=(k@P[t])[g]; nor[gy[g],gx[g]]=(k@N[t])[g]; cov[gy[g],gx[g]]=True
    p=pos[cov]; pn=nor[cov]; pn/=np.linalg.norm(pn,axis=1,keepdims=True); _,fi,cp=near(np.ascontiguousarray(p),V,E); t=F[~hid][fi]; a,b,cc_=V[t[:,0]],V[t[:,1]],V[t[:,2]]; bc=igl.barycentric_coordinates(np.ascontiguousarray(cp),*map(np.ascontiguousarray,(a,b,cc_))); u=np.concatenate([s['u'] for s in S]); uu=(np.nan_to_num(bc)[...,None]*u[t]).sum(1); C=np.zeros((len(p),3))
    for k,s in enumerate(S):
        g=ew[fi]==k; H,W=s['im'].shape[:2]; q=np.clip(uu[g],.001,.999)*[W,H]-.5; C[g]=np.stack([nd.map_coordinates(s['im'][...,j],[q[:,1],q[:,0]],order=1,mode='nearest') for j in range(3)],1)
    dist=np.sort(np.stack([near(np.ascontiguousarray(p),V,np.ascontiguousarray(E[ew==k]))[0] for k in range(len(S))]),0)[1] if len(S)>1 else np.full(len(p),9.)
    x=np.abs(p[:,0]-mid); band=(x>L['wrap'][0])&(x<L['wrap'][1]) if 'wrap' in L else np.zeros(len(p),bool)
    bad=(C.max(1)<34)|((C[:,2]>C[:,0]*.92))|((dist<.007)&~band)      # black, blue, or the dark line along a cut
    good=~bad; C[bad]=smooth(p[bad],p[good],C[good],.012,64)
    for sk,want,soft in((~band,Q['colour'],.35),(band,L.get('wrapcolour'),1.)): # the slow changes of colour go (painted light and shadow); nails, knuckles and folds stay, softer
        if not sk.any(): continue
        cell=np.unique(np.round(p[sk]/.004).astype(int),axis=0,return_inverse=True)[1].ravel(); cn=np.bincount(cell)[:,None]; av=lambda v:np.stack([np.bincount(cell,v[sk][:,j]) for j in range(3)],1)/cn; e=Q['even']
        low=smooth(p[sk],av(p),av(C),.011,32); C[sk]=np.array(want)**e*low**(1-e)*np.clip(C[sk]/low,.6,1.5)**soft
    im=np.zeros((z,z,3)); im[cov]=np.clip(C,0,255); im=im[tuple(nd.distance_transform_edt(~cov,return_distances=False,return_indices=True))]; f=io.BytesIO(); Image.fromarray(im.astype('u1')).save(f,'PNG'); D['images'].append(dict(data=base64.b64encode(f.getvalue()).decode(),mime='image/png'))
    D['parts']=[m for m in D['parts'] if m not in M]+[dict(name=name,mat=name,img=len(D['images'])-1,p=P.round(5).ravel().tolist(),n=N.round(3).ravel().tolist(),u=uv.round(5).ravel().tolist(),i=ix.ravel().tolist())]
    print(name,len(M),'pieces ->',len(ix),'triangles',len(P),'points; hidden faces taken away',int(hid.sum()),'; cloth band',round(band.mean(),2))
json.dump(D,open(sys.argv[3],'w'))
