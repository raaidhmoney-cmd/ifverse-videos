import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
D=38.4; s=Snd(D); q=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss","46","-i",glob.glob('/home/claude/neon/phonk/72203225*')[0],"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
s.noise(0,.40,.20,500,2600,.03,.1); s.evs([('impact',.0,.7),('clank',.36,1.),('thud',.44,.9)]); s.tone(.03,.36,260,520,.10,dec=.5); s.noise(0,7.7,.03,200,1600,.2,.3)
s.evs([('step',3.65,.5),('step',3.9,.4),('step',5.15,.5),('step',5.45,.4),('pop',5.88,.6),('click',6.15,.8)]); [s.heart(x,1.1) for x in (6.4,7.0,7.5)]
s.evs([('whoosh',7.55,1.),('impact',7.7,1.2)])
for a,z in ((7.7,13.4),(14.8,17.4)): s.noise(a,z,.24,900,9000,.05,.15); s.noise(a,z,.16,60,240,.1,.2)
s.evs([('clank',8.6,.25),('whoosh',10.05,.4),('step',10.75,.3),('thud',11.75,.4),('impact',12.,1.),('impact',13.4,.9)])
[s.ev('step',12+i/2.6*.5*2*.5,.0) for i in range(1)]; [s.evs([('step',x,1.),('thud',x,.45)]) for x in np.arange(12.15,13.4,1/2.6)]; [s.evs([('step',x,.9),('thud',x,.35)]) for x in np.arange(13.55,14.8,1/2.4)]
s.evs([('whoosh',15.05,.9),('impact',15.30,1.5),('thud',15.36,1.4),('clank',15.42,.5)]); [s.heart(x,1.2) for x in (15.7,16.2,16.7)]; s.tone(16.2,.9,60,110,.26,'saw',dec=.3); s.evs([('thud',17.0,.9),('whoosh',16.5,.6)])
s.ev('beep',17.45,.25); s.ev('beep',17.62,.25); s.evs([('whoosh',17.95,.6),('impact',18.22,1.),('thud',18.22,1.2),('click',18.24,.8)])
s.noise(18.9,21.05,.035,3000,8000,.2,.1); s.noise(21.9,23.2,.035,3000,8000,.1,.1); [s.ev('thud',18.9+i/4.2,.32) for i in range(1,17)]; [s.ev('tick',18.95+i*.25,.35) for i in range(17)]; s.evs([('thud',21.35,.7),('whoosh',21.85,.5)]); s.ev('riser',21.8,.7)
[s.evs([('impact',23.46+.30*i,.8),('thud',23.46+.30*i,1.),('click',23.47+.30*i,.8)]) for i in range(6)]
s.evs([('whoosh',25.2,.8)]); [s.evs([('step',x,.9),('thud',x,.3)]) for x in (25.6,26.05,26.45)]; s.evs([('impact',26.7,1.3),('whoosh',26.75,1.),('thud',27.15,1.),('step',27.4,.6)]); s.ev('riser',27.5,.8)
s.evs([('impact',28.9,.9),('clank',29.2,1.),('whoosh',29.2,.8),('thud',29.6,.8),('ding',29.65,.9),('ding',30.2,.6)]); s.noise(29.3,31.2,.05,3000,9000,.4,.5); s.evs([('impact',34.4,1.3),('whoosh',34.3,1.)])
N=s.N; Pm=q[:N].astype(float).copy(); G=[(0,1.),(1.7,1.),(2.,.68),(5.6,.68),(5.9,.9),(7.6,.9),(7.7,1.15),(10.6,1.1),(10.8,.7),(12,.8),(12.02,1.15),(14.9,1.15),(15.3,2.0),(23.2,2.1),(24,1.1),(27.9,1.1),(28.9,1.9),(33.9,1.9),(34.2,1.1),(D,1.1)]; Pm*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; Pm*=.19/np.sqrt((Pm**2).mean()); X=Pm+np.stack([s.S]*2,1)*.42; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(np.sqrt((m[i*SR:(i+1)*SR]**2).mean())),2) for i in range(38)])
