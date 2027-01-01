"""The pictures of the units, ready for the game project (open-populous3, assets/units): python3 bake/game.py <out folder> [kind,kind] [--later[=pose,pose]]
Writes <name>.png and <name>.txt with the game's names, pose names and numbers of pictures (bake/game.json), and <kind>_check.png to look at.
255 colours a unit: the game shares one colour table between the tribes and has a limit, and the files are three times smaller. The tribe's
pink has its own share of the colours, so that it never mixes with the rest. --later adds the poses the game has to learn first, all or those named: it
refuses a whole file with a pose name it does not know."""
import json,os,subprocess,sys,tempfile
import numpy as np
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__)); a=[x for x in sys.argv[1:] if not x.startswith('--later')]; late=next((x for x in sys.argv[1:] if x.startswith('--later')),None); out=os.path.abspath(a[0]); G=json.load(open(HERE+'/game.json')); os.makedirs(out,exist_ok=True)
LATE={} if late is None else G['later'] if late=='--later' else {n:G['later'][n] for n in late[8:].split(',')}
MOVES={m['name']:m for m in json.load(open(HERE+'/../export/moves.json'))['moves']}
KINDS=a[1].split(',') if len(a)>1 else ['shaman','brave','warrior','preacher','spy','fire','wild']
HEAD='''unit-atlas 1
# Baked by `just bake-units` (crates/unit-baker), see docs/specs/unit-art.md.
# pose dir frame x y width height feet_x feet_y
# x y width height: the frame's rectangle in the atlas PNG; feet_x feet_y: from its top-left corner.
''' # word for word what the game writes itself (crates/unit-atlas): it checks
def colours(im):
    p=np.asarray(im.convert('RGBA')); on=p[...,3]>0; c=p[on][:,:3]; q=c.astype(int); M=q.max(1); m=q.min(1); d=np.maximum(M-m,1)
    r,g,b=q.T; h=np.where(M==r,((g-b)/d)%6,np.where(M==g,(b-r)/d+2,(r-g)/d+4))*60; key=(np.abs(h-300)<=30)&((M-m)>.3*np.maximum(M,1)) # what the game recolours
    idx=np.zeros(len(c),'u1'); pal=[[0,0,0]]; share=[(key,56),(~key,199)] if key.any() else [(~key,255)]
    for k,n in share:
        z=Image.fromarray(c[k][None].reshape(1,-1,3)).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2,dither=Image.Dither.NONE); t=np.array(z.getpalette()[:3*n]).reshape(-1,3); idx[k]=np.asarray(z).ravel()+len(pal); pal+=np.maximum(t,[1,0,0]).tolist()
    o=np.zeros(on.shape,'u1'); o[on]=idx; z=Image.fromarray(o,'P'); z.putpalette(sum(pal,[])); return z,int(key.sum())
for k in KINDS:
    cf=json.load(open(f'{HERE}/{k}.json')); P=cf['poses']; name=G['names'].get(k,k); T={}
    for n,o in {**G['poses'],**LATE}.items():
        o=dict(o); u=o.pop('use',n); fights='strike' in P
        if o.pop('guard',0):
            if fights: T[n]={'move':'guard__weapon_ready' if cf.get('armed') else 'guard__fists_up',**o}
            continue
        if 'after' in o: # as bake.js does: its own number of pictures, neither the pose's end nor the guard among them
            m=MOVES.get(P.get(o['after'])) or {}; r=cf.get('armed') and m.get('then_armed') or m.get('then')
            if r and fights: T[n]={'move':r}
            continue
        if u in P and not(k=='shaman' and n=='shoved_fall'): T[n]={'move':P[u],**o}
    cf.update(poses=T,size=G['size'],lift=G['lift'])
    for x in[cf]+[h for v in(cf.get('hold') or {}).values() if v for h in(v if isinstance(v,list) else [v])]+([cf['book']] if cf.get('book') else []):
        for q in('glb','turn','track'):
            if q in x: x[q]=os.path.normpath(os.path.join(HERE,x[q]))
    with tempfile.TemporaryDirectory() as t:
        json.dump(cf,open(t+'/c.json','w')); r=subprocess.run(['node',HERE+'/bake.js',t+'/c.json',t],capture_output=True,text=True)
        if r.returncode: sys.exit(k+': '+r.stderr)
        z,pink=colours(Image.open(f'{t}/{k}.png')); f=f'{out}/{name}.png'; z.save(f,transparency=0,optimize=True)
        L=[l for l in open(f'{t}/{k}.txt') if l.strip() and l[0]!='#' and not l.startswith('unit-atlas')]; open(f'{out}/{name}.txt','w').write(HEAD+''.join(L)); os.replace(f'{t}/{k}_check.png',f'{out}/{name}_check.png')
        print(name,len(T),'poses,',len(L),'pictures,',z.size,round(os.path.getsize(f)/1e6,2),'MB,','tribe colour' if pink else 'no tribe colour','|',r.stdout.strip().replace('\n',' | '),flush=True)
