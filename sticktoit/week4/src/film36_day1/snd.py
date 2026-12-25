import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=35.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.5664; f=glob.glob('/home/claude/neon/phonk/816f*')[0]
def cut(a,d): return np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(a),"-t",str(d+.2),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float)[:int(d*SR)].copy()
# loud part first (18 beats back from the hush), then the hush before the drop, then the drop
C=19.7-16*B; A=cut(90.66-16*B-0-int(round(C/B))*B-32*B,C); Z=cut(90.66-16*B,D-C); P=np.zeros((N,2)); P[:len(A)]=A; P[len(A):len(A)+len(Z)]=Z[:N-len(A)]; r=lambda x:np.sqrt((x**2).mean()); print(C,[round(float(r(P[k*SR:(k+1)*SR])),2) for k in range(35)])
def land(t,k): s.evs([('impact',t,2.2*k),('thud',t,2.2*k)]); s.tone(t,.9,58,22,.38*k,dec=1.6); s.noise(t,t+.7,.14*k,80,1500,.004,.5); [s.ev('click',t+.10+.06*i,.4*k) for i in range(7)]
s.evs([('impact',0.,1.6),('clank',.05,.8),('whoosh',.55,1.4)]); s.noise(.55,1.6,.10,400,3000,.5,.05); land(1.60,1.1)
s.evs([('thud',2.4,.8),('step',3.3,.7),('step',3.7,.7)]); [s.evs([('clank',t,.45),('step',t,.7)]) for t in np.arange(4.25,5.1,.2)]; s.evs([('impact',5.15,1.5),('clank',5.15,1.),('whoosh',5.75,1.6)]); s.noise(5.75,6.7,.12,400,3000,.5,.05)
s.evs([('impact',6.75,1.4),('clank',6.8,.8)]); [s.ev('clank',t,.4) for t in (7.1,7.5,7.9,8.1,8.25,8.4)]; s.evs([('riser',7.4,1.2),('whoosh',8.55,1.8)]); s.noise(8.55,9.95,.16,300,3500,1.2,.02); land(9.95,1.7)
[s.heart(t,1.5) for t in (10.8,11.6,12.4,13.2,14.0,14.7)]; s.ev('impact',11.3,.8); [s.ev('step',t,.45) for t in (13.2,13.6,14.0)]; s.evs([('impact',15.0,1.4),('ding',15.02,.7)]); s.tone(15.0,2.0,220,220,.06,dec=.8); s.tone(15.0,2.0,330,330,.05,dec=.8)
s.evs([('step',17.3,.7),('clank',17.85,1.2),('impact',17.8,1.7),('clank',18.4,.9),('clank',19.1,.9),('riser',18.0,1.8)]); [s.heart(t,1.5) for t in (18.2,18.6,18.95,19.25,19.5)]; s.noise(18.2,19.7,.16,60,900,1.3,.02)
land(19.7,1.7); s.noise(19.7,21.,.2,200,4000,.004,.9); rg=np.random.default_rng(4); [s.ev('step',t,.3+.4*rg.random()) for t in np.sort(rg.uniform(19.8,28.4,110))]; s.noise(19.7,28.5,.07,60,400,.3,.1); [s.evs([('impact',t,1.5),('clank',t,1.0),('ding',t,.7)]) for t in (24.7,25.4,26.1,26.75)]; s.evs([('whoosh',27.9,1.5),('riser',27.1,1.7)])
s.evs([('impact',28.6,2.8),('thud',28.6,2.6),('clank',28.6,1.6)]); s.tone(28.6,1.7,72,22,.44,dec=1.3); s.noise(28.6,30.4,.26,120,5000,.004,1.3); [s.ev('thud',29.2+.17*i,1.0) for i in range(8)]; s.evs([('impact',31.2,1.),('impact',31.9,1.7),('impact',33.0,2.2)]); [s.ev('step',t,.25+.3*(i%4==0)) for i,t in enumerate(np.arange(31.3,34.8,.11))]
[s.ev('whoosh',t-.16,.9) for t in (22.35,23.5,2.35,4.2,6.75,13.0,17.0,22.2,24.6,27.3,31.2)]; s.evs([('impact',3.35,.5),('impact',7.45,.6),('whoosh',10.7,.9),('impact',14.15,.6),('impact',18.45,.7),('whoosh',19.05,1.3),('whoosh',20.75,.7),('impact',28.1,.7),('whoosh',29.75,.9)]);
G=[(0,1.05),(9.9,1.05),(10.05,.8),(15,.9),(19.6,1.),(19.7,1.12),(28.5,1.15),(28.62,.5),(29.5,1.0),(D,1.12)]; T=np.arange(N)/SR; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; P*=.24/r(P[I(20):I(28)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('day1/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(35)])
