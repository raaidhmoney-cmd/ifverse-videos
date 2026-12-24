import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=40.6; s=Snd(D); N=s.N
f=[x for x in glob.glob('/home/claude/neon/phonk/*') if 'a7f71fd9' in x][0]
q=lambda ss,n:np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(ss),"-t",str(n),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float)
A=q(90.04,18.8); B=q(64.25,D-18.8+.2); P=np.zeros((N,2)); i=int(18.8*SR); P[:min(i,len(A))]=A[:i]; b=B[:N-i].copy(); m=int((29.6-18.8)*SR); b[:m]=sosfilt(butter(4,480,fs=SR,output='sos'),b[:m],axis=0)*1.15; P[i:i+len(b)]=b
s.evs([('impact',0,.6),('step',.15,.6),('clank',.42,1.3),('thud',.44,.9),('thud',.8,.5),('clank',1.4,.5),('pop',2.1,.5),('whoosh',2.55,1.),('clank',3.1,1.2),('thud',3.12,.9),('whoosh',2.9,.6),('ding',3.4,.9),('click',3.7,.6)])
[s.ev('click',x,.55) for x in np.arange(4.6,6.2,.22)]; s.evs([('clank',6.32,1.2),('thud',6.42,1.),('impact',6.42,.5)]); [s.ev('click',x,.5) for x in np.arange(7.4,7.9,.16)]; s.evs([('ding',8.2,.6),('whoosh',8.25,.5)])
s.evs([('whoosh',9.5,.8),('impact',9.6,.8),('clank',9.96,1.3),('thud',9.98,.8),('whoosh',11.05,1.),('clank',11.6,1.2),('whoosh',11.4,.6),('ding',11.95,.9)]); [s.ev('click',x,.6) for x in np.arange(10.9,12.4,.14)]; s.evs([('ding',13.0,.6),('whoosh',13.1,.5),('clank',11.37,1.1),('thud',11.47,1.1),('pop',11.75,.7),('impact',11.75,.6),('pop',6.75,.7),('impact',6.75,.6)])
s.evs([('whoosh',14.9,.8),('impact',15.0,.9),('pop',15.3,.5),('ding',16.15,1.),('clank',16.17,.4)]); [s.ev('click',x,.6) for x in np.arange(15.1,17.3,.13)]
s.noise(17.4,D-.05,.075,1800,9000,.1,.15); s.tone(17.4,1.3,95,120,.16,'saw',dec=1.); s.tone(18.7,.55,110,34,.24,'saw',dec=.6); s.evs([('whoosh',17.4,1.),('impact',17.4,1.),('thud',18.75,.8),('clank',18.95,.6),('thud',19.3,.6)]); s.noise(18.8,29.4,.05,3000,8000,.3,.3)
[s.evs([('step',x,.6)]) for x in (19.85,20.1,20.35)]; s.evs([('clank',20.72,.6),('thud',21.1,.6),('beep',21.45,.3),('beep',22.0,.3),('beep',22.55,.3)]); [s.heart(x,1.) for x in (22.1,22.7,23.3)]
s.tone(23.2,2.0,60,48,.16,'saw',dec=1.); s.evs([('whoosh',23.3,.9),('impact',23.5,.7),('thud',24.6,.6)]); s.noise(24.2,24.7,.10,900,5000,.05,.3)
[s.ev('step',x,.8) for x in np.arange(25.55,26.9,.34)]; [s.evs([('click',x,.8)]) for x in np.arange(27.65,29.2,.15)]; s.ev('riser',28.6,.8); s.evs([('clank',29.38,1.),('thud',29.4,1.1),('impact',29.6,1.4)]); s.tone(29.6,1.6,70,125,.18,'saw',dec=1.)
s.evs([('whoosh',30.85,.5),('pop',31.35,.5),('whoosh',32.95,.6),('impact',33.0,.8),('clank',34.1,.7),('ding',34.12,.9),('whoosh',35.35,.8),('impact',35.4,.8)]); [s.ev('step',x,.6) for x in np.arange(35.5,36.9,.34)]; s.evs([('whoosh',37.1,.5),('impact',37.35,1.3),('ding',37.4,.5),('impact',38.45,1.6),('ding',38.5,.8),('clank',28.2,.7),('thud',28.5,1.),('pop',28.62,.8),('impact',28.62,.7)]); s.tone(28.15,.4,90,45,.2,'saw',dec=.4)
G=[(0,1.05),(2,1.),(9.5,.95),(9.6,1.05),(17.3,1.0),(17.4,1.1),(18.7,1.1),(19.2,.75),(29.3,.75),(29.6,1.25),(33,1.1),(D,1.15)]; P*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P[:i]*=.20/r(P[:i]); j=int(29.6*SR); P[i:j]*=.13/max(1e-6,r(P[i:j])); P[j:]*=.21/r(P[j:])
X=P+np.stack([s.S]*2,1)*.42; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.10*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('rich/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(39)])
