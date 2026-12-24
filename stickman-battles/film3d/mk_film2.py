S=open('scene_duel.py').read()
a=S.index("FB=[K(0"); b=S.index("TH,SHN,TOR,UA,FA="); 
R_SRC=open('f3/chor2.py').read()
S=S[:a]+R_SRC+S[b:]
c=S.index("def sim():"); d=S.index("def upcloth")
sim=S[c:d]
sim=sim.replace("capes_duel.npy","capes_film2.npy").replace("scene_duel.py","scene_film2.py").replace("out=np.zeros((2,N+1,CL,CW,3),np.float32)","out={}")
sim=sim.replace("if os.path.exists('capes_film2.npy') and os.path.getmtime('capes_film2.npy')>os.path.getmtime('scene_film2.py'): return np.load('capes_film2.npy')","if os.path.exists('capes_film2.pkl') and os.path.getmtime('capes_film2.pkl')>os.path.getmtime('scene_film2.py'): return pickle.load(open('capes_film2.pkl','rb'))")
sim=sim.replace("for w,fire in enumerate((True,False)):\n        for a,b,n in SHOT:\n            sg=1 if fire else -1; pos=None","for (a,b,n) in SHOT:\n        for w,A0 in enumerate(ACT[n]):\n            if not A0['cape']: continue\n            sg=A0['s']; pos=None; out[(n,w)]=np.zeros((b-a+2,CL,CW,3),np.float32)")
sim=sim.replace("J=solve(state(ff,fire),fire)","J=JJ(ff,w)").replace("if f>=a: out[w,int(f)]=pos","if f>=a: out[(n,w)][int(f)-a]=pos; out[(n,w)][int(f)-a+1]=pos")
sim=sim.replace("        out[w,N]=out[w,N-1]\n","").replace("np.save('capes_film2.npy',out)","pickle.dump(out,open('capes_film2.pkl','wb'))")
S=S[:c]+open('wrig.py').read()+sim+S[d:]
S=S.replace("import ctypes,","import pickle, ctypes,",1)
open('scene_film2.py','w').write(S)
