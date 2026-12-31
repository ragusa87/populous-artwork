"""The Shaman never lets go of her staff: for each of her movements, how she holds it, and arms that follow.
HOLD says, movement by movement, where the staff wants to be. solve() then looks for the right arm, the grip and the staff that come
closest to it, without the staff entering the body, the feathers or the ground, without a broken wrist, and without jumps.
    python3 staff.py [-v]       check of the saved result (page/data/clips.json), on the whole mesh: nothing may cross her
export.py calls hold(). The staff in the hand: joint gripR, whose place along the handle moves when the hand slides on the staff."""
import sys,json
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
from adapt import *
N=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
OFF=dict(R=(-.07,-.028,.01),L=(.07,-.028,.01)); FOOT,HEAD=-.56,.89       # the staff goes from FOOT to HEAD along the handle, hand at 0
ZS=np.linspace(-.52,.80,18); RS=np.interp(ZS,[-.56,-.40,-.30,.30,.36,.60,.66,.74,.84],[.07,.06,.045,.045,.06,.065,.09,.115,.10])
IDLE=dict(g=(-.33,.92,.14),d=(-.05,1,.03),s=.36)                          # planted at her side like a walking stick
GUARD=dict(g=(-.18,.85,.18),d=(.5,.8,.33),two=.34)                        # both hands, across the front
# movement -> way of holding. No entry: the pose is not hers (she never works, preaches, taunts, sits down to listen or runs in panic)
HOLD={'idle__calm_breathing':'plant','idle__relaxed_slow':'plant','idle__hands_on_hips':'plant','walk__natural_stride':'stick','pray__one_knee_head_down':'knee','pray__deep_bow_to_the_ground':'offer',
 'cast__leap_and_thrust':'thrust','cast__raise_the_staff':'as made','cast__long_summoning':'raised','cast__hovering_incantation':'as made','victory__jumping_for_joy':'cheer','jump__take_off_and_landing':'leap',
 'guard__fists_up':'guard','step__shuffle_forward':'guard','back__shuffle_back':'guard','sway__lean_back':'guard','strike__two_hand_shove':'shove','strike__straight_right':'rap','trade__heavy_punch':'jab','kick__push_kick_to_the_belly':'kick','kick__roundhouse':'kick',
 'reel__hit_in_the_chest':'guard','reel__hit_in_the_face':'guard','reel__heavy_recoil':'guard','reel__folded_by_a_belly_blow':'lean','reel__spun_by_a_blow_to_the_jaw':'guard','shoved__knocked_onto_the_backside':'knocked down','hack__heavy_swings':'as made',
 **{'return__after_'+k:'guard' for k in('straight_right','heavy_punch','hit_in_the_chest','hit_in_the_face','heavy_recoil','folded_by_a_belly_blow','knocked_onto_the_backside')},
 'fall__dramatic_death':'die','carbonized__jolted_then_topples':'stiff','drown__going_under_one_hand_up':'drown','flung__tilted_spin_head_low':'thrown','tumble__forward_rolls':'roll','combo__lands_rolling_gets_up':'roll, up',
 'spirit__sitting_up_out_of_the_body':'ghost','spirit__spiralling_up':'ghost','combo__spirit_out_of_the_body_then_spiralling_up':'ghost','pedal__forward_for_boats':'seat','pedal__backward_for_balloons':'seat'}
FREE=('drown','roll','roll, up','thrown')   # the ground does not stop the staff
BLOW=('rap','jab','shove')                  # the staff strikes: see contact()
LOOSE=('roll',)                             # rolling: it may pass through her (owner)
def ease(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def yaw(W): f=R.from_quat(W).apply([0,0,1]); return R.from_rotvec(np.arctan2(f[:,0],f[:,2])[:,None]*[0,1,0])
def wish(how,c,W,P,ref):
    """where the staff wants to be: grip (T,3), direction (T,3), place of the hand on the staff (T), distance of the left hand (0: free)"""
    T=len(P); one=np.ones(T); t=np.arange(T)/24; o=lambda v:np.tile(np.array(v,float),(T,1)); mix=lambda a,b,w:a*(1-w[:,None])+b*w[:,None]
    ch=R.from_quat(W[:,2]); Y=yaw(W[:,2]); gW,gP=ref; cg=ch*R.from_quat(gW[2]).inv(); two=0*one
    G=P[:,2]+cg.apply(np.array(GUARD['g'])-gP[2]); GD=cg.apply(N(np.array(GUARD['d']))); hand=P[:,10]+R.from_quat(W[:,10]).apply(OFF['R']); hd=R.from_quat(W[:,10]).apply([0,0,1]); mid=o([P[:,0,0].mean(),0,P[:,0,2].mean()])
    plant=lambda x,y,z,d:(mid+o((x,y,z)),o(d),(y-.56)*one)
    if how=='as made': return hand,hd,0*one,two
    if how=='raised': return P[:,8]+yaw(W[:,0]).apply((-.27,0,.16))+np.clip(hand[:,1]-P[:,8,1],-.24,.22)[:,None]*[0,1,0],N(hd*.3+(-.2,.95,.2)),0*one,two
    if how=='thrust': # up along her right side, then forward as she lands
        w=ease((hand[:,2]-.18)/.2)*ease((.95-hand[:,1])/.2); g=np.stack([np.minimum(hand[:,0],-.33),np.minimum(hand[:,1],P[:,8,1]+.24),hand[:,2]+.06],1); return g,N(mix(o(N(np.array((-.15,1,.15)))),o(N(np.array((.0,.35,1)))),w)),0*one,two
    if how=='plant': return *plant(*IDLE['g'],IDLE['d']),two
    if how=='stick': # goes with the left foot: on the ground when that foot is
        f=P[:,13]; z=f[:,2]-f[:,2].mean(); up=np.maximum(0,f[:,1]-f[:,1].min()-.01)*.8; b=np.stack([-.36*one,up,.14+.75*z],1); g=np.stack([-.32*one,.93*one+up*.5,.19+.28*z],1); return g,N(g-b),np.linalg.norm(g-b,axis=1)-.56,two
    if how=='knee': return *plant(-.27,.80,.24,(-.03,1,.02)),two
    if how=='seat': return *plant(-.27,.66,.24,(-.05,1,.04)),two
    if how=='offer':
        up=ease((P[:,4,1]-.76)/.16); m=(P[:,7]+P[:,10])/2; lo=np.stack([-.16*one,np.maximum(.09,m[:,1]-.03),m[:,2]+.04],1); hi=np.stack([-.16*one,P[:,8,1]+.24,P[:,8,2]+.27],1); return mix(lo,hi,up),o((1,0,0)),0*one,.32*one
    if how=='cheer': return np.stack([-.33*one,np.minimum(hand[:,1]-.02,P[:,8,1]+.26),P[:,8,2]+.13],1),o(N(np.array((-.22,1,.12)))),0*one,two
    if how=='leap':
        g=P[:,2]*[1,1,1]+Y.apply((-.31,-.12,.18)); g[:,1]=np.minimum(g[:,1],P[:,8,1]-.10); floor=P[:,[13,16],1].min(1)-.1; return g,o(N(np.array((-.06,1,.05)))),np.clip(g[:,1]-np.maximum(floor,0)-.58,0,.36),two
    if how=='guard': return G,GD,0*one,GUARD['two']*one
    if how in BLOW: # the staff is what hits: drawn back, then its head (or, for the shove, its middle) is on the enemy at the moment of contact
        h=c['hit']; hp=yaw(W[:,0]); k=int(round(h*24)); q=lambda v:np.tile(P[k,0]*[1,0,1]+hp[k].apply(v),(T,1)); e=ease((t-h+.15)/.15)*ease((h+.42-t)/.34); b=ease((t-h+.40)/.16)*ease((h-.02-t)/.14); u=lambda v:o(hp[k].apply(N(np.array(v,float)))) # e: on the enemy, b: drawn back
        G0,D0,s0,G1,D1,s1,l1=dict(rap=((-.22,1.10,.05),(-.25,1,-.35),-.05,(-.13,1.03,.36),(.10,.30,1),0,0),jab=((-.26,.86,-.10),(.05,.30,1),.30,(-.31,.90,.06),(.17,.16,1),.32,0),shove=((-.18,.92,.17),(1,.25,.05),0,(-.17,.98,.42),(1,.10,.04),0,.34))[how]
        g=mix(mix(G,q(G0) if how!='jab' else P[:,0]*[1,0,1]+o(G0),b),q(G1),e); d=N(mix(mix(GD,u(D0),b),u(D1),e)); m=np.maximum(e,b); return g,d,s0*b*(1-e)+s1*e,.34*(1-ease(m*2.5)*(l1==0))
    if how=='lean': # hit in the belly: the staff goes to her right, on the ground, and she hangs on to it
        e=ease(t/.10)*ease((t[-1]-t)/.24); return mix(G,P[:,0]*[1,0,1]+o((-.32,.80,.26)),e),N(mix(GD,o(N(np.array((-.08,1,.05)))),e)),.24*e,.34*(1-ease(e*2.5))
    if how=='kick': # out of the way of the leg: upright at her right, the left hand lets go
        e=ease(t/.22)*ease((t[-1]-t)/.24); hp=yaw(W[:,0]); return mix(G,P[:,8]+hp.apply((-.24,-.20,.12)),e),N(mix(GD,hp.apply(N(np.array((-.25,1,.05)))),e)),0*one,.34*(1-ease(e*2.5))
    if how=='knocked down':
        lo=ease((.62-P[:,0,1])/.3); g=np.stack([np.minimum(hand[:,0],P[:,0,0]-.30),np.maximum(hand[:,1],.09),hand[:,2]+.08],1); return mix(G,g,lo),N(mix(GD,o((-.35,.10,1)),lo)),0*one,GUARD['two']*(1-ease(lo*2.5))
    if how=='die':
        lo=ease((.80-P[:,0,1])/.5); g0=P[:1,0]*[1,0,1]+o(IDLE['g'])-ease(t/.4)[:,None]*[.05,0,0]; g0[:,2]+=(P[:,0,2]-P[0,0,2])*.7; g=np.stack([np.minimum(hand[:,0],P[:,2,0]-.36),np.maximum(hand[:,1]-.05,.10),hand[:,2]+.15],1); return mix(g0,g,lo),N(mix(o(IDLE['d']),o((-.30,.03,1)),lo)),.36*(1-lo),two
    if how=='stiff': r=ch*ch[0].inv(); return P[:,2]+r.apply(np.array(IDLE['g'])+P[0,0]*[1,0,1]-P[0,2]),r.apply(N(np.array(IDLE['d']))),.36*one,two
    if how=='drown': return np.stack([np.minimum(hand[:,0]-.10,-.27),hand[:,1]+.02,hand[:,2]+.14],1),N(o((-.22,1,.12))),0*one,two
    if how=='thrown': return P[:,2]+ch.apply((-.40,.02,.06)),ch.apply(N(np.array((-.3,.35,.9)))),0*one,two
    if how in('roll','roll, up'):
        g,d,s=P[:,2]+ch.apply((-.33,-.16,.10)),ch.apply(N(np.array((-.12,1,.1)))),.10*one
        if how=='roll': return g,d,s,two
        w=ease((t/t[-1]-.5)/.4); e=P[-1:,0]*[1,0,1]+o(IDLE['g']); return mix(g,e,w),N(mix(d,o(IDLE['d']),w)),s*(1-w)+.36*w,two
    if how=='ghost': return P[:,2]+ch.apply((-.32,-.18,.15)),N(ch.apply(N(np.array((-.08,1,.06))))+o((0,.4,0))),.2*one,two
    raise ValueError(how)
def arm(P,W,g,d,psi,side,rest,it=3):
    """the arm that holds the staff at g along d: elbow, wrist, and measures of comfort"""
    i=8 if side=='R' else 5; sg=-1. if side=='R' else 1.; off=np.array(OFF[side]); l1=np.linalg.norm(rest[i+1]-rest[i]); l2=np.linalg.norm(rest[i+2]-rest[i+1]); A=P[:,i]; ch=R.from_quat(W[:,2]); pole=ch.apply(N(np.array((sg*.55,-.75,-.35)))); H=g; far=0
    for _ in range(it):
        v=H-A; D=np.linalg.norm(v,axis=1,keepdims=True); u=v/np.maximum(D,1e-9); far=D[:,0]-(l1+l2); near=abs(l1-l2)+.05-D[:,0]; q=np.clip(D,abs(l1-l2)+.02,(l1+l2)*.997); x=(l1*l1-l2*l2+q*q)/(2*q); b=N(pole-(pole*u).sum(1,keepdims=True)*u); b2=np.cross(u,b); c,s=np.cos(psi)[:,None],np.sin(psi)[:,None]
        E=A+u*x+(b*c+b2*s)*np.sqrt(np.maximum(l1*l1-x*x,0)); H2=A+u*q; a=N(H2-E); along=(a*d).sum(1); f=N(a-along[:,None]*d); X=sg*f; Yv=np.cross(d,X); H=g-(X*off[0]+Yv*off[1]+d*off[2])
    return E,H2,np.stack([X,Yv,d],2),far,near,along
def points(body,grid=.036):
    """points of the skin, evenly spread, and whom they belong to; the right arm below the shoulder is left out"""
    V=b64(body['pos'],'<i2').reshape(-1,3)/1e4; J=b64(body['ji'],'u1').reshape(-1,4); w=b64(body['jw'],'u1').reshape(-1,4)/255; _,i=np.unique(np.floor(V/grid).astype(int),axis=0,return_index=True); return V[i],J[i],w[i]
def skin(V,J,w,W,P,rest):
    o=np.zeros((len(P),len(V),3)); r=R.from_quat(W.reshape(-1,4)).as_matrix().reshape(-1,17,3,3)
    for k in range(4): o+=w[None,:,k,None]*(np.einsum('tvab,vb->tva',r[:,J[:,k]],V-rest[J[:,k]])+P[:,J[:,k]])
    return o
def solve(name,c,L,hip,body,ref):
    how=HOLD[name]; rest=np.array(body['rest']); W=world(L); P=fkr(W,hip,rest); T=len(P); loop=bool(c['loop']) and T>3; n=T-1 if loop else T; g0,d0,sl,two=wish(how,c,W,P,ref); d0=N(d0)
    V,J,w=points(body); main=J[:,0]; both=two.max()>0; ok=~np.isin(main,(9,10)+((6,7) if both else ())); ok&=~((main==8)&(V[:,0]<rest[8,0]-.06)); S=skin(V[ok],J[ok],w[ok],W,P,rest)
    core=[P[:,0],P[:,1],P[:,2],P[:,3],P[:,4]+R.from_quat(W[:,4]).apply((0,.12,0)),(P[:,2]+P[:,3])/2]+[P[:,a]*(1-k)+P[:,b]*k for a,b in((11,12),(14,15),(12,13),(15,16)) for k in(.15,.4,.65,.9)]; cr=np.array([.09,.09,.09,.05,.09,.08]+[.055]*8+[.035]*8)
    S=np.concatenate([S,np.stack(core,1)],1).astype('f4'); rad=np.concatenate([np.full(ok.sum(),.014),cr]).astype('f4'); fr=slice(0,n); lim=RS+.010; hard=0. if how in LOOSE else 1.
    B=[S[t] for t in range(n)]; P_,W_=P[fr],W[fr]; g0,d0,s_,tw=g0[fr],d0[fr],sl[fr],two[fr]
    sure=np.ones((n,1))
    if how in BLOW: sure+=3*np.exp(-((np.arange(n)/24-c['hit'])/.05)**2)[:,None]
    def res(x):
        x=x.reshape(n,7); g,dv,psi=x[:,:3],x[:,3:6],x[:,6]; m=np.linalg.norm(dv,axis=1); d=dv/m[:,None]; E,H,M,far,near,al=arm(P_,W_,g,d,psi,'R',rest); C=g[:,None]+d[:,None]*(ZS[None,:,None]-s_[:,None,None])
        v=Sn-g[:,None].astype('f4'); z=np.clip(np.einsum('tva,ta->tv',v,d.astype('f4'))+s_[:,None],ZS[0],ZS[-1]); q=np.sqrt(((v-(z-s_[:,None])[...,None]*d[:,None])**2).sum(2)); u=(z-ZS[0])/(ZS[1]-ZS[0]); k0=np.minimum(u.astype(int),16); hit=np.maximum(0,lim[k0]+(lim[k0+1]-lim[k0])*(u-k0)+rad[None]-q); bn=(u*.4999).astype(int)+np.arange(n)[:,None]*9; col=np.sqrt(np.bincount(bn.ravel(),(hit**2).ravel(),n*9).reshape(n,9)+1e-10)*30*hard
        flo=np.maximum(0,RS*.8-C[:,:,1])*(0 if how in FREE else 18); r=[2.2*sure*(g-g0),1.3*sure*(d-d0),(m-1)[:,None],.10*psi[:,None],col,flo,30*np.maximum(0,far+.004)[:,None],15*np.maximum(0,near)[:,None],1.6*np.maximum(0,np.abs(al)-.55)[:,None]]
        if both: E2,H2,_,far2,near2,al2=arm(P_,W_,g+d*np.maximum(tw,.05)[:,None],d,0*psi,'L',rest); k=ease(tw/.2)[:,None]; r+=[18*k*np.maximum(0,far2+.004)[:,None],10*k*np.maximum(0,near2)[:,None],.8*k*np.maximum(0,np.abs(al2)-.6)[:,None]]
        z=np.concatenate([g-g0,d-d0,.25*psi[:,None],g*.35,d*.2],1); v=(np.roll(z,-1,0)-z); a=np.roll(z,-1,0)+np.roll(z,1,0)-2*z
        if not loop: v[-1]=0; a[0]=a[-1]=0
        return np.concatenate(r+[1.2*v,3.2*a],1).ravel()
    Sn=np.stack(B); x0=np.concatenate([g0,d0,np.zeros((n,1))],1); m=len(res(x0.ravel()))//n; sp=lil_matrix((n*m,n*7),dtype='i1')
    for t in range(n):
        for u in {t,(t+1)%n if loop else min(t+1,n-1),(t-1)%n if loop else max(t-1,0)}: sp[t*m:(t+1)*m,u*7:u*7+7]=1
    if n<=3: sp=None
    # start far from the body, along the wish: a few tries of the elbow
    best=None
    for psi,out in((0,0),(.7,0),(0,.6),(-.7,0),(.5,1.)): # out: start from a staff held upright, away at her right
        if best is not None and best.cost/n<.02: break
        Yh=yaw(W_[:,0]); x0[:,:3]=g0+Yh.apply((-.14*out,0,.03*out)); x0[:,3:6]=N(d0*(1-out*.8)+Yh.apply(N(np.array((-.15,1,.1))))*out*.8); x0[:,6]=psi; r=least_squares(res,x0.ravel(),jac_sparsity=sp,method='trf',max_nfev=28,x_scale='jac',ftol=1e-4)
        if best is None or r.cost<best.cost*.97: best=r
    x=best.x.reshape(n,7)
    if loop: x=np.concatenate([x,x[:1]])
    g,d,psi=x[:,:3],N(x[:,3:6]),x[:,6]; W2=W.copy()
    def put(side,g,d,psi,k):
        i=8 if side=='R' else 5; E,H,M,*_=arm(P,W,g,d,psi,side,rest,6); q0=R.from_quat(W[:,i]); U=aim(P[:,i+1]-P[:,i],E-P[:,i])*q0; F=aim(U.apply(np.tile(rest[i+2]-rest[i+1],(T,1))),H-E)*U; h=R.from_matrix(M); ax=N(H-E); rv=(h*F.inv()); f1=F.apply(np.tile((0,1.,0),(T,1))); f1=N(f1-(f1*ax).sum(1,keepdims=True)*ax); h1=h.apply(np.tile((0,1.,0),(T,1))); h1=N(h1-(h1*ax).sum(1,keepdims=True)*ax); a=np.unwrap(np.arctan2((np.cross(f1,h1)*ax).sum(1),(f1*h1).sum(1))); a-=2*np.pi*np.round(np.median(a)/(2*np.pi)); F=R.from_rotvec(ax*(a*.6)[:,None])*F # the forearm turns with the hand
        for j,q in((i,U),(i+1,F),(i+2,h)):
            q=q.as_quat(); o=W[:,j]; s=np.sign((q*o).sum(1)); s[s==0]=1; W2[:,j]=N(o*(1-k[:,None])+q*s[:,None]*k[:,None])
    put('R',g,d,psi,np.ones(T))
    if both: put('L',g+d*np.maximum(two,.05)[:,None],d,0*psi,ease(two/two.max()))
    return local(W2),hip,sl,best.cost/n
def contact(c,L,hip,slide,body,foe,fL,fh):
    """how far apart the two must stand for the staff to land at the moment of contact: the nearest distance at which it goes 2 cm in, on a foe on guard"""
    k=int(round(c['hit']*24)); W=world(L[k:k+1]); P=fkr(W,hip[k:k+1],np.array(body['rest'])); h=R.from_quat(W[0,10]); g=P[0,10]+h.apply(OFF['R']); d=h.apply((0,0,1)); z=np.linspace(FOOT,.80,60); A=g+d*(z-slide[k])[:,None]; ra=np.interp(z,ZS,RS)-.02
    r=np.array(foe['rest']); V,J,w=points(foe,.02); keep=~np.isin(J[:,0],(6,7,9,10)); W=world(fL[:1]); X=skin(V[keep],J[keep],w[keep],W,fkr(W,fh[:1],r),r)[0]*[-1,1,-1] # face to face; his arms do not count
    for deep,D in [(p,D) for p in(0,.021,.03) for D in np.arange(2.2,.5,-.01)]: # on a slim foe a blow may only graze: then the skin is enough
        q=np.linalg.norm(X[:,None]+[0,0,D]-A[None],axis=2)-ra-deep
        if q.min()<0: a,b=np.unravel_index(q.argmin(),q.shape); return round(float(D),2),round(float(X[a,1]),2),round(float(z[b]),2)
    raise ValueError('never lands')
def crossing(body,L,hip,slide,skip=()):
    """on the whole mesh: how many triangles the core of the staff crosses, per frame, right forearm and hand left out"""
    rest=np.array(body['rest']); V=b64(body['pos'],'<i2').reshape(-1,3)/1e4; J=b64(body['ji'],'u1').reshape(-1,4); w=b64(body['jw'],'u1').reshape(-1,4)/255; I=b64(body['idx'],'<u2').reshape(-1,3); W=world(L); P=fkr(W,hip,rest); X=skin(V,J,w,W,P,rest); own=np.isin(J[I[:,0],0],(9,10)+tuple(skip)); I=I[~own]; h=R.from_quat(W[:,10]); out=[]; low=[]
    for t in range(len(P)):
        o=P[t,10]+h[t].apply(OFF['R']); d=h[t].apply((0,0,1)); n=0; a,b,c=X[t][I[:,0]],X[t][I[:,1]],X[t][I[:,2]]; e1,e2=b-a,c-a; u,v=h[t].apply((1,0,0)),h[t].apply((0,1,0))
        for r,z0,z1 in((0,FOOT,HEAD-.08),(.022,FOOT,.6)): # the axis, and four lines on the bark
            for k in range(1 if r==0 else 4):
                q=o+r*(u*np.cos(k*np.pi/2)+v*np.sin(k*np.pi/2)); p=np.cross(d,e2); det=(e1*p).sum(1); iv=1/np.where(np.abs(det)<1e-12,1e-12,det); s=q-a; uu=(s*p).sum(1)*iv; qq=np.cross(s,e1); vv=(qq@d)*iv; tt=(e2*qq).sum(1)*iv+slide[t]; n+=int(((uu>=0)&(vv>=0)&(uu+vv<=1)&(tt>z0)&(tt<z1)).sum())
        out.append(n); low.append(min(o[1]+d[1]*(z-slide[t])-r for z,r in zip(ZS,RS)))
    return np.array(out),np.array(low)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    import export as X
    B=X.B['shaman']; U=X.D['units']['shaman']; raw=b64(U['data'],'<i2').reshape(-1,71).astype(float); bad=0
    global one
    def one(c): a=raw[U['off'][str(c['id'])]:][:c['T']]; n=X.name(c); h=HOLD[n]; return n,h,*crossing(B,N(a[:,:68].reshape(-1,17,4)),a[:,68:]/8000,np.array(U['slide'][str(c['id'])]),(6,7) if h in('guard','lean','rap','kick','jab','shove','offer','knocked down') else ())
    K=[c for c in X.kept() if X.name(c) in HOLD]
    with ProcessPoolExecutor() as e:
        for n,h,x,lo in e.map(one,K):
            low=lo.min() if h not in FREE else 0; f=int((x>0).sum()); wrong=(f and h not in LOOSE) or low<-.05; bad+=bool(wrong)
            if wrong or '-v' in sys.argv: print(f'{n:46} {h:12} staff through her in {f} of {len(x)} frames, lowest point {low:.2f} m')
    print(len(K),'movements,',bad,'to look at')
