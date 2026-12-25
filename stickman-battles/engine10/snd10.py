import sys,re
ARG=sys.argv[:]; sys.argv=['x']
from scene9 import N_,G as GL,J as JJ,vt,tau,TOT as TT_,COL,FALL,KAW,VAN,FIN,ORA,CLN,TEND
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
HT0=[(.30,2.0,'B'),(2.52,1.9,'I'),(2.92,1.5,'B'),(3.96,1.1,'F'),(4.28,1.2,'F'),(4.62,1.2,'F'),(4.96,1.7,'f'),(5.40,.9,'g'),(8.52,1.7,'i'),(8.80,1.7,'i'),(9.44,1.2,'i'),(9.70,1.2,'i'),(9.98,1.2,'i'),(10.26,1.4,'i'),(10.98,2.2,'i'),(11.27,2.8,'g'),(13.41,1.4,'f'),(13.75,1.4,'f'),(14.09,1.5,'f'),(14.72,2.2,'f'),(15.04,1.4,'g'),(17.66,2.2,'F'),(19.36,2.0,'B'),(20.98,1.3,'B'),(21.18,1.3,'B'),(21.38,1.3,'B'),(21.58,1.8,'B'),(25.86,3.0,'B'),(27.62,1.9,'i'),(30.86,3.4,'B')]
HT=[(.30,2.0,'L'),(2.44,1.0,'g'),(2.96,1.6,'L'),(3.36,1.0,'L'),(3.54,1.05,'L'),(3.72,1.1,'l'),(3.92,1.2,'L'),(4.12,1.9,'L'),(4.50,.7,'c'),(5.06,1.7,'F'),(5.62,1.7,'g'),(6.04,1.9,'g'),(6.776,1.3,'m'),(6.944,1.3,'m'),(8.06,1.7,'L'),(8.40,1.,'s'),(8.62,1.,'s'),(8.84,1.1,'s'),(9.04,1.4,'s'),(9.80,1.8,'g'),(11.16,1.7,'m'),(12.90,1.7,'g'),(13.62,1.3,'g')]+[(q[0],.95,'L' if q[3]!='dbl' else 'l') for q in CLN[:-1]]+[(15.92,1.8,'L'),(16.48,1.4,'g'),(16.54,1.4,'F'),(17.30,1.2,'F'),(17.54,1.3,'F'),(17.76,1.3,'F'),(18.02,2.0,'F'),(18.78,1.9,'F'),(19.02,2.2,'g'),(19.52,1.3,'g'),(22.30,2.5,'B')]+[(q,.85,'L' if i%2==0 else 'F') for i,q in enumerate(ORA)]+[(24.26,2.4,'B'),(26.64,2.4,'s')]
def face(v=1.):         # a fist in the face: a hard crack, a slap, a body behind it
    t=tt(.30); return (flt(nz(.30),1100,5200)*np.exp(-t/.016)*2.1+flt(nz(.30),260,1200)*np.exp(-t/.04)*1.5+np.sin(2*np.pi*np.cumsum(70+170*np.exp(-t/.018))/SR)*np.exp(-t/.075)*1.5)*v
def poof(v=1.): t=tt(.7); return (flt(nz(.7),200,2600)*np.interp(t,[0,.02,.12,.7],[0,1.3,.6,0])+np.sin(2*np.pi*np.cumsum(60+80*np.exp(-t/.04))/SR)*np.exp(-t/.09)*.9)*v
def marble(v=1.,d=1.1): x=thunder(.35*v,d); q=debris(d*.9,46)*.9*v; m=min(len(x),len(q)); x[:m]+=q[:m]; k=flt(nz(.3),500,4500)*np.exp(-tt(.3)/.03)*1.7*v; x[:len(k)]+=k; return x
for s_,S_,k_ in HT:
    v=S_**.75; t_=vt(s_); pan=r.uniform(-.15,.15)
    if k_ in 'LlF': P(t_,face(1.05*v),1.15,pan)
    if k_ in 'LFlcgBm': P(t_,punch(min(1.5,.95*v)),.95*max(1,.95*v/1.5),pan)
    P(t_,boom(.7+.35*S_,150,30,3.),.40*S_ if S_>1 else .25)
    if k_=='L' and s_ in(.30,2.96,4.12,8.06,15.92): P(t_,clang(.45*v),.55,pan)
    if k_=='s': P(t_-.03,slash(.24,1.5*v),1.5,pan); P(t_,shing(.7,2900),.42,-pan); P(t_,flt(metal(.4,900,12),400)*np.exp(-tt(.4)/.08),.55,pan)
    if k_ in 'FB': P(t_,flame(.4+.15*S_,1.2),.55*v,pan+.1)
    if k_=='B': P(t_,burst(1.2),1.3)
    if k_=='g': P(t_,flt(nz(.7),60,1400)*np.exp(-tt(.7)/.16),.8*v); P(t_+.02,debris(.8,26),.6); P(t_,thunder(.4*S_**.5,1.+.4*S_),.7)
    if k_=='m': P(t_,marble(v),1.15,pan)
    if S_>=1.9: P(t_,thunder(.5*S_**.5,1.2+.4*S_),.75)
import math
HID=lambda s:7.0<s<7.34 or 13.52<s<15.82
def scan(fn,th,gap,snd):
    g=np.arange(0,TEND,1/120.); p=_n.array([fn(q) for q in g]); v=_n.linalg.norm(_n.diff(p,axis=0),axis=1)*120; last=-9
    for i in range(1,len(v)-1):
        if v[i]>th and v[i]>=v[i-1] and v[i]>v[i+1] and g[i]-last>gap: snd(g[i],min(1.6,v[i]/th),p[i]); last=g[i]
tip=lambda M_,u:(lambda s:(lambda g,a:(g[0]+math.cos(math.radians(a))*u,g[1]+math.sin(math.radians(a))*u))(*M_.wpn(s)))
armed=lambda s:s<2.96 or 11.5<s<14.0 or 25.3<s<28.8
scan(tip(GL,300),5600,.13,lambda s,k,p: P(max(0,vt(s)-.08),whoo(.26,1.3),.62*k,.2) if armed(s) else None)
for M_,pa in((N_,-.25),(GL,.25)):
    hid=(lambda s:M_ is N_ and HID(s))
    for jn,th in(('haR',3400),('haL',3400),('ftL',3600)): scan(lambda s:tuple(M_.at(s)[JJ[jn],:2]),th,.16,lambda s,k,p: None if hid(s) else P(max(0,vt(s)-.07),whoo(.19,1.),.42*k,pa))
    scan(lambda s:tuple(M_.at(s)[0,:2]),2300,.22,lambda s,k,p: None if hid(s) else P(max(0,vt(s)-.10),whoo(.32,1.1),.55*k,pa))
# ---- feet: every step and landing, taken from the picture
for M_,pa,mt in((N_,-.2,1.15),(GL,.2,.85)):
    g=np.arange(0,TEND,1/240.)
    for n in('ftL','ftR'):
        y=_n.array([M_.at(q)[JJ[n],1] for q in g]); up=0.
        for i in range(1,len(y)):
            if y[i]<-30: up=max(up,-y[i])
            elif y[i-1]<-30:
                if not(M_ is N_ and HID(g[i])): v=min(1.5,.40+up/260.)*(.75 if M_ is N_ else 1.1); P(vt(g[i]),foot(r.uniform(.85,1.1)*mt,.9*v,.9),.95*v,pa)
                up=0.
for s_,pa,d in((.84,-.3,.4),(.80,.3,.4),(9.10,-.3,.4),(16.22,.3,.3),(16.84,.3,.35),(19.96,.3,.35),(25.04,.3,.35),(25.08,-.3,.35),(26.86,-.3,.5)): t=tt(d); Q(s_,flt(nz(d),500,4200)[:len(t)]*np.exp(-t/(d*.45))*1.1,.6,pa)
# ---- beat by beat
Q(0,riser(max(.12,vt(.30)),200,2600),.8); Q(.02,whoo(.28,1.4),.9)
Q(3.42,shing(.5),.35,.3); Q(3.42,punch(.6),.5,.3)
Q(4.13,debris(.7,16),.5); Q(5.30,whoo(.4,1.3),.9,-.2); Q(5.72,whoo(.4,1.3),.9,.2); Q(6.14,whoo(.45,1.5),1.); 
Q(7.02,poof(),1.1,.2); Q(7.05,wood(1.2),1.,.2); Q(7.32,poof(),1.1,-.2)
for i in range(7): Q(10.18+i*.115,foot(1.2,.8,.9),.75,-.1)
Q(9.62,riser(max(.1,vt(9.80)-vt(9.62)),70,900),.6)
for i,(x,h_,t0) in enumerate(COL): Q(t0,marble(.8,.9),.75,-.1-.15*i)
Q(11.0,flame(.4,1.2),.7); Q(FALL+.25,creak(max(.2,vt(12.0)-vt(FALL+.25))),.45,-.3); Q(12.14,marble(1.1),.9,-.35); Q(12.46,marble(.9),.7,-.45)
for q in(11.70,11.94,12.06): Q(q,slash(.14,1.1),.9,-.1); Q(q+.13,clang(.45),.9,.1); Q(q+.13,shing(.4,3600),.35)
a0=vt(11.62); d=vt(12.14)-a0; t=tt(d); w=np.sin(2*np.pi*np.cumsum(np.full(len(t),9.))/SR)**2; P(a0,flt(nz(d),300,3000)[:len(t)]*w*1.5,.8)
Q(12.34,whoo(.35,1.3),.9); Q(12.50,flt(metal(.4,2600,20),1200)*np.exp(-tt(.4)/.1),.6); Q(12.66,whoo(.3,1.5),1.)
Q(13.04,whoo(.4,1.2),.7); Q(13.36,riser(max(.1,vt(13.60)-vt(13.36)),90,1500),.5); Q(13.54,poof(),1.1); Q(13.62,shing(.8),.5)
for i in range(4): Q(14.06+.10*i,poof(.8),.65,-.5+.33*i); Q(14.87+.125*i,poof(.6),.4,.4-.25*i)
for q in CLN[:-1]: Q(q[0]-.10,whoo(.16,1.1),.7,.3*q[2]); Q(q[0]+.08,poof(.6),.4,.3*q[2])
Q(15.78,poof(.9),.6,.2); Q(16.10,riser(max(.1,vt(16.46)-vt(16.10)),50,1100),.8); Q(16.48,burst(1.5),1.6); Q(16.50,flame(1.0,1.6),1.1); Q(16.50,roar(.8,1.,85),.4)
for q in(17.20,17.46,17.68,17.94): Q(q,flame(.22,1.3),.7,.1)
Q(18.28,whoo(.45,1.4),.9); Q(18.60,flame(.3,1.3),.7); Q(18.84,whoo(.25,1.6),1.); Q(19.30,flt(nz(.35),200,3000)*np.linspace(.3,1.4,len(tt(.35))),.7); Q(19.02,flame(.9,1.4),.9)
# ---- the giants
Q(20.75,riser(max(.2,vt(21.1)-vt(20.75)),40,700),.8,-.1); Q(20.95,boom(1.8,75,26,3.),1.3); Q(20.95,flame(1.2,1.1),.8,-.1); Q(21.0,roar(1.,.9,120),.45,-.1); Q(21.40,boom(1.8,85,28,3.),1.3); Q(21.40,flame(1.1,1.5),1.); Q(21.42,roar(1.1,1.2,72),.95,.1)
P(vt(21.84),whoo(.3,1.6),1.2,-.4); P(vt(21.84)+.10,punch(.9),.7,-.3); P(vt(21.84)+.10,shing(.7),.5,-.3); P(vt(21.84)+.14,whoo(.3,1.6),1.2,.4); P(vt(21.84)+.24,punch(.9),.7,.3); P(vt(21.84)+.24,shing(.7,2900),.5,.3)
P(vt(22.30)-.5,riser(.5,80,2400),.8)
for i,q in enumerate(ORA): Q(q-.02,whoo(.11,1.1),.55,.25*(-1)**i)
Q(23.97,riser(max(.15,vt(24.24)-vt(23.97)),70,2200),.8); Q(24.27,clang(.6),.7); Q(24.30,debris(.8,14),.4)
Q(25.24,flame(.6,1.4),1.,.1); Q(25.3,shing(.9),.5,.1); Q(25.42,slash(.2,1.),.5,-.1); Q(25.95,shing(1.,3100),.55,-.1)
Q(26.18,riser(max(.2,vt(26.62)-vt(26.18)),60,2600),.8); Q(FIN,shing(1.8,2700),1.0); Q(FIN,burst(1.2),1.2); Q(FIN,boom(2.6,190,22,3.8),1.6)
t=tt(1.6); P(vt(27.2),flt(nz(1.6),200,900)[:len(t)]*np.interp(t,[0,.4,1.2,1.6],[0,1,1,0]),.12)
Q(28.62,shing(.5,3300),.4,-.1)
for q,g_ in((28.87,.8),(29.06,.6),(29.24,.6),(29.40,.5)): Q(q,flt(metal(.6,1300,14),500)*np.exp(-tt(.6)/.12),g_*.9); Q(q,wood(.8),g_)
Q(29.52,punch(1.1),1.1); Q(29.52,boom(.6,95,38,3.),1.0); Q(29.52,flt(nz(.4),300,2500)*np.exp(-tt(.4)/.08),.5)
for c in(4.95,7.14,9.14,9.90,11.02,13.60,16.44,20.02,21.36,24.72,26.18,27.30,27.66): P(vt(c)-.09,whoo(.20,1.4),.6)
# ---- music: his FUNK ESTRANHO. drop on the first clash, build-up while the beasts rise, second drop when they meet
F=1.12       # a little faster than the slowed track, for the pace of the fight
m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','2','-af',f'aresample=48000,asetrate={int(48000*F)},aresample={SR}','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
ax=np.arange(N)/SR; M_=np.zeros((N,2)); D1,D2=18.955/F,54.385/F; T1=vt(.30); T2=vt(22.30); TB=vt(21.36)
def lay(t0,t1,src):
    a,b=int(t0*SR),min(N,int(t1*SR)); q=m[int(src*SR):][:b-a]; f=np.ones(len(q)); k=int(.004*SR); f[:k]=np.linspace(0,1,k); f[-k:]=np.linspace(1,0,k); M_[a:a+len(q)]+=q*f[:,None]
lay(0,TB,D1-T1); lay(TB,T2,D2-(T2-TB)); lay(T2,TOT,D2)
M_*=.30/np.sqrt((M_[int(T1*SR):int(20*SR)]**2).mean())
lo=np.stack([flt(M_[:,c],hi=420,o=3) for c in(0,1)],1); K=lambda s0,s1,s2,s3,g:np.interp(ax,[vt(s0),vt(s1),vt(s2),vt(s3)],[0,g,g,0]); k=np.zeros(N)
for q in((4.50,4.54,4.98,5.06,.8),(7.02,7.08,7.98,8.06,.88),(13.34,13.40,13.56,13.62,.8),(14.02,14.1,14.9,15.0,.7),(16.05,16.12,16.42,16.48,.85),(20.0,20.1,20.7,20.9,.8),(23.98,24.04,24.2,24.26,.85),(25.46,25.55,26.54,26.64,.7),(27.1,27.4,30.0,30.1,.93)): k=np.maximum(k,K(*q))
M_=M_*(1-k[:,None])+lo*.95*k[:,None]; M_*=np.interp(ax,[vt(27.1),vt(27.6),TOT],[1,.6,.6])[:,None]
du=np.ones(N)
for s_,S_,_ in HT: du*=1-min(.6,.22*S_)*np.where(ax>=vt(s_),np.exp(-(ax-vt(s_))/.13),0)
# ---- the two of them
D=json.load(open('talk9.json')); VO=np.zeros((N,2)); V1=np.zeros(N)
for key,(tk,t_,sp,semi,g_,_dd) in D.items():
    a=2**(semi/12); fx='highpass=f=70,equalizer=f=170:t=q:w=1:g=%d,equalizer=f=420:t=q:w=1:g=-3,equalizer=f=2800:t=q:w=1.4:g=6,acompressor=threshold=-22dB:ratio=4:attack=4:release=80:makeup=5'%(3 if key[0]=='n' else 0)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'/home/claude/tts/out/{key}_{tk}.wav','-af',f'aresample=48000,asetrate={int(48000*a)},aresample=48000,atempo={sp/a:.4f},'+fx,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    on=np.where(np.abs(x)>.06*np.abs(x).max())[0]; x=x[max(0,on[0]-int(.012*SR)):on[-1]+int(.09*SR)]; x[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); q=np.abs(x)>.03; x=x*(.21*g_/np.sqrt((x[q]**2).mean())); x=np.tanh(x*1.25)/1.15
    if key=='g03': x=x[:int(.86*SR)]; x[-int(.18*SR):]*=np.linspace(1,0,int(.18*SR))
    i0=int(t_*SR); x=x[:N-i0]; p_=.5+(-.16 if key[0]=='n' else .16); VO[i0:i0+len(x),0]+=x*math.cos(p_*math.pi/2)*1.41; VO[i0:i0+len(x),1]+=x*math.sin(p_*math.pi/2)*1.41; V1[i0:i0+len(x)]+=x; print(key,tk,round(t_,2),'->',round(t_+len(x)/SR,2))
on=np.abs(V1)>.02; VO+=wet(VO,1)[:N]*.10
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(np.convolve(V1**2,np.ones(int(.06*SR))/int(.06*SR),'same')); e=np.minimum(1,e/.10); e=uniform_filter1d(maximum_filter1d(e,int(.16*SR)),int(.10*SR))
X=bus['sfx'][:N]; ft=bus['ft'][:N]; sx_=X*.36+wet(X,1)[:N]*.05; sx_=np.tanh(sx_*1.1); mix=sx_*(1-.66*e[:,None])+ft*.55*(1-.4*e[:,None])+M_*.82*(du*(1-.62*e))[:,None]+VO*1.55
mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.80); mix*=np.interp(ax,[0,.004,TOT-.10,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[2],SR,(mix*32767).astype(np.int16))
rm=lambda x,k=slice(None):round(20*math.log10(np.sqrt((x[k]**2).mean())+1e-9),1); print('voice',rm(V1[on]*1.55),'music under voice',rm((M_*1.05*(du*(1-.62*e))[:,None]).mean(1)[on]),'music alone',rm(M_*1.05),'sfx under voice',rm((sx_*(1-.66*e[:,None])).mean(1)[on]),'sfx',rm(sx_))
W_=int(.5*SR); print('level',[round(float(np.sqrt((mix[i:i+W_]**2).mean())),2) for i in range(0,N-W_,W_)])
