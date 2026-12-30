import json,glob,gzip,os,base64,io,numpy as np
from PIL import Image
from rig import *
from bodies import weights
d=json.load(gzip.open('data/shaman-parts.json.gz','rt')); S=1.88
A=[[.075,.106],[.124,.194]]; ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); wf=lambda x:sum(ss(a,a+.006,x)*(1-ss(b-.006,b,x)) for a,b in A)
gx=np.linspace(0,.4,4001); mid=(gx[1:]+gx[:-1])/2; w=wf(mid); amt=.056/(w.sum()*1e-4); M=np.concatenate([[0],np.cumsum(1e-4*(1+amt*w))]); st=lambda x:np.sign(x)*np.interp(np.abs(x),gx,M)
R0=np.array([[0,.515,0],[0,.57,0],[0,.625,0],[0,.695,0],[0,.725,0],[.066,.645,-.0],[.158,.638,0],[.262,.634,0],[-.066,.645,0],[-.158,.638,0],[-.262,.634,0],[.045,.485,0],[.048,.28,0],[.05,.055,0],[-.045,.485,0],[-.048,.28,0],[-.05,.055,0]])
V=[];N=[];Uv=[];T=[];W=[];o=0; at=Image.new('RGB',(1536,2048)); done=0; allp=np.concatenate([np.array(m['p']).reshape(-1,3) for m in d]); 
# centre joints in z on the limbs
R0[5:11,2]=[-.004]*6
for m in d:
    k=int(m['name'].split('_')[-1]); p=np.array(m['p']).reshape(-1,3); n=np.array(m['n']).reshape(-1,3); u=np.array(m['u']).reshape(-1,2); 
    if k in(4,7):
        z=p[:,2]; p=p.copy(); p[:,0]=st(p[:,0])
        if k==7: ze=[np.median(z[np.abs(np.abs(p[:,0])-x)<.02]) for x in(.066,.158,.262)]
        for a,x in zip((5,6,7) if p[:,0].mean()>0 else (8,9,10),(.066,.158,.262)): q=p[np.abs(np.abs(p[:,0])-x)<.015]; R0[a,1:]=q[:,1:].min(0)*.5+q[:,1:].max(0)*.5
    if k in(3,6):
        for a,y in zip((12,13) if p[:,0].mean()>0 else (15,16),(.28,.075)): q=p[np.abs(p[:,1]-y)<.012]; R0[a]=(q.min(0)+q.max(0))/2; 
    V.append((k,p)); N.append(n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)); cx,cy=done%3,done//3; done+=1
    im=Image.open(glob.glob(os.environ.get('SHAMAN_TEX','lib/shaman')+f'/*_part_{k}_basecolor.jpg')[0]).convert('RGB').resize((512,512),Image.LANCZOS); at.paste(im,(cx*512,cy*512))
    Uv.append(np.stack([(cx+np.clip(u[:,0],.002,.998))/3,(cy+1-np.clip(u[:,1],.002,.998))/4],1)); T.append(np.array(m['i']).reshape(-1,3)+o); o+=len(p)
for k,p in V:
    n=len(p); w=np.zeros((n,17)); y=p[:,1]; rest=R0*S
    side='L' if p[:,0].mean()>0 else 'R'; ch=lambda a,b,w0=.02:ss(a-w0,a+w0,b)
    if k in(4,7): x=np.abs(p[:,0]); a=I['arm'+side]; s0=ch(.052,x,.014); e=ch(.158,x,.018); h=ch(.262,x,.01); w[:,2]=1-s0; w[:,a]=s0*(1-e); w[:,a+1]=e*(1-h); w[:,a+2]=h
    elif k in(3,6): a=I['thigh'+side]; e=1-ch(R0[a+1,1],y,.03); h=1-ch(R0[a+2,1]+.0,y,.018); w[:,a]=1-e; w[:,a+1]=e*(1-h); w[:,a+2]=h
    elif k==0:
        c=ch(.60,y,.03); s=ch(.555,y,.025); sk=np.clip((.50-y)/.25,0,1)**.8*.85; lr=np.clip(.5+p[:,0]/.09,0,1); w[:,2]=c; w[:,1]=(1-c)*s; r=(1-c)*(1-s); w[:,0]=r*(1-sk); w[:,11]=r*sk*lr; w[:,14]=r*sk*(1-lr)
    elif k==1: w[:,4]=1
    elif k==8: h=ch(.71,y,.015); c=1-ch(.69,y,.015); w[:,4]=h; w[:,2]=c*(1-h); w[:,3]=1-w[:,4]-w[:,2]
    elif k==2: # mask and top of the head follow the head; hanging braids and the necklace ease into the chest
        c=1-ch(.70,y,.035); w[:,2]=c; w[:,4]=1-c
    else: w[:,2]=1-ch(.70,y,.035); w[:,4]=1-w[:,2]
    W.append(w)
P=np.concatenate([p for _,p in V])*S; N,Uv,T,W=map(np.concatenate,(N,Uv,T,W)); kk=np.argsort(-W,1)[:,:4]; ww=np.take_along_axis(W,kk,1); ww/=ww.sum(1,keepdims=True); ww=np.round(ww*255).astype(int); ww[:,0]+=255-ww.sum(1)
b=io.BytesIO(); at.save(b,'JPEG',quality=82); q=lambda a,t:base64.b64encode(np.ascontiguousarray(a).astype(t).tobytes()).decode()
r=json.load(open('page/data/bodies.json')); r['shaman']=dict(name='shaman',n=len(P),tris=len(T),pos=q(np.round(P*10000),'<i2'),nor=q(np.round(N*127),'i1'),uv=q(np.round(Uv*65535),'<u2'),ji=q(kk,'u1'),jw=q(ww,'u1'),idx=q(T,'<u2'),rest=(R0*S).round(4).tolist(),tex='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
json.dump(r,open('page/data/bodies.json','w')); print('shaman',len(P),len(T),len(b.getvalue()),(R0*S).round(2).tolist())
