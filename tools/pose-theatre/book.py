"""The Preacher's book, which opens and closes, and how she holds it.
    python3 book.py       writes export/prop_book.glb and page/data/props.json from props/book.json
The model is the open book of KayKit's Adventurers pack (CC0), given a hinge: joints spine, coverL and coverR, movement "close".
In the result: origin at the back of the spine, +Y the top of the pages, +Z where the open pages look, 1 the angle of the closed book.
export.py calls hold(): her hands go on the book, and the track says for each image where the book is, from the hips: place (3),
turn (4), how closed it is (0 open, 1 closed). Kept in clips.json (units.preacher.book) and export/book.json. In a movement that is not in
HOLD she has no book: her hands are busy, she fights, or she is on the ground."""
import sys,json,base64,io,struct
import numpy as np
from adapt import *
HOLD={'idle__calm_breathing':'carry','walk__upright_formal':'carry','preach__calm_explaining':'read','preach_raise__slow_lift_two_hands':'lift','preach_hold__head_bowed_over_it':'hug','preach_high__both_arms_up_still':'high'}
N=lambda v:np.asarray(v,float)/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
ease=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
GRIP=dict(L=np.array((.07,-.028,.01)),R=np.array((-.07,-.028,.01)))
def frame(y,z):
    """a turn whose +Y is y, and +Z as near z as can be"""
    y=N(np.array(y,float)); z=np.array(z,float); z=N(z-(z*y).sum(-1,keepdims=True)*y); return R.from_matrix(np.stack([np.cross(y,z),y,z],-1))
def hand(side,f,p):
    """turn of a hand whose fingers point to f and whose palm looks to p"""
    s=1 if side=='L' else -1; x=N(np.array(f,float))*s; y=-np.array(p,float); y=N(y-(y*x).sum(-1,keepdims=True)*x); return R.from_matrix(np.stack([x,y,np.cross(x,y)],-1))
def mix(a,b,w): q=a.as_quat(); r=b.as_quat(); r=r*np.where((q*r).sum(1)<0,-1,1)[:,None]; return R.from_quat(N(q*(1-w[:,None])+r*w[:,None]))
def hold(how,L,hip,rest):
    """L (T,17,4), hip (T,3) of one movement -> L with the hands on the book, track (T,8)"""
    T=len(L); one=np.ones(T); o=lambda v:np.tile(np.array(v,float),(T,1)); W=world(L); P=fkr(W,hip,rest); C=R.from_quat(W[:,2]); c=lambda v:P[:,2]+C.apply(v)
    up=lambda v:R.from_rotvec(np.arctan2(C.apply([0,0,1])[:,0],C.apply([0,0,1])[:,2])[:,None]*[0,1,0]).apply(v)
    def put(W,side,g,q): # the hand turned by q, its hollow at g
        i=5 if side=='L' else 8; V=W.copy(); V[:,i+2]=q.as_quat(); V=limb(V,hip,rest,i,g-q.apply(GRIP[side])); V[:,i+2]=q.as_quat(); return V
    if how=='carry': # closed, at her left side, the spine in her fingers
        q=R.from_quat(W[:,7]); f=q.apply([1,0,0]); g=P[:,7]+q.apply(GRIP['L'])+o((.045,.0,.03)); q=hand('L',N(f*[.3,1,.5]),up(o((-1,0,.1)))); W=put(W,'L',g,q); P=fkr(W,hip,rest); g=P[:,7]+q.apply(GRIP['L']); f=q.apply([1,0,0]); n=q.apply([0,-1,0])
        return local(W),np.concatenate([g+f*.055+n*.022-hip,frame(np.cross(n,-f)*-1,-f).as_quat(),one[:,None]],1)
    if how=='read': # open on her left palm, the pages to her eyes; the right hand speaks
        b=c((.10,-.03,.25)); n=N(P[:,4]+[0,.05,0]-b)+[0,.35,0]; Q=frame(np.cross(np.cross(n,up(o((0,.3,1)))),n),n); q=hand('L',Q.apply([-.35,1,0]),Q.apply([0,0,1])); W=put(W,'L',b-Q.apply([0,0,.012]),q); P=fkr(W,hip,rest); b=P[:,7]+q.apply(GRIP['L'])+Q.apply([0,0,.012])
        t=np.arange(T)/T*2*np.pi; return local(W),np.concatenate([b-hip,Q.as_quat(),(.13+.02*np.sin(t))[:,None]],1)
    y=(P[:,7,1]+P[:,10,1])/2-P[:,2,1]; w=dict(hug=0*one,high=one).get(how,ease((y-y.min())/(y.max()-y.min()))) # hug: closed against the chest; high: open above the head, the pages to the crowd
    b0=c((-.085,.02,.205)); Q0=frame(C.apply([0,1,0]),C.apply([1,0,0])); m=(P[:,7]+P[:,10])/2; mh=P[:,4]*[1,0,1]+[0,1,0]*(P[:,4,1:2]+.24); b1=mh+up(o((0,.03,.12))); Q1=frame(up(o((0,1,-.12))),up(o((0,-.12,1))))
    B=b0*(1-w[:,None])+b1*w[:,None]+up(o((0,0,1)))*(.10*np.sin(np.pi*w))[:,None]; Q=mix(Q0,Q1,ease(w*1.15)); close=1-.9*ease((w-.35)/.6)
    for s,x in(('L',1),('R',-1)):
        a=c((.112 if s=='L' else -.082,0,.205)); e=b1+Q1.apply([.095*x,-.055,-.022]); g=a*(1-w[:,None])+e*w[:,None]+up(o((0,0,1)))*(.10*np.sin(np.pi*w))[:,None]
        W=put(W,s,g,mix(hand(s,C.apply([-.55*x,.25,.8]),C.apply([-.8*x,0,-.55])),hand(s,Q1.apply([-.15*x,1,0]),Q1.apply([0,0,1])),w))
    return local(W),np.concatenate([B-hip,Q.as_quat(),close[:,None]],1)
def fold(P,w,h,a):
    """the book closed by a (0 to 1): each half turns around the hinge, at height h"""
    t=a*np.pi/2*np.sign(w); x,z=P[:,0],P[:,2]-h; q=np.stack([x*np.cos(t)-z*np.sin(t),P[:,1],h+x*np.sin(t)+z*np.cos(t)],1); return P+(q-P)*np.abs(w)[:,None]
if __name__=='__main__':
    U=json.load(open('props/book.json')); b=open('props/kaykit/spellbook_open.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i): a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]; k=dict(SCALAR=1,VEC2=2,VEC3=3)[a['type']]; return np.frombuffer(B,t,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    from PIL import Image
    p=j['meshes'][0]['primitives'][0]; P,Nn,uv=(acc(p['attributes'][k]).astype(float) for k in('POSITION','NORMAL','TEXCOORD_0')); I=acc(p['indices']).reshape(-1,3).astype(int); v=j['bufferViews'][j['images'][0]['bufferView']]; im=np.asarray(Image.open(io.BytesIO(B[v['byteOffset']:v['byteOffset']+v['byteLength']])).convert('RGB')).astype(int)
    H,Wd=im.shape[:2]; col=im[np.clip((uv[:,1]*H).astype(int),0,H-1),np.clip((uv[:,0]*Wd).astype(int),0,Wd-1)]; r,g,bl=col.T; sat=(col.max(1)-col.min(1))/np.maximum(col.max(1),1)
    kind=np.where(sat<.25,np.where(col.max(1)>190,3,2),np.where(bl>g*1.15,0,1)); print('cover, strap, stud, page:',np.bincount(kind,minlength=4))
    sz=np.array(U['size'])/(P.max(0)-P.min(0)); P=P*sz; P[:,2]-=P[:,2].min(); Nn=N(Nn/sz); h=P[:,2].max(); w=np.sign(P[:,0])*ease(np.abs(P[:,0])/.05)
    C=[[int(U['colours'][k][i:i+2],16) for i in(1,3,5)] for k in('cover','strap','stud','page')]; t=Image.fromarray(np.repeat(np.repeat(np.array(C,'u1')[None],32,1),32,0)); f=io.BytesIO(); t.save(f,'PNG'); png=f.getvalue(); Q=np.stack([(kind+.5)/4,np.full(len(P),.5)],1)
    q=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode(); A=json.load(open('page/data/props.json'))
    A['book']=dict(pos=q(np.round(P*10000),'<i2'),nor=q(np.round(Nn*127),'i1'),uv=q(np.round(Q*65535),'<u2'),idx=q(I,'<u2'),w=q(np.round(w*127),'i1'),hinge=round(float(h),4),tex='data:image/png;base64,'+base64.b64encode(png).decode()); json.dump(A,open('page/data/props.json','w'))
    buf=bytearray(); V=[]; Ac=[]
    def add(a,ty,ct,target=None,mm=False,norm=False):
        V.append(dict(buffer=0,byteOffset=len(buf),byteLength=a.nbytes,**({'target':target} if target else {}))); buf.extend(a.tobytes()); buf.extend(b'\0'*(-len(buf)%4)); Ac.append(dict(bufferView=len(V)-1,componentType=ct,count=len(a),type=ty,**({'normalized':True} if norm else {}),**({'min':np.atleast_1d(a.min(0)).tolist(),'max':np.atleast_1d(a.max(0)).tolist()} if mm else {}))); return len(Ac)-1
    jw=np.zeros((len(P),4)); jw[:,1]=np.round(np.abs(w)*255); jw[:,0]=255-jw[:,1]; ji=np.zeros((len(P),4)); ji[:,1]=np.where(jw[:,1]>0,np.where(w>0,1,2),0); ibm=np.tile(np.eye(4,dtype='<f4'),(3,1,1)); ibm[1:,3,2]=-h
    at=dict(POSITION=add(P.astype('<f4'),'VEC3',5126,34962,True),NORMAL=add(Nn.astype('<f4'),'VEC3',5126,34962),TEXCOORD_0=add(Q.astype('<f4'),'VEC2',5126,34962),JOINTS_0=add(ji.astype('u1'),'VEC4',5121,34962),WEIGHTS_0=add(jw.astype('u1'),'VEC4',5121,34962,norm=True)); ix=add(I.astype('<u2').reshape(-1),'SCALAR',5123,34963)
    ib=add(ibm.reshape(3,16),'MAT4',5126); tm=add(np.linspace(0,.6,7).astype('<f4'),'SCALAR',5126,mm=True); an=ease(np.linspace(0,1,7))*np.pi/2; rot=lambda s:add(np.stack([0*an,np.sin(-s*an/2),0*an,np.cos(an/2)],1).astype('<f4'),'VEC4',5126); sm=[dict(input=tm,output=rot(1),interpolation='LINEAR'),dict(input=tm,output=rot(-1),interpolation='LINEAR')]
    V.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(png))); buf.extend(png); buf.extend(b'\0'*(-len(buf)%4))
    G=dict(asset=dict(version='2.0',generator='pose-theatre book.py',copyright='CC0 1.0. Model: Kay Lousberg, www.kaylousberg.com'),scene=0,scenes=[dict(nodes=[0,3])],nodes=[dict(name='spine',children=[1,2]),dict(name='coverL',translation=[0,0,float(h)]),dict(name='coverR',translation=[0,0,float(h)]),dict(name='prop_book',mesh=0,skin=0)],
     skins=[dict(name='book',joints=[0,1,2],skeleton=0,inverseBindMatrices=ib)],meshes=[dict(primitives=[dict(attributes=at,indices=ix,material=0)])],materials=[dict(name='prop',pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.9))],textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9728,minFilter=9728)],images=[dict(mimeType='image/png',bufferView=len(V)-1)],
     animations=[dict(name='close',channels=[dict(sampler=k,target=dict(node=k+1,path='rotation')) for k in(0,1)],samplers=sm)],accessors=Ac,bufferViews=V,buffers=[dict(byteLength=len(buf))])
    s=json.dumps(G).encode(); s+=b' '*(-len(s)%4); open('export/prop_book.glb','wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(s)+len(buf),len(s),0x4E4F534A)+s+struct.pack('<II',len(buf),0x004E4942)+bytes(buf))
    z=fold(P,w,h,1); print('export/prop_book.glb',len(I),'triangles; open',np.ptp(P,0).round(3),'closed',np.ptp(z,0).round(3))
