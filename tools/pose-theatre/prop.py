"""A tool or weapon ready to be held: python3 prop.py light.json props/<name>.json   (light.json: from simplify.mjs)
Writes export/prop_<name>.glb and adds it to page/data/props.json. The model stands upright (Y up); in the result the hand is at
the origin and the handle goes along +Z, as the joints gripL and gripR expect.
props/<name>.json: name; length in metres; hand: where the hand holds it, 0 the foot, 1 the top; hue (if wanted): colours of the
texture between two hues, in degrees, that move to another hue. axis: two points of the model, foot and top, for a
model that does not stand upright. paint: for a model without texture, a colour for each part by name. turn: for some poses,
[degrees, direction]: tilted in the hand, so that it does not go through the head. flame: for a ball of fire without texture, its colours from the heart
to the tips; it shines by itself (no shade), its middle is at the origin and it stays upright, flames towards +Y."""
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
N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
if FL: C=np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in FL],float); g=np.linspace(0,len(C)-1,256); t=Image.fromarray(np.repeat(np.stack([np.interp(g,range(len(C)),C[:,i]) for i in range(3)],1)[None],16,0).round().astype('u1'))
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
