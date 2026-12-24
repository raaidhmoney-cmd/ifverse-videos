import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=34.7; s=Snd(D); s.evs([('impact',27.58,1.2),('impact',28.51,1.5)]); N=s.N; f=glob.glob('/home/claude/neon/phonk/81938778*')[0]; B=.4612; I=lambda t:int(t*SR)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f,"-ac","1","-ar","11025","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32); h=55; X=sosfilt(butter(4,150,fs=11025,output='sos'),x); e=np.sqrt(np.add.reduceat(X**2,np.arange(0,len(X),h))/h); d=np.maximum(0,np.diff(e)); T=h/11025; tt=np.arange(len(d))*T; ph=max(np.arange(0,B,.01),key=lambda p:sum(d[int((p+k*B)/T)] for k in range(90,160)))
k=round((57.3-ph)/B); OFF=ph+k*B-15.3; print('phase',ph,'offset',OFF)
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(OFF),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float); P=np.pad(P,((0,max(0,N-len(P))),(0,0)))[:N].copy()
lp=sosfilt(butter(4,360,fs=SR,output='sos'),P,axis=0); w=np.interp(np.arange(N)/SR,[0,6.5,6.7,15.25,15.3,29.7,29.9,D],[0,0,1,1,0,0,.55,.55])[:,None]; P=P*(1-w)+lp*w*.9
for g in (0,.42,1.14,1.86,3.45): s.evs([('thud',g+.01,1.5),('impact',g+.01,.6),('step',g+.24,.9),('whoosh',g+.45,.5),('thud',g+.95,.4)])
s.evs([('pop',5.3,.5),('whoosh',6.25,.5),('whoosh',6.55,.8),('impact',6.75,1.2),('thud',6.75,.8)]); [s.ev('step',t,.4) for t in (7.45,7.75,8.05)]; [s.heart(t,1.2) for t in (7.2,8.0,8.8,9.6,13.2,14.0,14.7)]; s.noise(8.3,15.3,.05,2500,9000,.2,.05); s.ev('impact',8.32,.8)
def leap(T0,land=True): [s.ev('step',T0+a,.6) for a in (.08,.24,.40)]; s.evs([('whoosh',T0+.5,.8),('thud',T0+.78,1.1),('click',T0+.78,.9)]); land and s.evs([('thud',T0+1.18,1.3),('impact',T0+1.18,.5)])
leap(10.15); leap(11.62); s.evs([('click',14.33,1.),('tick',14.36,.8)]); s.noise(14.3,14.5,.12,2500,8000,.02,.05); s.ev('riser',14.2,1.1)
Q=[15.30,16.45,17.61,18.53,19.68,20.83,21.76,22.91,24.06]
for q,k in zip(Q,'jjrjjrjj'):
    s.ev('impact',q,.7)
    if k=='j': leap(q-.32); s.ev('ding',q+.50,.22)
    else: s.evs([('whoosh',q+.05,.6),('thud',q+.5,.9),('clank',q+.46,.3)])
s.ev('impact',15.3,1.3); leap(24.0,False); s.evs([('impact',24.8,1.6),('riser',23.6,.7),('click',25.5,1.),('whoosh',25.5,.6),('clank',25.55,.3),('thud',26.2,.7),('whoosh',26.45,.9),('impact',27.0,1.1),('thud',27.05,.8)]); [s.heart(t,1.3) for t in (25.3,25.8,26.2)]; [s.ev('step',t,.6) for t in np.arange(28.75,30.5,.38)]
s.evs([('impact',29.76,.8),('pop',31.1,.6),('thud',31.4,.5)]); [s.heart(t,1.4) for t in (31.7,32.4,33.0,33.5,33.9)]; s.ev('riser',33.1,1.2); s.ev('impact',D-.12,1.2)
G=[(0,1.05),(6.5,1.),(6.7,1.1),(15.25,1.2),(15.3,1.1),(29.2,1.1),(29.4,1.),(D,1.2)]; P*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.23/r(P[I(16):I(28)]); X=P+np.stack([s.S]*2,1)*.44; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.05*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('ladder/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(34)])
