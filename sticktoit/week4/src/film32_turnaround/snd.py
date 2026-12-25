import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=35.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.4688; f=glob.glob('/home/claude/neon/phonk/406091*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(39.37-19.7),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
def slam(t,k): s.evs([('whoosh',t-.32,.9*k),('impact',t,2.0*k),('thud',t,1.9*k),('clank',t+.02,.9*k)]); s.tone(t,.9,66,26,.34*k,dec=1.6)
def roar(t,d,g): s.tone(t,d,58,34,g,'saw',dec=.7); s.tone(t,d,87,49,g*.6,'saw',dec=.7); s.noise(t,t+d,g*.7,60,700,.10,.6)
# a stampede
rg=np.random.default_rng(4); [s.ev('step',t,.35+.3*rg.random()) for t in np.sort(rg.uniform(0,8.0,95))]; [s.ev('step',t,.8) for t in np.arange(.05,7.0,.17*1.7)]
s.evs([('impact',0.,1.2),('impact',2.4,1.0),('impact',4.4,1.0),('impact',6.3,1.0)])
for i,t in enumerate((3.0,5.0,6.95)): s.evs([('whoosh',t,.7),('clank',t+.52,1.3+.2*i),('thud',t+.52,1.5+.2*i),('clank',t+.80,.6)]); s.tone(t+.52,.7,90-14*i,40,.24,dec=2.2)
s.ev('thud',7.55,1.1); [s.heart(t,1.3) for t in (8.3,8.95,9.6,10.0)]; s.tone(8.2,2.0,1320,1320,.035,dec=.3); s.tone(8.2,2.0,1760,1760,.025,dec=.3); s.ev('riser',9.0,1.3)
slam(10.3,1.0); roar(10.5,3.2,.26); s.evs([('impact',11.6,1.4),('impact',12.15,1.3)]); s.noise(10.4,14.0,.10,50,350,.8,.8)
s.noise(14.0,17.1,.05,900,5000,.8,.4); s.tone(14.6,2.5,1320,1320,.03,dec=.3); [s.heart(t,1.4) for t in (14.2,15.0,15.8,16.6,17.3,17.9,18.4,18.8,19.15,19.45)]; s.evs([('impact',18.45,1.6),('thud',18.45,1.5),('riser',18.0,1.6)]); s.noise(18.0,19.7,.16,60,900,1.4,.02)
for k in range(8): slam(19.7+2*k*B,1.15 if k==0 else .72)
roar(19.8,2.6,.18); [s.ev('step',t,.9) for t in np.arange(19.9,27.7,.23)]
for i,t in enumerate((23.02,24.47,25.87)): s.evs([('ding',t,.9),('clank',t,.8),('impact',t,1.2)]); s.tone(t,.6,220*2**(i/3),440*2**(i/3),.10,dec=3)
s.evs([('whoosh',27.75,1.2),('riser',27.2,1.5),('impact',28.6,2.6),('thud',28.6,2.4),('clank',28.6,1.8),('clank',28.72,1.2),('ding',28.65,1.)]); s.noise(28.6,30.0,.24,1800,9000,.004,1.2); s.tone(28.6,1.6,72,24,.42,dec=1.4); [s.ev('click',28.8+.07*i,.6) for i in range(12)]
roar(28.9,1.2,.20); slam(29.85,1.5); s.noise(29.85,31.4,.22,50,900,.01,1.2); s.evs([('impact',30.6,1.0),('impact',32.1,1.7)]); [s.ev('step',t,.22+.25*(i%4==0)) for i,t in enumerate(np.arange(31.2,34.8,.11))]
[s.ev('whoosh',t-.16,.9) for t in (2.4,4.4,6.3,8.2,14.0,17.1,22.4,23.85,25.25,26.7)]; s.evs([('whoosh',.05,1.2),('riser',.0,.5),('impact',.95,.7),('impact',3.55,.6),('impact',5.62,.6),('whoosh',7.5,1.),('thud',11.62,1.3),('impact',14.9,.6),('impact',16.45,.7),('whoosh',18.85,1.2),('whoosh',28.25,1.2),('thud',29.4,.9)]);
G=[(0,1.1),(8.1,1.1),(8.3,.7),(10.25,.8),(10.35,.75),(18.3,.95),(18.45,.6),(19.66,.9),(19.7,1.12),(28.5,1.15),(28.62,.45),(29.8,1.0),(D,1.12)]; T=np.arange(N)/SR; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.24/r(P[I(20):I(28)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('lure/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(35)])
