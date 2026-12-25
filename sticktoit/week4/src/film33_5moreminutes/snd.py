import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=35.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.4688; f=glob.glob('/home/claude/neon/phonk/a7f71fd9*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(75.05-19.7),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
def slam(t,k): s.evs([('whoosh',t-.34,1.*k),('impact',t,2.0*k),('thud',t,2.0*k)]); s.tone(t,.9,60,24,.36*k,dec=1.6); s.noise(t,t+.8,.13*k,80,1200,.004,.5); [s.ev('click',t+.12+.06*i,.35*k) for i in range(6)]
def ring(t0,t1,g):
    for t in np.arange(t0,t1,.062): s.tone(t,.06,2093,2093,g,dec=20); s.tone(t+.02,.05,2637,2637,g*.7,dec=20)
ring(0,.60,.11); slam(.62,1.1); s.noise(.8,2.3,.05,300,1500,.2,.6); s.ev('impact',1.0,.8)
[s.ev('click',t,.5+.3*(i%2)) for i,t in enumerate(np.arange(2.35,4.4,.12))]; slam(2.95,.75); s.ev('impact',2.3,1.); s.evs([('impact',4.4,.9)]); slam(5.05,1.25); s.ev('impact',5.35,.8)
s.ev('impact',6.5,.9); [s.evs([('thud',t,1.5),('impact',t,1.0),('clank',t+.03,.35)]) for t in (6.95,7.35,7.75,8.15)]; s.evs([('riser',8.75,1.5)]); slam(9.95,1.6); s.ev('clank',9.97,1.2)
[s.heart(t,1.7) for t in (10.7,11.5,12.2,13.0,13.8,14.6,15.2,15.7,16.5,16.9,17.5,17.9,18.4,18.7,19.0,19.25,19.5)]; slam(12.45,.8); s.noise(12.3,14.9,.07,120,700,.6,.6)
for i,t in enumerate((16.0,17.1,18.1)): s.evs([('thud',t,1.6+.4*i),('impact',t,1.2+.4*i),('clank',t,.4+.15*i)]); s.tone(t,.6,82,34,.26+.05*i,dec=2.4); [s.ev('click',t+.08+.06*j,.5) for j in range(7)]
s.evs([('impact',18.85,1.6),('riser',18.1,1.7)]); s.noise(18.2,19.7,.16,60,900,1.3,.02)
slam(19.7,1.6); s.noise(19.7,21.0,.22,200,3000,.004,1.); s.tone(20.2,1.6,56,34,.22,'saw',dec=.8); slam(22.65,1.4); [s.ev('step',t,1.) for t in np.arange(23.75,27.0,.21)]; s.evs([('whoosh',27.0,1.3),('riser',27.1,1.5)])
s.evs([('impact',28.6,2.7),('thud',28.6,2.4),('clank',28.6,2.0),('clank',28.7,1.4),('ding',28.6,1.6),('ding',28.75,1.2)]); s.tone(28.6,1.6,72,24,.42,dec=1.4); ring(28.65,30.6,.085); s.tone(28.9,1.6,52,28,.22,'saw',dec=.8); s.evs([('thud',29.5,1.6),('impact',30.5,1.4)]); s.noise(29.4,30.7,.18,50,800,.2,.6)
s.evs([('impact',30.7,1.0),('impact',32.1,2.0)]); [s.ev('step',t,.2+.25*(i%4==0)) for i,t in enumerate(np.arange(31.0,34.8,.11))]
[s.ev('whoosh',t-.16,.9) for t in (2.3,4.4,6.5,14.9,21.9,23.7,26.3)]; s.evs([('whoosh',.12,1.2),('whoosh',3.6,1.),('ding',4.0,.5),('whoosh',8.0,1.),('impact',11.25,.6),('impact',14.05,.8),('impact',20.4,.8),('whoosh',21.1,.7),('whoosh',24.5,.8),('whoosh',30.0,1.)]); T=np.arange(N)/SR; lp=sosfilt(butter(4,380,fs=SR,output='sos'),P,axis=0); w=np.interp(T,[0,9.95,10.05,19.68,19.7,D],[0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w
G=[(0,1.05),(9.9,1.1),(10.05,.60),(15.5,.60),(18.9,.8),(19.68,.9),(19.7,1.12),(28.5,1.15),(28.62,.45),(29.6,1.0),(D,1.12)]; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.24/r(P[I(20):I(28)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('bed/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(35)])
