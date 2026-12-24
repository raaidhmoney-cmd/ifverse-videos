import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=31.6; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.4688; f=glob.glob('/home/claude/neon/phonk/de28*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss","96.4","-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
r=lambda x:np.sqrt((x**2).mean()); P[I(5.2):I(8.2)]*=1.0
h=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss","112.0","-t","3.3","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float); P[:I(3.1)]=h[:I(3.1)]
for h_ in (.30,1.0,1.7,2.4): s.evs([('whoosh',h_-.28,.8),('clank',h_,1.5),('impact',h_,1.4),('thud',h_,1.6)])
s.noise(0,3.1,.05,400,2500,.05,.2); s.evs([('clank',3.85,.9),('click',3.85,1.),('impact',3.85,.5)]); [s.heart(t,1.2) for t in (4.1,4.7,5.3,5.9,6.4)]; s.tone(5.9,.9,60,100,.10,'saw',dec=.5); s.evs([('thud',6.9,1.6),('clank',6.9,1.)]); s.ev('riser',6.5,1.)
Q=[7.5+i*4*B for i in range(6)]; [s.evs([('impact',c,1.2 if i==0 else .8),('whoosh',c-.1,.6)]) for i,c in enumerate(Q[:5])]
s.evs([('thud',Q[0]+.3,.7),('whoosh',Q[0]+.9,.7),('clank',Q[1]+.15,.8),('whoosh',Q[1]+.4,.7),('clank',Q[1]+1.1,.8),('step',Q[2]+.3,.7),('step',Q[2]+.8,.7),('step',Q[2]+1.3,.7),('clank',Q[3]+.12,.8),('whoosh',Q[3]+.6,.6),('clank',Q[3]+1.32,1.8),('thud',Q[3]+1.32,1.8),('impact',Q[3]+1.33,1.3),('clank',Q[4]+.08,.9),('whoosh',Q[4]+.45,.7),('clank',Q[4]+.8,.9),('whoosh',Q[4]+1.0,.9),('impact',Q[4]+1.42,1.)])
E0=Q[5]; s.noise(E0,E0+15,.03,500,3000,.2,.3); s.evs([('impact',E0,1.),('clank',E0+.25,.6),('clank',E0+1.45,1.2),('thud',E0+1.45,1.4),('whoosh',E0+2.45,.5),('pop',E0+2.75,.7)]); [s.ev('step',E0+2.6+i*.33,.7) for i in range(4)]; s.evs([('clank',E0+4.6,.5),('click',E0+4.62,.8)]); [s.ev('pop',t,.25+.2*(i%3==0)) for i,t in enumerate(np.arange(E0+2.8,E0+4.2,.1))]
E1=E0+5.; [s.heart(E1+x,1.4) for x in (.1,.6)]; s.evs([('clank',E1+.95,.9),('whoosh',E1+1.2,.8),('clank',E1+2.2,1.),('thud',E1+2.2,.8),('riser',E1+2.6,1.2),('whoosh',E1+3.6,1.),('impact',E1+4.2,1.8),('ding',E1+4.25,.9)]); [s.heart(E1+x,1.4) for x in (2.5,2.9,3.3)]; s.noise(E1+4.2,D,.13,700,5000,.15,1.5)
E2=E1+6.; s.evs([('impact',E2+.22,1.9),('clank',E2+.22,1.8),('thud',E2+.24,1.8),('clank',E2+.4,.8),('click',E2+.55,.8)]); [s.ev('step',E2+x,.6) for x in (1.6,2.0,2.4)]; s.evs([('impact',29.0,1.2),('impact',29.7,1.5)])
lp=sosfilt(butter(4,420,fs=SR,output='sos'),P,axis=0); w=np.interp(np.arange(N)/SR,[0,3.1,3.15,7.45,7.5,D],[0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w; P[:I(3.1)]*=.23/r(P[:I(3.1)]); P[I(3.1):I(7.5)]*=.13/max(1e-6,r(P[I(3.1):I(7.5)])); P[I(7.5):]*=.24/r(P[I(9):I(28)])
X=P+np.stack([s.S]*2,1)*.42; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.10*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('stage/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(31)])
