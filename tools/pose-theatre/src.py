import json,struct,base64,os,numpy as np
from scipy.spatial.transform import Rotation as R, Slerp
CT={5126:('f4',4),5123:('u2',2),5122:('i2',2),5121:('u1',1),5120:('i1',1),5125:('u4',4)}; NC={'SCALAR':1,'VEC3':3,'VEC4':4,'VEC2':2,'MAT4':16}
class G:
    def __init__(s,p):
        b=open(p,'rb').read()
        if p.endswith('.glb'):
            l=struct.unpack('<I',b[12:16])[0]; s.g=json.loads(b[20:20+l]); s.b=b[28+l:]
        else:
            s.g=json.loads(b); s.b=open(os.path.join(os.path.dirname(p),s.g['buffers'][0]['uri']),'rb').read()
        g=s.g; s.n=g['nodes']; s.par=[-1]*len(s.n)
        for i,n in enumerate(s.n):
            for c in n.get('children',[]): s.par[c]=i
        s.name={n.get('name'):i for i,n in enumerate(s.n)}; s.anims={a['name']:a for a in g.get('animations',[])}
        s.order=[]; 
        def go(i): s.order.append(i); [go(c) for c in s.n[i].get('children',[])]
        [go(i) for i in range(len(s.n)) if s.par[i]<0]
    def acc(s,i):
        a=s.g['accessors'][i]; v=s.g['bufferViews'][a['bufferView']]; t,z=CT[a['componentType']]; k=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or z*k
        r=np.ndarray((a['count'],k),'<'+t,s.b,o,(st,z)).astype(float)
        if a.get('normalized') : r/={'u1':255,'i1':127,'u2':65535,'i2':32767}[t]
        return r
    def dur(s,n): return max(s.g['accessors'][x['input']]['max'][0] for x in s.anims[n]['samplers'])
    def world(s,clip,ts):
        """global pos (T,N,3) and rot (T,N) quaternions xyzw"""
        T=len(ts); N=len(s.n); lp=np.zeros((T,N,3)); lq=np.zeros((T,N,4)); sc=np.ones((N,3))
        for i,n in enumerate(s.n): lp[:,i]=n.get('translation',[0,0,0]); lq[:,i]=n.get('rotation',[0,0,0,1]); sc[i]=n.get('scale',[1,1,1])
        if clip:
            a=s.anims[clip]
            for c in a['channels']:
                sm=a['samplers'][c['sampler']]; t=s.acc(sm['input'])[:,0]; v=s.acc(sm['output']); i=c['target']['node']; p=c['target']['path']
                if sm.get('interpolation')=='CUBICSPLINE': v=v[1::3]
                x=np.clip(ts,t[0],t[-1])
                if p=='translation': lp[:,i]=np.stack([np.interp(x,t,v[:,k]) for k in range(3)],1)
                elif p=='rotation': lq[:,i]=Slerp(t,R.from_quat(v))(x).as_quat() if len(t)>1 else v[0]
        P=np.zeros((T,N,3)); Q=np.zeros((T,N,4)); S=np.ones((N,3))
        for i in s.order:
            p=s.par[i]
            if p<0: P[:,i]=lp[:,i]; Q[:,i]=lq[:,i]; S[i]=sc[i]
            else:
                r=R.from_quat(Q[:,p]); P[:,i]=P[:,p]+r.apply(lp[:,i]*S[p]); Q[:,i]=(r*R.from_quat(lq[:,i])).as_quat(); S[i]=S[p]*sc[i]
        return P,Q
# the two CC0 clip libraries (README "Rebuild")
UAL=os.path.join(os.environ.get('UAL','lib/ual'),'glTF/AnimationLibrary_Godot_Standard.gltf')
KAYKIT=os.environ.get('KAYKIT','lib/kaykit')
