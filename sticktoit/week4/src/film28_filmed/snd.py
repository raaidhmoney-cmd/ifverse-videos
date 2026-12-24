import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=31.0; s=Snd(D); N=s.N; I=lambda t:int(t*SR); f=glob.glob('/home/claude/neon/phonk/a7f71fd9*')[0]; B=.4688
q=lambda ss,n:np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(ss),"-t",str(n),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float)
P=q(75.05-10.0,D+.3)[:N].copy(); h=q(90.04+B*8,5.3); k=I(5.2); P[:k]=h[:k]; lp=sosfilt(butter(4,400,fs=SR,output='sos'),P,axis=0); w=np.interp(np.arange(N)/SR,[0,5.15,5.2,9.95,10.0,24.4,24.45,25.55,25.6,D],[0,0,1,1,0,0,.7,.7,0,0])[:,None]; P=P*(1-w)+lp*w*.9
s.evs([('impact',0,.8)]); [s.ev('clank',t,.35) for t in (.15,.5,.85)]; s.evs([('whoosh',1.05,.6),('thud',1.35,1.5),('clank',1.36,1.),('impact',1.36,1.)]); [s.ev('pop',t,.25+.25*(i%3==0)) for i,t in enumerate(np.arange(.1,2.8,.10))]
for i in range(4): s.evs([('pop',2.9+.5*i,.8),('ding',2.92+.5*i,.35),('impact',2.9+.5*i,.5)])
[s.ev('step',t,.6) for t in np.arange(5.3,7.5,.45)]; [s.ev('click',t,.35) for t in np.arange(5.3,7.5,.17)]; [s.heart(t,1.1) for t in (5.6,6.4,7.2,7.9,8.5)]; [s.ev('tick',t,.6) for t in (7.7,8.2,8.7,9.2,9.7)]; [s.ev('step',t,.6) for t in (7.9,8.25,8.6)]; s.evs([('clank',9.05,.9),('click',9.06,1.)]); s.noise(9.05,10,.03,90,130,.02,.1); s.ev('riser',9.0,1.)
Q=[10+i*4*B for i in range(6)]
for i,c in enumerate(Q[:5]):
    s.evs([('impact',c,1.1 if i==0 else .7),('whoosh',c-.1,.6)]); r=[1.5,2,2,2,2][i]; per=4*B/r; [s.evs([('clank',c+per*(j+.5),.45+.1*i),('whoosh',c+per*(j+.55),.4)]) for j in range(int(r))]; s.ev('tick',c+.1,.6)
E0=Q[5]; s.evs([('impact',E0,1.2),('riser',E0+1.4,1.2),('clank',E0+1.65,.8),('thud',E0+1.65,.8)]); [s.heart(E0+x,1.4) for x in (.4,1.0,1.7,2.2,2.7,3.2)]; s.evs([('impact',E0+3.95,1.3),('whoosh',E0+3.6,.6)]); E1=E0+4.7; s.evs([('clank',E1+.36,1.8),('impact',E1+.37,1.8),('thud',E1+.38,1.6)])
E2=E1+1.5; s.evs([('whoosh',E2+.1,.5),('clank',E2+.43,1.),('thud',E2+.45,1.2)]); [s.ev('pop',t,.25+.25*(i%3==0)) for i,t in enumerate(np.arange(E2+.1,E2+2.2,.10))]; [s.ev('step',E2+2+x,.8) for x in (.1,.4,.7)]; s.evs([('impact',E2+3.0,1.),('clank',E2+3.0,.8),('whoosh',E2+3.35,.6),('impact',E2+4.15,1.5)])
G=[(0,1.05),(5.2,1.15),(9.9,1.1),(10,1.1),(D,1.1)]; P*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.23/r(P[I(10.2):I(22)]); X=P+np.stack([s.S]*2,1)*.42; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.06*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('bench/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(31)])
