# collects character primitives and capes from the choreography files, as plain data
import os, pickle, sys; os.chdir('/home/claude/studio/usb2'); sys.path.insert(0,'/home/claude/studio/usb2')
import scene_pre as P, numpy as np
inv={v:k for k,v in P.MI.items()}
def conv(prims): return [(int(p[0]),inv[int(p[1])],[float(x) for x in p[2:24]]+[0]*(24-len(p))) for p in prims]
out={}; caps=P.sim(); GY=P.GY
def grab(name,f,a,x0=None):
    n,l,t0,t1=P.shot(f); J=P.JJ(f,a); k=P.ACT[n][a]['k']; c=caps.get((n,a)); g=None
    if c is not None: j=int(f)-t0; g=c[j]
    x=x0 if x0 is not None else P.state(f,a)[0]; out[name]=dict(k=k,s=P.ACT[n][a]['s'],prims=conv(P.rig2(J)),cape=None if g is None else np.array(g),x=float(x),base=J['base'],tip=J['tip'])
W={'axe':0,'archer':1,'spear':2,'twin':3,'hammer':4,'shield':5,'fk':6,'ik':7}
for k,a in W.items(): grab(k,24,a)
grab('fk_k',60,0); grab('ik_k',88,0)
for i,(f,a) in enumerate(((139,0),(139,1),(192.5,0),(192.5,1),(224.5,1),(212,0),(110,4),(110,5),(110,2),(110,3),(110,0))): 
    n=P.shot(f)[0]; grab('b_'+P.ACT[n][a]['k']+('_r' if n=='R' else ''),f,a)
import scene_duel as D
inv={v:k for k,v in D.MI.items()}; cd=D.sim()
for f in(56,130,232.2):
    for w,fire in((0,True),(1,False)):
        st=D.state(f,fire); J=D.solve(st,fire); out[f'd{int(f)}_{"fk" if fire else "ik"}']=dict(k='fk' if fire else 'ik',s=1 if fire else -1,prims=conv(D.rig(J,fire)),cape=np.array(cd[w][int(f)]),x=float(st[0]),base=J['base'],tip=J['tip'])
pickle.dump(out,open('/home/claude/studio/usb2/f3/prims.pkl','wb')); print(list(out),[len(v['prims']) for v in out.values()])
