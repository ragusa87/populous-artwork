import numpy as np, json, base64
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
from rig import REST as REST1,J,I,PAR
REST=REST1.copy()
for _i,_x in((6,.43),(7,.65),(9,-.43),(10,-.65)): REST[_i,0]=_x # the bodies are modelled with the first, shorter arms, then stretched
def longer(V):
    V=V.copy(); x=np.abs(V[:,0]); k=(V[:,1]>1.02)&(x>.19); V[k,0]=np.sign(V[k,0])*np.interp(x[k],[.19,.43,.65,2],[.19,.475,.738,2.088]); return V
def cap(a,b,r1,r2=None):
    a,b=np.array(a,float),np.array(b,float); r2=r1 if r2 is None else r2
    def f(p):
        ab=b-a; t=np.clip(((p-a)@ab)/max(ab@ab,1e-9),0,1); return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(r1+(r2-r1)*t)
    f.box=(np.minimum(a,b)-max(r1,r2),np.maximum(a,b)+max(r1,r2)); return f
def ell(c,r,rot=None):
    c,r=np.array(c,float),np.array(r,float); m=r.max(); rot=None if rot is None else np.array(rot,float)
    def f(p):
        q=p-c; q=q if rot is None else q@rot; k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/r**2,axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
    f.box=(c-m,c+m); return f
def cone(y0,y1,r0,r1,sq=.8,c=(0,0),rd=.02):
    """rounded frustum along y, squashed in z"""
    def f(p):
        t=np.clip((p[...,1]-y0)/(y1-y0),0,1); R=r0+(r1-r0)*t; d=np.sqrt((p[...,0]-c[0])**2+((p[...,2]-c[1])/sq)**2)-R+rd; dy=np.maximum(y0+rd-p[...,1],p[...,1]-y1+rd)
        return np.minimum(np.maximum(d*sq,dy),0)+np.sqrt(np.maximum(d*sq,0)**2+np.maximum(dy,0)**2)-rd
    m=max(r0,r1); f.box=(np.array([c[0]-m,y0,c[1]-m]),np.array([c[0]+m,y1,c[1]+m])); return f
def tor(c,R,r,sq=1.,tilt=0):
    c=np.array(c,float); s,k=np.sin(tilt),np.cos(tilt)
    def f(p):
        q=p-c; y=q[...,1]*k-q[...,2]*s; z=q[...,1]*s+q[...,2]*k; return np.sqrt((np.sqrt(q[...,0]**2+(z/sq)**2)-R)**2+y**2)-r
    f.box=(c-R-r,c+R+r); return f
def uni(fs,k=.03):
    def f(p):
        d=fs[0](p)
        for g in fs[1:]:
            e=g(p); h=np.clip(.5+.5*(e-d)/k,0,1); d=e*(1-h)+d*h-k*h*(1-h)
        return d
    f.box=(np.min([g.box[0] for g in fs],0),np.max([g.box[1] for g in fs],0)); return f
def cut(f,g):
    h=lambda p:np.maximum(f(p),-g(p)); h.box=f.box; return h
def both(f,g):
    h=lambda p:np.maximum(f(p),g(p)); h.box=f.box; return h
def half(n,d): # keep n.p<d
    n=np.array(n,float); n/=np.linalg.norm(n); return lambda p:p@n-d
SEG={0:(0,1),1:(1,2),2:(2,3),3:(3,4),4:(4,None)}
for a in (5,8): SEG.update({a:(a,a+1),a+1:(a+1,a+2),a+2:(a+2,None)})
for a in (11,14): SEG.update({a:(a,a+1),a+1:(a+1,a+2),a+2:(a+2,None)})
TIP={4:(0,.25,0),7:(.13,0,0),10:(-.13,0,0),13:(0,-.05,.12),16:(0,-.05,.12)}
BR={0:.13,1:.13,2:.14,3:.06,4:.14,5:.055,6:.05,7:.045,8:.055,9:.05,10:.045,11:.08,12:.06,13:.05,14:.08,15:.06,16:.05}
def weights(V,mode,rest=REST,soft=.028):
    n=len(V); 
    if isinstance(mode,str) and mode!='skirt': W=np.zeros((n,17)); W[:,I[mode]]=1; return W
    if isinstance(mode,str) and mode=='skirt':
        W=np.zeros((n,17)); top,bot=.80,.50; u=np.clip((top-V[:,1])/(top-bot),0,1)**.8*.85; s=np.clip(.5+V[:,0]/.16,0,1); W[:,0]=1-u; W[:,11]=u*s; W[:,14]=u*(1-s)
        lo=np.clip((.45-V[:,1])/.3,0,1)*.8; W[:,12]=W[:,11]*lo; W[:,15]=W[:,14]*lo; W[:,11]*=1-lo; W[:,14]*=1-lo; return W
    D=np.zeros((n,17))
    for b in range(17):
        a,c=SEG[b]; A=rest[a]; B=rest[c] if c is not None else A+np.array(TIP[b]); ab=B-A; t=np.clip(((V-A)@ab)/(ab@ab),0,1); D[:,b]=np.linalg.norm(V-A-t[:,None]*ab,axis=1)-BR[b]
    if mode is not None: # restrict to a list of bones
        k=[I[x] for x in mode]; m=np.full(17,9.); m[k]=0; D+=m
    p=D.argmin(1); nb=np.eye(17,dtype=bool)
    for i in range(1,17): nb[i,PAR[i]]=nb[PAR[i],i]=True
    X=np.where(nb[p],D-D.min(1,keepdims=True),9); W=np.exp(-X/soft); W[W<.03]=0; return W/W.sum(1,keepdims=True)
def mesh(f,h=.016,pad=.03):
    h=h*1.5
    lo,hi=f.box[0]-pad,f.box[1]+pad; ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)]; g=np.stack(np.meshgrid(*ax,indexing='ij'),-1); d=f(g)
    if d.min()>=0: raise ValueError('empty')
    v,t,_,_=marching_cubes(d,0); v=v*h+lo; e=.003; N=np.stack([f(v+np.eye(3)[i]*e)-f(v-np.eye(3)[i]*e) for i in range(3)],1); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    # fix winding
    q=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); 
    if (q*N[t[:,0]]).sum()<0: t=t[:,::-1]
    return v,N,t
hexc=lambda s:np.array([int(s[i:i+2],16) for i in (1,3,5)])/255
SK,HA,BL,CR,UM,HI,EM='#a5683c','#2e1a10','TRIBE','#f2e3c6','#4a2a18','#8a5a33','#e8664a'
class Body:
    def __init__(s): s.L=[]
    def add(s,f,col,bind=None,h=.016,soft=.028):
        v,n,t=mesh(f,h); c=np.zeros((len(v),4))
        q=col(v) if callable(col) else [col]*len(v)
        lut={}; 
        for i,x in enumerate(q):
            if x not in lut: lut[x]=np.array([*(hexc('#2f62c9') if x=='TRIBE' else hexc(x)),1. if x=='TRIBE' else 0.])
            c[i]=lut[x]
        s.L.append((v,n,t,c,weights(v,bind,soft=soft))); return s
    def shorts(s,lo,col=BL):
        Q=[*(hexc('#2f62c9') if col=='TRIBE' else hexc(col)),1. if col=='TRIBE' else 0.]
        for v,n,t,c,w in s.L[1:]: c[(n[:,1]<-.6)&(v[:,1]<.60)&(v[:,1]>.05)&(np.hypot(v[:,0],v[:,2])<.27)&(w[:,0]>.05)]=Q
        v,n,t,c,w=s.L[0]; k=(v[:,1]>lo)&(v[:,1]<.90)&(np.abs(v[:,0])<.35); c[k]=[*(hexc('#2f62c9') if col=='TRIBE' else hexc(col)),1. if col=='TRIBE' else 0.]; return s
    def pack(s):
        o=0; V=[];N=[];T=[];C=[];W=[]
        for v,n,t,c,w in s.L: V.append(v);N.append(n);T.append(t+o);C.append(c);W.append(w);o+=len(v)
        V,N,T,C,W=map(np.concatenate,(V,N,T,C,W)); k=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,k,1); w/=w.sum(1,keepdims=True); w=np.round(w*255).astype(int); w[:,0]+=255-w.sum(1)
        return V,N,T,C,k,w
def skin(m=1.,arm=1.,belly=1.):
    p=[ell((0,1.14,0),(.175*m,.135,.115*m)),ell((0,.97,.005),(.135*m*belly,.14,.108*m*belly)),ell((0,.82,-.005),(.15*m,.11,.12*m)),cap((0,1.2,0),(0,1.36,.01),.062)]
    for s in(1,-1):
        p+=[ell((.165*s*m,1.205,0),(.075,.07,.072)),cap((.19*s,1.21,0),(.43*s,1.21,-.004),.058*arm,.047*arm),cap((.43*s,1.21,-.004),(.63*s,1.21,0),.05*arm,.038*arm),
            cap((.10*s,.76,0),(.10*s,.44,.005),.088*m,.064),cap((.10*s,.45,.0),(.10*s,.11,-.006),.064,.045),ell((.10*s,.33,-.02),(.058,.09,.06)),cap((.10*s,.055,-.035),(.108*s,.045,.125),.046,.05)]
    return uni(p,.035)
def hands(b,col=SK,r=1.):
    for s,n in((1,'handL'),(-1,'handR')):
        b.add(uni([ell((.70*s,1.205,.0),(.062*r,.032*r,.05*r)),cap((.74*s,1.2,-.02),(.80*s,1.195,-.022),.019*r,.016*r),cap((.745*s,1.2,.012),(.805*s,1.195,.014),.019*r,.016*r),cap((.67*s,1.205,.03),(.71*s,1.2,.075),.02*r,.016*r)],.018),col,n,.0125)
def head(b,col=SK,brow=HA,face=True,ear=True):
    p=[ell((0,1.49,-.005),(.128,.15,.138)),ell((0,1.415,.03),(.095,.08,.095)),ell((0,1.455,.142),(.022,.03,.026))]
    if ear: p+=[ell((.127*s,1.46,-.005),(.02,.036,.026)) for s in(1,-1)]
    b.add(uni(p,.02),col,'head',.0135)
    if face:
        for s in(1,-1): b.add(ell((.05*s,1.487,.122),(.02,.026,.016)),'#fbf3e4','head',.007); b.add(ell((.048*s,1.485,.135),(.011,.015,.008)),'#1a0f0a','head',.005); b.add(cap((.025*s,1.527,.132),(.08*s,1.535,.112),.009),brow,'head',.007)
        b.add(cap((-.028,1.393,.118),(.028,1.393,.118),.008),'#6d3a26','head',.006)
def zig(lo,hi,k=11,base=BL,line=CR):
    def f(v):
        a=np.arctan2(v[:,0],v[:,2])/(2*np.pi)*k*2; tri=np.abs((a%1)-.5)*2; y=lo+(hi-lo)*tri; return [line if abs(q-r)<.0085 or q<lo-.028 else base for q,r in zip(v[:,1],y)]
    return f
def wrap(b,y0=.52,r0=.215,col=None,top=.90,r1=.155):
    b.add(cone(y0,top,r0,r1,.86),col or zig(y0+.055,y0+.10),'skirt',.013); 
def belt(b,c=UM,y=.885,r=.158,w=.02): b.add(tor((0,y,0),r,w,.84),c,'hips',.011)
def anklets(b,c=CR):
    for s,n in((1,'shinL'),(-1,'shinR')): b.add(uni([tor((.10*s,.125,-.004),.05,.013),tor((.10*s,.15,-.006),.052,.013)],.006),c,n,.009)
def cuffs(b,c=CR,x=.61,w=.012,n=2,r=.044):
    for s,q in((1,'foreL'),(-1,'foreR')): b.add(uni([cap(((x-.026*i)*s-.006,1.21,0),((x-.026*i)*s+.006,1.21,0),r) for i in range(n)],.003),c,q,.0095)
def hairs(b,col=HA,top=True):
    f=cut(ell((0,1.505,-.018),(.143,.153,.148)),half((0,1,-1.05),0)) # placeholder plane
    f=lambda p:np.maximum(ell((0,1.505,-.018),(.143,.15,.148))(p),-(p[...,1]-1.545+np.clip(p[...,2]+.03,-.2,0)*1.2+.0)*1.); f.box=(np.array([-.16,1.32,-.18]),np.array([.16,1.67,.14]))
    b.add(f,col,'head',.013)
    if top: b.add(uni([ell((0,1.70,-.035),(.05,.058,.05)),cap((0,1.62,-.03),(0,1.66,-.033),.035)],.02),col,'head',.013); b.add(tor((0,1.652,-.033),.036,.012),BL,'head',.008)
def brave():
    b=Body(); b.add(skin(),SK); hands(b); head(b); hairs(b); wrap(b); belt(b); anklets(b); cuffs(b,BL,n=1); b.add(tor((0,1.265,.012),.095,.011,.95,.35),CR,'chest',.009); return b
def warrior():
    b=Body(); b.add(skin(1.12,1.18),SK); hands(b,r=1.1); head(b)
    v=uni([ell((0,1.13,0),(.222,.155,.152)),ell((0,.985,.004),(.172,.13,.138))],.04); v2=lambda p:np.maximum(v(p),np.maximum(p[...,1]-1.232,.90-p[...,1])); v2.box=v.box
    b.add(v2,lambda x:[UM if (q%.075)<.013 else HI for q in x[:,1]],['chest','spine','hips'],.0135)
    n=np.array([.62,.78,0]); 
    sash=lambda p:np.maximum(uni([ell((0,1.13,0),(.236,.17,.168)),ell((0,.985,.004),(.186,.145,.154))],.04)(p),np.maximum(np.abs((p-np.array([0,1.09,0]))@np.array([.707,.707,0]))-.034,np.maximum(p[...,1]-1.262,.9-p[...,1]))); sash.box=v.box
    b.add(sash,BL,['chest','spine'],.0125)
    for s,q in((1,'armL'),(-1,'armR')): b.add(ell((.215*s,1.235,0),(.085,.062,.088)),HI,q,.0135); b.add(tor((.0,0,0),.01,.001),HI,q,.01) if 0 else None
    wrap(b,.56,.225,zig(.61,.65,10)); belt(b,UM,.89,.17,.024); anklets(b,HI); cuffs(b,HI,.60,n=3,r=.053)
    hat=lambda p:np.maximum(ell((0,1.53,-.008),(.156,.14,.16))(p),1.545-p[...,1]); hat.box=(np.array([-.17,1.5,-.18]),np.array([.17,1.7,.17])); b.add(hat,'#d8b76a','head',.0125); b.add(tor((0,1.55,-.008),.148,.019,1.03),UM,'head',.01)
    b.add(uni([ell((0,1.69+.025*np.cos(a),-.02+.13*np.sin(a)),(.022,.062,.04)) for a in np.linspace(-1.25,1.05,7)],.012),BL,'head',.0115); return b
def fire():
    b=Body(); b.add(skin(.92,.92,.93),'#97592f'); hands(b,'#2b1c16'); head(b,'#97592f'); hairs(b,top=False)
    b.add(uni([cap((.05*np.sin(a)*1.6,1.60+.02*np.cos(a),-.03),(.15*np.sin(a)*1.05,1.60+.17*np.cos(a),-.07),.045,.012) for a in np.linspace(-1.35,1.35,8)],.02),lambda v:[EM if y>1.70 or abs(x)>.15 else HA for x,y in v[:,:2]],'head',.0125)
    for s,q in((1,'foreL'),(-1,'foreR')): b.add(cap((.47*s,1.21,-.002),(.625*s,1.21,0),.052,.045),lambda v:['#2b1c16' if (abs(x)%.045)>.01 else '#5b3a28' for x in v[:,0]],q,.011)
    wrap(b,.56,.20); belt(b,UM); anklets(b,'#2b1c16')
    st=lambda p:np.maximum(uni([ell((0,1.14,0),(.177,.15,.127)),ell((0,.97,.005),(.140,.15,.115))],.04)(p),np.maximum(np.abs((p-np.array([0,1.08,0]))@np.array([-.707,.707,0]))-.022,.9-p[...,1])); st.box=(np.array([-.2,.88,-.2]),np.array([.2,1.32,.2])); b.add(st,BL,['chest','spine'],.0115)
    for s in(1,-1): b.add(cap((.055*s,1.452,.123),(.088*s,1.425,.098),.0075),EM,'head',.006)
    return b
def preacher():
    b=Body(); b.add(skin(),SK); hands(b); head(b)
    b.add(uni([cone(.10,.95,.275,.17,.88),ell((0,1.10,0),(.195,.17,.14))],.05),zig(.17,.23,9),'skirtx' if 0 else None,.0165) if 0 else None
    b.add(cone(.09,.93,.275,.165,.9),zig(.165,.225,9),'skirt',.0165); b.add(uni([ell((0,1.13,0),(.20,.15,.142)),cap((0,.92,0),(0,1.05,0),.155)],.04),BL,['chest','spine','hips'],.0155)
    for s in(1,-1): q='L' if s>0 else 'R'; b.add(uni([cap((.17*s,1.21,0),(.43*s,1.205,-.004),.075,.075),cap((.43*s,1.205,-.004),(.60*s,1.19,0),.07,.088)],.02),lambda v:[CR if abs(x)>.655 else BL for x in v[:,0]],['arm'+q,'fore'+q],.0145)
    belt(b,CR,.90,.168,.018)
    o=uni([ell((0,1.50,-.03),(.168,.185,.172)),cap((0,1.62,-.04),(0,1.80,-.07),.10,.045),cap((0,1.30,-.02),(0,1.36,-.02),.135,.13)],.05); inn=ell((0,1.462,.09),(.112,.142,.16)); hd=cut(o,inn); hd.box=o.box; b.add(hd,BL,'head',.0145)
    b.add(both(cut(ell((0,1.462,.085),(.132,.162,.10)),inn),half((0,0,-1),-.075)) ,CR,'head',.01) if 1 else None
    return b
def spy():
    b=Body(); D='#3b2a20'; b.add(skin(.95),SK); hands(b); head(b)
    b.add(cone(.42,.93,.225,.16,.88),lambda v:[UM if y<.47 else D for y in v[:,1]],'skirt',.0145); b.add(uni([ell((0,1.13,0),(.192,.145,.135)),cap((0,.92,0),(0,1.05,0),.148)],.04),D,['chest','spine','hips'],.0145); belt(b,BL,.90,.166,.036)
    for s in(1,-1): q='L' if s>0 else 'R'; b.add(cap((.17*s,1.21,0),(.42*s,1.205,-.004),.072,.064),D,['arm'+q,'fore'+q],.0135)
    o=uni([ell((0,1.50,-.03),(.165,.178,.172)),cap((0,1.30,-.02),(0,1.36,-.02),.13,.13),cap((0,1.6,-.09),(0,1.63,-.19),.07,.03)],.05); inn=ell((0,1.475,.09),(.112,.125,.16)); hd=cut(o,inn); hd.box=o.box; b.add(hd,lambda v:[BL if z>.075 and np.hypot(x/.135,(y-1.475)/.15)<1.03 else D for x,y,z in v],'head',.0125)
    m=ell((0,1.425,.02),(.118,.085,.128)); mk=lambda p:np.maximum(m(p),p[...,1]-1.445); mk.box=m.box; b.add(mk,BL,'head',.011); return b
def wild():
    b=Body(); S='#8c5a36'; b.add(skin(.98),S); hands(b,S); head(b,S); G='#4b3322'
    rs=np.random.RandomState(4); f=[ell((0,1.51,-.03),(.15,.15,.15))]+[cap((0,1.52,-.03),tuple(np.array([0,1.50,-.04])+q/np.linalg.norm(q)*.2),.05,.018) for q in rs.normal(size=(18,3))*[1,.9,.7]+[0,.35,-.75]]
    b.add(uni(f,.02),G,'head',.0145); b.add(uni([ell((0,1.375,.085),(.085,.06,.05)),cap((0,1.35,.09),(.0,1.26,.09),.05,.015)],.02),G,'head',.012)
    wrap(b,.57,.205,lambda v:['#6b4a2c' if (np.sin(x*60)+np.cos(z*50+y*40))>-.9 else '#4b3322' for x,y,z in v]); belt(b,'#8a6a44'); return b
def export(name,b):
    V,N,T,C,k,w=b.pack(); V=longer(V); q=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
    return dict(name=name,n=len(V),tris=len(T),pos=q(np.round(V*10000),'<i2'),nor=q(np.round(N*127),'i1'),col=q(np.round(C*255),'u1'),ji=q(k,'u1'),jw=q(w,'u1'),idx=q(T,'<u2' if len(V)<65536 else '<u4'),rest=REST1.round(4).tolist())
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import functools
    F=dict(brave=brave,warrior=warrior,fire=fire,preacher=preacher,spy=spy,wild=wild)
    with ProcessPoolExecutor() as e: r=dict(zip(F,e.map(_run:=run if 0 else None,F))) if 0 else {}
    for n,f in F.items(): r[n]=export(n,f().shorts(*dict(brave=(.61,),warrior=(.64,),fire=(.64,),preacher=(.20,),spy=(.46,'#3b2a20'),wild=(.64,'#5a3e26'))[n])); print(n,r[n]['n'],r[n]['tris'])
    import os; o='page/data/bodies.json'; old=json.load(open(o)) if os.path.exists(o) else {}; r={**r,**{k:v for k,v in old.items() if k not in r or 'tex' in v}} # units with their own model stay
    json.dump(r,open(o,'w')); import os; print(os.path.getsize('page/data/bodies.json'))
