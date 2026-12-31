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
  {parts, out: how far the part moves outwards}  and
  {parts, thin: thickness left (0.7), from, to: the heights between which the limb gets thinner}.
skin: a list of {parts, colour: the skin's red, green, blue, even: 0 to 1, beyond: only farther than this from the middle}: takes
blue spots and, with even, painted shadows out of bare skin.
pale: a list of {parts, above, colour}: what is not blue higher than this gets that colour (a cloth's hidden edge left white).
lining: {colour, tubes}: skin inside the clothes where the model has none (belly, thighs). A tube: like, the heights whose outline it
copies (part: of that part only); from, to, size: its heights and its size at each ring; end: the point it leans to; bind.
  Or {inside: the clothes' parts, middle: [x, z], from, to, gap, bind}: a layer that follows the clothes from within, that far from them.
cut: a list of {parts, from, to}: takes away the triangles of a part inside a box, for loose bits.
skirt: {top, full, split, shin}: heights in metres where it leaves the hips and where it follows the legs fully; width of the middle
that follows both; shin (0 to 1): for a dress longer than the knee, how much its lower part follows the shins; back: the same behind the
legs (1: no calf comes through).
sleeve: {parts, from, to}: arms whose open end hides in a vest; before "from" (distance from the middle) they follow the chest."""
import sys,json,base64,io,re
import numpy as np
from PIL import Image,ImageDraw
from rig import J,I,PAR,REST
cmd,lf,uf=sys.argv[1:4]; D=json.load(open(lf)); parts=[{**m,**{k:np.array(m[k],float).reshape(-1,c) for k,c in(('p',3),('n',3),('u',2))},'i':np.array(m['i']).reshape(-1,3)} for m in D['parts'] if m['i']]
for q in (json.load(open(uf)).get('cut',[]) if cmd!='guess' else []):
    for m in parts:
        if re.fullmatch(q['parts'],m['name']): c=m['p'][m['i']].mean(1); m['i']=m['i'][~((c>q['from'])&(c<q['to'])).all(1)]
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
        if 'out' in q: P+=m['n']*q['out']
        elif 'tuck' in q:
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
for z,q in enumerate(U.get('lining',{}).get('tubes',[])): # skin inside the clothes, where the model has none
    if 'inside' in q: # follows the clothes from within, height by height
        n=24; V=np.concatenate([m['p'][m['i']].mean(1) for m in parts if re.fullmatch(q['inside'],m['name'])]+[m['p'] for m in parts if re.fullmatch(q['inside'],m['name'])]); c=np.array(q['middle'],float); t=np.arange(n)/n*2*np.pi; o=np.stack([np.cos(t),0*t,np.sin(t)],1); H_=np.linspace(q['from'],q['to'],q.get('rings',9)); E=np.full((len(H_),n),np.nan)
        for k,h in enumerate(H_):
            v=V[np.abs(V[:,1]-h)<.016]; a=np.arctan2(v[:,2]-c[1],v[:,0]-c[0]); d=np.hypot(v[:,0]-c[0],v[:,2]-c[1])
            for i in range(n):
                w=(np.abs((a-t[i]+np.pi)%(2*np.pi)-np.pi)<.3)&(d>.03)
                if w.any(): E[k,i]=d[w].min()
            g=np.isfinite(E[k])
            if g.sum()<n/2: E[k]=np.nan; continue
            E[k]=np.interp(np.arange(n),np.arange(n)[g],E[k][g],period=n)
        g=np.isfinite(E[:,0]); E=np.stack([np.interp(H_,H_[g],E[g,i]) for i in range(n)],1) # a height without cloth: between its neighbours
        E=np.minimum(E,np.mean([np.roll(E,s,1) for s in(-1,0,1)],0))-q['gap']; p=np.concatenate([o*e[:,None]+[c[0],h,c[1]] for e,h in zip(E,H_)]); T=[]
        for k in range(len(H_)-1):
            for i in range(n): j=(i+1)%n; T+=[[k*n+i,k*n+n+i,k*n+j],[k*n+j,k*n+n+i,k*n+n+j]]
        parts.append(dict(name=f'lining{z}',mat='lining',p=p,n=np.tile(o,(len(H_),1)),u=np.full((len(p),2),.5),i=np.array(T))); U['bind']={**U.get('bind',{}),f'lining{z}':q['bind']}; continue
    n=24; V=A if 'part' not in q else np.concatenate([m['p'] for m in parts if m['name']==q['part']]); V=V[(V[:,1]>q['like'][0])&(V[:,1]<q['like'][1])]; V=V[np.abs(V[:,0])<.16]; c=(V.min(0)+V.max(0))/2; end=np.array(q.get('end',[c[0],0,c[2]]),float)
    b=((np.arctan2(V[:,2]-c[2],V[:,0]-c[0])+np.pi)/(2*np.pi)*n).astype(int)%n; d=np.hypot(V[:,0]-c[0],V[:,2]-c[2]); e=np.full(n,np.nan)
    for i in range(n):
        k=np.minimum((b-i)%n,(i-b)%n)<2
        if k.any(): e[i]=np.median(np.sort(d[k])[-4:])
    k=np.isfinite(e); e=np.interp(np.arange(n),np.arange(n)[k],e[k],period=n); e=np.mean([np.roll(e,k) for k in(-1,0,1)],0); t=(np.arange(n)+.5)/n*2*np.pi-np.pi; o=np.stack([np.cos(t),0*t,np.sin(t)],1); r=len(q['size']); p=[]
    for h,f in zip(np.linspace(q['from'],q['to'],r),q['size']):
        g=np.clip((h-c[1])/(end[1]-c[1]),0,1) if end[1] else 0; p.append(o*e[:,None]*f+[c[0]+(end[0]-c[0])*g,h,c[2]+(end[2]-c[2])*g])
    T=[]
    for k in range(r-1):
        for i in range(n): j=(i+1)%n; T+=[[k*n+i,k*n+n+i,k*n+j],[k*n+j,k*n+n+i,k*n+n+j]]
    parts.append(dict(name=f'lining{z}',mat='lining',p=np.concatenate(p),n=np.tile(o,(r,1)),u=np.full((r*n,2),.5),i=np.array(T))); U['bind']={**U.get('bind',{}),f'lining{z}':q['bind']}
foot=lo[1]; S=U['height']/(U['top']-foot); org=np.array([R0[0,0],foot,R0[0,2]]); rest=(R0-org)*S; k=U['height']/1.64
for x in(TIP,BR): # limbs as thick as the body is tall
    for a in x: x[a]=tuple(np.array(x[a])*k) if isinstance(x[a],tuple) else x[a]*k
imgs=D['images']; area={}
for m in parts: # one texture sheet: a picture gets a place as large as what it covers
    t=m['p'][m['i']]*S; area[m.get('img')]=area.get(m.get('img'),0)+np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1).sum()/2
area.pop(None,0); tot=sum(area.values()) or 1; z={i:min(1024 if len(area)<5 else 512,max(64,2**int(np.round(np.log2(1500*np.sqrt(a/tot)))))) for i,a in area.items()}; cell={}; x=y=h=0
for i in sorted(z,key=lambda i:-z[i]):
    if x+z[i]>2048: x=0; y+=h; h=0
    cell[i]=(x,y,z[i]); x+=z[i]; h=max(h,z[i])
if x>1980: y+=h; h=64
at=Image.new('RGB',(2048,max(64,-(-(y+h)//64)*64)),tuple(U['lining']['colour']) if 'lining' in U else '#a08060'); cell[None]=(2030,-(-(y+h)//64)*64-18,8)
def paint(m,c): # a part's picture at its size on the sheet; what Tripo left black takes the nearest colour on the body itself
    from scipy import ndimage as nd
    from scipy.spatial import cKDTree
    a=np.asarray(Image.open(io.BytesIO(base64.b64decode(imgs[m['img']]['data']))).convert('RGB').resize((c,c),Image.LANCZOS)).astype(float)
    pos=np.zeros((c,c,3)); cov=np.zeros((c,c),bool); uv=np.clip(m['u'],.002,.998)*c-.5
    for t in m['i']: # where on the body each point of the picture lies
        q=uv[t]; x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-1,0); x1,y1=np.minimum(np.ceil(q.max(0)).astype(int)+2,c); gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); M=np.array([q[1]-q[0],q[2]-q[0]]).T; det=np.linalg.det(M)
        if abs(det)<1e-9: continue
        w=np.stack([gx-q[0,0],gy-q[0,1]],-1)@np.linalg.inv(M).T; w=np.concatenate([1-w.sum(-1,keepdims=True),w],-1); k=w.min(-1)>-.02; pos[gy[k],gx[k]]=(w@m['p'][t])[k]; cov[gy[k],gx[k]]=True
    lab,n=nd.label(a.max(2)<26); big=np.bincount(lab.ravel()); big[0]=0; r=max(2,c//128); bad=nd.binary_dilation((big>c*c*.0006)[lab],iterations=r); K=next((q for q in U.get('skin',[]) if re.fullmatch(q['parts'],m['name'])),None)
    if K: bad|=nd.binary_dilation(a[...,2]>a[...,0]*.95,iterations=r)
    good=cov&~bad; todo=cov&bad
    if good.any() and todo.any(): d,i=cKDTree(pos[good]).query(pos[todo],k=8); w=1/(d+1e-4)**2; a[todo]=(a[good][i]*(w/w.sum(1,keepdims=True))[...,None]).sum(1)
    if K and K.get('even'): # bare skin: the shadows painted in it go, they are wrong as soon as the limb moves
        V,z=np.unique(np.round(pos[cov]*S/.018).astype(int),axis=0,return_inverse=True); z=z.ravel(); g=np.stack([np.bincount(z,a[cov][:,j]) for j in range(3)],1)/np.bincount(z)[:,None]; ctr=np.stack([np.bincount(z,(pos[cov]*S)[:,j]) for j in range(3)],1)/np.bincount(z)[:,None]
        d,i=cKDTree(ctr).query(pos[cov]*S,k=min(24,len(ctr))); w=np.exp(-(d/.022)**2); far=np.abs(pos[cov][:,0]-R0[0,0])>K.get('beyond',-1); a[cov]*=np.where(far[:,None],np.clip(np.array(K['colour'])/(g[i]*(w/w.sum(1,keepdims=True))[...,None]).sum(1),.6,3)**K['even'],1)
    for q in U.get('pale',[]): # an edge left white, that shows when the arm moves
        if re.fullmatch(q['parts'],m['name']): k=cov&(pos[...,1]>q['above'])&((a.min(2)>75)|(a[...,0]>a[...,2]*.8)); a[k]=q['colour']
    if cov.any(): a=a[tuple(nd.distance_transform_edt(~cov,return_distances=False,return_indices=True))]
    return Image.fromarray(np.clip(a,0,255).astype('u1'))
for m in parts:
    if m.get('img') is not None: x,y,c=cell[m['img']]; at.paste(paint(m,c),(x,y))
P=[];N=[];Q=[];T=[];W=[];F=[];o=0
for m in parts:
    p=(m['p']-org)*S; b=next((v for r,v in U.get('bind',{}).items() if re.fullmatch(r,m['name'])),None); w=weights(p,b,rest=rest,soft=.028*k);
    if b=='skirt' and 'skirt' in U: # how fast it goes from the hips to the legs, so that no knee comes through
        q=U['skirt']; h=np.clip((q['top']-p[:,1])/(q['top']-q['full']),0,1); h=h*h*(3-2*h); s=np.clip(.5+p[:,0]/q['split'],0,1); w=np.zeros_like(w); w[:,0]=1-h; w[:,I['thighL']]=h*s; w[:,I['thighR']]=h*(1-s)
        if 'shin' in q: # a dress longer than the knee: below it, part of the cloth follows the shins
            y=rest[I['shinL'],1]; e=np.clip((y+.05-p[:,1])/.22,0,1); back=np.clip(.5-p[:,2]/.12,0,1); e=e*e*(3-2*e)*(q['shin']+(q.get('back',q['shin'])-q['shin'])*back)
            for a in 'LR': w[:,I['shin'+a]]=w[:,I['thigh'+a]]*e; w[:,I['thigh'+a]]*=1-e
    if re.fullmatch(U.get('sleeve',{}).get('parts','-'),m['name']): # an arm whose open end hides in the clothes: that end stays with the chest
        s=5 if p[:,0].mean()>0 else 8; f,t=U['sleeve']['from'],U['sleeve']['to']; q=np.clip((np.abs(p[:,0])/S-f)/(t-f),0,1); q=(q*q*(3-2*q))[:,None]; g=w.copy(); g[:,[I['chest'],I['neck'],I['spine']]]=0; g[g.sum(1)<.01,s]=1; g/=g.sum(1,keepdims=True); w=g*q; w[:,I['chest']]+=1-q[:,0]
    u=np.clip(m['u'],.002,.998); x,y,c=cell.get(m.get('img'),(0,0,1))
    P.append(p);N.append(m['n']/np.maximum(np.linalg.norm(m['n'],axis=1,keepdims=True),1e-9));Q.append(np.stack([(x+u[:,0]*c)/at.width,(y+u[:,1]*c)/at.height],1));T.append(m['i']+o);W.append(w);o+=len(p);F+=[m['mat'] in U.get('tribe',[])]*len(m['i'])
P,N,Q,T,W=map(np.concatenate,(P,N,Q,T,W)); assert len(P)<65536,'too many points: ask simplify.mjs for fewer triangles'; miss=set(U.get('tribe',[]))-{m['mat'] for m in parts}; assert not miss,f'no material {miss}'
j4=np.argsort(-W,1)[:,:4]; ww=np.take_along_axis(W,j4,1); ww/=ww.sum(1,keepdims=True); ww=np.round(ww*255).astype(int); ww[:,0]+=255-ww.sum(1)
f=io.BytesIO(); at.save(f,'JPEG',quality=85); q=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); B=json.load(open('page/data/bodies.json'))
B[U['kind']]=dict(name=U['kind'],n=len(P),tris=len(T),pos=q(np.round(P*10000),'<i2'),nor=q(np.round(N*127),'i1'),uv=q(np.round(Q*65535),'<u2'),ji=q(j4,'u1'),jw=q(ww,'u1'),idx=q(T,'<u2'),tri=q(np.array(F),'u1'),rest=rest.round(4).tolist(),tex='data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode())
if 'shoes' in U: import shoes; shoes.put(B[U['kind']],U['shoes'])
json.dump(B,open('page/data/bodies.json','w')); print(U['kind'],len(P),'points,',len(T),'triangles, tribe',sum(F))
