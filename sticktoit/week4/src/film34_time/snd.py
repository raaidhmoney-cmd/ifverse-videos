import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=35.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.4; f=glob.glob('/home/claude/neon/phonk/f0498*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(70.45-19.7),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy(); print(len(P)/SR)
if len(P)<N: P=np.vstack([P,np.zeros((N-len(P),2))])
def crush(t,k=1.): s.evs([('impact',t,2.3*k),('thud',t,2.2*k),('clank',t+.01,1.*k)]); s.tone(t,.9,62,24,.36*k,dec=1.6); s.noise(t,t+.8,.18*k,100,2500,.004,.5); [s.ev('click',t+.08+.05*i,.5*k) for i in range(9)]
# the wheel: a rumble that comes nearer, a knock for every bar on the tread
s.noise(0,27.6,.13,30,220,.05,.3); [s.ev('thud',t,.55) for t in np.arange(.1,27.5,2*np.pi*6/14/4.4)]
[s.ev('step',t,.55) for t in np.arange(.05,31.0,.2)]; s.evs([('impact',0.,1.8),('thud',0.,1.6),('impact',2.4,1.)])
s.evs([('step',2.95,.8),('click',3.2,.7),('click',3.5,.6),('click',3.9,.6),('riser',3.6,1.4)]); crush(4.62)
s.evs([('impact',4.74,.6),('whoosh',5.4,1.1),('whoosh',6.6,.9),('impact',8.3,1.0),('whoosh',8.6,1.0),('whoosh',9.4,.9)]); s.noise(8.3,10.6,.06,1500,7000,.2,.3)
[s.heart(t,1.) for t in (11.2,11.9,12.5,12.9)]; s.ev('riser',12.3,1.4); crush(13.35,1.05); [s.heart(t,1.5) for t in (14.0,14.7,15.4,16.1,16.8,17.4,17.9,18.3,18.6)]; s.evs([('thud',17.55,1.2),('riser',18.0,1.5)]); crush(19.05,1.1)
s.evs([('impact',19.7,2.3),('thud',19.7,2.)]); s.noise(19.7,20.9,.2,100,2500,.004,.8)
for j in (20.15,21.75,23.35): s.evs([('whoosh',j,1.1),('impact',j+.72,1.3),('thud',j+.72,1.3),('clank',j-.5,.5)]); s.noise(j-.75,j+.2,.12,80,1500,.02,.4)
s.evs([('riser',25.4,1.6),('whoosh',27.0,1.5),('thud',27.0,1.5),('impact',27.55,1.6),('clank',27.6,1.4)]); s.noise(27.55,29.0,.22,40,500,.02,.9); s.tone(27.6,1.8,70,22,.36,dec=1.0)
s.evs([('impact',28.7,2.4),('thud',28.7,2.2),('ding',28.72,.9),('impact',29.6,2.0),('clank',29.6,1.4)]); s.tone(29.6,1.2,50,22,.30,dec=1.4); s.evs([('riser',29.4,1.3),('impact',31.0,1.4),('impact',31.9,1.4),('impact',32.9,1.7)]); [s.ev('step',t,.6) for t in np.arange(31.0,34.8,.2)]
[s.ev('whoosh',t-.16,.9) for t in (2.4,8.3,10.6,16.6,22.2,27.0)]; s.evs([('whoosh',.10,1.3),('impact',3.1,.5),('impact',11.6,.5),('whoosh',12.2,.7),('impact',13.47,.6),('impact',17.62,.6),('whoosh',20.1,.8),('whoosh',23.2,.8),('impact',24.6,.6),('whoosh',29.25,1.)]);
G=[(0,1.1),(13.3,1.1),(13.5,.75),(19.0,.95),(19.1,.45),(19.68,.7),(19.7,1.12),(27.0,1.15),(27.6,.8),(28.68,.8),(28.7,1.12),(D,1.12)]; T=np.arange(N)/SR; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); print([round(float(r(P[k*SR:(k+1)*SR])),2) for k in range(35)]); P*=.24/r(P[I(20):I(27)]); X=P+np.stack([s.S]*2,1)*.42; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('wheel/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(35)])
