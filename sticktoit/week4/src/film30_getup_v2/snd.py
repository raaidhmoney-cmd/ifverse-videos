import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=33.6; s=Snd(D); N=s.N; I=lambda t:int(t*SR); BT=.4688; f=glob.glob('/home/claude/neon/phonk/a7f71fd9*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(75.05-15.0),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
def slam(t,k): 
    s.evs([('whoosh',t-.42,1.*k),('impact',t,2.*k),('thud',t,2.*k),('thud',t+.05,1.4*k),('clank',t+.02,.5*k)]); s.tone(t,1.2,62,26,.34*k,'sine',dec=.9); s.noise(t,t+1.3,.16*k,60,900,.005,.8); [s.ev('click',t+.12+.09*i,.45*k) for i in range(8)]
s.noise(0,24.4,.05,1500,8000,.05,.4); s.tone(0,.7,48,40,.30,'saw',dec=.6); slam(.62,1.); slam(6.55,1.15); slam(11.15,1.3)
[s.heart(t,1.4) for t in (3.0,3.6,4.2,7.6,8.15,8.7,9.25,10.0,10.5,11.95,12.6,13.2,13.75,14.3,14.7)]; s.tone(3.15,1.0,52,44,.22,'saw',dec=.7); s.tone(7.35,1.1,54,42,.26,'saw',dec=.7); s.tone(12.45,1.2,56,40,.24,'saw',dec=.7); s.evs([('step',4.75,.8),('step',5.1,.8),('step',9.1,.8),('step',9.5,.8),('thud',8.45,.7)]); s.evs([('riser',5.6,.9),('riser',10.2,1.),('riser',13.4,1.5),('impact',14.1,.8)])
for i in range(8):
    t=15+i*BT; s.evs([('impact',t,1.0+.08*i),('thud',t,1.2),('clank',t+.03,.5+.05*i),('click',t+.08,.9),('click',t+.16,.7)]); s.noise(t,t+.3,.07,300,3000,.01,.2)
s.evs([('riser',19.6,1.6),('impact',18.75,1.2)]); s.noise(18.8,21.5,.10,200,2500,1.5,.05); s.evs([('impact',21.56,2.6),('thud',21.56,2.4),('clank',21.58,1.2),('impact',21.68,1.6),('thud',22.0,1.4),('impact',23.0,1.4),('thud',23.3,1.6),('thud',23.7,1.4)]); s.tone(21.56,2.0,70,24,.42,'sine',dec=1.3); s.noise(21.56,24.4,.20,60,1800,.005,1.5); s.noise(22.6,24.6,.16,50,500,.4,.5); s.ev('ding',24.42,.6); s.noise(25.0,30.0,.09,120,900,1.2,1.0); [s.ev('step',t,.30+.25*(i%3==0)) for i,t in enumerate(np.arange(25.1,29.8,.085))]; [s.ev('step',t,.8) for t in np.arange(30.1,33.4,.5)]; slam(30.55,.8)
lp=sosfilt(butter(4,300,fs=SR,output='sos'),P,axis=0); T=np.arange(N)/SR; w=np.interp(T,[0,11.15,11.2,14.95,15.0,D],[0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w
[s.ev('whoosh',t-.16,.9) for t in (2.5,4.9,24.4)]; s.evs([('impact',1.25,.5),('whoosh',1.18,.7)]); s.evs([('impact',0.,1.3),('whoosh',.10,1.4),('impact',3.45,.5),('impact',9.7,.8),('impact',14.2,.6),('impact',17.75,.6),('impact',19.85,.8),('whoosh',20.9,1.2),('impact',22.55,.6),('whoosh',26.3,1.)]);
G=[(0,1.),(.58,1.),(.64,.55),(1.1,1.),(6.5,1.),(6.57,.5),(7.1,.95),(11.1,1.),(11.2,1.3),(14.9,1.5),(15,1.15),(21.5,1.2),(21.6,.45),(22.4,1.1),(D,1.15)]; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.235/r(P[I(15.2):I(21)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.15)/np.tanh(1.15); e=int(.08*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('getup2/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(33)])
