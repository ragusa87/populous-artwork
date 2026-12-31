"""Save the chosen movements for reuse: export/moves.glb (skeleton and movements), export/unit_<kind>.glb (body, skeleton and the
movements fitted to it), export/moves.json (what each is). Also gives the page the movements fitted to each body of its own proportions. Needs only page/data."""
import json,base64,re,struct,os,sys,hashlib,pickle
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from adapt import *
import staff,bone,book,axe,who
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
RATE=dict(idle=6,_guard=6,walk=10,_step=10,_back=10,taunt_hide=6,taunt_wave=6,taunt_punch=6,_return=12)      # as FPSG in page/app.js
FLOAT=('flung','spirit','drown','pedal','jump','cast','tumble')       # not resting on the ground
D=json.load(open('page/data/clips.json')); A=b64(D['data'],'<i2').reshape(-1,71); B=json.load(open('page/data/bodies.json'))
slug=lambda s:re.sub('[^a-z0-9]+','_',s.lower()).strip('_')
def kept():
    """what the owner kept (specifications/unit-pose-sources.md), what the fights need, and the returns of those"""
    t=open('../../specifications/unit-pose-sources.md').read(); k={m[1]+':'+m[2] for m in re.finditer(r'^\| `(\w+)` \| (.*?) \| .*\| \*\*kept\*\*[^|]*\|$',t,re.M)}|{'combo:'+m[1] for m in re.finditer(r'^\| ([^`|]+?) \| [^|]*`[^|]*\| (?:\*\*kept\*\*|asked for by the owner) \|$',t,re.M)}
    k|={'strike:Two-hand shove','_guard:Fists up','_guard:Weapon ready','_step:Shuffle forward','_back:Shuffle back','_step:Shuffle forward, armed','_back:Shuffle back, armed','_sway:Lean back'}; ids={c['pose']+':'+c['label'] for c in D['clips']}
    assert k<=ids,k-ids
    return [c for c in D['clips'] if c['pose']+':'+c['label'] in k or c['pose']=='_return' and c['of'] in k]
name=lambda c:slug(c['pose'])+'__'+slug(c['label'])
def frames(c): a=A[c['off']:c['off']+c['T']].astype(float); L=a[:,:68].reshape(-1,17,4); return L/np.linalg.norm(L,axis=2,keepdims=True),a[:,68:]/8000
def fitted(a):
    c,u=a; L,h=frames(c)
    if u not in _U: return L,h
    L,h=adapt(L,h,_S,_U[u],c['pose'] not in FLOAT)
    if c['label']=='Log under the arm': # the hand under the wood, as thick as the arm is long: see log_arm in page/app.js
        r=np.array(B[u]['rest']); s=(r[8,0]-r[10,0])/.548; W=world(L); P=fkr(W,h,r); W=limb(W,h,r,8,P[:,2]+R.from_quat(W[:,2]).apply(r[8]-r[2]+np.array((-.075,-.268,.19))*s)); f=np.array((.30,.12,.94)); f/=np.linalg.norm(f); y=np.array((0,1.,0)); y-=(y@f)*f; y/=np.linalg.norm(y) # fingers forward, palm up
        W[:,10]=(R.from_quat(W[:,2])*R.from_matrix(np.stack([-f,-y,np.cross(f,y)],1))).as_quat(); L=local(W)
    if u=='warrior' and c.get('atk')=='W': L,h,a=bone.aim(c,L,h,np.array(B[u]['rest'])); print(c['label'],'chest turned by',round(a),'degrees')
    if u=='brave' and name(c) in axe.HOLD: L=axe.hold(name(c),L,h,np.array(B[u]['rest'])); L=L/np.linalg.norm(L,axis=2,keepdims=True)
    if u=='preacher' and name(c) in book.HOLD: L,b=book.hold(book.HOLD[name(c)],L,h,np.array(B[u]['rest'])); L=L/np.linalg.norm(L,axis=2,keepdims=True)
    return L,h
def held(a):
    """the Shaman with her staff (staff.py); kept in data/, as it takes a while: only what changed is done again"""
    c,L,h,ref=a; k=hashlib.sha1(pickle.dumps((open('staff.py').read(),name(c),c.get('hit'),c['loop'],L.round(5).tolist(),h.round(5).tolist(),B['shaman']['pos'],B['shaman']['rest']))).hexdigest()[:16]; f='data/staff/'+name(c)+'.npz'
    if os.path.exists(f):
        z=np.load(f)
        if str(z['k'])==k: return z['L'].astype(float),z['h'].astype(float),z['s'].astype(float)
    L,h,s,_=staff.solve(name(c),c,L,h,B['shaman'],ref); np.savez_compressed(f,k=k,L=L.astype('f4'),h=h.astype('f4'),s=s.astype('f4')); return L.astype('f4').astype(float),h.astype('f4').astype(float),s
_S=Skin(B['base']); _U={u:Skin(b) for u,b in B.items() if b['rest']!=B['base']['rest']}      # bodies of other proportions
def glb(path,u,K,mov,mesh=True,slide=None):
    b=B[u]; rest=np.array(b['rest']); buf=bytearray(); V=[]; Ac=[]
    def acc(a,ty,ct,norm=False,target=None,mm=False):
        while len(buf)%4: buf.append(0)
        v=dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes); 
        if target: v['target']=target
        V.append(v); buf.extend(a.tobytes()); x=dict(bufferView=len(V)-1,componentType=ct,count=len(a),type=ty)
        if norm: x['normalized']=True
        if mm: x.update(min=np.atleast_1d(a.min(0)).tolist(),max=np.atleast_1d(a.max(0)).tolist())
        Ac.append(x); return len(Ac)-1
    J=D['joints']; nodes=[]
    for i,n in enumerate(J): nodes.append(dict(name=n,translation=(rest[i]-(rest[PAR[i]] if PAR[i]>=0 else 0)).round(5).tolist(),children=[j for j in range(17) if PAR[j]==i]))
    for h,n,s in((7,'gripL',1),(10,'gripR',-1)): nodes[h]['children'].append(len(nodes)); nodes.append(dict(name=n,translation=[.07*s,-.028,.01]))
    for n in nodes:
        if not n.get('children'): n.pop('children',None)
    g=dict(asset=dict(version='2.0',generator='tools/pose-theatre/export.py'),nodes=nodes); roots=[0]
    ibm=np.tile(np.eye(4,dtype='<f4'),(17,1,1)); ibm[:,3,:3]=-rest; g['skins']=[dict(name='unit',joints=list(range(17)),skeleton=0,inverseBindMatrices=acc(ibm.reshape(17,16),'MAT4',5126))]
    if mesh:
        n=b['n']; P=(b64(b['pos'],'<i2').reshape(-1,3)/1e4).astype('<f4'); N=b64(b['nor'],'i1').reshape(-1,3).astype('<f4'); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); w=b64(b['jw'],'u1').reshape(-1,4); ji=np.where(w>0,b64(b['ji'],'u1').reshape(-1,4),0).astype('u1'); I=b64(b['idx'],'<u2').reshape(-1,3)
        at=dict(POSITION=acc(P,'VEC3',5126,target=34962,mm=True),NORMAL=acc(N.astype('<f4'),'VEC3',5126,target=34962),JOINTS_0=acc(ji,'VEC4',5121,target=34962),WEIGHTS_0=acc(w,'VEC4',5121,True,34962))
        ix=lambda t:acc(t.astype('<u2').reshape(-1),'SCALAR',5123,target=34963)
        pbr=lambda **k:dict(metallicFactor=0,roughnessFactor=.88,**k)
        if 'col' in b:
            c=b64(b['col'],'u1').reshape(-1,4); tr=(c[I,3]>127).sum(1)>=2; lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)
            C=np.full((n,4),255,'u1'); C[:,:3]=np.round(lin(c[:,:3]/255)*255); C[c[:,3]>127]=255; at['COLOR_0']=acc(C,'VEC4',5121,True,34962)
            g['materials']=[dict(name='body',pbrMetallicRoughness=pbr()),dict(name='tribe',pbrMetallicRoughness=pbr(baseColorFactor=[*lin(np.array([47,98,201])/255).round(4).tolist(),1]))]
            pr=[dict(attributes=at,indices=ix(I[m]),material=j) for j,m in enumerate((~tr,tr)) if m.any()]
        else:
            uv=(b64(b['uv'],'<u2').reshape(-1,2)/65535).astype('<f4'); at['TEXCOORD_0']=acc(uv,'VEC2',5126,target=34962); im=np.frombuffer(base64.b64decode(b['tex'].split(',')[1]),'u1'); acc(im,'SCALAR',5121); Ac.pop()
            V[-1].pop('target',None); g['images']=[dict(name=u,mimeType='image/jpeg',bufferView=len(V)-1)]; g['textures']=[dict(source=0)]; tx=pbr(baseColorTexture=dict(index=0)); tr=b64(b['tri'],'u1')>0 if 'tri' in b else np.zeros(len(I),bool)
            g['materials']=[dict(name='body',pbrMetallicRoughness=tx),dict(name='tribe',pbrMetallicRoughness=tx)][:2 if tr.any() else 1]; pr=[dict(attributes=at,indices=ix(I[m]),material=j) for j,m in enumerate((~tr,tr)) if m.any()]
        g['meshes']=[dict(name=u,primitives=pr)]; roots.append(len(nodes)); nodes.append(dict(name=u,mesh=0,skin=0))
    times={}; g['animations']=[]
    for c,(L,h) in zip(K,mov):
        T=c['T']; ch=[]; sm=[]
        gr=next(i for i,x in enumerate(nodes) if x['name']=='gripR')
        def add(i,p,a,o):
            if np.abs(a-a[:1]).max()<1e-6: t,out=acc_t(1),a[:1]
            else: t,out=acc_t(T),a
            sm.append(dict(input=t,output=o(out),interpolation='LINEAR')); ch.append(dict(sampler=len(sm)-1,target=dict(node=i,path=p)))
        def acc_t(n):
            if n not in times: times[n]=acc((np.arange(n)/D['fps']).astype('<f4'),'SCALAR',5126,mm=True)
            return times[n]
        add(0,'translation',h,lambda a:acc(a.astype('<f4'),'VEC3',5126))
        for i in range(17): add(i,'rotation',np.round(L[:,i]*32767).astype('<i2'),lambda a:acc(a,'VEC4',5122,True))
        if slide is not None: add(gr,'translation',np.array([-.07,-.028,.01])-slide[c['id']][:,None]*[0,0,1],lambda a:acc(a.astype('<f4'),'VEC3',5126)) # the hand slides along the staff
        g['animations'].append(dict(name=name(c),channels=ch,samplers=sm))
    while len(buf)%4: buf.append(0)
    g.update(scene=0,scenes=[dict(nodes=roots)],bufferViews=V,accessors=Ac,buffers=[dict(byteLength=len(buf))]); js=json.dumps(g,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
    open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(buf))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(buf),0x004E4942)+bytes(buf)); print(path,round(os.path.getsize(path)/1e6,2),'MB')
if __name__=='__main__':
    K=kept(); os.makedirs('export',exist_ok=True)
    with ProcessPoolExecutor() as e:
        r=iter(e.map(fitted,[(c,u) for u in _U for c in K],chunksize=2)); S={u:[next(r) for c in K] for u in _U}
        G=next(i for i,c in enumerate(K) if name(c)=='guard__fists_up'); W=world(S['shaman'][G][0]); ref=W[0],fkr(W,S['shaman'][G][1],np.array(B['shaman']['rest']))[0]; own=[i for i,c in enumerate(K) if name(c) in staff.HOLD]; assert len(own)==len(staff.HOLD); os.makedirs('data/staff',exist_ok=True); SL={}
        for i,(L,h,s) in zip(own,e.map(held,[(K[i],*S['shaman'][i],ref) for i in own])): S['shaman'][i]=(L,h); SL[K[i]['id']]=s
        GW=next(c for c in K if name(c)=='guard__weapon_ready'); FOE=dict(brave=(B['brave'],*S['brave'][G]),warrior=(B['warrior'],*frames(GW)),shaman=(B['shaman'],*S['shaman'][G]))
        REACH={K[i]['id']:{u:staff.contact(K[i],*S['shaman'][i],SL[K[i]['id']],B['shaman'],*f)[0] for u,f in FOE.items()} for i in own if staff.HOLD[name(K[i])] in staff.BLOW}; print('her staff lands at',REACH)
    HITS={c['id']:{u:round(float(bone.touch(*S['warrior'][i],B['warrior'],*f)[round(c['hit']*24),0]),2) for u,f in FOE.items()} for i,c in enumerate(K) if c.get('atk')=='W'}; print('his bone lands at',HITS); assert all(x>.5 for h in HITS.values() for x in h.values())
    for c in D['clips']: c['for']=who.units(c,name(c),staff.HOLD)
    M=[frames(c) for c in K]; D['units']={}
    for u,s in S.items():
        bad=[name(c) for c,(L,h) in zip(K,s) if not(np.isfinite(L).all() and np.isfinite(h).all())]; assert not bad,(u,bad)
        out=[];o=0;off={}
        for c,(L,h) in zip(K,s):
            if u not in c['for']: continue
            off[c['id']]=o; o+=c['T']; out.append(np.concatenate([np.round(L.reshape(len(h),-1)*32767),np.round(h*8000)],1).astype('<i2').tobytes())
        D['units'][u]=dict(off=off,data=base64.b64encode(b''.join(out)).decode())
    D['units']['shaman']['slide']={i:s.round(3).tolist() for i,s in SL.items()} # her poses, and where her hand is on the staff
    D['units']['warrior']['reach']=HITS; D['units']['shaman']['reach']=REACH # how far apart the two stand when her staff lands
    BK={c['id']:book.hold(book.HOLD[name(c)],*adapt(*frames(c),_S,_U['preacher'],c['pose'] not in FLOAT),np.array(B['preacher']['rest']))[1] for c in K if name(c) in book.HOLD}; assert len(BK)==len(book.HOLD)
    D['units']['preacher']['book']={i:b.round(4).tolist() for i,b in BK.items()} # where her book is, from the hips, and how closed
    json.dump({name(c):D['units']['preacher']['book'][c['id']] for c in K if c['id'] in BK},open('export/book.json','w'))
    json.dump(D,open('page/data/clips.json','w'),ensure_ascii=False)
    if '--page' in sys.argv: sys.exit()
    J=[]
    for c in K:
        r=RATE.get(c['pose'],8); d=(c['T']-1)/D['fps']; ret=[x for x in K if x.get('of')==c['pose']+':'+c['label']]
        m=dict(name=name(c),pose=c['pose'],label=c['label'],loop=bool(c['loop']),seconds=round(d,3),pictures_a_second=r,pictures=c['pics'] if 'pics' in c else max(1,round(d*r)) if c['loop'] else int(d*r+1e-6)+1,made_for=c.get('who') or 'brave',units=c['for'])
        if c.get('prop') and c['prop'] not in('water','shore'): m['held_or_set']=c['prop']     # water belongs to the game's ground
        if 'hit' in c: m['contact_second']=c['hit']
        if name(c) in staff.HOLD: m['shaman']='holds her staff: '+staff.HOLD[name(c)]
        if c['id'] in HITS: m['warrior_distance']=HITS[c['id']]
        if c['id'] in REACH: m['shaman_distance']=REACH[c['id']]
        for x in ret: m['then_armed' if x['armed'] else 'then']=name(x)
        m.update(source=c['src'],original=c.get('orig') or '',licence=c['lic']); J.append(m)
    json.dump(dict(fps=D['fps'],joints=D['joints'],grips=['gripL','gripR'],moves=J),open('export/moves.json','w'),ensure_ascii=False,indent=1)
    glb('export/moves.glb','base',K,M,False)
    for u in B:
        if u=='base': continue     # the figure the movements were made on: not a unit
        q=[i for i,c in enumerate(K) if u in c['for']]; m=S.get(u,M); glb(f'export/unit_{u}.glb',u,[K[i] for i in q],[m[i] for i in q],slide=SL if u=='shaman' else None)
    print(len(K),'movements,',sum(c['T'] for c in K),'frames')
