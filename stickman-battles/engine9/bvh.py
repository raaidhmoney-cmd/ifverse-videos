import numpy as np,glob,os,re
ROOT='/home/claude/mocap/cmu-mocap'
KEEP=dict(hip='Hips',neck='Neck1',head='Head',shL='LeftArm',elL='LeftForeArm',haL='LeftHand',shR='RightArm',elR='RightForeArm',haR='RightHand',thL='LeftUpLeg',knL='LeftLeg',ftL='LeftFoot',toL='LeftToeBase',thR='RightUpLeg',knR='RightLeg',ftR='RightFoot',toR='RightToeBase',chest='Spine1')
def path(k): return glob.glob(f'{ROOT}/data/*/{k}.bvh')[0]
def load(k,step=2):
    c=f'/tmp/bvh_{k}_{step}.npz'
    if os.path.exists(c): return dict(np.load(c))
    L=open(path(k)).read().split('\n'); names=[];par=[];off=[];chan=[];st=[];i=0;end=False
    while 'MOTION' not in L[i]:
        w=L[i].split()
        if w:
            if w[0] in('ROOT','JOINT'): names.append(w[1]); par.append(st[-1] if st else -1); off.append(None); chan.append([]); st.append(len(names)-1); end=False
            elif w[0]=='End': end=True; st.append(-2)
            elif w[0]=='OFFSET' and st[-1]>=0: off[st[-1]]=[float(v) for v in w[1:4]]
            elif w[0]=='CHANNELS': chan[st[-1]]=w[2:]
            elif w[0]=='}': st.pop()
        i+=1
    n=int(L[i+1].split()[1]); D=np.array([[float(v) for v in l.split()] for l in L[i+3:i+3+n:step] if l.strip()]); T=len(D); G=[];P=[];q=0
    def rot(ax,a):
        a=np.radians(a); c_,s_=np.cos(a),np.sin(a); o=np.zeros((T,3,3)); j={'X':0,'Y':1,'Z':2}[ax]; a_,b_=(j+1)%3,(j+2)%3; o[:,j,j]=1; o[:,a_,a_]=c_; o[:,b_,b_]=c_; o[:,a_,b_]=-s_; o[:,b_,a_]=s_; return o
    for j in range(len(names)):
        t=np.tile(np.array(off[j]),(T,1)); R=np.tile(np.eye(3),(T,1,1))
        for ch in chan[j]:
            v=D[:,q]; q+=1
            if 'position' in ch:
                if par[j]<0: t[:,'XYZ'.index(ch[0])]=v
            else: R=R@rot(ch[0],v)
        if par[j]<0: G.append(R); P.append(t)
        else: G.append(G[par[j]]@R); P.append(P[par[j]]+np.einsum('tij,tj->ti',G[par[j]],t))
    o={k_:P[names.index(v)] for k_,v in KEEP.items()}; o['headR']=np.einsum('tij,j->ti',G[names.index('Head')],np.array([0,1.,0])); o['face']=np.einsum('tij,j->ti',G[names.index('Head')],np.array([0,0,1.])); np.savez(c,**o); return o
def view(o,az):     # azimuth of the camera -> screen x, up, depth (toward the viewer)
    a=np.radians(az); X=np.array([np.cos(a),0,-np.sin(a)]); Z=np.array([np.sin(a),0,np.cos(a)]); return {k:np.stack([v@X,v[...,1],v@Z],-1) for k,v in o.items()}
