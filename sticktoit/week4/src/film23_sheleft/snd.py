import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=37.8; s=Snd(D); N=s.N; f=glob.glob('/home/claude/neon/phonk/406091*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss","27.87","-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy()
I=lambda t:int(t*SR)
lp=sosfilt(butter(4,420,fs=SR,output='sos'),P,axis=0); w=np.interp(np.arange(N)/SR,[0,23.3,23.4,31.7,31.76,D],[0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w*.8
s.noise(0,11.5,.040,2500,9000,.02,.2); [s.evs([('step',x,.6)]) for x in (.12,.45,.78)]; s.noise(0,1.2,.05,300,1500,.02,.2); s.evs([('whoosh',1.05,.9),('impact',1.38,1.7),('thud',1.39,1.6),('clank',1.64,1.),('click',1.66,1.),('thud',1.65,.5)])
[s.heart(x,1.1) for x in (2.2,3.0,3.8,4.5)]; [s.ev('click',x,.35) for x in (2.45,2.6,2.8,2.95,3.1)]; s.ev('pop',3.2,.7); s.ev('ding',5.25,.35); s.ev('impact',5.25,.7); s.ev('thud',5.25,.8)
s.evs([('whoosh',6.95,.5),('clank',7.2,.7),('thud',7.22,.5)]); s.tone(7.35,1.4,70,120,.10,'saw',dec=1.); [s.heart(x,1.2) for x in (7.5,7.95,8.4)]; s.evs([('whoosh',8.75,.5),('impact',8.98,1.1),('thud',8.98,1.5)])
[s.heart(x,1.3) for x in (9.6,10.1,10.55,10.95,11.25)]; s.ev('riser',10.4,1.)
cuts=[11.5,13.375,15.25,17.125,19.0,20.875]; per=[None,.625,.46875,.375,.3125,.3125]
for i,c in enumerate(cuts):
    s.evs([('impact',c,1.2 if i in(0,5) else .7),('whoosh',c-.12,.6)])
    if per[i]:
        e=cuts[i+1] if i<5 else 23.35
        [s.evs([('whoosh',x,.28),('click',x+per[i]*.45,.35)]) for x in np.arange(c,e-.1,per[i])]
s.noise(11.5,13.375,.05,2500,9000,.02,.1); s.noise(19.0,20.875,.05,2500,9000,.02,.1)
for k in range(8):
    a=23.35+1.5*k
    if a<34.6:
        v=.34 if a<30 else .20
        for m in np.arange(0,.95,.10): s.tone(a+m,.09,146,146,v,'saw',dec=1.); 
        if a<30: s.evs([('beep',a+.02,.22),('beep',a+.30,.22)])
s.evs([('impact',23.36,.9),('thud',26.1,.7),('step',26.3,.6),('step',26.6,.6),('click',27.22,.6)]); [s.heart(x,1.3) for x in (24.6,25.4,27.9,28.5,29.1)]
s.evs([('click',30.08,1.),('thud',30.09,.8)]); [s.ev('step',x,.7) for x in (31.05,31.35,31.62)]; s.ev('riser',30.7,.8); s.evs([('click',31.73,1.),('impact',31.76,1.6),('whoosh',31.8,1.)]); [s.ev('step',x,.7) for x in (32.5,32.9,33.3,33.7)]; s.evs([('impact',34.5,.9),('impact',35.7,1.3)])
G=[(0,1.25),(1.36,1.25),(1.42,.85),(1.9,1.),(10.3,1.6),(11.45,1.6),(11.5,1.),(23.3,1.),(23.4,.75),(31.7,.7),(31.76,1.05),(D,1.05)]; P*=np.interp(np.arange(N)/SR,[a for a,_ in G],[b for _,b in G])[:,None]; r=lambda x:np.sqrt((x**2).mean()); P*=.22/r(P[I(11.5):I(23)]); X=P+np.stack([s.S]*2,1)*.45; X=np.tanh(X*1.1)/np.tanh(1.1); e=int(.10*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('left/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(37)])
