import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
D=34.4; s=Snd(D); s.evs([('impact',31.75,1.2),('impact',32.35,1.5)]); N=s.N; f=glob.glob('/home/claude/neon/phonk/816f*')[0]; B=.5664
q=lambda ss,n:np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(ss),"-t",str(n),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float)
I=lambda t:int(t*SR); P=q(72.56,D+.3)[:N].copy(); h=q(72.56-8*B,5*B+.1); k=I(5*B); P[:k]=h[:k]
s.evs([('whoosh',.02,1.),('impact',.0,.7),('clank',.51,1.3),('thud',.53,1.)]); [s.evs([('thud',x,1.5),('impact',x,.55),('click',x,1.)]) for x in (1.45,1.72,1.99)]; s.evs([('step',2.5,.5),('step',2.8,.5),('click',3.0,.9),('whoosh',3.05,.8),('ding',3.45,.7),('ding',3.75,.4)])
[s.ev('step',x,.45) for x in np.arange(4.75,6.1,.17)]; s.ev('whoosh',4.9,.4); s.ev('whoosh',5.5,.4); s.ev('pop',6.35,.6); [s.heart(x,1.) for x in (7.4,8.3,9.0,9.7)]; s.evs([('clank',10.72,.5),('click',10.9,.6),('impact',11.75,.6)]); [s.heart(x,1.2) for x in (11.9,12.5,13.1)]
s.evs([('whoosh',13.55,.4),('thud',13.94,.5),('thud',14.0,.3)]); [s.ev('step',x,.4) for x in np.arange(14.15,15.45,.26)]; s.evs([('thud',15.93,1.1),('click',15.94,.8)]); [s.heart(x,1.3) for x in (16.3,16.9,17.45)]; s.evs([('click',17.72,1.2),('clank',17.74,.4)]); s.ev('riser',17.0,1.)
C=[18.1,18.1+4*B,18.1+7*B,18.1+10*B,18.1+15*B]
for i in range(4):
    s.evs([('impact',C[i],1.2 if i==0 else .7),('whoosh',C[i]-.1,.6)]); hit=C[i]+[.95,.80,.80,1.15][i]; [s.ev('tick',x,.35) for x in np.arange(C[i]+.05,hit-.05,.12)]; s.evs([('impact',hit,1.1),('thud',hit,1.3),('click',hit,1.)]); 
    if i==3: s.evs([('ding',hit+.05,1.),('ding',hit+.35,.8),('ding',hit+.65,.6)])
t=C[4]; s.evs([('riser',t-1.0,.7),('impact',t,1.5),('whoosh',t,1.2),('whoosh',t+2.2,.9),('impact',t+2.25,.8),('ding',t+2.7,.9),('ding',t+3.0,.6)]); s.tone(t,D-t,88,104,.10,'saw',dec=.2); s.noise(t,D-.1,.06,400,3000,.1,.3)
G=[(0,1.),(2.8,1.),(2.84,1.05),(17.9,1.05),(18.1,1.),(D,1.05)]; P*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.23/r(P[I(18.2):I(30)]); X=P+np.stack([s.S]*2,1)*.43; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.10*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('ten/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(34)])
