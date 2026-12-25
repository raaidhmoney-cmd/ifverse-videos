import sys,re
ARG=sys.argv[:]; sys.argv=['x']
from scene8 import V,K_,J as JJ,vt,tau,TOT as TT_,THROW,CATCH,PIL,CUT,FRZ,BRK,TEND
import numpy as _n; sys.argv=ARG
import re
src=open('/home/claude/studio/usb7/snd6.py').read()
src=src.replace("R1=json.load(open('r6.json')); TOT=R1['N']/60.; T=R1['T']","TOT=TT_; T=[i/60. for i in range(int(TOT*60))]")
exec(src[:src.index("# hook: the hammer")])
VT=lambda t:float(t)
clamp=lambda x:max(0.,min(1.,x))
PA=lambda t:-.25 if t else .25
def wood(v=1.): t=tt(.35); return (flt(nz(.35),180,1400)*np.exp(-t/.035)*1.6+np.sin(2*np.pi*np.cumsum(190+120*np.exp(-t/.02))/SR)*np.exp(-t/.06)*.9)*v
def crack(v=1.): x=np.zeros(int(.7*SR)); 
def snap(v=1.):
    x=np.zeros(int(.8*SR))
    for d,g in((0,1.),(.018,.7),(.041,.55),(.075,.3)): q=wood(g)+0; i=int(d*SR); x[i:i+len(q)]+=q
    c=flt(nz(.8),1500,9000)*np.exp(-tt(.8)/.05); return (x+c*1.3)*v
def slash(d=.26,v=1.): t=tt(d); f=np.sin(np.pi*t/d)**2; return (flt(nz(d),900,6500)*f*1.5+flt(nz(d),5000,11000)*f*.7)*v
def steel(v=1.,b=2100): t=tt(1.3); return (ping(b,1.2)[:int(1.2*SR)]*.0).sum()*0+clang(v)
def twang(v=1.): t=tt(.5); f=118+22*np.exp(-t/.03); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(4*np.pi*np.cumsum(f)/SR)+.3*np.sin(6.02*np.pi*np.cumsum(f)/SR))*np.exp(-t/.09)*v+flt(nz(.5),2000,8000)*np.exp(-t/.012)*.8*v
def creak(d): t=tt(d); k=(np.sin(2*np.pi*np.cumsum(18+26*t/d)/SR)>.6)*1.; return flt(k*nz(d)[:len(t)],400,2600)*np.linspace(.4,1,len(t))*1.4
def hoof(v=1.): t=tt(.25); return (np.sin(2*np.pi*np.cumsum(72+90*np.exp(-t/.015))/SR)*np.exp(-t/.055)*1.4+flt(nz(.25),250,1700)*np.exp(-t/.022)*1.1)*v
def neigh():
    d=1.35; t=tt(d); u=t/d; f=np.interp(u,[0,.12,.35,1],[620,1250,1080,420])*(1+.085*np.sin(2*np.pi*np.cumsum(np.interp(u,[0,1],[13,8]))/SR)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k)*g for k,g in((1,1),(2,.8),(3,.55),(4,.35),(5,.2))); x=np.tanh(x*1.3)+flt(nz(d),1200,5000)[:len(t)]*.35; return flt(x*np.interp(u,[0,.05,.5,1],[0,1,.8,0])*(.75+.25*np.sin(2*np.pi*np.cumsum(np.interp(u,[0,1],[13,8]))/SR)),350,6500)
def whistle(): d=.55; t=tt(d); f=np.interp(t/d,[0,.25,.5,.75,1],[1700,2500,1900,2700,2300]); return np.sin(2*np.pi*np.cumsum(f)/SR)*fd(d,.03,.08)+flt(nz(d),2000,5000)[:len(t)]*.10
def shieldhit(v=1.): x=clang(.9*v); b=boom(.7,150,50,2.6)[:len(x)]; x=x.copy(); x[:len(b)]+=b*.7; w_=wood(.8); x[:len(w_)]+=w_; return x
def flame(d,v=1.,lo=90,hi=2600): x=np.random.default_rng(int(d*997)).normal(size=int(d*SR)); t=np.arange(len(x))/SR; fl=np.interp(t,np.arange(0,d+.05,.035),r.uniform(.45,1.,len(np.arange(0,d+.05,.035)))); return (flt(x,lo,hi)*1.5+flt(x,40,220)*2.2)*fl*np.interp(t,[0,min(.05,d*.2),d*.55,d],[0,1,.75,0])*v
def zap(d,v=1.):
    t=tt(d); n=len(t); g=np.zeros(n)
    for a_ in np.cumsum(r.exponential(.012,int(d/.012)+4)): 
        j=int(a_*SR)
        if j<n-200: l=min(n-j,int(r.uniform(.004,.02)*SR)); g[j:j+l]+=np.linspace(1,0,l)*r.uniform(.4,1)
    return (flt(nz(d)[:n],1200,9500)*g*1.6+np.sign(np.sin(2*np.pi*(60+8*np.sin(40*t))*t))*.16*g)*np.interp(t,[0,.01,d*.6,d],[0,1,.8,0])*v
def thunder(v=1.,d=2.2): t=tt(d); n=len(t); x=nz(d)[:n]; c=flt(x,700,9000)*np.exp(-t/.05)*2.2; b=flt(x,28,190)*np.exp(-t/.6)*(.65+.35*np.sin(2*np.pi*7.3*t+2*np.sin(9*t)))*3.6; sub=np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t/.08))/SR)*np.exp(-t/.35)*1.2; return (c+b+sub)*v
def roar(d=1.1,v=1.,f0=95):
    t=tt(d); u=t/d; f=np.interp(u,[0,.15,.6,1],[f0*.8,f0*1.5,f0*1.2,f0*.6])*(1+.05*np.sin(2*np.pi*27*t)); ph=np.cumsum(f)/SR; x=sum(np.sin(2*np.pi*ph*k*(1+.003*k))/k**.55 for k in range(1,16)); x=np.tanh(x*.7)*(.7+.3*np.sin(2*np.pi*31*t)); x=flt(x,120,900)*1.3+flt(x,1000,3400)*.6+flt(nz(d)[:len(t)],300,3200)*.6
    return x*np.interp(u,[0,.08,.6,1],[0,1,.9,0])*v
def burst(v=1.): x=thunder(.55*v,1.4); f=flame(1.,1.3*v); x[:len(f)]+=f; b=boom(1.2,150,30,3.2); x[:len(b)]+=b*v; return x

def ice(v=1.,d=.9):       # ice cracks and rings
    x=np.zeros(int(d*SR)); 
    for i in range(16): f=r.uniform(2200,7800); q=ping(f,.35)*r.uniform(.1,.35); j=int(r.exponential(.07)*SR); m=min(len(x)-j,len(q)); x[j:j+m]+=q[:m] if m>0 else 0
    c=flt(nz(d),2500,11000)*np.exp(-tt(d)/.045)*1.6; k=flt(nz(d),300,1500)*np.exp(-tt(d)/.03)*1.6; return (x[:len(c)]+c+k)*v
def icegrow(d,v=1.): t=tt(d); x=flt(nz(d),1800,9000)[:len(t)]*(np.sin(2*np.pi*np.cumsum(np.interp(t/d,[0,1],[18,46]))/SR)>.2)*np.linspace(.3,1,len(t)); return x*1.1*v+flt(nz(d),60,240)[:len(t)]*1.6*np.linspace(.3,1,len(t))*v
def howl(d=1.1,v=1.): t=tt(d); u=t/d; f=np.interp(u,[0,.25,.7,1],[260,540,520,300])*(1+.012*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; x=np.sin(ph)+.45*np.sin(2*ph)+.25*np.sin(3*ph)+.1*np.sin(4*ph); return (np.tanh(x*1.2)+flt(nz(d),400,2500)[:len(t)]*.15)*np.interp(u,[0,.12,.8,1],[0,1,.8,0])*v
Q=lambda s,x,v=1.,p=0.: P(max(0,vt(s)),x,v,p)
import json as js
# ---- every blow
HT=[(.30,2.0,'B'),(2.52,1.9,'I'),(2.92,1.5,'B'),(3.96,1.1,'F'),(4.28,1.2,'F'),(4.62,1.2,'F'),(4.96,1.7,'f'),(5.40,.9,'g'),(8.52,1.7,'i'),(8.80,1.7,'i'),(9.44,1.2,'i'),(9.70,1.2,'i'),(9.98,1.2,'i'),(10.26,1.4,'i'),(10.98,2.2,'i'),(11.27,2.8,'g'),(13.41,1.4,'f'),(13.75,1.4,'f'),(14.09,1.5,'f'),(14.72,2.2,'f'),(15.04,1.4,'g'),(17.66,2.2,'F'),(19.36,2.0,'B'),(20.98,1.3,'B'),(21.18,1.3,'B'),(21.38,1.3,'B'),(21.58,1.8,'B'),(25.86,3.0,'B'),(27.62,1.9,'i'),(30.86,3.4,'B')]
for s_,S_,k_ in HT:
    v=S_**.75; t_=vt(s_); pan=r.uniform(-.15,.15)
    if k_ in 'BF' and s_!=17.66: P(t_,clang(.75*v),1.25,pan)
    if k_ in 'fi': P(t_,flt(metal(.4,900,12),400)*np.exp(-tt(.4)/.08),.55,pan)
    P(t_,punch(min(1.5,.95*v)),1.15*max(1,.95*v/1.5),pan); P(t_,boom(.8+.35*S_,150,30,3.),.42*S_)
    if k_ in 'BFf': P(t_,flame(.5+.15*S_,1.2),.55*v,pan+.1)
    if k_ in 'BIi': P(t_,ice(.8*v),.75,pan-.1)
    if S_>=1.9: P(t_,thunder(.55*S_**.5,1.2+.4*S_),.85); P(t_+.05,debris(.9,30),.5)
    if k_=='g': P(t_,flt(nz(.7),60,1400)*np.exp(-tt(.7)/.16),.8*v); P(t_+.02,debris(.8,26),.6)
from scene8 import V,K_,J as JJ,vt
# ---- air: every fast blade and every leap
def scan(fn,th,gap,snd):
    g=np.arange(0,TEND,1/120.); p=_n.array([fn(q) for q in g]); v=_n.linalg.norm(_n.diff(p,axis=0),axis=1)*120; last=-9
    for i in range(1,len(v)-1):
        if v[i]>th and v[i]>=v[i-1] and v[i]>v[i+1] and g[i]-last>gap: snd(g[i],min(1.6,v[i]/th),p[i]); last=g[i]
import math
tip=lambda M_,u:(lambda s:(lambda g,a:(g[0]+math.cos(math.radians(a))*u,g[1]+math.sin(math.radians(a))*u))(*M_.wpn(s)))
scan(tip(V,200),5200,.13,lambda s,k,p: None if THROW<s<CATCH else P(max(0,vt(s)-.07),slash(.24,1.)+0*1,.62*k,-.2)); scan(tip(K_,240),5600,.13,lambda s,k,p: P(max(0,vt(s)-.07),slash(.2,1.),.62*k,.2))
for M_,pa in((V,-.25),(K_,.25)): scan(lambda s:tuple(M_.at(s)[0,:2]),2300,.22,lambda s,k,p: P(max(0,vt(s)-.10),whoo(.32,1.1),.60*k,pa))
# ---- feet
for M_,pa,mt in((V,-.2,.9),(K_,.2,1.05)):
    g=np.arange(0,TEND,1/240.); 
    for n in('ftL','ftR'):
        y=_n.array([M_.at(q)[JJ[n],1] for q in g]); up=0.
        for i in range(1,len(y)):
            if y[i]<-26: up=max(up,-y[i])
            elif y[i-1]<-26: 
                if not 18.2<g[i]<21.9: v=min(1.5,.45+up/260.); P(vt(g[i]),foot(r.uniform(.85,1.1)*mt,.9*v,.9),.95*v,pa); P(vt(g[i]),shing(.18,3300),.05,pa) if M_ is K_ else None
                up=0.
for s_,pa,d in((.95,-.3,.4),(.98,.3,.4),(5.98,.3,.4),(6.92,0,.55),(12.84,-.2,.35),(15.54,.3,.35),(22.02,-.3,.35),(22.04,.3,.35),(28.30,.3,.3),(28.40,-.3,.3),(31.24,0,.5)): t=tt(d); Q(s_,flt(nz(d),500,4200)[:len(t)]*np.exp(-t/(d*.45))*1.1+flt(metal(d,1700,8),1200)[:len(t)]*.10,.6,pa)
# ---- the axe that comes back
a0,a1=vt(THROW),vt(CATCH); d=a1-a0; t=tt(d); n=len(t); sp=_n.interp(t/d,[0,.45,.62,1],[9,13,13,11]); w=np.sin(2*np.pi*np.cumsum(sp)/SR)**2; lv=_n.interp(t,[0,vt(7.08)-a0,vt(7.6)-a0,vt(8.05)-a0,vt(8.45)-a0,d],[.7,1.3,.35,.30,1.4,.7]); P(a0,(flt(nz(d),300,3200)[:n]*w*1.5+np.sin(2*np.pi*np.cumsum(170+60*w)/SR)*w*.4)*lv,.95,0); Q(CATCH,punch(.5),.7,.1); Q(CATCH,shing(.4),.3)
# ---- ice: the row, the block, the pillars
Q(2.54,icegrow(.42),.8,.2); Q(3.43,ice(.8),.5,.3); Q(16.30,punch(1.2),1.1,.2); Q(16.30,boom(1.,120,34,3.),.9); Q(16.33,icegrow(.34,1.2),1.,0); Q(FRZ,ice(1.3),1.3,-.1); Q(FRZ,clang(.5),.4)
for s_ in(17.05,17.2,17.33,17.44,17.52,17.58): Q(s_,ice(.7,.5),.6,-.1)
Q(17.1,riser(vt(BRK)-vt(17.1),50,900),.6); Q(BRK,ice(1.6,1.2),1.2); Q(17.92,punch(1.2),1.1,.2)
for i,(x,h_,t0) in enumerate(PIL): Q(t0,icegrow(.42,1.2),.7,-.4+.27*i); Q(t0,boom(.8,90,36,2.5),.6)
for s_,pa in((18.56,.4),(18.94,.2),(19.86,.2),(19.82,-.3)): Q(s_,ice(.5,.4),.5,pa); Q(s_,foot(.9,1.1,.9),.8,pa)
Q(CUT,slash(.34,1.5),1.7); Q(CUT,flame(.6,1.5),1.1); Q(CUT+.03,ice(1.6,1.1),1.2); 
for i in range(4): Q(CUT+.55+.12*i,thunder(.35,.9),.6,-.4+.27*i); Q(CUT+.55+.12*i,ice(1.,.7),.7,-.4+.27*i)
# ---- fury
Q(12.3,riser(max(.2,vt(12.8)-vt(12.3)),60,1500),.7); Q(12.80,burst(1.4),1.5); Q(12.80,roar(.9,1.,80),.55,.1); Q(12.82,flame(.9,1.5),1.)
for s_,p0 in((13.36,.4),(13.70,-.4),(14.04,.4)): Q(s_,slash(.16,1.6),1.4,p0); Q(s_,flame(.35,1.4),.9,-p0)
Q(11.05,flt(nz(.4),200,3000)*np.linspace(.3,1.5,len(tt(.4))),.9); Q(10.70,riser(vt(10.98)-vt(10.70),80,1600),.5)
# ---- lion and wolf
Q(22.62,riser(.45,70,900),.5,.3); Q(22.78,flame(1.6,1.2),.9,.3); Q(23.05,roar(1.25,1.3,74),1.7,.25); Q(23.05,boom(1.6,80,30,2.6),.9); Q(24.22,howl(1.05,1.),1.05,-.25); Q(24.3,ice(1.2,1.),.7,-.3); Q(24.35,roar(.8,.8,120),.5,-.25)
t=vt(25.12)
while t<vt(25.84): P(t,boom(.35,120,46,3.),.7,r.uniform(-.4,.4)); P(t+.05,foot(.6,1.4,.9),.8,r.uniform(-.4,.4)); t+=.105
Q(25.45,roar(.6,1.2,90),1.0,.3); Q(25.45,roar(.6,1.,135),.8,-.3)
# ---- blades locked
a0,a1=vt(25.98),vt(27.60); d=a1-a0; t=tt(d); g_=flt(metal(d,2500,26),1700)[:len(t)]*(.5+.5*np.sin(t*2*np.pi*23)); P(a0,g_,.22); P(a0,flame(d,1.),.5,.2); P(a0,hum(d),.16)
Q(27.42,whoo(.2,1.3),.8)
# ---- the last one
Q(28.86,flame(1.5,1.5),1.1,.25); Q(28.95,riser(vt(29.4)-vt(28.95),60,900),.6); Q(28.86,shing(1.2),.6,.2); Q(29.45,icegrow(vt(30.05)-vt(29.45),1.),.9,-.2); Q(29.5,ice(1.3,1.),.8,-.2); Q(29.45,riser(vt(30.1)-vt(29.45),70,1300),.6)
Q(30.15,flame(1.2,1.3),.8,.2); Q(30.50,riser(vt(30.86)-vt(30.50),90,2600),.8); Q(30.86,burst(1.6),1.6); Q(30.86,boom(3.,190,22,3.8),1.8); Q(30.90,ice(1.8,1.4),1.1); Q(31.24,flame(.6,1.),.6)
t=tt(2.0); P(vt(31.75),flt(nz(2.0),200,900)[:len(t)]*np.interp(t,[0,.4,1.6,2.],[0,1,1,0]),.13)
P(TOT-.42,ice(.6,.4),.5); P(TOT-.40,boom(.39,90,40,3.),.6)
Q(33.42,foot(.7,1.3,.9),1.,-.3); Q(33.42,flt(metal(.5,1400,14),600)*np.exp(-tt(.5)/.1),.5,-.3); Q(33.50,foot(.65,1.4,.9),1.,.3); Q(33.50,wood(.8),.6,.3)
# ---- music: his FUNK ESTRANHO. drop on the first clash, build-up while the beasts rise, second drop when they meet
m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
ax=np.arange(N)/SR; M_=np.zeros((N,2)); D1,D2=38.435,70.439; T1=vt(.30); T2=vt(25.86)
def lay(t0,t1,src): 
    a,b=int(t0*SR),min(N,int(t1*SR)); q=m[int(src*SR):][:b-a]; f=np.ones(len(q)); k=int(.004*SR); f[:k]=np.linspace(0,1,k); f[-k:]=np.linspace(1,0,k); M_[a:a+len(q)]+=q*f[:,None]
lay(0,T1,D1-T1); lay(T1,vt(22.66),D1); lay(vt(22.66),T2,D2-(T2-vt(22.66))); lay(T2,TOT,D2)
M_*=.30/np.sqrt((M_[int(T1*SR):int(20*SR)]**2).mean())
lo=np.stack([flt(M_[:,c],hi=420,o=3) for c in(0,1)],1); K=lambda s0,s1,s2,s3,g:np.interp(ax,[vt(s0),vt(s1),vt(s2),vt(s3)],[0,g,g,0]); k=np.zeros(N)
for q in((6.98,7.05,8.40,8.52,.75),(10.70,10.76,10.93,10.98,.8),(12.05,12.15,12.72,12.80,.9),(16.95,17.05,17.55,17.66,.85),(27.44,27.48,27.58,27.62,.8),(28.80,28.9,30.70,30.86,.62),(31.25,31.6,33.9,33.98,.93)): k=np.maximum(k,K(*q))
M_=M_*(1-k[:,None])+lo*.95*k[:,None]; M_*=np.interp(ax,[vt(31.3),vt(31.9),TOT],[1,.62,.62])[:,None]
du=np.ones(N)
for s_,S_,_ in HT: du*=1-min(.6,.22*S_)*np.where(ax>=vt(s_),np.exp(-(ax-vt(s_))/.13),0)
# ---- the two of them
D=json.load(open('talk8_snd.json')); VO=np.zeros((N,2)); V1=np.zeros(N)
for key,(tk,t_,sp,semi,g_,_dd) in D.items():
    a=2**(semi/12); fx='highpass=f=70,equalizer=f=170:t=q:w=1:g=%d,equalizer=f=420:t=q:w=1:g=-3,equalizer=f=2800:t=q:w=1.4:g=6,acompressor=threshold=-22dB:ratio=4:attack=4:release=80:makeup=5'%(3 if key[0]=='v' else 0)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'/home/claude/tts/out/{key}_{tk}.wav','-af',f'aresample=48000,asetrate={int(48000*a)},aresample=48000,atempo={sp/a:.4f},'+fx,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    on=np.where(np.abs(x)>.06*np.abs(x).max())[0]; x=x[max(0,on[0]-int(.012*SR)):on[-1]+int(.09*SR)]; x[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); q=np.abs(x)>.03; x=x*(.21*g_/np.sqrt((x[q]**2).mean())); x=np.tanh(x*1.25)/1.15
    i0=int(t_*SR); x=x[:N-i0]; p_=.5+(-.16 if key[0]=='v' else .16); VO[i0:i0+len(x),0]+=x*math.cos(p_*math.pi/2)*1.41; VO[i0:i0+len(x),1]+=x*math.sin(p_*math.pi/2)*1.41; V1[i0:i0+len(x)]+=x; print(key,tk,round(t_,2),'->',round(t_+len(x)/SR,2))
on=np.abs(V1)>.02; VO+=wet(VO,1)[:N]*.10
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(np.convolve(V1**2,np.ones(int(.06*SR))/int(.06*SR),'same')); e=np.minimum(1,e/.10); e=uniform_filter1d(maximum_filter1d(e,int(.16*SR)),int(.10*SR))
X=bus['sfx'][:N]; ft=bus['ft'][:N]; sx_=X*.36+wet(X,1)[:N]*.05; sx_=np.tanh(sx_*1.1); mix=sx_*(1-.66*e[:,None])+ft*.55*(1-.4*e[:,None])+M_*.82*(du*(1-.62*e))[:,None]+VO*1.55
mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.80); mix*=np.interp(ax,[0,.004,TOT-.10,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[2],SR,(mix*32767).astype(np.int16))
rm=lambda x,k=slice(None):round(20*math.log10(np.sqrt((x[k]**2).mean())+1e-9),1); print('voice',rm(V1[on]*1.55),'music under voice',rm((M_*1.05*(du*(1-.62*e))[:,None]).mean(1)[on]),'music alone',rm(M_*1.05),'sfx under voice',rm((sx_*(1-.66*e[:,None])).mean(1)[on]),'sfx',rm(sx_))
W_=int(.5*SR); print('level',[round(float(np.sqrt((mix[i:i+W_]**2).mean())),2) for i in range(0,N-W_,W_)])
