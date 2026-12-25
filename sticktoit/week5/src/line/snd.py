import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/home/claude/neon2/phone'); sys.path.insert(0,'/home/claude/neon')
from w import Snd,SR,wavfile
from scipy.signal import butter,sosfilt
D=45.4; s=Snd(D); N=s.N; I=lambda t:int(t*SR); B=.605; h=lambda n:n*B; f=glob.glob('/home/claude/neon/phonk/72203225*')[0]
Q=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2).astype(float); r=lambda x:np.sqrt((x**2).mean())
DR=h(48); P=np.zeros((N,2))
def seg(a,z,src,x=.02):
    i,j=I(a),min(N,I(z)+I(x)); y=Q[I(src):I(src)+j-i].copy(); n=I(x); y[:n]*=np.linspace(0,1,n)[:,None]; y[-n:]*=np.linspace(1,0,n)[:,None]; P[i:i+len(y)]+=y
seg(0,h(19),21.785); seg(h(19),h(25),45.39); seg(h(25),h(37),23.92); seg(h(37),DR,27.0); seg(DR,D,46.605)
for a,b in((0,h(19)),(h(19),h(25)),(h(25),h(37)),(h(37),DR),(DR,D)): P[I(a):I(b)]*=.2/r(P[I(a):I(b)])
def L(n,k):
    _,x=wavfile.read('line/v/'+n+'.wav'); x=x.astype(float); x=x if x.ndim==1 else x.mean(1); x/=np.abs(x).max(); return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
V=np.zeros(N); rg=np.random.default_rng(5)
def put(x,t,g): i=I(t); e=min(N,i+len(x)); V[i:e]+=x[:max(0,e-i)]*g
VC=['am_puck','am_michael','bf_emma','af_bella','bm_george','am_fenrir']
def murmur(a,b,g,n=2.6):
    for t in np.sort(rg.uniform(a,b,int((b-a)*n))): put(L('t_'+VC[rg.integers(6)],rg.uniform(.80,1.05)),t,g*rg.uniform(.35,1.))
murmur(1.9,h(11),.16); murmur(h(11.5),h(18.5),.11,2.); murmur(h(37),h(43),.13,2.4)
for v,k,g in(('am_fenrir',.62,.95),('bm_george',.60,.6)): put(L('b_'+v,k),h(26.35),g)
def slam(t,k): s.evs([('whoosh',t-.32,.9*k),('impact',t,2.0*k),('thud',t,1.9*k),('clank',t+.02,.7*k)]); s.tone(t,.8,64,26,.32*k,dec=1.8); s.noise(t,t+.6,.12*k,100,1800,.004,.4)
# steps of the thousand
def march(a,b,g):
    for t in np.arange(a,b,.6): s.evs([('step',t,g),('thud',t,g*.45)])
s.evs([('impact',0,1.6),('whoosh',.05,1.1)]); [s.ev('step',t,1.) for t in np.arange(.05,1.0,.17)]; s.ev('whoosh',.80,1.2); s.evs([('whoosh',h(2)-.05,1.6),('clank',h(2),1.2)]); s.noise(h(2),h(3)+.1,.18,150,1400,.02,.4); slam(h(3),.9); march(2.0,h(11),.7)
[s.ev('whoosh',t-.14,.9) for t in(h(5),h(7),h(9),h(11),h(16),h(28),h(31),h(34),h(56),h(58),h(60),h(68))]
s.evs([('whoosh',h(8),1.4),('clank',h(8),.8),('thud',h(8)+.42,1.3)]); s.noise(h(9),h(10),.12,1500,9000,.03,.1); s.noise(h(10),h(11),.10,200,900,.05,.2)
march(h(11),h(13),.6); s.evs([('riser',h(11.6),.7),('impact',h(13),1.6),('thud',h(13),1.2)]); s.noise(h(13),h(16),.16,1800,9000,.01,1.4); [s.ev('click',h(13)+.05*i,.45) for i in range(22)]
[s.heart(t,1.2) for t in(h(14.5),h(15.2),h(16.2),h(17))]; s.noise(h(16),h(19),.08,2500,9000,.1,.3); [s.ev('step',t,.9) for t in np.arange(h(17.6),h(19),.18)]
s.evs([('riser',h(19.3),1.5),('whoosh',h(20),1.6)]); s.noise(h(19.5),h(22),.12,200,3000,1.0,.05)
for q,k in((22,1.3),(23.5,1.5)): slam(h(q),k); s.ev('ding',h(q),1.)
[s.ev('tick',h(22)+i*B/2,.8) for i in range(1,6)]
s.evs([('impact',h(25),1.0),('impact',h(25.75),1.6),('riser',h(25),1.0)]); slam(h(26.5),1.3); s.tone(h(26.5),1.0,70,38,.35,'saw',dec=1.2)
s.evs([('thud',h(28.2),1.2),('thud',h(28.6),1.),('whoosh',h(30)-.1,1.2),('impact',h(30),1.3)]); [s.ev('step',t,.8) for t in np.arange(h(30),h(32),.18)]
slam(h(32),1.7); [s.ev('click',h(32)+.07*i,.6) for i in range(9)]; s.ev('thud',h(33.3),1.4); s.noise(h(34.6),h(36),.20,80,900,.6,.01); s.ev('riser',h(34.4),1.2); slam(h(36),1.8); s.ev('thud',h(37)-.1,1.3)
[s.heart(t,1.7) for t in(h(37.4),h(38.4),h(39.2),h(39.9),h(40.5),h(41),h(41.4),h(41.8))]; s.evs([('impact',h(39.4),1.0),('whoosh',h(41),.9)]); march(h(37),h(42),.4)
s.noise(h(42.2),h(44),.16,80,900,.8,.01); slam(h(44),1.5); s.noise(h(44),h(47.9),.15,300,2600,.05,.02); s.noise(h(44),h(47.9),.12,2500,9000,.05,.02); s.tone(h(44),h(4)-.1,40,92,.22,'saw',dec=.0); s.ev('riser',h(45.4),1.8); s.ev('impact',h(46.4),1.6)
s.evs([('impact',DR,2.8),('thud',DR,2.5),('clank',DR,2.),('clank',DR+.12,1.6),('clank',DR+.3,1.2)]); s.tone(DR,1.6,72,24,.45,dec=1.3); s.noise(DR,DR+1.8,.26,300,10000,.004,1.4); slam(h(50),1.4); [s.ev('clank',h(50)+.1+.12*i,.8) for i in range(6)]
s.evs([('impact',h(52),1.4),('clank',h(52.4),1.),('clank',h(53),1.)]); s.noise(h(53),h(56),.20,50,500,.6,.3); slam(h(55.4),1.6)
for t in np.arange(h(56),h(62),.075): s.ev('step',t+rg.uniform(-.02,.02),.55)
s.evs([('whoosh',h(62)-.1,1.5),('impact',h(62),1.6),('impact',h(63),1.3),('impact',h(68),.8),('impact',h(68.6),.9)]); [s.ev('step',t,.8) for t in np.arange(h(69),h(70.3),.19)]; s.evs([('ding',h(71.6),1.6),('impact',h(71.6),1.8),('thud',h(71.6),1.4),('whoosh',h(72.9)-.1,1.2)]); s.noise(h(71.6),h(73.6),.14,2000,9000,.01,1.0); [s.ev('click',h(71.7)+.05*i,.5) for i in range(18)]; [s.ev('step',t+d,.95) for t in np.arange(h(72.9),D,.17) for d in(0,.07)]
T=np.arange(N)/SR; lp=sosfilt(butter(4,340,fs=SR,output='sos'),P,axis=0)*1.25
w=np.interp(T,[0,h(16),h(16.5),h(18.9),h(19),h(36),h(36.05),h(44),h(47.7),h(47.75),h(48),h(68),h(68.3),h(71.55),h(71.6),D],[0,0,.75,.75,0,0,1,1,.35,1,0,0,.8,.8,0,0])[:,None]; P=P*(1-w)+lp*w
G=[(0,1.15),(h(16),1.1),(h(17),.8),(h(19),.75),(h(21.9),.7),(h(22),1.1),(h(25),1.),(h(36),1.05),(h(36.1),.45),(h(42),.55),(h(44),.8),(h(47.6),.95),(h(47.75),.25),(DR-.01,.2),(DR,1.25),(h(62),1.2),(h(68),1.15),(h(68.4),.65),(h(71.5),.7),(h(71.6),1.3),(D,1.2)]; P*=np.interp(T,[a for a,_ in G],[b for _,b in G])[:,None]
V=np.stack([V,np.roll(V,I(.013))*.95],1); X=P*1.15+np.stack([s.S]*2,1)*.40+V*.75; X=np.tanh(X*1.15)/np.tanh(1.15); e=int(.10*SR); X[-e:]*=np.linspace(1,0,e)[:,None]; wavfile.write('line/film.wav',SR,(np.clip(X,-1,1)*32000).astype(np.int16)); m=X.mean(1); print([round(float(r(m[k*SR:(k+1)*SR])),2) for k in range(45)])
