import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=62.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.5664; f=glob.glob('/home/claude/neon/phonk/816f*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(90.66-36),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
def hit(t,k,m=1.): 
    s.evs([('whoosh',t-.35,.8*k),('impact',t,1.7*k),('thud',t,1.8*k),('clank',t+.02,.6*k)]); s.tone(t,.9,64,28,.28*k,dec=1.5); s.noise(t,t+.9,.12*k,80,1200,.005,.6); [s.ev('click',t+.1+.07*i,.4*k) for i in range(6)]
s.noise(0,26,.045,1500,8000,.05,.4); s.noise(33,52.6,.045,1500,8000,.3,.4); hit(.62,1.); [s.ev('step',t,.6) for t in np.arange(1.2,3.2,.5)]
for a,z,d in ((3.2,4.95,.42),(4.95,6.65,.56),(6.65,8.3,.78)): s.ev('impact',a,.5); [s.ev('step',t,.7) for t in np.arange(a+.1,z,d)]
s.evs([('thud',8.95,.9),('step',9.6,.7),('impact',9.95,.6)]); [s.heart(t,1.) for t in (9.0,9.8,10.6,11.2)]; [s.ev('step',t,.6) for t in np.arange(11.7,17.2,.30)]; s.evs([('impact',11.6,.7),('riser',15.6,1.4)]); s.tone(13.2,1.3,54,44,.24,'saw',dec=.6); hit(17.72,1.35)
[s.evs([('thud',17.8+h,1.3-.12*i),('step',17.85+h,.6)]) for i,h in enumerate((.42,.84,1.26,1.68,2.1,2.75))]; [s.heart(t,1.4) for t in (21.2,22.0,22.8,23.6,24.4,25.2)]; s.ev('step',23.7,.35)
s.evs([('ding',26.02,.5)]); [s.ev('step',t,.55) for t in np.arange(26.1,33,.62)]; [hit(t,k) for t,k in ((27.05,.75),(28.85,.9),(30.75,1.1))]; [s.heart(t,1.3) for t in (31.4,32.1,32.7,33.3,34.0,34.6,35.2,35.6)]; s.evs([('riser',34.2,1.5),('step',33.7,.6),('thud',34.8,.7)])
s.evs([('impact',36.0,1.8),('thud',36.0,1.6)]); [s.ev('step',t,.8) for t in np.arange(36.1,45.9,B/2)]; [s.evs([('impact',36+i*2*B,.6)]) for i in range(1,9)]; hit(41.9,1.1); hit(44.15,1.3); s.noise(46.0,48.7,.16,40,500,2.0,.02); s.ev('riser',46.6,1.4); hit(48.7,1.4); [s.evs([('thud',48.95+i*.25,1.1),('click',49.0+i*.25,1.)]) for i in range(4)]; s.evs([('impact',49.1,1.),('riser',48.6,1.4)])
s.evs([('impact',50.1,2.6),('thud',50.1,2.4),('clank',50.12,1.2),('impact',50.25,1.5),('thud',51.2,1.5),('thud',51.8,1.5)]); s.tone(50.1,2.,70,24,.42,dec=1.3); s.noise(50.1,52.9,.20,60,1800,.005,1.5); s.evs([('ding',52.62,.7),('impact',57.1,.9),('impact',59.4,1.8)]); [s.ev('step',t,.5) for t in np.arange(52.8,56.3,.5)]; s.noise(56.4,61.6,.09,120,900,.6,.6); [s.ev('step',t,.22+.2*(i%3==0)) for i,t in enumerate(np.arange(56.5,61.5,.09))]
[s.ev('whoosh',t-.16,.9) for t in (4.95,6.65,11.6,43.75,45.9)]; [s.evs([('impact',t,.45),('whoosh',t-.1,.5)]) for t in (1.95,4.05,5.75,7.35,9.55,10.6,12.35,14.65,15.4,16.75,28.15,34.85,38.95,40.0,41.25,45.2,46.55,50.95,53.7)]; s.evs([('impact',13.2,.9),('impact',43.2,.9)]);
T=np.arange(N)/SR; lp=sosfilt(butter(4,420,fs=SR,output='sos'),P,axis=0); w=np.interp(T,[0,17.75,17.8,35.95,36,D],[0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w
G=[(0,1.),(8.3,1.),(8.6,.75),(11.5,.75),(11.6,1.),(17.7,1.),(17.8,.55),(26,.6),(33,.9),(35.9,1.1),(36,1.1),(48.7,1.1),(50.05,1.2),(50.15,.5),(51.2,1.1),(D,1.1)]; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.23/r(P[I(36.2):I(48)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('carry/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(61)])
