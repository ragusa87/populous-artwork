"""Put the shared skeleton in a new unit's light model (simplify.mjs) and add it to page/data/bodies.json.
    python3 fit_model.py guess   light.json units/<kind>.json        a first guess of the joints, to correct by hand
    python3 fit_model.py picture light.json units/<kind>.json x.png  the joints drawn over the model, front and side
    python3 fit_model.py add     light.json units/<kind>.json        writes the body; then run export.py
units/<kind>.json: kind; height in metres (rest pose, from the feet to the top of the head, without feathers or hat);
top: where that head top is in the model's own units; joints: 17 points in the model's own units; bind: which joints a part may
follow, by part name (a joint, a list, or "skirt"); tribe: the names of the materials in tribe colour.
arms (if the owner wants them longer): add, the length to add to each arm; between, the stretches of bare arm that take it, as
distances from the middle, so that bracelets and hands keep their shape; parts, the pattern of the arm parts. All in the model's
own units; joints are given before lengthening.
under (what clothes hide, so that no hole and no skin shows when the unit moves): a list of
  {parts, tuck: how far the lower edge goes down inside the clothes, edge: height of that edge band}  and
  {parts, thin: thickness left (0.7), from, to: the heights between which the limb gets thinner}."""
import sys,json,base64,io,re
import numpy as np
from PIL import Image,ImageDraw
from rig import J,I,PAR,REST
cmd,lf,uf=sys.argv[1:4]; D=json.load(open(lf)); parts=[{**m,**{k:np.array(m[k],float).reshape(-1,c) for k,c in(('p',3),('n',3),('u',2))},'i':np.array(m['i']).reshape(-1,3)} for m in D['parts'] if m['i']]
A=np.concatenate([m['p'] for m in parts]); lo,hi=A.min(0),A.max(0)
if cmd=='guess':
    mid=(lo[0]+hi[0])/2; span=(hi[0]-lo[0])/2; x=np.abs(A[:,0]-mid)/span; arm=np.median(A[(x>.55)&(x<.8),1]); k=(arm-lo[1])/1.21 # the arms of a T-pose give the scale: hats and feathers do not count
    j=REST*k; j[:,1]+=lo[1]; j[:,0]+=mid; top=min(hi[1],lo[1]+1.64*k)
    for s,a in((1,5),(-1,8)): j[a:a+3,0]=mid+s*np.array([.3,.55,.8])*span
    for i in range(17): # the middle of the matter around the joint, front to back
        q=A[(np.abs(A[:,1]-j[i,1])<.03*k*1.6)&(np.abs(A[:,0]-j[i,0])<.05*k*1.6)]
        if len(q)>8: j[i,2]=(q[:,2].min()+q[:,2].max())/2
    json.dump(dict(kind='NAME',height=1.62,top=round(top,4),joints={n:j[i].round(4).tolist() for i,n in enumerate(J)},bind={},tribe=[]),open(uf,'w'),indent=1); print('correct by hand:',uf); sys.exit()
U=json.load(open(uf)); R0=np.array([U['joints'][n] for n in J],float)
if U.get('arms'):
    a=U['arms']; mid=R0[0,0]; x=np.linspace(0,1.2*max(abs(A[:,0]-mid)),4001); m=(x[1:]+x[:-1])/2; st=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
    w=sum(st(f,f+.006,m)*(1-st(t-.006,t,m)) for f,t in a['between']); new=np.concatenate([[0],np.cumsum((1+a['add']*w/(w@np.diff(x)))*np.diff(x))]); far=lambda v:mid+np.sign(v-mid)*np.interp(np.abs(v-mid),x,new)
    print('bare arm stretched',round(1+a['add']/sum(t-f for f,t in a['between']),2),'times')
    for m in parts:
        if re.fullmatch(a['parts'],m['name']): m['p'][:,0]=far(m['p'][:,0])
    R0[5:11,0]=far(R0[5:11,0]); A=np.concatenate([m['p'] for m in parts]); lo,hi=A.min(0),A.max(0)
for q in U.get('under',[]):
    for m in parts:
        if not re.fullmatch(q['parts'],m['name']): continue
        P=m['p']
        if 'tuck' in q:
            c=P.mean(0); a=np.arctan2(P[:,2]-c[2],P[:,0]-c[0]); b=((a+np.pi)/(2*np.pi)*24).astype(int)%24; low=np.array([P[b==i,1].min() if (b==i).any() else 9e9 for i in range(24)])[b]; w=np.clip(1-(P[:,1]-low)/q['edge'],0,1)
            P[:,1]-=w*q['tuck']; P[:,[0,2]]+=(c[[0,2]]-P[:,[0,2]])*w[:,None]*.06
        else:
            s='L' if P[:,0].mean()>R0[0,0] else 'R'; h,k=R0[I['thigh'+s]],R0[I['shin'+s]]; t=np.clip((P[:,1]-k[1])/(h[1]-k[1]),0,1)[:,None]; ax=k+(h-k)*t; u=np.clip((P[:,1]-q['from'])/(q['to']-q['from']),0,1); f=1-(1-q['thin'])*(u*u*(3-2*u))[:,None]
            P[:,[0,2]]=ax[:,[0,2]]+(P-ax)[:,[0,2]]*f
if cmd=='picture':
    H=900; s=(H-60)/(hi[1]-lo[1]); W=[int((hi[a]-lo[a])*s)+60 for a in(0,2)]; im=Image.new('RGB',(sum(W),H),'#e9dcc0'); d=ImageDraw.Draw(im); o=0
    for a,w in zip((0,2),W):
        T=np.concatenate([m['p'][m['i']] for m in parts]); n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); v=2-a; f=lambda q:(o+30+(q[a]-lo[a])*s,H-30-(q[1]-lo[1])*s)
        for t,nn in sorted(zip(T,n),key=lambda x:x[0][:,v].mean()):
            if nn[v]>0: c=int(110+110*nn[v]); d.polygon([f(q) for q in t],fill=(c,c-12,c-30))
        for i in range(17):
            x,y=f(R0[i]); 
            if PAR[i]>=0: d.line([f(R0[PAR[i]]),(x,y)],fill='#c02020',width=3)
        for i in range(17): x,y=f(R0[i]); d.ellipse([x-6,y-6,x+6,y+6],fill='#2050d0'); d.text((x+8,y-6),J[i],fill='#102060')
        o+=w
    im.save(sys.argv[4]); im=Image.new('RGB',((W[0])*2,H),'#e9dcc0'); d=ImageDraw.Draw(im); import colorsys # the parts, front and back, with their numbers
    for b in(0,1):
        L=[]
        for z,m in enumerate(parts):
            t=m['p'][m['i']]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); L+=[(q[:,2].mean()*(1-2*b),z,q,w[2]*(1-2*b)) for q,w in zip(t,n)]
        f=lambda q:(b*W[0]+30+((q[0]-lo[0]) if not b else (hi[0]-q[0]))*s,H-30-(q[1]-lo[1])*s); seen={}
        for _,z,q,w in sorted(L,key=lambda x:x[0]):
            if w>0: d.polygon([f(v) for v in q],fill=tuple(int(255*v) for v in colorsys.hsv_to_rgb(z*.618%1,.55,.45+.5*w)))
        for z,m in enumerate(parts): d.text(f(m['p'].mean(0)),re.sub(r'.*?(\d+)$',r'\1',m['name']),fill='black',stroke_width=2,stroke_fill='white')
    im.save(sys.argv[4].replace('.png','_parts.png')); print('drawn'); sys.exit()
from bodies import weights,TIP,BR
foot=lo[1]; S=U['height']/(U['top']-foot); org=np.array([R0[0,0],foot,R0[0,2]]); rest=(R0-org)*S; k=U['height']/1.64
for x in(TIP,BR): # limbs as thick as the body is tall
    for a in x: x[a]=tuple(np.array(x[a])*k) if isinstance(x[a],tuple) else x[a]*k
imgs=D['images']; area={}
for m in parts: # one texture sheet: a picture gets a place as large as what it covers
    t=m['p'][m['i']]*S; area[m.get('img')]=area.get(m.get('img'),0)+np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1).sum()/2
area.pop(None,None); tot=sum(area.values()) or 1; z={i:min(1024 if len(area)<5 else 512,max(64,2**int(np.round(np.log2(1500*np.sqrt(a/tot)))))) for i,a in area.items()}; cell={}; x=y=h=0
for i in sorted(z,key=lambda i:-z[i]):
    if x+z[i]>2048: x=0; y+=h; h=0
    cell[i]=(x,y,z[i]); x+=z[i]; h=max(h,z[i])
at=Image.new('RGB',(2048,max(64,-(-(y+h)//64)*64)),'#a08060')
def filled(im): # the empty, black places of a picture take the nearest colour: no black specks at the seams
    from scipy import ndimage as nd
    a=np.asarray(im); k=nd.binary_opening(a.max(2)<14,iterations=2); lab,n=nd.label(k)
    if not n: return im
    big=np.bincount(lab.ravel()); big[0]=0; k=nd.binary_dilation((big>k.size*.0008)[lab],iterations=2)
    if k.all() or not k.any(): return im
    return Image.fromarray(a[tuple(nd.distance_transform_edt(k,return_distances=False,return_indices=True))])
for i,(x,y,c) in cell.items(): at.paste(filled(Image.open(io.BytesIO(base64.b64decode(imgs[i]['data']))).convert('RGB')).resize((c,c),Image.LANCZOS),(x,y))
P=[];N=[];Q=[];T=[];W=[];F=[];o=0
for m in parts:
    p=(m['p']-org)*S; b=next((v for r,v in U.get('bind',{}).items() if re.fullmatch(r,m['name'])),None); w=weights(p,b,rest=rest,soft=.028*k); u=np.clip(m['u'],.002,.998); x,y,c=cell.get(m.get('img'),(0,0,1))
    P.append(p);N.append(m['n']/np.maximum(np.linalg.norm(m['n'],axis=1,keepdims=True),1e-9));Q.append(np.stack([(x+u[:,0]*c)/at.width,(y+u[:,1]*c)/at.height],1));T.append(m['i']+o);W.append(w);o+=len(p);F+=[m['mat'] in U.get('tribe',[])]*len(m['i'])
P,N,Q,T,W=map(np.concatenate,(P,N,Q,T,W)); assert len(P)<65536,'too many points: ask simplify.mjs for fewer triangles'; miss=set(U.get('tribe',[]))-{m['mat'] for m in parts}; assert not miss,f'no material {miss}'
j4=np.argsort(-W,1)[:,:4]; ww=np.take_along_axis(W,j4,1); ww/=ww.sum(1,keepdims=True); ww=np.round(ww*255).astype(int); ww[:,0]+=255-ww.sum(1)
f=io.BytesIO(); at.save(f,'JPEG',quality=85); q=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); B=json.load(open('page/data/bodies.json'))
B[U['kind']]=dict(name=U['kind'],n=len(P),tris=len(T),pos=q(np.round(P*10000),'<i2'),nor=q(np.round(N*127),'i1'),uv=q(np.round(Q*65535),'<u2'),ji=q(j4,'u1'),jw=q(ww,'u1'),idx=q(T,'<u2'),tri=q(np.array(F),'u1'),rest=rest.round(4).tolist(),tex='data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode())
json.dump(B,open('page/data/bodies.json','w')); print(U['kind'],len(P),'points,',len(T),'triangles, tribe',sum(F))
