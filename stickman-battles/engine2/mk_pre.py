S=open('scene_duel.py').read()
a=S.index("FB=[K(0"); b=S.index("TH,SHN,TOR,UA,FA="); 
R_SRC=open('chor.py').read()
S=S[:a]+R_SRC+S[b:]
c=S.index("def sim():"); d=S.index("def upcloth")
sim=S[c:d]
sim=sim.replace("capes_duel.npy","capes_pre.npy").replace("scene_duel.py","scene_pre.py").replace("out=np.zeros((2,N+1,CL,CW,3),np.float32)","out={}")
sim=sim.replace("if os.path.exists('capes_pre.npy') and os.path.getmtime('capes_pre.npy')>os.path.getmtime('scene_pre.py'): return np.load('capes_pre.npy')","if os.path.exists('capes_pre.pkl') and os.path.getmtime('capes_pre.pkl')>os.path.getmtime('scene_pre.py'): return pickle.load(open('capes_pre.pkl','rb'))")
sim=sim.replace("for w,fire in enumerate((True,False)):\n        for a,b,n in SHOT:\n            sg=1 if fire else -1; pos=None","for (a,b,n) in SHOT:\n        for w,A0 in enumerate(ACT[n]):\n            if not A0['cape']: continue\n            sg=A0['s']; pos=None; out[(n,w)]=np.zeros((b-a+2,CL,CW,3),np.float32)")
sim=sim.replace("J=solve(state(ff,fire),fire)","J=JJ(ff,w)").replace("if f>=a: out[w,int(f)]=pos","if f>=a: out[(n,w)][int(f)-a]=pos; out[(n,w)][int(f)-a+1]=pos")
sim=sim.replace("        out[w,N]=out[w,N-1]\n","").replace("np.save('capes_pre.npy',out)","pickle.dump(out,open('capes_pre.pkl','wb'))")
S=S[:c]+open('wrig.py').read()+sim+S[d:]
S=S.replace("import ctypes,","import pickle, ctypes,",1)
open('scene_pre.py','w').write(S)
D=open('draw_duel.py').read()
D=D.replace("from scene_duel import *","from scene_pre import *"); i=D.index("SEG=["); j=D.index("TM=[];"); D=D[:i]+D[j:]
D=D.replace("NT=NM+13","NT=NM").replace("def armylayer(f,c,bgc):","def armylayer(f,c,bgc,ARMY):")
i=D.index("def lightsat"); j=D.index("def aces"); D=D[:i]+D[j:]
i=D.index("def bursts():"); j=D.index("def rgbadd"); D=D[:i]+open('fxpre.py').read()+D[j:]
D=D.replace("def energy(f,c,fire,pw):","def energy(f,c,ai,pw):\n    fire=ACT[shot(f)[0]][ai]['s']>0").replace("J=solve(state(min(kb,N-1.01),fire),fire); cache[kb]=J","J=JJ(min(kb,N-1.01),ai); cache[kb]=J").replace("rr=random.Random(i*31+(7 if fire else 5))","rr=random.Random(i*31+(7 if fire else 5)+ai*977)").replace("n=int(260*min(2.2,.55+pw))","n=int(260*min(2.2,(.55+pw) if ACT[shot(f)[0]][ai]['k'] in('fk','ik') else .35))")
i=D.index("def frame(i"); j=D.index("    # god rays + sun bloom"); D=D[:i]+open('framepre.py').read()+D[j:]
D=D.replace("bg+=np.minimum(lay,7)+","bg+=np.minimum(lay,7)*1.+",1)
D=D.replace("    if mode=='fight'","    if mode=='ready': sw=1.62+.03*math.sin(t*.2); hp=(0,158+1.5*math.sin(t*.16)); hn=(40,-10); hf=(52,20); fn=(34,0); ff=(-40,0); le=.03\n    elif mode=='charge': p=t*.6; sw=2.2+.2*math.sin(p); hp=(0,152+8*abs(math.sin(p))); hn=(-10+20*math.cos(p),46); hf=(56,20); fn=(math.cos(p)*70,max(0,math.sin(p))*50); ff=(-math.cos(p)*70,max(0,-math.sin(p))*50); le=.38\n    elif mode=='fight'").replace("TM=[]; \n","TM=[]\n")
D=D.replace('br=np.clip(sm-1.7,0,7)','alS=cv2.resize(cv2.dilate(al,np.ones((25,25),np.uint8)),(W//8,H//8),interpolation=cv2.INTER_AREA)[...,None]; br=np.clip(sm-1.7,0,7)*(1-alS)'); D=D.replace('x=x**(1/2.2)','x=np.maximum(x,0)**(1/2.2)')
open('draw_pre.py','w').write(D)
