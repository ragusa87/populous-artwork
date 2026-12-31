"""A tool or weapon ready to be held: python3 prop.py light.json props/<name>.json   (light.json: from simplify.mjs)
Writes export/prop_<name>.glb and adds it to page/data/props.json. The model stands upright (Y up); in the result the hand is at
the origin and the handle goes along +Z, as the joints gripL and gripR expect.
props/<name>.json: name; length in metres; hand: where the hand holds it, 0 the foot, 1 the top; hue (if wanted): colours of the
texture between two hues, in degrees, that move to another hue. axis: two points of the model, foot and top, for a
model that does not stand upright. paint: for a model without texture, a colour for each part by name. turn: for some poses,
[degrees, direction]: tilted in the hand, so that it does not go through the head. flame: for a ball of fire without texture, its colours from the heart
to the tips; it shines by itself (no shade), its middle is at the origin and it stays upright, flames towards +Y.
log: for a log without texture: bark, cut and ring, its colours; thick: its width in metres, whatever its length."""
import sys,json,base64,io,struct
import numpy as np
from PIL import Image
D=json.load(open(sys.argv[1])); U=json.load(open(sys.argv[2])); P=[];N=[];T=[];Q=[];o=0; im={m.get('img') for m in D['parts']}
assert len(im)==1,'one colour texture only'
for m in D['parts']: p=np.array(m['p']).reshape(-1,3); P.append(p); N.append(np.array(m['n']).reshape(-1,3)); Q.append(np.array(m['u']).reshape(-1,2)); T.append(np.array(m['i'])+o); o+=len(p)
P,N,Q,T=map(np.concatenate,(P,N,Q,T)); 
if 'axis' in U: # stand it up: the shortest turn that brings its axis on +Y
    a=np.subtract(U['axis'][1],U['axis'][0]); a=a/np.linalg.norm(a); v=np.cross(a,[0,1,0]); K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); R=np.eye(3)+K+K@K/(1+a[1]); P=P@R.T; N=N@R.T
if 'paint' in U: L=[U['paint'][m['name']] for m in D['parts']]; Q=np.concatenate([np.full((len(m['p'])//3,2),[(z+.5)/len(L),.5]) for z,m in enumerate(D['parts'])])
lo,hi=P.min(0),P.max(0); s=U['length']/(hi[1]-lo[1]); FL=U.get('flame'); at=lo[1]+U.get('hand',.5)*(hi[1]-lo[1]); near=np.abs(P[:,1]-at)<.04*(hi[1]-lo[1]); c=(P[near].min(0)+P[near].max(0))/2
turn=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1)
if FL: # the ball under the flames: a sphere through the points that stay close to it
    k=np.ones(len(P),bool)
    for _ in range(30): x=np.linalg.lstsq(np.c_[2*P[k],np.ones(k.sum())],(P[k]**2).sum(1),rcond=None)[0]; c=x[:3]; R=np.sqrt(x[3]+c@c); d=np.linalg.norm(P-c,axis=1); k=d<np.quantile(d,.45)
    h=np.clip((d-R)/(np.quantile(d,.94)-R),0,1)**.7; Q=np.stack([.01+.98*h,np.full(len(h),.5)],1); P=(P-c)*s; print('ball',round(R*2*s,3),'m across')
else: P=turn((P-[c[0],at,c[2]])*s); N=turn(N)
if 'log' in U: # bark around, cut wood with rings at both ends
    G_=U['log']; T=T.reshape(-1,3); f=G_['thick']/((np.ptp(P[:,0])+np.ptp(P[:,1]))/2); P*=f; hl=np.abs(P[:,2]).max()
    for e_ in(-1,1): # the cuts straight across
        k=(N[:,2]*e_>.75)&(P[:,2]*e_>.7*hl); a=np.linalg.lstsq(np.c_[P[k,:2],np.ones(k.sum())],P[k,2],rcond=None)[0]; w=np.clip(P[:,2]*e_/hl,0,1); P[:,2]-=w*(P[:,:2]@a[:2])
    hl=np.abs(P[:,2]).max(); L_=U['length']/2; z=np.abs(P[:,2]); P[:,2]=np.sign(P[:,2])*np.where(z>hl/2,z+L_-hl,z*(L_-hl/2)/(hl/2)) # only the middle gets longer
    v=P[T]; n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    end=(np.abs(n[:,2])>.6)&(np.abs(v[:,:,2]).min(1)>L_-.25*G_['thick']); k=np.repeat(end,3); P=v.reshape(-1,3); N=N[T].reshape(-1,3); N[k]=np.repeat(n,3,0)[k]; h=G_['thick']*.56; Q=np.where(k[:,None],np.stack([.75+P[:,0]/h*.24,.5+P[:,1]/h*.48],1),np.stack([.02+.46*np.abs(np.arctan2(P[:,1],P[:,0]))/np.pi,.5+P[:,2]/U['length']*.96],1)); T=np.arange(len(P)).reshape(-1,3)
    _,a,b=np.unique(np.round(np.c_[P,N,Q],4),axis=0,return_index=True,return_inverse=True); P,N,Q=P[a],N[a],Q[a]; T=b.ravel()[T].ravel()
N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
if FL: C=np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in FL],float); g=np.linspace(0,len(C)-1,256); t=Image.fromarray(np.repeat(np.stack([np.interp(g,range(len(C)),C[:,i]) for i in range(3)],1)[None],16,0).round().astype('u1'))
elif 'log' in U:
    from scipy.ndimage import gaussian_filter as gf
    C=[np.array([int(G_[c][i:i+2],16) for i in(1,3,5)],float) for c in('bark','cut','ring')]; g=np.random.default_rng(3); a=np.zeros((512,512,3)); w=gf(g.normal(size=(512,256)),(38,3.2)); w/=w.std(); z=gf(g.normal(size=(512,256)),(70,16)); z/=z.std(); a[:,:256]=C[0]*np.clip(1+.17*w+.10*z,.55,1.5)[...,None]
    y,x=np.mgrid[-1:1:512j,-1:1:256j]; r=np.hypot(x,y)*(1+.03*np.sin(3*np.arctan2(y,x))); q=np.clip(.5+.5*np.cos(r*30),0,1)[...,None]**3*.55; a[:,256:]=np.where(r[...,None]>.90,C[0]*.9,C[1]*(1-q)+C[2]*q); t=Image.fromarray(a.clip(0,255).astype('u1'))
elif 'paint' in U: t=Image.fromarray(np.repeat(np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in L],'u1'),32,0)[None].repeat(32,0))
else: t=Image.open(io.BytesIO(base64.b64decode(D['images'][im.pop()]['data']))).convert('RGB').resize((512,512),Image.LANCZOS)
if U.get('hue'):
    a=np.array(t.convert('HSV')).astype(int); h=a[...,0]*360/255; k=(h>U['hue']['from'][0])&(h<U['hue']['from'][1])&(a[...,1]>110); a[...,0][k]=round(U['hue']['to']*255/360); t=Image.fromarray(a.astype('u1'),'HSV').convert('RGB'); print('recoloured',round(k.mean()*100,1),'% of the texture')
b=io.BytesIO(); t.save(b,'JPEG',quality=88); jpg=b.getvalue()
G=dict(asset=dict(version='2.0',generator='pose-theatre prop.py'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name='prop_'+U['name'],mesh=0)],materials=[dict(name='prop',pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.9))],textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987)],images=[dict(mimeType='image/jpeg',bufferView=4)],accessors=[],bufferViews=[]); B=b''
if FL: G['materials'][0]['extensions']={'KHR_materials_unlit':{}}; G['extensionsUsed']=['KHR_materials_unlit']
for i,(a,ty,ct) in enumerate(((P.astype('<f4'),'VEC3',5126),(N.astype('<f4'),'VEC3',5126),(Q.astype('<f4'),'VEC2',5126),(T.astype('<u2'),'SCALAR',5123))):
    d=a.tobytes(); G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=len(d),target=34963 if i==3 else 34962)); G['accessors'].append(dict(bufferView=i,componentType=ct,count=len(a),type=ty,**(dict(min=a.min(0).tolist(),max=a.max(0).tolist()) if i==0 else {}))); B+=d+b'\0'*(-len(d)%4)
G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=len(jpg))); B+=jpg+b'\0'*(-len(jpg)%4); G['buffers']=[dict(byteLength=len(B))]; G['meshes']=[dict(primitives=[dict(attributes=dict(POSITION=0,NORMAL=1,TEXCOORD_0=2),indices=3,material=0)])]
j=json.dumps(G).encode(); j+=b' '*(-len(j)%4); f='export/prop_'+U['name']+'.glb'; open(f,'wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(B),len(j),0x4E4F534A)+j+struct.pack('<II',len(B),0x004E4942)+B)
q=lambda a,t:base64.b64encode(a.astype(t).tobytes()).decode(); pf='page/data/props.json'
try: A=json.load(open(pf))
except FileNotFoundError: A={}
A[U['name']]=dict(pos=q(np.round(P*10000),'<i2'),nor=q(np.round(N*127),'i1'),uv=q(np.round(np.clip(Q,0,1)*65535),'<u2'),idx=q(T,'<u2'),tex='data:image/jpeg;base64,'+base64.b64encode(jpg).decode(),**({'glow':1} if FL else {}),**({'turn':U['turn']} if 'turn' in U else {})); json.dump(A,open(pf,'w')); print(f,len(T)//3,'triangles, along Z from',P[:,2].min().round(2),'to',P[:,2].max().round(2))
