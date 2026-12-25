import sys,re
ARG=sys.argv[:]; sys.argv=['x']
from scene10 import *; from scene10 import J as JJ; TT_=TOT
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
def face(v=1.):         # a fist in the face: a hard crack, a slap, a body behind it
    t=tt(.30); return (flt(nz(.30),1100,5200)*np.exp(-t/.016)*2.1+flt(nz(.30),260,1200)*np.exp(-t/.04)*1.5+np.sin(2*np.pi*np.cumsum(70+170*np.exp(-t/.018))/SR)*np.exp(-t/.075)*1.5)*v
def poof(v=1.): t=tt(.7); return (flt(nz(.7),200,2600)*np.interp(t,[0,.02,.12,.7],[0,1.3,.6,0])+np.sin(2*np.pi*np.cumsum(60+80*np.exp(-t/.04))/SR)*np.exp(-t/.09)*.9)*v
def marble(v=1.,d=1.1): x=thunder(.35*v,d); q=debris(d*.9,46)*.9*v; m=min(len(x),len(q)); x[:m]+=q[:m]; k=flt(nz(.3),500,4500)*np.exp(-tt(.3)/.03)*1.7*v; x[:len(k)]+=k; return x

Q=lambda s,x,v=1.,p=0.: P(max(0,vt(s)),x,v,p)
# ---- every blow, taken from the picture's own list
src_=open('render10.py').read(); env={}
def water(d=.8,v=1.):
    t=tt(d); n=len(t); x=flt(nz(d),300,5200)[:n]*np.exp(-t/(d*.35))*1.4+flt(nz(d),40,220)[:n]*np.exp(-t/(d*.3))*2.4
    for i in range(int(14*d)): j=int(r.uniform(.05,d*.8)*SR); q=tt(.09); w_=np.sin(2*np.pi*np.cumsum(r.uniform(350,900)*(1+q*6))/SR)*np.exp(-q/.02)*.5; m=min(len(w_),n-j); x[j:j+m]+=w_[:m]
    return x*v
def sand(d=.8,v=1.): t=tt(d); n=len(t); return flt(nz(d),1500,8500)[:n]*np.interp(t/d,[0,.08,.5,1],[0,1,.6,0])*(.7+.3*np.sin(2*np.pi*23*t))*1.3*v
def cannon(v=1.): x=boom(1.4,110,28,3.2).copy(); c=flt(nz(.5),200,6000)*np.exp(-tt(.5)/.07)*2.2; x[:len(c)]+=c; return np.tanh(x*1.3)*v
L_='LFB'
def blow(s,S_,pw,pan=0.):
    h=vt(s); P(h-.09,whoo(.13,1.),.55,pan); P(h,punch(min(1.6,.6+.35*S_)),1.15,pan)
    if S_>=1.6: P(h,boom(.8+S_*.25,140,30,3.),.8,pan)
    if S_>=2.2: P(h,thunder(.45*S_**.5,1.4),.7,pan)
    if pw=='L' and S_>=1.9: P(h,water(.7),.45,pan)
    if pw=='F' and S_>=1.7: P(h,sand(.7),.5,pan); P(h,debris(.7,18),.5,pan)
for s_,S_,pw in ((.95,2.4,'L'),(3.36,1.6,'L'),(3.66,1.7,'F'),(6.06,2.2,'F'),(8.26,2.2,'L'),(8.98,1.7,'L'),(9.22,1.3,'L'),(9.40,1.3,'L'),(9.58,1.4,'L'),(9.80,2.4,'L'),(10.26,2.2,'L'),(12.34,2.2,'L'),(14.46,1.1,'F'),(14.62,1.1,'F'),(14.78,1.4,'F'),(18.20,2.5,'L'),(24.98,2.5,'L'),(26.64,2.6,'L')): blow(s_,S_,pw,.2 if pw=='L' else -.2)
for t_,w_,a_,re_ in AIR: blow(t_,1.2,'F' if w_=='H' else 'L')
# ---- steel
for i,q in enumerate([2.10,2.34,2.66,3.10,15.92,20.52,24.02]+[f_[0] for f_ in FAST]):
    Q(q-.10,slash(.16,1.),.6,.25*(-1)**i); Q(q,clang(.75 if q in(20.52,24.02,15.92) else .5),.95,.15*(-1)**i); Q(q,shing(.6,2100+i*137%1500),.45)
    if q in(20.52,24.02): Q(q,boom(1.6,110,28,3.),1.1)
# ---- the desert holds him, he bursts out
Q(0,sand(.9),1.); Q(0,boom(1.2,70,32,2.),.8); Q(.02,riser(max(.2,vt(.62)-.05),80,1800),.8); Q(.62,burst(1.2),1.2); Q(.62,water(.9),.8); Q(.62,sand(.8),.8)
# ---- sand in the eye, the storm
Q(4.36,sand(.5),1.3); Q(4.50,punch(.7),.8)
t=tt(vt(6.05)-vt(4.62)); P(vt(4.62),flt(nz(len(t)/SR),250,2600)[:len(t)]*(.6+.4*np.sin(2*np.pi*np.cumsum(np.linspace(2.5,7,len(t)))/SR))*np.interp(t/t[-1],[0,.15,.9,1],[0,1,1,0])*1.7,.9)
Q(6.28,boom(1.8,90,26,3.2),1.3); Q(6.28,debris(.9,30),.8); Q(6.28,sand(.9),.8)
# ---- the sea
Q(6.92,riser(max(.1,vt(7.02)-vt(6.92)),60,1200),.7); Q(7.02,water(1.4),1.5); Q(7.02,boom(1.6,100,28,3.),1.1); Q(7.05,roar(.9,.8,70),.5)
a0,a1=vt(7.3),vt(8.6); t=tt(a1-a0); P(a0,flt(nz(a1-a0),150,3200)[:len(t)]*np.interp(t/t[-1],[0,.2,.8,1],[0,1,1,0])*1.6,.9)
Q(8.26,water(.8),.9); Q(8.62,slash(.2,1.),.8); Q(8.62,clang(.3),.6); Q(8.74,water(1.0),1.1)
# ---- all cannons
Q(10.86,water(1.6),1.0); Q(10.86,creak(1.0),.7,-.3); Q(11.0,riser(max(.2,vt(11.4)-vt(11.0)),40,500),.7)
for i,q in enumerate(SHOT): Q(q,cannon(1.),1.25,-.4+.1*i); Q(q+.02,whoo(.18,1.2),.6,.1)
for q in(11.60,12.06): Q(q,slash(.2,1.2),.9); Q(q,shing(1.0,2900),.7); Q(q,clang(.6),.7)
Q(11.82,whoo(.3,1.5),.7,.4); Q(12.34,cannon(.8),1.2,.3); Q(12.36,whoo(.45,1.3),.9,.3)
Q(12.30,riser(max(.2,vt(12.68)-vt(12.30)),50,800),.5,.4); Q(12.76,boom(2.2,95,24,3.4),1.5,.3); Q(12.76,debris(1.4,44),1.1,.3); Q(12.76,sand(1.2),.8,.3)
# ---- the tomb
Q(13.6,sand(.5),.6); Q(13.92,boom(1.3,90,30,3.),1.3); Q(13.92,marble(1.0),.9)
for q in(14.46,14.62,14.78): Q(q,wood(1.3),1.0); Q(q+.01,debris(.35,8),.5)
Q(15.02,clang(.8),1.0); Q(15.02,boom(1.0,120,32,3.),1.0); Q(15.05,riser(max(.2,vt(15.44)-vt(15.05)),50,1600),.9); Q(15.44,burst(1.4),1.4); Q(15.44,debris(1.2,36),1.0); Q(15.44,water(.8),.6)
# ---- stones and sky
for i,(x,h_,t0) in enumerate(STN): Q(t0-.08,marble(.8,.9),.85,-.2+.13*i); Q(t0-.08,boom(.8,90,34,3.),.7)
Q(17.72,slash(.2,1.),.7); Q(17.90,riser(max(.15,vt(18.2)-vt(17.9)),120,3200),1.0); Q(18.20,debris(1.4,46),1.2); Q(18.20,boom(2.4,85,22,3.6),1.6); Q(18.20,water(1.0),.8)
# ---- the god and the beast
Q(19.10,riser(max(.2,vt(19.4)-vt(19.10)),40,900),.8,.3); Q(19.14,boom(1.8,75,26,3.),1.3,.2); Q(19.14,flame(1.3,1.4),1.0,.3); Q(19.50,roar(1.2,1.2,130),.55,.35)
Q(19.60,water(1.6),1.2,-.3); Q(19.62,boom(1.8,80,24,3.),1.2,-.3); Q(19.75,roar(1.4,1.4,62),.7,-.35)
for c in(19.98,20.08): P(vt(c),whoo(.3,1.6),1.0,-.4 if c<20 else .4); P(vt(c)+.10,punch(.9),.6); P(vt(c)+.10,shing(.7),.5)
Q(20.74,whoo(.4,1.2),.9,.2); Q(20.86,water(.5),.6,.3); Q(20.95,whoo(.3,1.4),.8,-.2); Q(21.0,punch(1.2),1.0,-.2); Q(21.0,roar(.9,1.,120),.45,-.2)
for q in(21.10,21.46): Q(q-.14,whoo(.28,1.5),1.0,.3); Q(q,punch(1.3),1.1,.3); Q(q,boom(1.5,100,26,3.2),1.2,.3); Q(q,debris(.8,24),.7,.3)
Q(21.66,whoo(.45,1.6),1.1,-.2); Q(22.06,punch(.9),.8,-.2); Q(22.06,debris(.5,14),.5)
Q(22.18,roar(1.3,1.5,58),.8,-.1); Q(22.30,water(1.2),1.0,.3); Q(22.55,riser(max(.15,vt(22.72)-vt(22.55)),60,700),.7,.3); Q(22.72,water(1.6),1.4,.3); Q(22.72,boom(2.0,80,22,3.4),1.3,.3)
# ---- blades locked, the hand cannon
for i,q in enumerate(np.arange(24.05,24.9,.085)): Q(q,zap(.14,.8),.55,.3*(-1)**i); Q(q,debris(.2,5),.25)
a0,a1=vt(24.02),vt(24.95); t=tt(a1-a0); P(a0,flt(metal(a1-a0,1900,18),900)[:len(t)]*np.linspace(.2,1,len(t))*.35,.8)
Q(24.5,riser(max(.2,vt(24.98)-vt(24.5)),90,3000),.9); Q(24.98,cannon(1.2),1.5); Q(24.99,water(1.0),.9)
# ---- the sun of Egypt, one cut
a0,a1=vt(25.66),vt(26.60); P(a0,flame(a1-a0,1.3,60,1800),.8); Q(25.7,riser(max(.3,a1-a0),50,2600),.8); Q(26.20,shing(.9,3100),.55)
Q(FIN,shing(1.8,2700),1.0); Q(FIN,burst(1.2),1.2); Q(FIN,boom(2.6,190,22,3.8),1.6); Q(26.72,clang(.35),.5); Q(26.9,whoo(.5,1.0),.5,.2)
# ---- the crown, and the sand takes him
Q(27.5,shing(.6,4200),.3); Q(28.26,chime(880),.7,-.1); Q(28.30,shing(.7,3600),.35)
a0=vt(29.55); P(a0,sand(1.7),.9,.2); Q(29.25,clang(.3),.5,.2); Q(29.45,wood(.8),.6,.2); Q(29.86,punch(.6),.6,.2); Q(30.3,sand(.9),.5,.2)
for c in(1.06,2.62,4.10,5.30,6.90,8.90,10.80,13.40,15.90,18.90,19.68,21.80,25.62,27.34): P(vt(c)-.09,whoo(.20,1.4),.5)
# ---- whooshes of blades, hands, bodies
def scan(fn,th,gap,snd):
    g=np.arange(0,TEND,1/120.); p=_n.array([fn(q) for q in g]); v=_n.linalg.norm(_n.diff(p,axis=0),axis=1)*120; last=-9
    for i in range(1,len(v)-1):
        if v[i]>th and v[i]>=v[i-1] and v[i]>v[i+1] and g[i]-last>gap: snd(g[i],min(1.6,v[i]/th),p[i]); last=g[i]
tip=lambda M_,u:(lambda s:(lambda g,a:(g[0]+math.cos(math.radians(a))*u,g[1]+math.sin(math.radians(a))*u))(*M_.wpn(s)))
HID=lambda s:13.95<=s<15.44
for M_,u,pa in((PR,230,-.25),(PH,300,.25)):
    scan(tip(M_,u),5200,.14,lambda s,k,p: None if (M_ is PR and HID(s)) else P(max(0,vt(s)-.08),whoo(.24,1.3),.5*k,pa))
    for jn,th in(('haR',3400),('haL',3400),('ftL',3600)): scan(lambda s:tuple(M_.at(s)[JJ[jn],:2]),th,.16,lambda s,k,p: None if (M_ is PR and HID(s)) else P(max(0,vt(s)-.07),whoo(.19,1.),.36*k,pa))
    scan(lambda s:tuple(M_.at(s)[0,:2]),2300,.22,lambda s,k,p: None if (M_ is PR and HID(s)) else P(max(0,vt(s)-.10),whoo(.32,1.1),.5*k,pa))
# ---- feet: every step and landing, taken from the picture
for M_,pa,mt in((PR,-.2,.95),(PH,.2,1.1)):
    g=np.arange(0,TEND,1/240.)
    for n in('ftL','ftR'):
        y=_n.array([M_.at(q)[JJ[n],1] for q in g]); up=0.
        for i in range(1,len(y)):
            if y[i]<-30: up=max(up,-y[i])
            elif y[i-1]<-30:
                if not(M_ is PR and HID(g[i])) and not(M_ is PH and g[i]>29.6): v=min(1.5,.40+up/260.); P(vt(g[i]),foot(r.uniform(.85,1.1)*mt,.9*v,.9),.95*v,pa)
                up=0.
# ---- music: FUNK "EMPIRE" (his file). the drop lands on the first kick, the second drop when the god rises
F=1.0
m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','2','-af','aresample=48000,aresample=%d'%SR,'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
ax=np.arange(N)/SR; M_=np.zeros((N,2)); mono=m.mean(1); w_=int(.01*SR); env=np.sqrt(np.convolve(mono[:int(100*SR)]**2,np.ones(w_)/w_,'same'))
def onset(a,b): q=env[int(a*SR):int(b*SR):w_]; d_=np.diff(q); return a+(int(np.argmax(d_))+1)*.01
D1=onset(45.0,48.0); D2=D1+.302*round((76.0-D1)/.302)
T1=vt(.95); T2=vt(19.14)
def lay(t0,t1,src):
    a,b=int(t0*SR),min(N,int(t1*SR)); q=m[int(src*SR):][:b-a]; f=np.ones(len(q)); k=int(.004*SR); f[:k]=np.linspace(0,1,k); f[-k:]=np.linspace(1,0,k); M_[a:a+len(q)]+=q*f[:,None]
lay(0,T2,D1-T1); lay(T2,TOT,D2); print('D1',round(D1,2),'D2',round(D2,2))
M_*=.30/np.sqrt((M_[int(T1*SR):int(20*SR)]**2).mean())
lo=np.stack([flt(M_[:,c],hi=420,o=3) for c in(0,1)],1); K=lambda s0,s1,s2,s3,g:np.interp(ax,[vt(s0),vt(s1),vt(s2),vt(s3)],[0,g,g,0]); k=np.zeros(N)
for q in((4.50,4.56,4.95,5.05,.7),(6.6,6.7,6.95,7.02,.85),(13.92,14.0,15.3,15.44,.85),(17.9,17.95,18.15,18.2,.8),(24.05,24.15,24.9,24.98,.6),(25.6,25.7,26.56,26.64,.8),(27.2,27.5,30.4,30.45,.9)): k=np.maximum(k,K(*q))
M_=M_*(1-k[:,None])+lo*.95*k[:,None]; M_*=np.interp(ax,[vt(27.1),vt(27.6),TOT],[1,.65,.65])[:,None]
du=np.ones(N)
for s_,S_ in((.95,2.4),(3.36,1.6),(6.06,2.2),(8.26,2.2),(9.80,2.3),(10.26,2.),(12.34,2.2),(12.76,2.),(15.44,2.3),(18.20,2.5),(20.52,2.4),(24.98,2.5),(26.64,2.6)): du*=1-min(.55,.2*S_)*np.where(ax>=vt(s_),np.exp(-(ax-vt(s_))/.13),0)
# ---- the two of them
D=json.load(open('talk10.json')); VO=np.zeros((N,2)); V1=np.zeros(N)
for key,(tk,t_,sp,semi,g_,_dd) in D.items():
    a=2**(semi/12); fx='highpass=f=70,equalizer=f=170:t=q:w=1:g=%d,equalizer=f=420:t=q:w=1:g=-3,equalizer=f=2800:t=q:w=1.4:g=6,acompressor=threshold=-22dB:ratio=4:attack=4:release=80:makeup=5'%(3 if key[0]=='h' else 0)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'/home/claude/tts/out/{key}_{tk}.wav','-af',f'aresample=48000,asetrate={int(48000*a)},aresample=48000,atempo={sp/a:.4f},'+fx,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    on=np.where(np.abs(x)>.06*np.abs(x).max())[0]; x=x[max(0,on[0]-int(.012*SR)):on[-1]+int(.09*SR)]; x[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); q=np.abs(x)>.03; x=x*(.21*g_/np.sqrt((x[q]**2).mean())); x=np.tanh(x*1.25)/1.15
    if len(x)>_dd*SR*1.15+.1*SR: x=x[:int(_dd*SR*1.15+.1*SR)]; x[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
    i0=int(t_*SR); x=x[:N-i0]; p_=.5+(-.16 if key[0]=='p' else .16); VO[i0:i0+len(x),0]+=x*math.cos(p_*math.pi/2)*1.41; VO[i0:i0+len(x),1]+=x*math.sin(p_*math.pi/2)*1.41; V1[i0:i0+len(x)]+=x; print(key,tk,round(t_,2),'->',round(t_+len(x)/SR,2))
on=np.abs(V1)>.02; VO+=wet(VO,1)[:N]*.10
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(np.convolve(V1**2,np.ones(int(.06*SR))/int(.06*SR),'same')); e=np.minimum(1,e/.10); e=uniform_filter1d(maximum_filter1d(e,int(.16*SR)),int(.10*SR))
X=bus['sfx'][:N]; ft=bus['ft'][:N]; sx_=X*.36+wet(X,1)[:N]*.05; sx_=np.tanh(sx_*1.1); mix=sx_*(1-.66*e[:,None])+ft*.55*(1-.4*e[:,None])+M_*.82*(du*(1-.62*e))[:,None]+VO*1.55
mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.80); mix*=np.interp(ax,[0,.004,TOT-.10,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[2],SR,(mix*32767).astype(np.int16))
rm=lambda x,k=slice(None):round(20*math.log10(np.sqrt((x[k]**2).mean())+1e-9),1); print('voice',rm(V1[on]*1.55),'music under voice',rm((M_*1.05*(du*(1-.62*e))[:,None]).mean(1)[on]),'music alone',rm(M_*1.05),'sfx under voice',rm((sx_*(1-.66*e[:,None])).mean(1)[on]),'sfx',rm(sx_))
W_=int(.5*SR); print('level',[round(float(np.sqrt((mix[i:i+W_]**2).mean())),2) for i in range(0,N-W_,W_)])
