# CMU mocap (BVH, free to use) -> joint points on the Stick To It rig, 30 fps
import json,numpy as np,sys
SRC='/home/claude/ext/cmu-mocap/data/'
def load(name):
    L=open(SRC+f"{int(name.split('_')[0]):03d}/{name}.bvh").read().split('\n');J=[];st=[];i=0
    while L[i].strip()!='MOTION':
        w=L[i].split()
        if w and w[0] in('ROOT','JOINT','End'):
            J.append(dict(n=w[1] if w[0]!='End' else J[st[-1]]['n']+'_end',p=st[-1] if st else -1,ch=[]));st_new=len(J)-1
        elif w and w[0]=='{':st.append(st_new)
        elif w and w[0]=='}':st.pop()
        elif w and w[0]=='OFFSET':J[st[-1]]['o']=np.array([float(v) for v in w[1:4]])
        elif w and w[0]=='CHANNELS':J[st[-1]]['ch']=w[2:]
        i+=1
    n=int(L[i+1].split()[1]);ft=float(L[i+2].split()[-1]);D=np.array([[float(v) for v in L[i+3+k].split()] for k in range(n)])
    return J,D,ft
def rot(a,d):
    c,s=np.cos(np.radians(d)),np.sin(np.radians(d))
    return np.array([[1,0,0],[0,c,-s],[0,s,c]]) if a=='X' else np.array([[c,0,s],[0,1,0],[-s,0,c]]) if a=='Y' else np.array([[c,-s,0],[s,c,0],[0,0,1]])
def fk(J,row):
    P={};R=[None]*len(J);X=[None]*len(J);k=0
    for i,j in enumerate(J):
        t=j['o'].copy();M=np.eye(3)
        for c in j['ch']:
            v=row[k];k+=1
            if c.endswith('position'):t['XYZ'.index(c[0])]=v
            else:M=M@rot(c[0],v)
        p=j['p']
        if p<0:R[i]=M;X[i]=t
        else:X[i]=X[p]+R[p]@t;R[i]=R[p]@M
        P[j['n']]=X[i]
    return P
u=lambda v:v/(np.linalg.norm(v)+1e-9)
def clip(name,t0=0,t1=None,facing=None):
    J,D,ft=load(name);step=(1/30)/ft;t1=len(D)*ft if t1 is None else min(t1,len(D)*ft)
    idx=[min(len(D)-1,int(round(t0/ft+i*step))) for i in range(int((t1-t0)*30))]
    Ps=[fk(J,D[i]) for i in idx]
    U=np.array([0,1.,0])
    def hipF(P):
        r=P['RightUpLeg']-P['LeftUpLeg'];r[1]=0;return u(np.cross(U,u(r)))
    travel=Ps[-1]['Hips']-Ps[0]['Hips'];travel[1]=0
    F=u(travel) if np.linalg.norm(travel)>8 and facing!='hips' else u(sum(hipF(P) for P in Ps[:10]))
    Rg=np.cross(F,U);loc=lambda v:np.array([v@F,v@U,v@Rg])
    out=[];prev=None;dist=0
    for P in Ps:
        hip=np.zeros(3);chest=hip+loc(u(P['Neck']-P['Hips']))*.30;neck=hip+(chest-hip)*.9
        head=chest+loc(u(P['Head_end']-P['Neck']))*.12
        arms=[];legs=[]
        for s,sg in(('Right',1),('Left',-1)):
            sh=neck+np.array([0,0,.03*sg]);el=sh+loc(u(P[s+'ForeArm']-P[s+'Arm']))*.185;ha=el+loc(u(P[s+'Hand']-P[s+'ForeArm']))*.185
            # keep hands outside the body line
            arms.append([sh,el,ha])
            h=hip+np.array([0,0,.035*sg]);kn=h+loc(u(P[s+'Leg']-P[s+'UpLeg']))*.238;an=kn+loc(u(P[s+'Foot']-P[s+'Leg']))*.238;toe=an+loc(u(P[s+'ToeBase']-P[s+'Foot']))*.055
            legs.append([h,kn,an,toe])
        pts=[hip,chest,head]+arms[0]+arms[1]+legs[0]+legs[1]
        low=min(min(p[1] for l in legs for p in l[2:]),min(p[1] for p in pts)+.0);lift=.032-low
        pts=[p+np.array([0,lift,0]) for p in pts]
        # ground speed from the planted foot: no sliding
        feet=[legs[0][2],legs[1][2]]
        if prev is not None:
            k=int(np.argmin([f[1] for f in feet]));dist+=max(-.02,min(.06,prev[k][0]-feet[k][0]))
        prev=[f.copy() for f in feet]
        out.append([round(float(dist),4)]+[round(float(v),4) for p in pts for v in p])
    return out
C=dict(walk=clip('07_01'),slow=clip('07_04'),pick=clip('69_70'),carry=clip('69_69'),up=clip('140_01'),up2=clip('140_02'),laugh=clip('13_14',0,8),laugh2=clip('13_15',0,8))
open('clips.js','w').write('export const MO='+json.dumps(C,separators=(',',':'))+';')
for k,v in C.items():print(k,len(v),round(v[-1][0],2))
