import os, pickle, sys; os.chdir('/home/claude/studio/usb2'); sys.path.insert(0,'/home/claude/studio/usb2')
import scene_pre as P, scene_film as Fm, scene_duel as D, numpy as np
def conv(prims,MI): inv={v:k for k,v in MI.items()}; return [(int(p[0]),inv[int(p[1])],[float(x) for x in p[2:24]]+[0]*(24-len(p))) for p in prims]
out=dict(run={},idle={},A=[],B=[],D=[])
caps=P.sim()
for a,A0 in enumerate(P.ACT['R']):
    L=[]
    for f in range(103,113): J=P.JJ(f,a); g=caps.get(('R',a)); L.append(dict(s=A0['s'],prims=conv(P.rig2(J),P.MI),cape=None if g is None else np.array(g[f-92]),x=float(P.state(f,a)[0])))
    out['run'][A0['k']]=L
for k,a in dict(axe=0,archer=1,spear=2,twin=3,hammer=4,shield=5).items(): J=P.JJ(24,a); g=caps.get(('W',a)); out['idle'][k]=dict(s=P.ACT['W'][a]['s'],prims=conv(P.rig2(J),P.MI),cape=None if g is None else np.array(g[24]),x=float(P.state(24,a)[0]))
cf=Fm.sim()
def pack(J,rig,MI,cape,x,s): return dict(s=s,prims=conv(rig,MI),cape=np.array(cape),x=float(x),base=J['base'],tip=J['tip'])
for f in range(Fm.N):
    n,l,t0,t1=Fm.shot(f); r=[]
    for a in(0,1): J=Fm.JJ(f,a); r.append(pack(J,Fm.rig2(J),Fm.MI,cf[(n,a)][l],Fm.state(f,a)[0],1 if a==0 else -1))
    out[n].append(r)
cd=D.sim(); T=[]
for a,b,n in((0,9,13),(9,13,30),(13,28,26)): T+=[a+(b-a)*i/n for i in range(n)]
for l in T:
    f=45+l; r=[]
    for w,fire in((0,True),(1,False)): st=D.state(f,fire); J=D.solve(st,fire); j=int(f); u=f-j; r.append(pack(J,D.rig(J,fire),D.MI,cd[w][j]*(1-u)+cd[w][j+1]*u,st[0],1 if fire else -1))
    out['D'].append(r)
out['T']=T; pickle.dump(out,open('/home/claude/studio/usb2/f3/film.pkl','wb')); print(len(out['A']),len(out['B']),len(out['D']))
