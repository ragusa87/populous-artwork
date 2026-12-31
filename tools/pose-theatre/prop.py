"""A tool or weapon ready to be held: python3 prop.py light.json props/<name>.json   (light.json: from simplify.mjs)
Writes export/prop_<name>.glb and adds it to page/data/props.json. The model stands upright (Y up); in the result the hand is at
the origin and the handle goes along +Z, as the joints gripL and gripR expect.
props/<name>.json: name; length in metres; hand: where the hand holds it, 0 the foot, 1 the top; hue (if wanted): colours of the
texture between two hues, in degrees, that move to another hue."""
import sys,json,base64,io,struct
import numpy as np
from PIL import Image
D=json.load(open(sys.argv[1])); U=json.load(open(sys.argv[2])); P=[];N=[];T=[];Q=[];o=0; im={m.get('img') for m in D['parts']}
assert len(im)==1,'one colour texture only'
for m in D['parts']: p=np.array(m['p']).reshape(-1,3); P.append(p); N.append(np.array(m['n']).reshape(-1,3)); Q.append(np.array(m['u']).reshape(-1,2)); T.append(np.array(m['i'])+o); o+=len(p)
P,N,Q,T=map(np.concatenate,(P,N,Q,T)); lo,hi=P.min(0),P.max(0); s=U['length']/(hi[1]-lo[1]); at=lo[1]+U['hand']*(hi[1]-lo[1]); near=np.abs(P[:,1]-at)<.04*(hi[1]-lo[1]); c=(P[near].min(0)+P[near].max(0))/2
P=(P-[c[0],at,c[2]])*s; turn=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1); P,N=turn(P),turn(N); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
t=Image.open(io.BytesIO(base64.b64decode(D['images'][im.pop()]['data']))).convert('RGB').resize((512,512),Image.LANCZOS)
if U.get('hue'):
    a=np.array(t.convert('HSV')).astype(int); h=a[...,0]*360/255; k=(h>U['hue']['from'][0])&(h<U['hue']['from'][1])&(a[...,1]>110); a[...,0][k]=round(U['hue']['to']*255/360); t=Image.fromarray(a.astype('u1'),'HSV').convert('RGB'); print('recoloured',round(k.mean()*100,1),'% of the texture')
b=io.BytesIO(); t.save(b,'JPEG',quality=88); jpg=b.getvalue()
G=dict(asset=dict(version='2.0',generator='pose-theatre prop.py'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name='prop_'+U['name'],mesh=0)],materials=[dict(name='prop',pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.9))],textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987)],images=[dict(mimeType='image/jpeg',bufferView=4)],accessors=[],bufferViews=[]); B=b''
for i,(a,ty,ct) in enumerate(((P.astype('<f4'),'VEC3',5126),(N.astype('<f4'),'VEC3',5126),(Q.astype('<f4'),'VEC2',5126),(T.astype('<u2'),'SCALAR',5123))):
    d=a.tobytes(); G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=len(d),target=34963 if i==3 else 34962)); G['accessors'].append(dict(bufferView=i,componentType=ct,count=len(a),type=ty,**(dict(min=a.min(0).tolist(),max=a.max(0).tolist()) if i==0 else {}))); B+=d+b'\0'*(-len(d)%4)
G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=len(jpg))); B+=jpg+b'\0'*(-len(jpg)%4); G['buffers']=[dict(byteLength=len(B))]; G['meshes']=[dict(primitives=[dict(attributes=dict(POSITION=0,NORMAL=1,TEXCOORD_0=2),indices=3,material=0)])]
j=json.dumps(G).encode(); j+=b' '*(-len(j)%4); f='export/prop_'+U['name']+'.glb'; open(f,'wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(B),len(j),0x4E4F534A)+j+struct.pack('<II',len(B),0x004E4942)+B)
q=lambda a,t:base64.b64encode(a.astype(t).tobytes()).decode(); pf='page/data/props.json'
try: A=json.load(open(pf))
except FileNotFoundError: A={}
A[U['name']]=dict(pos=q(np.round(P*10000),'<i2'),nor=q(np.round(N*127),'i1'),uv=q(np.round(np.clip(Q,0,1)*65535),'<u2'),idx=q(T,'<u2'),tex='data:image/jpeg;base64,'+base64.b64encode(jpg).decode()); json.dump(A,open(pf,'w')); print(f,len(T)//3,'triangles, along Z from',P[:,2].min().round(2),'to',P[:,2].max().round(2))
