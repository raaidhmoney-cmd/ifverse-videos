import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=35.; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.4612; f=glob.glob('/home/claude/neon/phonk/81938778*')[0]
P=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-ss",str(24*B),"-t",str(D+.3),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)[:N].astype(float).copy(); r=lambda x:np.sqrt((x**2).mean()); print(len(P)/SR,[round(float(r(P[k*SR:(k+1)*SR])),2) for k in range(35)])
def L(n,k): 
    _,x=wavfile.read('laugh/'+n+'.wav'); x=x.astype(float); x=x if x.ndim==1 else x.mean(1); x/=np.abs(x).max(); return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
rg=np.random.default_rng(5); V=np.zeros(N)
def put(x,t,g): i=I(t); e=min(N,i+len(x)); V[i:e]+=x[:max(0,e-i)]*g
VC=['am_puck','am_michael','bf_emma','af_bella','bm_george','am_fenrir']
def crowd(a,b,g,n=3.2):
    for t in np.sort(rg.uniform(a-.3,b,int((b-a)*n))): put(L(('l1_' if rg.random()<.4 else 'l2_')+VC[rg.integers(6)],rg.uniform(.86,1.22)),max(0,t),g*rg.uniform(.35,1.))
def giant(a,b,g):
    x=L('l1_am_fenrir',.60); y=L('l1_bm_george',.60)[:len(x)]; x[:len(y)]+=.7*y; t=a
    while t<b: put(x,t,g); t+=len(x)/SR*.98
crowd(0,10.6,.20); giant(.0,10.6,.62); e0=I(10.2); V[e0:]*=0; crowd(10.2,15.0,.12,2.); giant(10.2,14.5,.30); a0,a1=I(10.2),I(19.6); q=sosfilt(butter(3,520,fs=SR,output='sos'),V[a0:]); V[a0:]=q*1.3
n1=I(15.5); V[a0:n1]*=np.linspace(1,.12,n1-a0); V[n1:]=0; W0=V.copy(); V[:]=0; crowd(19.9,28.2,.17); giant(19.8,28.2,.58); V[I(28.55):]=0; V[I(27.7):I(28.55)]*=np.linspace(1,.2,I(28.55)-I(27.7)); V=V+W0
def slam(t,k): s.evs([('whoosh',t-.32,.9*k),('impact',t,2.0*k),('thud',t,1.9*k),('clank',t+.02,.7*k)]); s.tone(t,.8,64,26,.32*k,dec=1.8); s.noise(t,t+.6,.12*k,100,1800,.004,.4); [s.ev('click',t+.09+.06*i,.4*k) for i in range(6)]
slam(.10,1.1); slam(.92,.85); slam(1.62,1.); [s.ev('step',t,.6) for t in np.arange(.3,7.4,.86)]; slam(3.0,1.0); slam(5.0,1.2); slam(7.0,1.4); [slam(t,.75) for t in (7.55,7.75,7.95,8.12,8.26,8.38)]; slam(8.8,1.0)
[s.heart(t,1.6) for t in (11.4,12.3,13.2,14.1,15.0,15.8,16.6,17.1,17.7,18.2,18.6,18.95,19.25,19.5)]; s.noise(11.2,19.5,.03,300,2200,.5,.2); s.evs([('impact',17.1,1.5),('riser',18.0,1.7)]); s.noise(18.2,19.7,.16,60,900,1.3,.02)
s.evs([('impact',19.7,2.5),('thud',19.7,2.3),('clank',19.72,1.6),('clank',19.85,1.)]); s.tone(19.7,1.2,70,24,.40,dec=1.4); s.noise(19.7,21.,.22,200,4000,.004,.9); [s.ev('click',19.9+.06*i,.6) for i in range(14)]
[slam(21.75+i*.2306,.55+.2*(i%2==0)) for i in range(10)]; [s.ev('step',t,.9) for t in np.arange(21.6,23.9,.2)]
[s.evs([('whoosh',23.9+.25+i*B-.1,.8),('thud',23.9+.25+i*B,1.5),('impact',23.9+.25+i*B,1.0)]) for i in range(7)]; s.evs([('whoosh',26.95,1.5),('riser',27.1,1.6),('impact',28.6,2.7),('thud',28.6,2.4),('clank',28.6,2.2),('clank',28.7,1.8),('clank',28.86,1.4)]); s.tone(28.6,1.6,72,24,.42,dec=1.4); s.noise(28.6,30.2,.26,2500,11000,.004,1.3); [s.ev('clank',28.95+.11*i,.5) for i in range(8)]
s.evs([('thud',29.55,1.8),('impact',29.55,1.2),('clank',31.0,.7),('impact',31.3,1.2),('impact',32.0,1.4),('impact',33.1,1.8)]); [s.ev('step',t,.5) for t in np.arange(31.5,34.8,.72)]
[s.ev('whoosh',t-.16,.9) for t in (2.3,4.3,6.3,8.55,21.6,23.9,26.9)]; s.evs([('whoosh',.15,1.3),('impact',9.25,.7),('impact',11.2,.7),('impact',12.75,.5),('impact',13.75,.6),('impact',15.4,.5),('whoosh',16.25,1.1),('impact',16.3,.7),('impact',17.72,.6),('impact',18.55,.8),('whoosh',20.72,.8),('impact',22.45,.5),('whoosh',24.75,.7),('impact',28.08,.7),('impact',30.2,.6)]);
T=np.arange(N)/SR; lp=sosfilt(butter(4,360,fs=SR,output='sos'),P,axis=0); w=np.interp(T,[0,10.3,10.9,19.68,19.7,28.6,28.62,30.8,31.3,D],[0,0,1,1,0,0,1,1,0,0])[:,None]; P=P*(1-w)+lp*w
G=[(0,1.05),(10.2,1.05),(10.9,.6),(15.5,.6),(18.9,.85),(19.68,.9),(19.7,1.12),(28.55,1.15),(28.62,.4),(30.8,.6),(31.3,1.12),(D,1.12)]; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]; P*=.23/r(P[I(21):I(28)]); X=P+np.stack([s.S]*2,1)*.42+np.stack([V*1.05,np.roll(V,I(.011))*.95],1)*.62; X=np.tanh(X*1.12)/np.tanh(1.12); e=int(.12*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('laugh/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(35)]); print('voice',[round(float(r(V[k*SR:(k+1)*SR]*.62)),2) for k in range(30)])
