import os,pickle,sys; os.chdir('/home/claude/studio/usb2'); sys.path.insert(0,'/home/claude/studio/usb2')
import scene_pre2 as P, scene_film2 as Fm, scene_duel2 as D, numpy as np
def conv(prims,MI): inv={v:k for k,v in MI.items()}; return [(int(p[0]),inv[int(p[1])],[float(x) for x in p[2:24]]+[0]*(24-len(p))) for p in prims]
def pk(J,rig,MI,cape,x,s): 
    d=dict(s=s,prims=conv(rig,MI),cape=None if cape is None else np.array(cape,np.float32),x=float(x))
    for k in('base','tip','hd','sh','wF','wN','d'): d[k]=J[k]
    if 'arrow' in J: d['arrow']=J['arrow']
    return d
out=dict(run={},film={},V={},duel={})
c=P.sim()
for a,A0 in enumerate(P.ACT['R']):
    out['run'][A0['k']]=[pk(P.JJ(f,a),P.rig2(P.JJ(f,a)),P.MI,c[('R',a)][f-92] if ('R',a) in c else None,P.state(f,a)[0],A0['s']) for f in range(103,113)]
for n,t0,t1 in(('V1',124,166),('V2',166,208),('V3',208,244)):
    out['V'][n]=[[pk(P.JJ(f,a),P.rig2(P.JJ(f,a)),P.MI,c[(n,a)][f-t0] if (n,a) in c else None,P.state(f,a)[0],A0['s']) for a,A0 in enumerate(P.ACT[n])] for f in range(t0,t1)]
c=Fm.sim()
for a,b,n in Fm.SHOT: out['film'][n]=[[pk(Fm.JJ(f,q),Fm.rig2(Fm.JJ(f,q)),Fm.MI,c[(n,q)][f-a],Fm.state(f,q)[0],A0['s']) for q,A0 in enumerate(Fm.ACT[n])] for f in range(a,b)]
c=D.sim()
def seq(L):
    o=[]
    for f in L:
        r=[]; j=int(f); u=f-j
        for w,fire in((0,True),(1,False)): st=D.state(f,fire); J=D.solve(st,fire); r.append(pk(J,D.rig(J,fire),D.MI,c[w][j]*(1-u)+c[w][min(j+1,len(c[w])-1)]*u,st[0],1 if fire else -1))
        o.append(r)
    return o
def tl(*S): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in S]; return T
TT=dict(D=tl((37,45,8),(45,54,13),(54,58,30),(58,73,26)),KC=tl((109,115.5,7),(115.5,117.5,7),(117.5,127.5,10),(127.5,130.5,10),(130.5,163,28)),KP1=tl((166,190.9,34)),KP2=tl((191.1,210.9,28)),KR=tl((211,233,22),(233,235,12)))
out['T']=TT
for k,L in TT.items(): out['duel'][k]=seq(L)
pickle.dump(out,open('f3/film2.pkl','wb')); print({k:len(v) for k,v in out['duel'].items()},{k:len(v) for k,v in out['film'].items()})
