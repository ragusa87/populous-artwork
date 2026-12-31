from rig import *
KAY=dict(src='KayKit Character Animations 1.1',by='Kay Lousberg',lic='CC0 1.0',url='https://kaylousberg.itch.io/kaykit-character-animations')
QUA=dict(src='Universal Animation Library 1 (free)',by='Quaternius',lic='CC0 1.0',url='https://quaternius.itch.io/universal-animation-library')
OURS=dict(src='Made for this project',by='Keyframed with Claude',lic='Yours: no third-party material',url='')
OUT=[]
def add(pose,label,clip,origin=None,who='brave',prop=None,note='',**k):
    """origin: 'K:clip' / 'U:clip' as is; '+K:clip' = adapted; None = ours"""
    o=OURS
    if origin: o=KAY if 'K:' in origin else QUA
    OUT.append(dict(pose=pose,label=label,clip=clip,who=who,prop=prop,note=note,orig=(origin or '').lstrip('+')[2:],kind='made' if not origin else 'adapted' if origin[0]=='+' else 'as is',**{**o,**k}))
K=lambda f,n,**k:retarget(f,n,**k)
U=lambda n,**k:retarget('UAL',n,**k)
def arms(c,L=None,Rr=None,**k):
    c=c.copy()
    if L is not None: set_arm(c,'L',L,**k)
    if Rr is not None: set_arm(c,'R',Rr,**{a:(tuple(np.array(v)*[-1,1,1]) if a=='elbow' else v) for a,v in k.items()})
    return c
def wob(c,ax,amp,per,ph=0): t=np.arange(c.T)/(c.T-1); return amp*np.sin(2*np.pi*(t*per+ph))
def nod(c,p=0,y=0,r=0):
    c=c.copy(); q=R.from_euler('YXZ',np.stack([np.broadcast_to(x,c.T) for x in(y,p,r)],1),degrees=True)
    c.W[:,4]=(R.from_quat(c.W[:,4])*q).as_quat(); return c
def lean(c,p=0,y=0,r=0,j=(1,2)):
    """bend the spine (and all it carries)"""
    c=c.copy(); q=R.from_euler('YXZ',np.stack([np.broadcast_to(x,c.T) for x in(y,p,r)],1),degrees=True); B=R.from_quat(c.W[:,0])
    for i in range(1,11): c.W[:,i]=(B*q*B.inv()*R.from_quat(c.W[:,i])).as_quat()
    return c
def air(c,arc): c=c.copy(); c.hip=ground(c.W,c.hip,arc); return c
def lying(c): return c
def tuck(c,d):
    c=c.copy(); q0=R.from_quat(c.W[:,2])
    for S,s in(('L',-1),('R',1)):
        q=q0*R.from_euler('Z',s*d,degrees=True)*q0.inv()
        for j in('arm','fore','hand'): i=I[j+S]; c.W[:,i]=(q*R.from_quat(c.W[:,i])).as_quat()
    return c
def calm(c,up=.4,xz=1.):
    c=c.copy(); y=c.hip[:,1]; c.hip[:,1]=np.where(y>.78,.78+(y-.78)*up,y); c.hip[:,[0,2]]=c.hip[0,[0,2]]+(c.hip[:,[0,2]]-c.hip[0,[0,2]])*xz; return c
# ---------- basics
add('idle','Calm breathing',K('general','Idle_A'),'K:Idle_A')
add('idle','Looking around',K('general','Idle_B'),'K:Idle_B')
add('idle','Relaxed, slow',U('Idle_Loop'),'U:Idle_Loop')
add('idle','Guard stance',U('Sword_Idle'),'U:Sword_Idle','warrior','club')
add('idle','Hands on hips',author([(0,dict(hr=(0,0,2),hL=(.20,-.23,.02),hR=(-.20,-.23,.02),eL=(1,-.1,-.5),eR=(-1,-.1,-.5),nr=(-3,-14,0))),(1.2,dict(hr=(0,0,-2),nr=(-3,16,0),hp=(.02,.77,0))),(2.4,dict(hr=(0,0,2),nr=(-3,-14,0),hp=(0,.775,0)))]))
add('walk','Brisk',K('movement-basic','Walking_A'),'K:Walking_A')
add('walk','Bouncy',K('movement-basic','Walking_B'),'K:Walking_B')
add('walk','Heavy',K('movement-basic','Walking_C'),'K:Walking_C','warrior','club')
add('walk','Natural stride',U('Walk_Loop'),'U:Walk_Loop')
add('walk','Upright, formal',U('Walk_Formal_Loop'),'U:Walk_Formal_Loop','preacher','book')
KN=dict(hp=(0,.42,-.10),fL=(.11,.09,-.45),fR=(-.11,.09,-.45),aL=(75,0,0),aR=(75,0,0),kL=(.15,-1,.35),kR=(-.15,-1,.35))
def kneel(**k): return {**KN,**k}
sky=kneel(hL=(.22,.59,.06),hR=(-.22,.59,.06),eL=(1,.2,-.2),eR=(-1,.2,-.2),nr=(-20,0,0),hr=(-6,0,0))
mid=dict(hp=(0,.39,-.13),hr=(22,0,0),sr=(12,0,0),cr=(8,0,0),nr=(-6,0,0),hL=(.21,.56,.17),hR=(-.21,.56,.17))
bow=dict(hp=(0,.30,-.24),hr=(64,0,0),sr=(26,0,0),cr=(16,0,0),nr=(-8,0,0),hL=(.21,.54,.19),hR=(-.21,.54,.19))
add('pray','Deep bow to the ground',author([(0,sky),(.35,dict(hr=(-9,0,0),nr=(-26,0,0))),(.85,mid),(1.25,bow),(1.85,dict(nr=(-4,0,0))),(2.35,mid),(2.85,{**sky,'sr':DEF['sr'],'cr':DEF['cr']}),(3.2,{**sky,'sr':DEF['sr'],'cr':DEF['cr']})]))
add('pray','Hands joined, swaying',author([(0,kneel(hL=(.035,.0,.27),hR=(-.035,.0,.27),nr=(18,0,0),hr=(6,0,2),wL=(0,-50,0),wR=(0,50,0))),(1.1,dict(hr=(12,0,-2),nr=(24,0,0))),(2.2,dict(hr=(6,0,2),nr=(18,0,0)))]))
add('pray','Arms open to the sky',author([(0,kneel(hL=(.33,.30,.17),hR=(-.33,.30,.17),nr=(-26,0,0),hr=(-6,0,0))),(1.,dict(hL=(.27,.40,.14),hR=(-.27,.40,.14),hr=(-10,0,0),nr=(-32,0,0))),(2.,dict(hL=(.33,.30,.17),hR=(-.33,.30,.17),hr=(-6,0,0),nr=(-26,0,0)))]))
add('pray','One knee, head down',nod(U('Fixing_Kneeling',cut=(1.2,1.25)),0) if 0 else author([(0,dict(hp=(0,.46,-.04),hr=(14,0,0),nr=(30,0,0),fL=(.13,.09,.24),aL=(0,6,0),fR=(-.11,.09,-.36),aR=(62,0,0),kR=(-.1,-1,.5),hL=(.06,-.16,.30),hR=(-.02,-.13,.32))),(1.3,dict(hr=(18,0,0),nr=(34,0,0))),(2.6,dict(hr=(14,0,0),nr=(30,0,0)))]))
STAFF='staff'
add('cast','Leap and thrust',author([(0,dict(hR=(-.25,-.1,.18))),(.35,dict(hp=(0,.60,0),hr=(16,-18,0),hR=(-.28,.02,-.12),hL=(.2,-.05,.28))),(.62,dict(up=.40,hp=(0,.78,.05),hr=(-12,18,0),hR=(-.17,.60,.06),hL=(.52,.30,-.02),fL=(.12,.52,-.12),fR=(-.12,.44,.10),aL=(40,0,0),aR=(20,0,0),nr=(-8,0,0))),(.80,dict(up=.36)),(1.02,dict(up=0.,hp=(0,.58,.05),hr=(24,8,0),hR=(-.08,-.02,.44),hL=(.40,-.10,-.12),fL=(.17,.09,-.18),fR=(-.15,.09,.20),aL=(0,14,0),aR=(0,-8,0))),(1.5,dict(hp=(0,.62,.05))),(1.95,{**DEF,'hR':(-.25,-.1,.18),'kL':(.15,0,1),'kR':(-.15,0,1)})]),who='shaman',prop=STAFF)
add('cast','Leap, both arms to the sky',author([(0,{}),(.4,dict(hp=(0,.56,0),hr=(24,0,0),hL=(.25,-.22,.24),hR=(-.25,-.22,.24),nr=(6,0,0))),(.72,dict(up=.46,hr=(-10,0,0),hp=(0,.78,0),hL=(.27,.59,.02),hR=(-.27,.59,.02),nr=(-26,0,0),fL=(.14,.50,-.20),fR=(-.14,.50,-.20),aL=(50,0,0),aR=(50,0,0))),(.95,dict(up=.42)),(1.2,dict(up=0.,hp=(0,.60,0),hr=(14,0,0),fL=(.16,.09,0),fR=(-.16,.09,0),aL=(0,10,0),aR=(0,-10,0),hL=(.42,-.02,.22),hR=(-.42,-.02,.22),nr=(0,0,0))),(1.9,{**DEF,'kL':(.15,0,1),'kR':(-.15,0,1)})]),who='shaman')
add('cast','Raise the staff',K('combat-ranged','Ranged_Magic_Raise'),'K:Ranged_Magic_Raise','shaman',STAFF)
add('cast','Long summoning',K('combat-ranged','Ranged_Magic_Summon'),'K:Ranged_Magic_Summon','shaman',STAFF)
c=K('combat-ranged','Ranged_Magic_Spellcasting_Long'); t=np.linspace(0,1,c.T); add('cast','Hovering incantation',air(c,.24*np.sin(np.pi*t)**2),'+K:Ranged_Magic_Spellcasting_Long','shaman',STAFF,'Lifted off the ground')
add('stranded','Cheer',K('simulation','Cheering'),'K:Cheering')
up=dict(hL=(.29,.58,.03),hR=(-.29,.58,.03),nr=(-14,0,0))
add('stranded','Waving for help',author([(0,{**up,'hr':(0,0,4)}),(.4,dict(hr=(0,0,-4),hL=(.12,.59,.04),hR=(-.47,.48,.04))),(.8,dict(hr=(0,0,4),hL=(.47,.48,.04),hR=(-.12,.59,.04))),(1.2,dict(hr=(0,0,-4),hL=(.12,.59,.04),hR=(-.47,.48,.04))),(1.6,{**up,'hr':(0,0,4)})]))
add('victory','Jumping for joy',author([(0,{**up,'hp':(0,.64,0),'hL':(.30,.12,.2),'hR':(-.30,.12,.2)}),(.28,dict(up=.24,hp=(0,.78,0),hL=(.29,.58,.03),hR=(-.29,.58,.03),fL=(.14,.3,-.12),fR=(-.14,.3,-.12),aL=(40,0,0),aR=(40,0,0))),(.62,{**up,'up':0.,'hp':(0,.64,0),'hL':(.30,.12,.2),'hR':(-.30,.12,.2),'fL':DEF['fL'],'fR':DEF['fR'],'aL':DEF['aL'],'aR':DEF['aR']})]))
# ---------- work
add('chop','Steady axe swings',K('tools','Chopping'),'K:Chopping',prop='axe')
add('chop','Big two-handed blow',loopfix(K('combat-melee','Melee_2H_Attack_Chop',loop=False)),'K:Melee_2H_Attack_Chop',prop='axe')
def side(w,**k): return dict(wR=(0,-60 if w>0 else -20,0),hr=(6,w*.45,0),sr=(6,w*.3,0),cr=(4,w*.35,0),nr=(0,-w*.5,0),**k)
add('chop','Side swing at the trunk',author([(0,{**side(-62),'fL':(.16,.09,.12),'fR':(-.18,.09,-.08),'aL':(0,20,0),'aR':(0,-40,0),'hp':(0,.72,0),'hR':(-.26,.06,.12),'hL':(-.16,.0,.18)}),(.42,{**side(-78),'hR':(-.30,.16,.06),'hL':(-.20,.10,.14)}),(.60,{**side(34),'hR':(.03,-.05,.42),'hL':(.09,-.04,.36),'hp':(0,.69,.04)}),(.82,{**side(32)}),(1.3,{**side(-62),'hp':(0,.72,0),'hR':(-.26,.06,.12),'hL':(-.16,.0,.18)})]),prop='axe')
SH=dict(L=(.25,.16,.10)); 
def carry(base,mode):
    if mode=='shoulder': base=tuck(base,17)
    c=base.copy()
    if mode=='shoulder': c=lean(c,4,0,4); set_arm(c,'R',(-.20,.13,.24),elbow=(-.6,-.8,.1)); return c
    if mode=='arm': c=lean(c,2,0,-4); set_arm(c,'R',(-.25,-.115,.20),elbow=(-1,-.35,-.25),wrist=(0,0,-70)); return c # clamped against the side, the hand under it
    if mode=='front': c=lean(c,-7); set_arm(c,'L',(.20,-.13,.27),elbow=(.8,-.7,-.3)); set_arm(c,'R',(-.20,-.13,.27),elbow=(-.8,-.7,-.3)); return c
    set_arm(c,'L',(.17,.56,.03),elbow=(1,.1,.2),space='c'); set_arm(c,'R',(-.17,.56,.03),elbow=(-1,.1,.2)); return c
for nm,b in(('carry_walk','Walking_A'),('carry_idle','Idle_A')):
    f='movement-basic' if 'walk' in nm else 'general'
    add(nm,'Log on the shoulder',carry(K(f,b),'shoulder'),'+K:'+b,prop='log_shoulder'); add(nm,'Log in both arms',carry(K(f,b),'front'),'+K:'+b,prop='log_front'); add(nm,'Log on the head',carry(K(f,b),'head'),'+K:'+b,prop='log_head'); add(nm,'Log under the arm',carry(K(f,b),'arm'),'+K:'+b,prop='log_arm')
add('hammer','Steady hammering',K('tools','Hammering'),'K:Hammering',prop='hammer')
add('hammer','Work at chest height',K('tools','Working_A'),'K:Working_A',prop='hammer')
add('hammer','Kneeling at a post',author([(0,dict(hp=(0,.46,-.04),hr=(12,0,0),fL=(.13,.09,.24),aL=(0,6,0),fR=(-.11,.09,-.36),aR=(62,0,0),kR=(-.1,-1,.5),hL=(.08,-.20,.38),hR=(-.24,.26,.14),nr=(14,0,0),wR=(0,0,0))),(.30,dict(hR=(-.25,.32,.06),cr=(-3,-8,0))),(.44,dict(hR=(-.05,-.08,.40),cr=(8,8,0))),(.58,dict(hR=(-.08,-.04,.38))),(.95,dict(hR=(-.24,.26,.14),cr=DEF['cr']))]),prop='hammer')
add('jump','Quick hop',K('movement-basic','Jump_Full_Short',loop=False),'K:Jump_Full_Short')
add('jump','High leap',K('movement-basic','Jump_Full_Long',loop=False),'K:Jump_Full_Long')
add('jump','Take-off and landing',seq(U('Jump_Start',loop=False,cut=(0,.75)),U('Jump_Land',loop=False)),'+U:Jump_Start + Jump_Land')
add('jump','Two-foot stomp to flatten',author([(0,{}),(.3,dict(hp=(0,.60,0),hr=(18,0,0),hL=(.30,-.24,-.12),hR=(-.30,-.24,-.12))),(.56,dict(up=.38,hp=(0,.78,0),hr=(4,0,0),hL=(.36,.26,.1),hR=(-.36,.26,.1),fL=(.13,.72,.10),fR=(-.13,.72,.10),aL=(-10,0,0),aR=(-10,0,0))),(.76,dict(up=0.,hp=(0,.56,0),hr=(20,0,0),hL=(.36,-.22,.12),hR=(-.36,-.22,.12),fL=(.15,.09,0),fR=(-.15,.09,0),aL=(0,14,0),aR=(0,-14,0))),(1.0,dict(hp=(0,.60,0))),(1.35,{**DEF,'kL':(.15,0,1),'kR':(-.15,0,1)})]))
# ---------- fight
G0=dict(up=0.,hp=(0,.72,0),hr=(6,-26,0),sr=(5,6,0),cr=(4,6,0),nr=(-4,14,0),fL=(.11,.09,.18),aL=(0,-4,0),fR=(-.14,.09,-.16),aR=(0,-44,0),hL=(.07,.02,.36),hR=(-.12,.0,.26),eL=(.5,-1,-.2),eR=(-.6,-1,-.3),wL=(0,0,-30),wR=(0,0,30))
def g(**k): return {**G0,**k}
def full(**k): return {**DEF,'kL':(.15,0,1),'kR':(-.15,0,1),**k}
add('strike','Straight right',U('Punch_Cross',loop=False),'U:Punch_Cross',atk='R')
add('strike','Haymaker',author([(0,g()),(.30,g(hr=(4,-56,0),hR=(-.34,.05,-.10),hp=(0,.68,-.05))),(.46,g(hr=(16,26,0),sr=(6,14,0),hR=(-.44,.22,.30),eR=(-1,.3,0),hp=(0,.73,.18),fL=(.12,.09,.34),fR=(-.14,.09,-.05),aR=(25,-30,0),nr=(-4,-16,0))),(.60,g(hr=(16,36,0),sr=(6,18,0),hR=(-.30,.18,.38),eR=(-1,.3,0),hp=(0,.73,.18),fL=(.12,.09,.34),fR=(-.14,.09,-.05),aR=(25,-30,0),nr=(-4,-20,0))),(1.,g())]),atk='R')
add('strike','Two-hand shove',author([(0,g(hr=(0,0,0),nr=(0,0,0),sr=(3,0,0),cr=(3,0,0))),(.26,g(hr=(-4,0,0),nr=(0,0,0),sr=(3,0,0),cr=(3,0,0),hL=(.17,-.02,.12),hR=(-.17,-.02,.12),hp=(0,.68,-.06))),(.42,g(hr=(24,0,0),nr=(-16,0,0),sr=(3,0,0),cr=(3,0,0),hL=(.12,.10,.45),hR=(-.12,.10,.45),hp=(0,.70,.20),wL=(0,0,-70),wR=(0,0,70),fL=(.12,.09,.32))),(.60,g(hr=(22,0,0),nr=(-14,0,0),sr=(3,0,0),cr=(3,0,0),hL=(.12,.10,.44),hR=(-.12,.10,.44),hp=(0,.70,.20),wL=(0,0,-70),wR=(0,0,70),fL=(.12,.09,.32))),(1.05,g(hr=(0,0,0),nr=(0,0,0),sr=(3,0,0),cr=(3,0,0)))]),atk='R')
for n,l in(('Melee_1H_Attack_Slice_Diagonal','Diagonal slash'),('Melee_1H_Attack_Chop','Overhead chop'),('Melee_1H_Attack_Slice_Horizontal','Wide slash'),('Melee_1H_Attack_Jump_Chop','Leaping chop')): add('strike',l,K('combat-melee',n,loop=False),'K:'+n,'warrior','arm',atk='W')
c=OUT[-1]['clip']=OUT[-1]['clip'].copy(); y0=c.hip[0,1]; c.hip[:,1]=np.where(c.hip[:,1]>.8,.8+(c.hip[:,1]-.8)*.42,c.hip[:,1]); OUT[-1].update(kind='adapted',note='Jump lowered')
add('strike','Sword swing',U('Sword_Attack',loop=False),'U:Sword_Attack','warrior','arm',atk='W')
add('trade','Quick jab',U('Punch_Jab',loop=False),'U:Punch_Jab',atk='L')
add('trade','Heavy punch',K('combat-melee','Melee_Unarmed_Attack_Punch_A',loop=False),'K:Melee_Unarmed_Attack_Punch_A',atk='R')
add('trade','Left, right, left',author([(0,g()),(.14,g(hL=(.34,.16,.38),hr=(8,-34,0),hp=(0,.72,.10))),(.30,g(hL=(.08,.02,.30))),(.46,g(hR=(-.38,.16,.36),hr=(10,16,0),hp=(0,.71,.14),nr=(-4,-8,0),aR=(25,-30,0))),(.64,g()),(.78,g(hL=(.34,.02,.39),hr=(14,-34,0),hp=(0,.69,.12))),(1.05,g())]),atk='L')
add('trade','Rising uppercut',author([(0,g()),(.26,g(hp=(0,.60,.02),hr=(18,-44,0),hR=(-.20,-.24,.16),nr=(-12,20,0))),(.42,g(hp=(0,.76,.20),hr=(-6,18,0),fL=(.11,.09,.34),hR=(-.26,.24,.30),eR=(-.2,-1,.1),nr=(-14,-6,0),aR=(30,-20,0),wR=(0,0,80))),(.56,g(hp=(0,.77,.20),hr=(-8,24,0),fL=(.11,.09,.34),hR=(-.22,.36,.24),eR=(-.2,-1,.1),nr=(-16,-8,0),aR=(30,-20,0),wR=(0,0,80))),(.95,g())]),atk='R')
add('kick','Straight kick',K('combat-melee','Melee_Unarmed_Attack_Kick',loop=False),'K:Melee_Unarmed_Attack_Kick',atk='F')
KU=dict(kR=(-.1,.3,1))
add('kick','Push kick to the belly',author([(0,g(kR=(-.1,.3,1))),(.24,g(hp=(0,.74,.04),hr=(-6,-10,0),fR=(-.09,.62,.22),aR=(-10,-5,0),**KU)),(.40,g(hp=(0,.75,.12),hr=(-24,14,0),nr=(16,-8,0),fR=(-.03,.92,.74),aR=(-62,0,0),hL=(.26,-.06,.18),hR=(-.32,-.14,.02),**KU)),(.52,g(hp=(0,.75,.12),hr=(-24,14,0),nr=(16,-8,0),fR=(-.03,.92,.74),aR=(-62,0,0),hL=(.26,-.06,.18),hR=(-.32,-.14,.02),**KU)),(.72,g(hp=(0,.74,.04),hr=(-6,-10,0),fR=(-.09,.60,.22),aR=(-10,-5,0),**KU)),(1.05,g(**KU))]),atk='F')
RK=dict(kR=(-.8,.2,.6))
add('kick','Roundhouse',author([(0,g(**RK)),(.24,g(hp=(0,.72,.02),hr=(0,-10,0),fR=(-.42,.50,-.06),aR=(30,-60,0),**RK)),(.44,g(hp=(.02,.75,.10),hr=(-14,64,18),sr=(5,-24,0),nr=(6,-46,0),fR=(.02,1.02,.70),aR=(30,60,-50),hL=(.22,.0,.20),hR=(-.34,-.18,-.02),aL=(0,50,0),**RK)),(.54,g(hp=(.02,.75,.10),hr=(-14,74,18),sr=(5,-24,0),nr=(6,-50,0),fR=(.16,1.0,.66),aR=(30,70,-50),hL=(.22,.0,.20),hR=(-.34,-.18,-.02),aL=(0,55,0),**RK)),(.82,g(hp=(0,.72,.02),fR=(-.30,.36,.0),aR=(20,-30,0),**RK)),(1.15,g(**RK))]),atk='F')
add('kick','Low shin kick',author([(0,g()),(.22,g(fR=(-.12,.26,-.30),aR=(50,-10,0),hr=(8,-14,0))),(.36,g(fR=(-.02,.26,.56),aR=(-28,10,0),hr=(-10,14,0),hp=(0,.735,.04),nr=(12,-6,0))),(.48,g(fR=(-.02,.28,.56),aR=(-28,10,0),hr=(-10,14,0),hp=(0,.735,.04),nr=(12,-6,0))),(.9,g())]),atk='F')
# reactions: the blow lands at t=0
add('reel','Hit in the chest',U('Hit_Chest',loop=False,speed=.6),'U:Hit_Chest',react=1); add('reel','Hit in the face',U('Hit_Head',loop=False,speed=.6),'U:Hit_Head',react=1)
add('reel','Short recoil',K('general','Hit_A',loop=False),'K:Hit_A',react=1); add('reel','Heavy recoil',K('general','Hit_B',loop=False),'K:Hit_B',react=1)
add('reel','Folded by a belly blow',author([(0,g()),(.10,g(hr=(30,-10,0),sr=(18,0,0),cr=(12,0,0),nr=(-10,0,0),hp=(0,.68,-.30),hL=(.10,-.24,.20),hR=(-.08,-.22,.22),fL=(.11,.12,.02),fR=(-.15,.14,-.40))),(.24,g(hr=(36,-10,0),sr=(20,0,0),cr=(14,0,0),nr=(8,0,0),hp=(0,.63,-.46),hL=(.08,-.26,.18),hR=(-.06,-.24,.20),fL=(.11,.09,-.16),fR=(-.15,.09,-.60))),(.62,g(hr=(38,-10,0),sr=(22,0,0),cr=(14,0,0),nr=(14,0,0),hp=(0,.63,-.46),hL=(.08,-.26,.18),hR=(-.06,-.24,.20),fL=(.11,.09,-.16),fR=(-.15,.09,-.60))),(1.1,g(hp=(0,.72,-.40),fL=(.11,.09,-.22),fR=(-.14,.09,-.56)))],loop=False),react=1)
add('reel','Spun by a blow to the jaw',author([(0,g()),(.10,g(hr=(-8,34,0),cr=(-4,24,0),nr=(-10,44,14),hp=(0,.71,-.08),hL=(.34,-.02,.10),hR=(-.20,-.06,.30))),(.38,g(hr=(12,52,0),cr=(8,26,0),nr=(16,30,0),hp=(-.03,.66,-.12),hL=(.20,.18,.18),hR=(-.26,-.24,.10),fR=(-.20,.09,-.22))),(.95,g())]),react=1)
add('shoved','Stumbling back',author([(0,g()),(.12,g(hr=(-20,0,0),nr=(16,0,0),hp=(0,.72,-.14),hL=(.40,.06,.22),hR=(-.40,.06,.22),fR=(-.14,.18,-.36))),(.30,g(hr=(-14,0,0),nr=(10,0,0),hp=(0,.68,-.34),hL=(.46,.10,.0),hR=(-.44,.20,.02),fR=(-.14,.09,-.58),fL=(.12,.12,-.05))),(.52,g(hr=(-2,0,0),hp=(0,.68,-.52),hL=(.42,-.02,.10),hR=(-.44,.04,.08),fL=(.14,.09,-.62),fR=(-.14,.14,-.62))),(.74,g(hr=(12,-20,0),hp=(0,.68,-.62),fL=(.11,.09,-.40),fR=(-.14,.09,-.82))),(1.1,g(hp=(0,.72,-.58),fL=(.11,.09,-.40),fR=(-.14,.09,-.74)))],loop=False),react=1)
add('shoved','Knocked onto the backside',author([(0,g()),(.14,g(hr=(-24,0,0),nr=(20,0,0),hp=(0,.66,-.20),hL=(.38,.04,.30),hR=(-.38,.04,.30))),(.38,g(hr=(-30,0,0),nr=(24,0,0),hp=(0,.24,-.52),fL=(.18,.12,.06),fR=(-.18,.16,.04),aL=(-20,10,0),aR=(-24,-10,0),kL=(.3,1,.4),kR=(-.3,1,.4),hL=(.30,-.26,-.18),hR=(-.30,-.26,-.18))),(.9,g(hr=(-22,0,0),nr=(16,0,0),hp=(0,.18,-.52),fL=(.18,.09,.02),fR=(-.18,.09,.02),aL=(-8,10,0),aR=(-8,-10,0),kL=(.3,1,.4),kR=(-.3,1,.4),hL=(.30,-.32,-.20),hR=(-.30,-.32,-.20))),(1.12,g(hr=(-8,0,0),nr=(8,0,0),hp=(.02,.19,-.50),fL=(.16,.17,-.07),fR=(-.18,.09,.02),aL=(-4,8,0),aR=(-8,-10,0),kL=(.3,1,.5),kR=(-.3,1,.4),hL=(.30,-.30,-.14),hR=(-.30,-.32,-.18))),(1.28,g(hr=(10,0,0),nr=(0,0,0),hp=(.04,.23,-.47),fL=(.14,.09,-.18),fR=(-.18,.09,.01),aL=(0,4,0),aR=(-4,-10,0),kL=(.3,.8,.7),kR=(-.3,1,.5),hL=(.28,-.26,.02),hR=(-.28,-.32,-.12))),(1.48,g(hr=(24,0,0),nr=(-8,0,0),hp=(.05,.34,-.40),fL=(.14,.09,-.18),fR=(-.18,.18,-.24),aL=(0,0,0),aR=(16,-6,0),kL=(.3,.4,1),kR=(-.3,.4,1),hL=(.22,-.28,.18),hR=(-.26,-.24,.02))),(1.68,g(hr=(26,0,0),nr=(-12,0,0),hp=(.02,.45,-.38),fL=(.12,.09,-.18),fR=(-.14,.09,-.52),aR=(20,-20,0),hL=(.20,-.28,.20),hR=(-.20,-.14,.20))),(2.2,g(hp=(0,.72,-.36),fL=(.11,.09,-.18),fR=(-.14,.09,-.52)))],loop=False),react=1)
def push(c,d,t): c=c.copy(); u=np.clip(np.arange(c.T)/FPS/t,0,1); c.hip[:,2]-=d*(1-(1-u)**2); return c
add('shoved','Hop back, off balance',push(K('general','Hit_B',loop=False),.45,.35),'+K:Hit_B','brave',None,'Travel added',react=1)
# hack
add('hack','Two-handed smashing',loopfix(K('combat-melee','Melee_2H_Attack_Chop',loop=False)),'K:Melee_2H_Attack_Chop','warrior','arm')
add('hack','Side to side blows',loopfix(K('combat-melee','Melee_1H_Attack_Slice_Horizontal',loop=False)),'K:Melee_1H_Attack_Slice_Horizontal','warrior','arm')
add('hack','Heavy swings',loopfix(U('Sword_Attack',loop=False)),'U:Sword_Attack','warrior','arm')
add('hack','Bare fists and shoulder',author([(0,g(hr=(8,0,0),nr=(0,0,0))),(.22,g(hr=(-6,0,0),nr=(0,0,0),hL=(.20,.36,.12),hR=(-.20,.36,.12))),(.38,g(hr=(20,0,0),nr=(-8,0,0),hL=(.12,.10,.42),hR=(-.12,.10,.42),hp=(0,.70,.08))),(.62,g(hr=(-6,0,0),nr=(0,0,0),hL=(.20,.36,.12),hR=(-.20,.36,.12))),(.78,g(hr=(20,0,0),nr=(-8,0,0),hL=(.12,.10,.42),hR=(-.12,.10,.42),hp=(0,.70,.08))),(1.02,g(hr=(4,50,0),nr=(0,-30,0),hp=(0,.70,-.08))),(1.22,g(hr=(16,74,0),nr=(0,-40,0),hp=(0,.68,.18),fL=(.02,.09,.30))),(1.6,g(hr=(8,0,0),nr=(0,0,0)))]))
add('throw','Overarm throw',K('general','Throw',loop=False),'K:Throw','fire','fireball'); add('throw','Magic push, one hand',K('combat-ranged','Ranged_Magic_Shoot',loop=False),'K:Ranged_Magic_Shoot','fire','fireball')
add('throw','Quick palm shot',seq(U('Spell_Simple_Enter',loop=False),U('Spell_Simple_Shoot',loop=False),U('Spell_Simple_Exit',loop=False)),'+U:Spell_Simple_Enter, Shoot, Exit','fire','fireball')
add('throw','Two-handed blast',author([(0,g(hr=(4,0,0),nr=(0,0,0))),(.36,g(hr=(2,-50,0),nr=(0,36,0),hp=(0,.66,-.08),hL=(-.14,-.12,.26),hR=(-.20,-.14,.12),wL=(0,0,-60),wR=(0,0,60))),(.54,g(hr=(20,0,0),nr=(-12,0,0),hp=(0,.68,.14),hL=(.055,.08,.47),hR=(-.055,.08,.47),wL=(0,0,-80),wR=(0,0,80))),(.80,g(hr=(16,0,0),nr=(-10,0,0),hp=(0,.69,.12),hL=(.06,.09,.45),hR=(-.06,.09,.45),wL=(0,0,-80),wR=(0,0,80))),(1.3,g(hr=(4,0,0),nr=(0,0,0)))]),who='fire',prop='fireball')
ey=dict(hL=(.055,.17,.17),hR=(-.055,.17,.17),eL=(.8,-1,.3),eR=(-.8,-1,.3),wL=(0,0,-20),wR=(0,0,20))
op=dict(hL=(.21,.18,.17),hR=(-.21,.18,.17))
add('taunt_hide','Peekaboo',author([(0,full(**ey,nr=(12,0,0),hr=(6,0,0)),),(.6,{}),(.78,dict(**op,nr=(-6,0,0),hr=(16,0,0),hp=(0,.72,.05))),(1.25,{}),(1.5,full(**ey,nr=(12,0,0),hr=(6,0,0)))]),head=('hL','hR') if 0 else ()) if 0 else None
def hide(keys): return author(keys,head=('hL','hR'))
EY=dict(hL=(.05,.14,.17),hR=(-.05,.14,.17),eL=(.9,-1,.2),eR=(-.9,-1,.2)); OPN=dict(hL=(.20,.14,.10),hR=(-.20,.14,.10))
add('taunt_hide','Peekaboo',hide([(0,full(**EY,nr=(12,0,0),hr=(6,0,0))),(.55,dict(hr=(7,0,0))),(.72,dict(**OPN,nr=(-6,0,0),hr=(18,0,0),hp=(0,.72,.05))),(1.2,dict(hr=(19,0,0))),(1.45,full(**EY,nr=(12,0,0),hr=(6,0,0)))]))
add('taunt_hide','Mock fear, knees shaking',hide([(0,full(**EY,nr=(16,0,0),hr=(18,8,0),hp=(0,.63,0)))]+[(.12*i,dict(kL=(.15+.35*(i%2),0,1),kR=(-.15-.35*(i%2),0,1),hp=(.012*(-1)**i,.63,0))) for i in range(1,10)]+[(1.2,full(**EY,nr=(16,0,0),hr=(18,8,0),hp=(0,.63,0)))]))
add('taunt_hide','Turning away, one hand up',author([(0,full(hr=(0,-38,0),nr=(8,-26,0),hL=(.10,.16,.36),hR=(-.14,.32,.16),eR=(-.9,-.6,.2),wL=(0,0,-70))),(.35,dict(hL=(.20,.18,.38))),(.7,dict(hL=(.06,.16,.38))),(1.05,dict(hL=(.20,.18,.38))),(1.4,dict(hL=(.10,.16,.36)))]))
def tk(keys,**h): return author(keys,**h)
_g=dict(kL=(.5,0,1),kR=(-.5,0,1),fL=(.19,.09,.05),fR=(-.19,.09,-.02),aL=(0,18,0),aR=(0,-18,0))
_a=full(**_g,hp=(0,.70,0),hr=(-8,0,0),nr=(-8,0,0),hL=(.34,-.04,.32),hR=(-.34,-.04,.32),eL=(.8,-1,-.2),eR=(-.8,-1,-.2),wL=(0,0,110),wR=(0,0,-110)); _b=dict(hL=(.25,.16,.20),hR=(-.25,.16,.20),hr=(-13,0,0),hp=(0,.73,-.02))
add('taunt_hide','Come on! both hands',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)]))
_a=full(**_g,hp=(0,.74,0),hr=(-8,8,0),nr=(-16,-6,0),hL=(.05,.03,.19),hR=(-.30,.10,.26),eL=(1,-.1,.1),eR=(-1,-.1,.1)); _b=dict(hr=(-8,-8,0),nr=(-16,6,0),hL=(.30,.10,.26),hR=(-.05,.03,.19))
add('taunt_hide','Beating the chest',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)]))
_a=full(**_g,hp=(.03,.66,0),hr=(16,0,6),nr=(-16,0,8),hL=(.17,.13,.03),hR=(-.17,.13,.03),eL=(1,-.2,-.1),eR=(-1,-.2,-.1),wL=(0,0,30),wR=(0,0,-30)); _b=dict(hp=(-.03,.66,0),hr=(16,0,-6),nr=(-16,0,-8),wL=(0,0,-15),wR=(0,0,15))
add('taunt_hide','Hands at the ears, waggling',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)],head=('hL','hR')))
_a=full(**_g,hp=(0,.68,-.05),hr=(36,0,0),nr=(-22,-82,0),hL=(.17,-.30,.20),eL=(1,-.2,-.2),hR=(-.36,-.22,-.20),eR=(-1,.2,-.6)); _b=dict(hR=(-.14,-.38,-.15),hp=(0,.69,-.02))
_c=tk([(0,_a),(.2,_b),(.45,_a),(.65,_b),(1.,_a)]); add('taunt_hide','Slapping its backside',spin(_c,yaw=140+0*np.arange(_c.T)))
_a=full(**_g,hp=(0,.74,.02),hr=(8,14,0),nr=(-2,22,0),hR=(-.05,.17,.19),eR=(-1,.1,.1),hL=(.21,-.27,.0),eL=(1,-.1,-.5)); _b=dict(hr=(8,-14,0),nr=(-2,-22,0))
add('taunt_hide','Hand over the eyes: where are you?',tk([(0,_a),(.42,_b),(.55,_b),(1.,_a)],head=('hR',)))
# owner's reading (2026-12-30): the unit recovers from the shove, or dodges
def _wm(i,**k):
    a=np.radians(90*i); b=a+np.pi
    return dict(hL=(.40,.20+.24*np.sin(a),.02+.24*np.cos(a)),hR=(-.40,.20+.24*np.sin(b),.02+.24*np.cos(b)),eL=(.6,-.6,-.6),eR=(-.6,-.6,-.6),**k)
_f=dict(kL=(.35,0,1),kR=(-.35,0,1),fL=(.15,.09,.20),fR=(-.15,.09,-.14),aL=(0,15,0),aR=(0,-15,0))
add('taunt_wave','Arms windmilling, catching its balance',tk([(0,full(**_f,**_wm(0),hp=(0,.72,-.05),hr=(-16,0,5),nr=(12,0,0))),(.25,_wm(1,hp=(.02,.71,0),hr=(-4,0,-6),nr=(4,0,0))),(.5,_wm(2,hp=(0,.70,.05),hr=(16,0,-4),nr=(-12,0,0))),(.75,_wm(3,hp=(-.02,.71,0),hr=(2,0,6),nr=(0,0,0))),(1.,_wm(0,hp=(0,.72,-.05),hr=(-16,0,5),nr=(12,0,0)))]))
_w=dict(kL=(.6,0,1),kR=(-.6,0,1),fL=(.25,.09,.0),fR=(-.25,.09,.0),aL=(0,25,0),aR=(0,-25,0))
_a=full(**_w,hp=(0,.70,0),hr=(8,0,0),nr=(-6,0,0),hL=(.26,-.04,.24),hR=(-.26,-.04,.24),eL=(1,-.4,-.4),eR=(-1,-.4,-.4))
_b=dict(hp=(-.15,.62,-.02),hr=(6,14,24),nr=(-4,-12,-14),hL=(.50,.30,.06),hR=(-.22,-.16,.22))
add('taunt_wave','Dodging to the side, arm flung out',tk([(0,_a),(.3,_b),(.55,_b),(1.,_a)]))
_a=full(**_f,hp=(0,.70,-.03),hr=(-6,-14,0),nr=(4,10,0),hR=(-.10,.20,.34),eR=(-1,-.7,.1),wR=(0,0,60),hL=(.40,-.06,-.12),eL=(.6,-.3,-1)); _b=dict(hp=(0,.66,-.11),hr=(-18,-20,0),nr=(14,14,0),hR=(-.20,.30,.38))
add('taunt_wave','Leaning back, one arm warding off',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)]))
_a=full(**_w,hp=(0,.64,-.02),hr=(30,-8,0),nr=(8,-14,0),hR=(-.03,.10,.17),eR=(-1,-.5,.2),hL=(.20,-.42,.22),eL=(1,.1,-.3)); _b=dict(nr=(8,16,0),hr=(28,-2,0))
add('taunt_hide','Holding its sore face',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)],head=('hR',)))
_a=full(**_w,hp=(.03,.68,0),hr=(12,0,5),nr=(6,-26,6),hL=(.15,.17,.05),hR=(-.15,.17,.05),eL=(1,-.3,.3),eR=(-1,-.3,.3)); _b=dict(hp=(-.03,.68,0),hr=(12,0,-5),nr=(6,26,-6))
add('taunt_hide','Shaking off the dizziness',tk([(0,_a),(.25,_b),(.5,_a),(.75,_b),(1.,_a)],head=('hL','hR')))
_a=full(**_f,hp=(0,.70,-.02),hr=(4,0,0),nr=(10,0,0),hL=(.09,.16,.24),hR=(-.09,.10,.24),eL=(.9,-1,.3),eR=(-.9,-1,.3)); _b=dict(hp=(.0,.55,-.12),hr=(20,16,0),nr=(16,0,0))
add('taunt_hide','Ducking behind its forearms',tk([(0,_a),(.3,_b),(.6,_b),(1.,_a)],head=('hL','hR')))
# owner's second reading (2026-12-30): combat transitions, guard -> move -> guard; all start and end on the fists-up guard
_G=g(); _hi=dict(hL=(.08,.17,.27),hR=(-.08,.15,.24),eL=(.5,-1,.1),eR=(-.5,-1,.1))
add('taunt_hide','Closing the guard, then opening it',tk([(0,_G),(.18,g(hL=(.26,-.20,.18),hR=(-.26,-.20,.16),hr=(2,-16,0),hp=(0,.74,0))),(.42,g(**_hi,hr=(12,-20,0),nr=(8,12,0),hp=(0,.66,-.03))),(.68,g(**_hi,hr=(13,-20,0),nr=(8,12,0),hp=(0,.65,-.04))),(1.,_G)]))
add('taunt_hide','Bob and weave, fists at the face',tk([(0,_G),(.22,g(**_hi,hp=(.13,.64,.02),hr=(14,-22,-14),nr=(-2,12,8))),(.45,g(**_hi,hp=(0,.53,.04),hr=(26,-14,0),nr=(-12,8,0))),(.70,g(**_hi,hp=(-.13,.64,.02),hr=(14,-6,14),nr=(-2,2,-8))),(1.,_G)]))
add('taunt_hide','Rocking back behind the guard',tk([(0,_G),(.28,g(**_hi,hp=(0,.66,-.13),hr=(-12,-34,0),nr=(16,20,0))),(.55,g(**_hi,hp=(0,.66,-.14),hr=(-13,-36,0),nr=(16,22,0))),(.8,g(hp=(0,.69,.06),hr=(14,-20,0))),(1.,_G)]))
add('taunt_wave','Rolling the shoulder, arm full circle',tk([(0,_G),(.2,g(hR=(-.30,-.20,-.22),eR=(-1,-.3,-.6),hr=(4,-44,0),nr=(-4,30,0))),(.42,g(hR=(-.34,.36,-.14),eR=(-1,.2,-.2),hr=(-4,-40,0),nr=(0,28,0))),(.62,g(hR=(-.22,.44,.20),eR=(-1,.1,.2),hr=(4,-20,0),nr=(-4,10,0))),(1.,_G)]))
add('taunt_wave','Sweeping the lead arm aside',tk([(0,_G),(.2,g(hL=(-.10,.12,.30),eL=(.6,-.6,.4),hr=(8,-44,0),nr=(-4,30,0),hp=(-.03,.69,-.02))),(.48,g(hL=(.46,.20,.18),eL=(.6,-.8,-.4),hr=(6,8,0),nr=(-4,-12,0),hp=(.05,.68,.04))),(.62,g(hL=(.46,.18,.16),eL=(.6,-.8,-.4),hr=(6,10,0),nr=(-4,-14,0),hp=(.05,.68,.04))),(1.,_G)]))
add('taunt_wave','Feint, then back on guard',tk([(0,_G),(.2,g(hR=(-.24,.08,.02),eR=(-1,-.2,-.6),hr=(4,-46,0),nr=(-4,30,0),hp=(0,.70,-.06))),(.42,g(hR=(-.26,.18,.34),eR=(-1,-.2,0),hr=(12,8,0),nr=(-6,-10,0),hp=(0,.68,.09))),(.62,g(hR=(-.16,.06,.16),hr=(0,-24,0),hp=(0,.70,-.08))),(1.,_G)]))
# proposal of 2026-12-30: no wave, no hiding; fists stay at the chest, face in view
_lo=dict(hL=(.10,.0,.27),hR=(-.10,-.02,.24),eL=(.7,-1,-.2),eR=(-.7,-1,-.2))
add('taunt_hide','Duck and weave, fists at the chest',tk([(0,_G),(.2,g(**_lo,hp=(.14,.62,.0),hr=(12,-24,-16),nr=(-14,14,8))),(.45,g(**_lo,hp=(.02,.47,.03),hr=(30,-16,0),nr=(-30,10,0))),(.70,g(**_lo,hp=(-.15,.62,.02),hr=(12,-10,16),nr=(-14,4,-8))),(1.,_G)]))
def _mir(d):
    o={}
    for f,v in d.items():
        if f=='up': o[f]=v; continue
        a=list(v)
        if f in('hp','hL','hR','eL','eR','fL','fR','kL','kR'): a[0]=-a[0]
        else: a[1]=-a[1]; a[2]=-a[2]
        o[{'L':f[0]+'R','R':f[0]+'L'}.get(f[1],f) if f not in('hr','sr','cr','nr','hp') else f]=tuple(a)
    return o
_Gw=g(fL=(.13,.09,.24),fR=(-.15,.09,-.20)); _M=_mir(_Gw); _dn=dict(hp=(0,.63,0))
_mid=g(up=.09,hp=(0,.78,0),hr=(2,0,0),nr=(-2,0,0),fL=(.15,.09,.02),fR=(-.15,.09,.02),aL=(20,-8,0),aR=(20,8,0),hL=(.13,-.02,.30),hR=(-.13,-.02,.30))
add('taunt_wave','Switching feet, then back',tk([(0,_Gw),(.12,{**_Gw,**_dn}),(.25,_mid),(.38,{**_M,**_dn}),(.5,_M),(.62,{**_M,**_dn}),(.75,_mid),(.88,{**_Gw,**_dn}),(1.,_Gw)],loop=False))
_up=g(fL=(.12,.44,.24),kL=(.25,.2,1),aL=(-15,-4,0),hp=(-.07,.74,-.07),hr=(-6,-20,-4),nr=(4,12,2),hL=(.17,.0,.27),hR=(-.17,-.02,.22))
_st=g(fL=(.13,.09,.30),kL=(.25,0,1),hp=(.01,.63,.08),hr=(16,-22,0),nr=(-14,12,0),hL=(.16,-.10,.30),hR=(-.18,-.10,.24))
add('taunt_hide','Stamping the front foot',tk([(0,g(kL=(.25,0,1))),(.28,_up),(.38,_up),(.52,_st),(.70,_st),(1.,g(kL=(.25,0,1)))]))
add('taunt_hide','Step back, then lean in',tk([(0,_G),(.18,g(fR=(-.16,.17,-.28),hp=(0,.71,-.08),hr=(-2,-30,0),nr=(0,16,0))),(.32,g(fR=(-.18,.09,-.40),hp=(0,.64,-.19),hr=(-8,-36,0),nr=(6,20,0),hL=(.12,-.02,.28),hR=(-.14,-.04,.20))),(.46,g(fR=(-.18,.09,-.40),hp=(0,.64,-.19),hr=(-8,-36,0),nr=(6,20,0),hL=(.12,-.02,.28),hR=(-.14,-.04,.20))),(.66,g(fR=(-.18,.09,-.40),aR=(18,-44,0),hp=(0,.63,.10),hr=(22,-18,0),nr=(-18,10,0),hL=(.12,-.02,.34),hR=(-.12,-.02,.30))),(.84,g(fR=(-.16,.16,-.26),hp=(0,.70,.04),hr=(10,-24,0))),(1.,_G)]))
add('taunt_hide','Coiling up, fist drawn back',tk([(0,_G),(.32,g(hp=(-.02,.62,-.10),hr=(8,-62,0),sr=(4,-6,0),cr=(4,-6,0),nr=(-6,52,0),hL=(.12,-.04,.34),hR=(-.28,-.10,-.12),eR=(-.8,-.1,-1))),(.60,g(hp=(-.02,.61,-.11),hr=(8,-66,0),sr=(4,-6,0),cr=(4,-6,0),nr=(-6,56,0),hL=(.12,-.04,.34),hR=(-.28,-.10,-.13),eR=(-.8,-.1,-1))),(1.,_G)]))
# owner, 2026-12-31: only bend the knees a little, to firm up the guard; the feet do not move
_kn=dict(kL=(.35,0,1),kR=(-.45,0,1))
def _sink(y,lean,arm): return g(**_kn,hp=(0,y,.01),hr=(lean,-26,0),nr=(-4-(lean-6),14,0),hL=(.08,.02+arm,.33),hR=(-.12,.0+arm,.25))
_G2=g(**_kn)
add('taunt_hide','Knees bend a little, firm on guard',tk([(0,_G2),(.25,_sink(.635,9,.01)),(.62,_sink(.63,9,.01)),(1.,_G2)],loop=False))
add('taunt_hide','Knees bend more, weight down',tk([(0,_G2),(.25,_sink(.575,13,.02)),(.62,_sink(.57,13,.02)),(1.,_G2)],loop=False))
add('taunt_wave','Friendly wave',K('simulation','Waving'),'K:Waving')
add('taunt_wave','Come here, then!',author([(0,g(hr=(0,-8,0),nr=(-8,6,0),hR=(-.10,.04,.42),wR=(0,0,170),hL=(.20,-.23,.02),eL=(1,-.1,-.5))),(.22,dict(hR=(-.12,.18,.25))),(.44,dict(hR=(-.10,.04,.42))),(.66,dict(hR=(-.12,.18,.25))),(.88,dict(hR=(-.10,.04,.42))),(1.5,dict(hR=(-.10,.04,.42)))]))
add('taunt_wave','Huge arm over the head',author([(0,full(hR=(-.44,.50,.03),hL=(.20,-.23,.02),eL=(1,-.1,-.5),hr=(0,0,6),nr=(-8,0,0))),(.32,dict(hR=(.04,.55,.06),hr=(0,0,-6),up=.0)),(.64,dict(hR=(-.44,.50,.03),hr=(0,0,6))),(.96,dict(hR=(.04,.55,.06),hr=(0,0,-6))),(1.28,dict(hR=(-.44,.50,.03),hr=(0,0,6)))]))
add('taunt_punch','Crouch, then uppercut',author([(0,g()),(.3,g(hp=(0,.46,0),hr=(26,-30,0),nr=(-20,18,0),hR=(-.18,-.18,.20))),(.75,g(hp=(0,.47,0),hr=(26,-30,0),nr=(-20,18,0),hR=(-.18,-.18,.20))),(.95,g(up=.08,hp=(0,.80,.05),hr=(-8,16,0),hR=(-.05,.46,.16),nr=(-20,-6,0),aR=(30,-20,0),fL=(.12,.15,.1),fR=(-.13,.15,-.1))),(1.2,g(hp=(0,.76,.05),hr=(-4,10,0),hR=(-.06,.42,.18))),(1.7,g())],loop=False))
add('taunt_punch','Shadow boxing, low',author([(0,g(hp=(0,.56,0))),(.18,g(hp=(-.05,.54,.02),hr=(12,-34,4),hL=(.34,.12,.38))),(.36,g(hp=(0,.56,0))),(.54,g(hp=(.05,.54,.04),hr=(12,14,-4),hR=(-.36,.12,.38),nr=(-4,-8,0))),(.72,g(hp=(0,.56,0))),(.92,g(hp=(0,.74,0))),(1.15,g(hp=(0,.56,0)))]))
add('taunt_punch','Leap and stomp',calm(K('special','Skeletons_Taunt',loop=False)),'+K:Skeletons_Taunt','warrior',None,'')
add('taunt_punch','Threatening show',calm(K('special','Skeletons_Taunt_Longer',loop=False)),'+K:Skeletons_Taunt_Longer','warrior','arm')
# ---------- thrown, hurt, dying
def hold(c,t): n=int(t*FPS); return Clip(np.concatenate([c.W,np.repeat(c.W[-1:],n,0)]),np.concatenate([c.hip,np.repeat(c.hip[-1:],n,0)]),c.loop)
add('fall','Flat on the back',hold(K('general','Death_A',loop=False),1),'K:Death_A',react=1); add('fall','Slow collapse',hold(K('general','Death_B',loop=False),.8),'K:Death_B',react=1); add('fall','Dramatic death',hold(U('Death01',loop=False),.8),'U:Death01',react=1); add('fall','Crumbling down',hold(calm(K('special','Skeletons_Death',loop=False),.3,.25),.8),'+K:Skeletons_Death',react=1)
def water(c,h=-.92): c=c.copy(); c.hip[:,1]+=0; return c
c=U('Swim_Idle_Loop',speed=2.6); n=c.T; t=np.linspace(0,1,n); c.hip[:,1]=.12+.05*np.sin(4*np.pi*t); add('drown','Treading water, frantic',nod(c,-46),'+U:Swim_Idle_Loop','brave','water','2.6 times faster')
def dr(keys): return author(keys,ground_it=False)
lg=lambda s:dict(fL=(.14,-.72,.16*s),fR=(-.14,-.72,-.16*s),aL=(40,0,0),aR=(40,0,0))
# an arm is either wholly above the surface or wholly under it: the water must never cut it at the elbow
_e=dict(eL=(.1,1,-.3),eR=(-.1,1,-.3))
add('drown','Arms beating the surface',dr([(0,full(hp=(0,.08,0),cr=(-10,0,0),nr=(-54,0,0),hL=(.46,.46,.10),hR=(-.60,.20,.14),**_e,**lg(1))),(.22,dict(hp=(0,.12,0),hL=(.60,.20,.14),hR=(-.46,.46,.10),**lg(-1))),(.44,dict(hp=(0,.08,0),hL=(.46,.46,.10),hR=(-.60,.20,.14),**lg(1)))]),prop='water')
_o=(.60,.27,.12); _d=(.36,-.14,.20)
add('drown','Going under, one hand up',dr([(0,full(hp=(0,.08,0),cr=(-10,0,0),nr=(-52,0,0),hR=(-.24,.60,.04),hL=_o,eL=(.1,1,-.3),**lg(1))),(.3,dict(hp=(0,.13,0),hR=(-.13,.60,.04),hL=(.60,.19,.14),**lg(-1))),(.6,dict(hp=(0,.10,0),hR=(-.33,.58,.04),hL=(.58,.32,.10),**lg(1))),(.82,dict(hp=(0,.0,0),hL=(.62,.04,.14))),(1.05,dict(hp=(0,-.12,0),cr=(-12,0,0),nr=(-68,0,0),hR=(-.20,.60,.03),hL=_d,eL=(.6,-.3,-1))),(1.4,dict(hp=(0,-.20,0),hR=(-.14,.61,.02),hL=(.34,-.10,.22),**lg(-1))),(1.8,dict(hp=(0,-.16,0),hR=(-.26,.60,.03),hL=_d)),(2.2,dict(hp=(0,.02,0),nr=(-60,0,0),hL=(.62,.08,.16),eL=(.2,.8,-.6))),(2.5,dict(hp=(0,.08,0),cr=(-10,0,0),nr=(-52,0,0),hR=(-.24,.60,.04),hL=_o,eL=(.1,1,-.3),**lg(1)))]),prop='water')
star=dict(hL=(.46,.24,.02),hR=(-.46,.24,.02),fL=(.42,.10,.0),fR=(-.42,.10,.0),kL=(.6,0,1),kR=(-.6,0,1),aL=(30,30,0),aR=(30,-30,0),hp=(0,.76,0))
def fly(keys,dur,ax,turns,h=.75):
    c=author(keys,ground_it=False); u=np.linspace(0,1,c.T); a=360*turns*u; c=spin(c,**{ax:a}); c.hip[:]=(0,h,0); return c
add('flung','Spread-eagled, cartwheel',fly([(0,full(**star)),(.45,dict(hL=(.44,.12,.12),fL=(.38,.12,.1))),(.9,full(**star))],.9,'roll',1),note='The game would move the body along its arc')
add('flung','Backward somersault',fly([(0,full(hL=(.40,.30,.10),hR=(-.36,.36,.06),fL=(.2,.22,.24),fR=(-.18,.10,-.20),aL=(30,0,0),aR=(40,0,0),hr=(-10,0,0),nr=(-16,0,0))),(.4,dict(fL=(.2,.12,-.12),fR=(-.18,.22,.20))),(.8,dict(fL=(.2,.22,.24),fR=(-.18,.10,-.20)))],.8,'pitch',-1))
add('flung','Limp rag doll',fly([(0,full(hr=(-26,0,0),sr=(-14,0,0),nr=(-26,10,0),hL=(.36,.10,-.18),hR=(-.40,.24,-.10),fL=(.12,.16,.26),fR=(-.10,.12,.36),aL=(40,0,0),aR=(50,0,0))),(.7,dict(nr=(-18,-16,0),hL=(.40,.26,-.08),hR=(-.34,.04,-.16))),(1.4,dict(nr=(-26,10,0),hL=(.36,.10,-.18),hR=(-.40,.24,-.10)))],1.4,'yaw',1))
def twirl(keys,dur,pitch,turns=1,h=.8):
    """spin about the vertical axis, the body held at a fixed tilt"""
    c=author(keys,ground_it=False); c=spin(c,pitch=pitch,yaw=360*turns*np.linspace(0,1,c.T)); c.hip[:]=(0,h,0); return c
_w=full(hL=(.52,.26,.06),hR=(-.52,.22,-.04),fL=(.30,.14,.16),fR=(-.28,.12,-.18),kL=(.5,0,1),kR=(-.5,0,1),aL=(35,10,0),aR=(45,-10,0),hr=(-8,0,4),nr=(-14,0,0),hp=(0,.76,0))
_w2=dict(hL=(.50,.14,.12),hR=(-.50,.34,.04),fL=(.32,.10,-.08),fR=(-.30,.18,.10),hr=(-8,0,-4))
SN='No way to get there: it reaches for the place and barely moves.'
_r=full(hR=(-.24,.58,.24),eR=(-1,-.1,-.1),hL=(.24,-.24,.10),hr=(8,10,0),sr=(-3,4,0),cr=(-4,8,0),nr=(-22,-6,0),fL=(.11,.09,-.14),aL=(16,12,0),fR=(-.12,.09,.16),aR=(0,-4,0),hp=(0,.76,.05))
add('stranded','One arm reaching up',author([(0,_r),(1.3,dict(hR=(-.22,.61,.26),hr=(10,11,0),hp=(0,.77,.07),fL=(.11,.11,-.14),aL=(24,12,0))),(1.9,{}),(3.2,_r)]),note=SN)
_r=full(hR=(-.20,.56,.28),hL=(.20,.56,.28),hr=(7,0,0),sr=(-3,0,0),cr=(-4,0,0),nr=(-22,0,0),hp=(0,.77,.03),fL=(.11,.10,.02),fR=(-.11,.10,-.04),aL=(12,8,0),aR=(16,-8,0))
add('stranded','Both arms reaching, on tiptoe',author([(0,_r),(1.2,dict(hR=(-.17,.59,.31),hL=(.17,.59,.31),hp=(0,.80,.05),fL=(.11,.14,.02),fR=(-.11,.14,-.04),aL=(28,8,0),aR=(32,-8,0))),(1.9,{}),(3.,_r)]),note=SN)
_r=full(hR=(-.28,.44,.36),eR=(-1,-.2,0),hL=(.09,.30,.20),eL=(1,.3,.1),hr=(2,6,0),nr=(-14,-4,0),hp=(0,.775,0))
add('stranded','Pointing up, shading the eyes',author([(0,_r),(1.3,dict(hR=(-.26,.48,.37),nr=(-17,2,0),hr=(3,4,0))),(2.6,_r)]),note=SN)
_r=full(hR=(-.24,.56,.26),eR=(-1,-.1,-.1),hL=(.24,-.24,.10),hr=(8,10,0),sr=(-3,4,0),cr=(-4,8,0),nr=(-22,-6,0),fL=(.11,.09,-.10),aL=(6,12,0),fR=(-.12,.09,.12),hp=(0,.765,.04))
add('stranded','Reaching, then giving up',author([(0,_r),(1.5,dict(hR=(-.22,.60,.28),hr=(10,11,0))),(2.1,dict(hR=(-.30,.10,.34),nr=(0,-4,0),hr=(4,6,0))),(2.6,dict(hR=(-.24,-.25,.10),nr=(16,0,0),hr=(6,2,0),sr=(6,0,0),cr=(6,0,0),hp=(0,.75,.0))),(3.4,{}),(4.4,_r)]),note=SN)
FN='Shown at the game speed: one turn in 1.2 s. The game does the turning; the sprite only needs the body.'
add('flung','Upright spin, arms spread',twirl([(0,_w),(.35,_w2),(.7,_w)],.7,0),note=FN)
add('flung','Flat spin, on the back',twirl([(0,_w),(.4,_w2),(.8,_w)],.8,-78),note=FN)
add('flung','Tilted spin, head low',twirl([(0,_w),(.4,_w2),(.8,_w)],.8,48),note=FN)
c=K('general','Spawn_Air',loop=False,cut=(0,.6)); 
add('tumble','Forward rolls',loopfix(U('Roll',loop=True,cut=(.28,1.02)),.16),'+U:Roll',note='The rolling part only, looped')
tk=full(hr=(20,0,0),sr=(30,0,0),cr=(24,0,0),nr=(34,0,0),hL=(.13,-.24,.27),hR=(-.13,-.24,.27),fL=(.10,.50,.26),fR=(-.10,.50,.26),kL=(.1,1,.6),kR=(-.1,1,.6),aL=(30,0,0),aR=(30,0,0),hp=(0,.78,0))
def roll(keys,ax,tn):
    c=author(keys,ground_it=False); c=spin(c,**{ax:360*tn*np.linspace(0,1,c.T)}); c.hip=ground(c.W,c.hip*0); return c
add('tumble','Tucked ball',roll([(0,tk),(.35,{}),(.7,tk)],'pitch',1)); add('tumble','Log roll, arms loose',spin(roll([(0,full(hr=(0,0,0),hL=(.18,.44,.05),hR=(-.22,.40,.1),fL=(.10,.10,.08),fR=(-.10,.12,-.06),aL=(40,0,0),aR=(40,0,0),hp=(0,.76,0))),(.45,dict(hL=(.26,.38,.12),hR=(-.16,.46,.0),fL=(.12,.16,-.08),fR=(-.12,.10,.1))),(.9,dict(hL=(.18,.44,.05),hR=(-.22,.40,.1),fL=(.10,.10,.08),fR=(-.10,.12,-.06)))],'yaw',1),pitch=90),note='Sideways to the slope')
OUT[-1]['clip'].hip=ground(OUT[-1]['clip'].W,OUT[-1]['clip'].hip*0)
add('tumble','Backward, legs over head',roll([(0,{**tk,'fL':(.16,.36,.34),'fR':(-.14,.52,.2),'hL':(.38,.12,.1),'hR':(-.36,.2,.05)}),(.45,dict(fL=(.14,.52,.2),fR=(-.16,.36,.34))),(.9,{**tk,'fL':(.16,.36,.34),'fR':(-.14,.52,.2),'hL':(.38,.12,.1),'hR':(-.36,.2,.05)})],'pitch',-1))
c=K('movement-basic','Running_A'); n=c.T; t=np.linspace(0,2*np.pi,n); c2=c.copy()
set_arm(c2,'L',np.stack([.26+.1*np.sin(2*t),.46+0*t,.04+.08*np.cos(2*t)],1)); set_arm(c2,'R',np.stack([-.26+.1*np.sin(2*t),.46+0*t,.04-.08*np.cos(2*t)],1)); add('panic','Arms in the air',nod(c2,-14),'+K:Running_A',prop='flames')
c2=U('Sprint_Loop'); set_arm(c2,'L',(.135,.16,.02),space='h',elbow=(1,-.2,.4)); set_arm(c2,'R',(-.135,.16,.02),space='h',elbow=(-1,-.2,.4)); add('panic','Holding the head',nod(c2,-10),'+U:Sprint_Loop')
c2=K('movement-basic','Running_B'); n=c2.T; t=np.linspace(0,2*np.pi,n); set_arm(c2,'L',np.stack([.12+.10*np.sin(2*t),-.12+.22*np.cos(2*t),.24+0*t],1)); set_arm(c2,'R',np.stack([-.12-.10*np.sin(2*t),-.12-.22*np.cos(2*t),.24+0*t],1)); add('panic','Beating out the flames',lean(c2,0,12*np.sin(t),0),'+K:Running_B',prop='flames')
def char(keys): return author(keys,loop=False)
frz=full(hL=(.34,.34,.08),hR=(-.30,.40,-.02),hr=(-8,6,0),nr=(-26,10,0),fL=(.18,.09,.08),fR=(-.16,.09,-.10),hp=(0,.70,0))
add('carbonized','Frozen, arms up',char([(0,frz)]+[(.08*i,dict(hr=(-8+2*(-1)**i,6+3*(-1)**i,0))) for i in range(1,7)]+[(.6,frz),(2.,{})]),prop='smoke')
add('carbonized','Jolted, then topples',char([(0,full())]+[(.07*i,dict(hL=(.42,.1*(-1)**i,.1),hR=(-.42,-.1*(-1)**i,.1),hr=(0,6*(-1)**i,4*(-1)**i),nr=(-16,10*(-1)**i,0))) for i in range(1,9)]+[(.66,dict(hL=(.40,.10,.12),hR=(-.40,.10,.12),hr=(0,0,0),nr=(-10,0,0))),(1.05,dict(hr=(-10,0,0)))]),prop='smoke')
b=OUT[-1]['clip']; e=Clip(np.repeat(b.W[-1:],14,0),np.repeat(b.hip[-1:],14,0),False); a=-80*(np.linspace(0,1,14)**2); e=spin(e,pitch=a); e.hip=ground(e.W,e.hip); e.hip[:,2]-=.75*np.sin(np.radians(-a)); OUT[-1]['clip']=hold(Clip(np.concatenate([b.W,e.W]),np.concatenate([b.hip,e.hip]),False),.7)
add('carbonized','Curled up, crouched',char([(0,full()),(.15,frz),(.5,full(hp=(0,.36,-.06),hr=(44,0,0),sr=(24,0,0),cr=(12,0,0),nr=(30,0,0),fL=(.13,.09,.05),fR=(-.13,.09,.02),aL=(14,8,0),aR=(14,-8,0),hL=(.10,.20,.16),hR=(-.10,.20,.16),eL=(1,-.4,.4),eR=(-1,-.4,.4))),(2.,{})]),prop='smoke')
def rise(keys,h0,h1):
    c=author(keys,ground_it=False,loop=False); u=np.linspace(0,1,c.T); c.hip[:,1]=h0+(h1-h0)*u**1.4; return c
fl=dict(fL=(.09,.08,-.06),fR=(-.09,.05,-.12),aL=(48,0,0),aR=(56,0,0),hp=(0,.78,0))
add('spirit','Rising, arms opening',rise([(0,full(**fl,hL=(.12,-.02,.20),hR=(-.12,-.02,.20),nr=(24,0,0))),(1.2,dict(hL=(.38,.12,.14),hR=(-.38,.12,.14),nr=(-6,0,0))),(2.4,dict(hL=(.36,.34,.08),hR=(-.36,.34,.08),nr=(-28,0,0),hr=(-6,0,0)))],.72,1.55),prop='ghost')
def situp():
    c=rise([(0,full(hr=(-88,0,0),sr=(0,0,0),cr=(0,0,0),hL=(.18,-.24,.05),hR=(-.18,-.24,.05),fL=(.1,.0,.70),fR=(-.1,.0,.70),aL=(-70,0,0),aR=(-70,0,0),kL=(.1,1,0),kR=(-.1,1,0),hp=(0,.12,0))),(1.1,dict(hr=(-40,0,0),nr=(14,0,0),fL=(.1,-.45,.45),fR=(-.1,-.45,.45),aL=(-20,0,0),aR=(-20,0,0),hp=(0,.2,0))),(2.6,dict(hr=(0,0,0),nr=(-22,0,0),fL=(.09,-.5,-.06),fR=(-.09,-.52,-.1),aL=(48,0,0),aR=(52,0,0),kL=(.1,0,1),kR=(-.1,0,1),hL=(.34,.20,.10),hR=(-.34,.20,.10)))],.14,1.5); return c
add('spirit','Sitting up out of the body',situp(),prop='ghost')
add('spirit','Woken from the ground',calm(K('special','Skeletons_Awaken_Floor',loop=False,speed=.8),.35,.3),'+K:Skeletons_Awaken_Floor','brave','ghost')
c=rise([(0,full(**fl,hL=(.22,-.25,.05),hR=(-.22,-.25,.05))),(1.3,dict(hL=(.30,-.10,.12),hR=(-.30,-.10,.12))),(2.6,dict(hL=(.20,.46,.03),hR=(-.20,.46,.03),nr=(-30,0,0)))],.72,1.6); c=spin(c,yaw=np.linspace(0,540,c.T)); add('spirit','Spiralling up',c,prop='ghost')
# ---------- sermon
sit=full(hp=(0,.13,0),hr=(-6,0,0),sr=(8,0,0),cr=(6,0,0),fL=(-.13,.07,.30),fR=(.13,.07,.22),kL=(1,.42,.55),kR=(-1,.42,.55),aL=(0,-60,-40),aR=(0,60,40),hL=(.26,-.23,.26),hR=(-.26,-.23,.26),eL=(1,-.3,-.2),eR=(-1,-.3,-.2))
def seat(k,hip=.155):
    c=author(k); c.hip[:,1]=np.maximum(hip,c.hip[:,1]*0+hip); return c
add('listen','Cross-legged, nodding',seat([(0,sit),(.5,dict(nr=(14,0,0))),(.9,dict(nr=(-2,0,0))),(1.3,dict(nr=(14,0,0))),(1.8,dict(nr=(-4,0,0))),(3.,dict(nr=(0,0,0)))]))
add('listen','Chin in hand',seat([(0,{**sit,'hr':(10,0,0),'sr':(14,0,0),'nr':(-6,0,8),'hR':(-.07,.19,.21),'eR':(-.7,-1,.4)}),(1.6,dict(nr=(-2,0,12),hr=(12,0,0))),(3.2,{**sit,'hr':(10,0,0),'sr':(14,0,0),'nr':(-6,0,8),'hR':(-.07,.19,.21),'eR':(-.7,-1,.4)})]))
add('listen','Swaying, hands on knees',seat([(0,{**sit,'hr':(-6,0,7),'nr':(0,0,-5)}),(1.,dict(hr=(-6,0,-7),nr=(0,0,5))),(2.,dict(hr=(-6,0,7),nr=(0,0,-5)))]))
BK=dict(hL=(.13,-.10,.24),eL=(.9,-.7,-.2)); 
c=U('Idle_Talking_Loop'); set_arm(c,'L',(.13,-.10,.24),elbow=(.9,-.7,-.2)); add('preach','Calm explaining',c,'+U:Idle_Talking_Loop','preacher','book','Left arm holds the book')
add('preach','Chopping the air',author([(0,full(**BK,hR=(-.20,.24,.24),nr=(-2,0,0))),(.18,dict(hR=(-.16,-.04,.36),hr=(8,6,0),nr=(4,0,0))),(.42,dict(hR=(-.20,.24,.24),hr=(0,0,0),nr=(-2,0,0))),(.60,dict(hR=(-.16,-.04,.36),hr=(8,6,0),nr=(4,0,0))),(.9,dict(hR=(-.20,.24,.24),hr=(0,0,0),nr=(-2,0,0))),(1.4,dict(hr=(0,0,0)))]),who='preacher',prop='book')
add('preach','Sweeping over the crowd',author([(0,full(**BK,hR=(.02,.08,.42),hr=(2,22,0),nr=(-4,14,0))),(.9,dict(hR=(-.44,.12,.16),hr=(2,-24,0),nr=(-4,-16,0))),(1.3,dict(hR=(-.45,.16,.12))),(2.2,dict(hR=(.02,.08,.42),hr=(2,22,0),nr=(-4,14,0)))]),who='preacher',prop='book')
add('preach','Pointing to the sky',author([(0,full(**BK,hR=(-.22,-.12,.2))),(.45,dict(hR=(-.19,.61,.03),nr=(-20,0,0),hr=(-5,0,0))),(1.2,dict(hR=(-.17,.61,.03))),(1.6,dict(hR=(-.10,.06,.44),nr=(2,0,0),hr=(9,0,0))),(2.1,dict(hR=(-.10,.05,.44))),(2.6,full(**BK,hR=(-.22,-.12,.2)))]),who='preacher',prop='book')
cross=full(hL=(-.02,.02,.24),eL=(.9,-.7,-.1),hR=(.04,-.03,.27),eR=(-.9,-.7,-.1)); high=full(hL=(.11,.60,.05),hR=(-.11,.60,.05),nr=(-24,0,0),hr=(-6,0,0),eL=(1,0,.2),eR=(-1,0,.2))
add('preach_raise','Slow lift, two hands',author([(0,cross),(.3,dict(hp=(0,.72,0),nr=(10,0,0))),(1.1,high),(1.6,{})],loop=False),who='preacher',prop='book')
add('preach_raise','One hand, step forward',author([(0,cross),(.25,dict(hR=(-.22,-.10,.14))),(.7,full(hL=(.17,.61,.04),nr=(-12,0,0),fL=(.11,.09,.26),hp=(0,.74,.12),hR=(-.40,-.02,.16),aR=(20,-14,0),fR=(-.13,.09,-.10))),(1.4,{})],loop=False),who='preacher',prop='book')
add('preach_raise','Sudden, up on the toes',author([(0,cross),(.35,dict(hp=(0,.62,0),hr=(18,0,0),nr=(8,0,0))),(.55,{**high,'fL':(.12,.17,0),'fR':(-.12,.17,0),'aL':(38,8,0),'aR':(38,-8,0),'hp':(0,.85,0)}),(.9,{}),(1.15,high),(1.6,{})],loop=False),who='preacher',prop='book')
add('preach_hold','Both arms crossed on it',author([(0,cross),(1.4,dict(hr=(1,0,1.5),nr=(4,6,0))),(2.8,cross)]),who='preacher',prop='book')
add('preach_hold','One arm, the other behind',author([(0,full(hL=(.0,.01,.25),eL=(.9,-.7,-.1),hR=(-.10,-.26,-.16),eR=(-.9,-.2,-.4),nr=(-6,-10,0))),(1.6,dict(nr=(-6,12,0),hr=(0,3,0))),(3.2,dict(nr=(-6,-10,0),hr=(0,0,0)))]),who='preacher',prop='book')
add('preach_hold','Head bowed over it',author([(0,{**cross,'nr':(30,0,0),'hr':(6,0,0)}),(1.5,dict(nr=(35,0,0),hr=(9,0,0))),(3.,{**cross,'nr':(30,0,0),'hr':(6,0,0)})]),who='preacher',prop='book')
add('preach_high','Both arms up, still',author([(0,high),(1.2,dict(hr=(-9,0,0),nr=(-28,0,0))),(2.4,high)]),who='preacher',prop='book')
add('preach_high','Shaking it at the sky',author([(0,high),(.14,dict(hL=(.19,.54,.14),hR=(-.02,.54,.14))),(.28,dict(hL=(.03,.60,.0),hR=(-.17,.60,.0))),(.42,dict(hL=(.19,.54,.14),hR=(-.02,.54,.14))),(.56,dict(hL=(.03,.60,.0),hR=(-.17,.60,.0))),(.70,high),(1.3,high)]),who='preacher',prop='book')
add('preach_high','Swaying side to side',author([(0,{**high,'hr':(-5,0,9),'sr':(3,0,5)}),(.9,dict(hr=(-5,0,-9),sr=(3,0,-5))),(1.8,{**high,'hr':(-5,0,9),'sr':(3,0,5)})]),who='preacher',prop='book')
# ---------- other
def pedal(lean_=4,cad=.8,hands=None,base=None,hh=.42):
    n=int(cad*FPS)+1 if base is None else base.T; t=-np.linspace(0,2*np.pi*(1 if base is None else round(base.dur/cad)),n)
    if base is None: c=author([(0,full(hr=(-10+lean_,0,0),hL=hands[0],hR=hands[1],nr=(-lean_*.7,0,0))),(cad/2,dict(hr=(-10+lean_,3,2))),(cad,dict(hr=(-10+lean_,0,0)))],ground_it=False)
    else: c=base.copy()
    c.hip[:]=(0,hh,-.1)
    for S,x,ph in(('L',.10,0),('R',-.10,np.pi)): set_leg(c,S,np.stack([x+0*t,.20+.09*np.sin(t+ph),.36+.09*np.cos(t+ph)],1),np.stack([-14+14*np.sin(t+ph),0*t,0*t],1),knee=(x*2,1,.6))
    return c
add('pedal','Upright, holding the rail',pedal(4,.8,((.17,-.12,.33),(-.17,-.12,.33))),prop='seat')
add('pedal','Forward, for boats',pedal(34,.5,((.13,-.10,.36),(-.13,-.10,.36))),prop='seat')
_c=OUT[-1]['clip']; add('pedal','Backward, for balloons',Clip(_c.W[::-1].copy(),_c.hip[::-1].copy(),True),prop='seat')
add('pedal','Hands at the tiller',pedal(cad=.835,base=U('Driving_Loop')),'+U:Driving_Loop','brave','seat','Pedalling legs added')
add('pedal','Tired, arms hanging',pedal(16,1.3,((.24,-.26,.10),(-.24,-.26,.10))),prop='seat')
add('set_fire','Kneeling, torch held low',author([(0,full(hp=(0,.46,-.04),hr=(16,0,0),fL=(.13,.09,.24),aL=(0,6,0),fR=(-.11,.09,-.36),aR=(62,0,0),kR=(-.1,-1,.5),hR=(-.06,-.20,.42),hL=(.12,-.08,.30),nr=(10,0,0))),(.4,dict(hR=(.0,-.22,.43))),(.8,dict(hR=(-.12,-.18,.42))),(1.2,dict(nr=(-4,44,0),hr=(12,8,0))),(1.7,dict(nr=(-4,46,0))),(2.1,full(hp=(0,.46,-.04),hr=(16,0,0),fL=(.13,.09,.24),aL=(0,6,0),fR=(-.11,.09,-.36),aR=(62,0,0),kR=(-.1,-1,.5),hR=(-.06,-.20,.42),hL=(.12,-.08,.30),nr=(10,0,0)))]),who='spy',prop='torch')
sq=full(hp=(0,.34,-.08),hr=(30,0,0),sr=(12,0,0),fL=(.15,.09,.06),fR=(-.15,.09,.0),aL=(10,16,0),aR=(14,-16,0),hL=(.05,-.16,.32),hR=(-.05,-.15,.33),nr=(4,0,0),kL=(.5,.2,1),kR=(-.5,.2,1))
add('set_fire','Squatting, blowing on embers',author([(0,sq),(.5,dict(hr=(24,0,0),nr=(-4,0,0))),(.9,dict(hr=(46,0,0),nr=(8,0,0),hL=(.09,-.10,.28),hR=(-.09,-.10,.28))),(1.5,dict(hr=(47,0,0))),(2.1,sq)]),who='spy',prop='ember')
add('set_fire','Striking a spark',author([(0,sq),(.16,dict(hR=(-.16,-.02,.30))),(.28,dict(hR=(-.02,-.17,.33))),(.46,dict(hR=(-.16,-.02,.30))),(.58,dict(hR=(-.02,-.17,.33))),(.8,dict(hR=(-.05,-.15,.33))),(1.2,dict(nr=(-10,-40,0))),(1.7,dict(nr=(-10,36,0))),(2.1,sq)]),who='spy',prop='ember')
add('set_fire','Kneeling at work',U('Fixing_Kneeling'),'U:Fixing_Kneeling','spy','torch')
add('scratch','Head',author([(0,full(hR=(-.11,.24,.03),eR=(-1,.3,.1),nr=(6,0,10)))]+[(.13*i,dict(hR=(-.11-.03*(i%2),.24+.035*(i%2),.03))) for i in range(1,8)]+[(1.04,dict(hR=(-.11,.24,.03))),(1.9,dict(hR=(-.11,.24,.03)))]),head=()) if 0 else None
HD=dict(hR=(-.09,.30,.0),eR=(-1,.5,.1),nr=(8,-8,10))
add('scratch','The head, puzzled',author([(0,full(**HD))]+[(.13*i,dict(hR=(-.09-.035*(i%2),.30-.03*(i%2),.0))) for i in range(1,8)]+[(1.04,dict(hR=(-.09,.30,.0))),(1.9,full(**HD))],head=('hR',)))
BM=dict(hR=(-.09,-.27,-.18),eR=(-1,-.1,-.4),hr=(6,14,0),nr=(0,-18,0))
add('scratch','The backside',author([(0,full(**BM))]+[(.14*i,dict(hR=(-.09-.02*(i%2),-.27+.06*(i%2),-.18))) for i in range(1,8)]+[(1.12,dict(hR=(-.09,-.27,-.18))),(1.9,full(**BM))]))
AP=dict(hL=(.30,.44,.02),eL=(1,.4,.2),hR=(.12,.03,.17),eR=(-.6,-.9,.4),nr=(14,26,0),hr=(0,0,-5))
add('scratch','Under the arm',author([(0,full(**AP))]+[(.13*i,dict(hR=(.12+.02*(i%2),.03-.06*(i%2),.17))) for i in range(1,8)]+[(1.04,dict(hR=(.12,.03,.17))),(1.7,full(**AP))]))
add('scratch','Belly, with a yawn',author([(0,full(hR=(-.04,-.17,.17))),(.2,dict(hR=(.05,-.13,.17))),(.4,dict(hR=(-.04,-.20,.17))),(.6,dict(hR=(.05,-.13,.17))),(1.0,dict(hR=(-.04,-.17,.17),hL=(.12,.18,.22),eL=(1,-.3,.2),nr=(-24,0,0),hr=(-6,0,0))),(1.7,dict(hR=(.02,-.15,.17))),(2.3,full(hR=(-.04,-.17,.17)))]))
add('pushup','Regular',K('simulation','Push_Ups'),'K:Push_Ups','warrior')
def pu(keys): 
    """plank: the body is a straight line from feet to shoulders"""
    ts=np.array([k[0] for k in keys]); T=int(round(ts[-1]*FPS))+1; x=np.linspace(0,ts[-1],T); a=PchipInterpolator(ts,[k[1] for k in keys])(x); rl=PchipInterpolator(ts,[k[2] for k in keys])(x); up=PchipInterpolator(ts,[k[3] for k in keys])(x); one=keys[0][4]
    c=author([(0,full(sr=(0,0,0),cr=(0,0,0),nr=(-24,0,0))),(ts[-1],{})],ground_it=False); c.W=np.repeat(c.W[:1],T,0); c.hip=np.repeat(c.hip[:1],T,0)
    c=spin(c,pitch=90-a,roll=rl); L=.67; foot=np.array([0,.13,-1.0]); q=R.from_quat(c.W[:,0]); c.hip=foot+q.apply(np.tile([0,.72,0],(T,1))); c.hip[:,1]+=up
    for S,sx in(('L',1),('R',-1)): set_leg(c,S,np.stack([np.full(T,sx*(.16 if one else .1)),.13+up,np.full(T,-1.0)],1),np.tile([62.,0,0],(T,1)),knee=(0,-1,.2)); 
    P=fk(c.W,c.hip)
    for S,sx in(('L',1),('R',-1)):
        if one and S=='L': set_arm(c,S,(.03,-.24,-.17),elbow=(1,-.2,-.4)); continue
        set_arm(c,S,np.stack([np.full(T,sx*(.10 if one else .27)),.04+up,np.full(T,.30)],1),elbow=(sx*1.2,-.8,-.5),space='w')
        i=I['hand'+S]; c.W[:,i]=R.from_euler('Y',-90*sx,degrees=True).as_quat()
    return c
add('pushup','Slow and tired',pu([(0,21,0,0,0),(1.1,7,0,0,0),(1.5,7,2,0,0),(2.0,12,-3,0,0),(2.3,11,3,0,0),(3.0,21,0,0,0),(3.5,21,0,0,0)]),who='warrior')
add('pushup','One arm, showing off',pu([(0,20,6,0,1),(.55,9,8,0,1),(1.1,20,6,0,1)]),who='warrior'); add('pushup','Clapping hop',pu([(0,20,0,0,0),(.45,7,0,0,0),(.68,22,0,.03,0),(.82,24,0,.06,0),(1.0,18,0,0,0),(1.25,20,0,0,0)]),who='fire')
OUT[-1]['label']='Explosive hop'
SF=dict(sit)
mouth=(-.02,.14,.23)
add('eat','Sitting, biting a fruit',seat([(0,{**SF,'hR':(-.20,-.12,.26)}),(.5,dict(hR=mouth,nr=(8,0,0),eR=(-.8,-1,.2))),(.8,dict(nr=(-4,0,0),hR=(-.02,.13,.24))),(1.2,dict(hR=(-.16,-.06,.28),nr=(2,0,0))),(1.45,dict(nr=(7,0,0))),(1.7,dict(nr=(1,0,0))),(1.95,dict(nr=(7,0,0))),(2.4,{**SF,'hR':(-.20,-.12,.26)})]),who='wild',prop='fruit')
add('eat','Crouched, both hands',author([(0,{**sq,'hL':(.05,.12,.24),'hR':(-.05,.12,.24),'hr':(20,0,0)}),(.2,dict(nr=(14,0,0))),(.42,dict(nr=(-10,8,0),hL=(.08,.06,.28),hR=(-.04,.06,.28))),(.8,dict(nr=(0,0,0),hL=(.05,.12,.24),hR=(-.05,.12,.24))),(1.,dict(nr=(14,0,0))),(1.25,dict(nr=(-10,-8,0),hL=(.04,.06,.28),hR=(-.08,.06,.28))),(1.7,{**sq,'hL':(.05,.12,.24),'hR':(-.05,.12,.24),'hr':(20,0,0)})]),who='wild',prop='fruit')
add('eat','Picking, then eating',author([(0,full()),(.5,dict(hR=(-.12,.42,.28),nr=(-20,0,0))),(.75,dict(hR=(-.14,.38,.26))),(1.2,dict(hR=(-.02,.15,.22),nr=(6,0,0))),(1.45,dict(nr=(-3,0,0))),(1.7,dict(nr=(7,0,0))),(1.95,dict(nr=(-2,0,0))),(2.5,full())]),who='wild',prop='fruit')
kb=kneel(hp=(0,.36,-.14),hr=(44,0,0),sr=(12,0,0),hL=(.07,.0,.44),hR=(-.07,.0,.44),nr=(0,0,0),wL=(0,0,150),wR=(0,0,-150))
add('drink','Cupped hands',author([(0,{**full(),**kb}),(.4,dict(hL=(.05,-.04,.44),hR=(-.05,-.04,.44))),(1.1,dict(hr=(4,0,0),sr=(6,0,0),hL=(.045,.13,.24),hR=(-.045,.13,.24),nr=(-14,0,0))),(1.8,dict(nr=(-22,0,0),hL=(.045,.15,.23),hR=(-.045,.15,.23))),(2.6,{**full(),**kb})]),who='wild',prop='shore')
a4=full(hp=(0,.42,-.20),hr=(72,0,0),sr=(8,0,0),cr=(6,0,0),fL=(.12,.09,-.56),fR=(-.12,.09,-.56),aL=(78,0,0),aR=(78,0,0),kL=(.1,-1,.2),kR=(-.1,-1,.2),hL=(.24,.05,.42),hR=(-.24,.05,.42),hd=0) if 0 else None
def allfour():
    k=dict(hp=(0,.40,-.20),hr=(82,0,0),sr=(4,0,0),cr=(2,0,0),fL=(.12,.09,-.60),fR=(-.12,.09,-.60),aL=(80,0,0),aR=(80,0,0),kL=(.1,-1,.3),kR=(-.1,-1,.3),hL=(.22,.05,.30),hR=(-.22,.05,.30),eL=(1,.3,-.6),eR=(-1,.3,-.6))
    d=dict(hr=(106,0,0),nr=(-14,0,0))
    return author([(0,full(**k,nr=(-40,0,0))),(.6,d),(1.1,dict(nr=(-22,0,0))),(1.4,dict(nr=(-10,0,0))),(1.7,dict(nr=(-22,0,0))),(2.4,full(**k,nr=(-40,0,0)))],ground_it=False,world=('hL','hR'))
add('drink','On all fours, like an animal',allfour(),who='wild',prop='shore')
add('drink','Squatting, one hand',author([(0,{**sq,'hR':(-.08,-.10,.44),'hL':(.18,-.18,.24)}),(.25,dict(hR=(-.02,-.10,.44))),(.8,dict(hR=(-.02,.14,.23),hr=(18,0,0),nr=(-8,0,0))),(1.3,dict(nr=(-14,0,0))),(1.9,{**sq,'hR':(-.08,-.10,.44),'hL':(.18,-.18,.24)})]),who='wild',prop='shore')
for o in OUT:
    if o['kind']=='as is' and o['orig'] in('Idle_A','Idle_B','Walking_A','Walking_B','Walking_C'): o['clip']=tuck(o['clip'],17); o['note']='Arms brought closer to the body'
# ---------- fight-only clips (pairs)
def guard(pose,label,clip,origin=None,who='brave',prop=None,**k): add('_'+pose,label,clip,origin,who,prop,**k)
guard('guard','Fists up',author([(0,g()),(.4,g(hp=(0,.70,.015),hL=(.07,.0,.36))),(.8,g())])); guard('guard','Weapon ready',K('combat-melee','Melee_2H_Idle') if 0 else U('Sword_Idle'),'U:Sword_Idle','warrior','arm')
guard('block','Forearm block',author([(0,g()),(.14,g(hL=(.0,.16,.30),hR=(-.08,.12,.26),hr=(10,-20,0),hp=(0,.68,-.04))),(.30,g(hL=(.0,.15,.26),hR=(-.08,.11,.22),hr=(4,-20,0),hp=(0,.67,-.12))),(.75,g())]),guard=.16)
guard('duck','Duck under',author([(0,g()),(.16,g(hp=(.08,.44,-.16),hr=(16,-16,-6),nr=(-8,10,0))),(.36,g(hp=(.13,.43,-.14),hr=(18,-16,-12),nr=(-8,10,6))),(.75,g())]),guard=.22)
guard('sway','Lean back',author([(0,g()),(.15,g(hr=(-22,-20,0),sr=(-8,0,0),nr=(14,14,0),hp=(0,.70,-.12))),(.34,g(hr=(-22,-20,0),sr=(-8,0,0),nr=(14,14,0),hp=(0,.70,-.12))),(.75,g())]),guard=.2)
guard('hopback','Hop back',calm(K('movement-advanced','Dodge_Backward',loop=False),1,.45),'+K:Dodge_Backward',guard=.2)
guard('catch','Catch the foot and twist',author([(0,g()),(.12,g(hL=(.08,-.14,.38),hR=(-.08,-.18,.36),hp=(0,.68,-.06),hr=(10,-10,0))),(.36,g(hL=(.10,-.04,.38),hR=(-.06,-.10,.38),hp=(0,.66,-.12),hr=(4,-20,0))),(.60,g(hL=(.22,.16,.40),hR=(.06,.10,.42),hp=(0,.72,.02),hr=(10,20,0))),(1.05,g())]),guard=.12)
guard('parry','Weapon parry',K('combat-melee','Melee_Block_Hit',loop=False),'K:Melee_Block_Hit','warrior','arm',guard=.08)
guard('parry','Block and strike back',K('combat-melee','Melee_Block_Attack',loop=False),'K:Melee_Block_Attack','warrior','arm',guard=.1)
guard('step','Shuffle forward',author([(0,g()),(.12,g(fL=(.11,.15,.27),hp=(0,.70,.0))),(.24,g(fL=(.11,.09,.30),fR=(-.14,.09,-.26))),(.36,g(fL=(.11,.09,.20),fR=(-.14,.15,-.16),hp=(0,.73,0))),(.48,g())]))
guard('back','Shuffle back',author([(0,g()),(.12,g(fR=(-.14,.15,-.26),hp=(0,.70,.0))),(.24,g(fR=(-.14,.09,-.28),fL=(.11,.09,.26))),(.36,g(fR=(-.14,.09,-.18),fL=(.11,.15,.17),hp=(0,.73,0))),(.48,g())]))

# ---------- combined moves, from the owner's choices
G_=lambda p,l:[o['clip'] for o in OUT if o['pose']==p and o['label']==l][0]
def sub_(c,a,b): return Clip(c.W[a:b].copy(),c.hip[a:b].copy(),False)
def still(c,t,k=-1): n=max(2,int(t*FPS)); return Clip(np.repeat(c.W[[k]],n,0),np.repeat(c.hip[[k]],n,0),False)
def combo(label,clip,made,note,**k): add('combo',label,clip,**k); OUT[-1].update(made=made,note=note)
_d=G_('fall','Dramatic death'); _s=sub_(G_('spirit','Sitting up out of the body'),0,46); _s.hip[:,2]+=_d.hip[-1,2]; _s.hip[:,0]+=_d.hip[-1,0]
_n=int(2.9*FPS); _u=np.linspace(0,1,_n); _p=author([(0,full(**fl,hL=(.34,.16,.10),hR=(-.34,.16,.10))),(.7,dict(hL=(.26,-.16,.12),hR=(-.26,-.16,.12),nr=(-4,0,0))),(2.0,dict(hL=(.30,.40,.06),hR=(-.30,.40,.06),nr=(-20,0,0))),(2.9-1/FPS,dict(hL=(.12,.60,.03),hR=(-.12,.60,.03),nr=(-28,0,0)))],ground_it=False,loop=False)
_u=np.linspace(0,1,_p.T); _p=spin(_p,yaw=720*_u**1.7); _p.hip=np.stack([0*_u+_d.hip[-1,0],_s.hip[-1,1]-.13+1.35*_u**1.35+.12*_u,0*_u+_d.hip[-1,2]],1)
combo('Spirit: out of the body, then spiralling up',seq(still(_d,.9),_s,_p,blend=.45),['fall: Dramatic death','spirit: Sitting up out of the body','spirit: Spiralling up'],'The body stays on the ground while the spirit leaves it.',prop='ghost')
_h=G_('preach_hold','Head bowed over it'); _r=G_('preach_raise','Slow lift, two hands'); _i=G_('preach_high','Both arms up, still')
combo('Sermon round: bowed, lift, held high',loopfix(seq(sub_(_h,0,40),_r,_i,still(_h,.6,0),blend=.4),.2),['preach_hold: Head bowed over it','preach_raise: Slow lift, two hands','preach_high: Both arms up, still'],'One round of a sermon.',who='preacher',prop='book')
_x=full(hL=(.20,.24,.34),hR=(-.20,.24,.34),hr=(16,0,0),sr=(12,0,0),cr=(8,0,0),nr=(8,0,0),fL=(.12,.30,.10),fR=(-.12,.26,.02),aL=(24,0,0),aR=(28,0,0),hp=(0,.74,0))
_f=author([(0,_x),(.30,dict(hL=(.18,.02,.40),hR=(-.18,.02,.40),hr=(34,0,0),sr=(20,0,0),cr=(14,0,0),nr=(22,0,0),fL=(.12,.14,.06),fR=(-.12,.12,-.02),hp=(0,.50,.0)))],loop=False,ground_it=False); _u=np.linspace(0,1,_f.T); _f.hip[:,1]+=.50*(1-_u**2)
_t=G_('tumble','Forward rolls'); _e=U('Roll',loop=False,cut=(.46,1.46))
combo('Lands rolling, gets up',seq(_f,_e,blend=.12),['tumble: Forward rolls'],'After a throw or a fall: it drops in, rolls and stands. The game moves the unit along.')
_a=U('Jump_Start',loop=False,cut=(0,.75)); _b=G_('jump','Two-foot stomp to flatten'); _b=sub_(_b,10,_b.T); _a.hip[:,1]+=.12*np.clip(np.linspace(-.6,1,_a.T),0,1)
combo('Jump: leap, then two-foot stomp',seq(_a,_b,blend=.14),['jump: Take-off and landing','jump: Two-foot stomp to flatten'],'The leap of one, the landing of the other.')
def pace(c,dur):
    """same movement in dur seconds"""
    n=int(round(dur*FPS))+1; y=np.linspace(0,c.T-1,n); a=np.minimum(y.astype(int),c.T-2); u=y-a
    W=np.stack([np.array([Slerp([0,1],R.from_quat([c.W[k,j],c.W[k+1,j]]))(b).as_quat() for k,b in zip(a,u)]) for j in range(17)],1)
    return Clip(W,c.hip[a]*(1-u[:,None])+c.hip[a+1]*u[:,None],c.loop)
# real game speeds: a taunt shows for 12 turns (1 s), a thrown body turns once in 2048/147 turns (1.16 s)
for o in OUT:
    if o['label'] in('Peekaboo','Mock fear, knees shaking','Crouch, then uppercut','Shadow boxing, low'): o['clip']=pace(o['clip'],1.)
    if o['pose']=='flung' and 'spin' in o['label']: o['clip']=pace(o['clip'],28/24)
if __name__=='__main__':
    from collections import Counter
    c=Counter(o['pose'] for o in OUT); print(len(OUT),len([k for k in c if k[0]!='_']),'min',min((v,k) for k,v in c.items() if k[0]!='_')); print(Counter(o['kind'] for o in OUT))
    for o in OUT:
        q=o['clip']; assert np.isfinite(q.W).all() and np.isfinite(q.hip).all(),o['label']; assert np.allclose(np.linalg.norm(q.W,axis=2),1,atol=1e-3),(o['pose'],o['label'])
