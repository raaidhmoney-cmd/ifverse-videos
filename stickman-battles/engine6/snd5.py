import sys,types,json,os,math,random,subprocess,numpy as np; sys.path.insert(0,'/home/claude/studio/usb5')
R1=json.load(open('r5.json')); TOT=R1['N']/60.; T=R1['T']
src=open('/home/claude/studio/usb2/snd.py').read().split('# ambience')[0].replace('558/24',f'{TOT}'); D_=os.getcwd(); os.chdir('/home/claude/studio/usb2/f3'); exec(src); r=np.random.RandomState(5); from scipy.io import wavfile as wf; from scipy.signal import fftconvolve
s5=open('snd5.py').read(); exec(s5[s5.index("def foot("):s5.index("AN=dict(")]); exec(s5[s5.index("def ir("):s5.index("ax=np.arange")]); s9=open('snd9.py').read(); exec(s9[s9.index("def fd("):s9.index("# ---- the air of")]); os.chdir(D_)
VT=lambda t: next((i for i,v in enumerate(T) if v>=t-1e-9),len(T))/60.
def shing(d=1.1,b=2300): return metal(d,b,16)*np.exp(-tt(d)/.35)*.9+flt(nz(d),5000,12000)*np.exp(-tt(d)/.09)*.7
def clang(v=1.): 
    x=np.zeros(int(1.6*SR)); 
    for q,g in((punch(.5*v),.9),(plate(.9),.9),(metal(1.4,1500,20)*np.exp(-tt(1.4)/.30),.55)): m=min(len(x),len(q)); x[:m]+=q[:m]*g
    return np.tanh(x*1.2)
def hum(d): t=tt(d); f=58+6*np.sin(t*5); ph=2*np.pi*np.cumsum(f)/SR; x=np.tanh(2.2*np.sin(ph))+.6*np.sin(ph*2.01)+.35*np.sin(ph*3.02+3*np.sin(t*31)); return x*(.75+.25*np.sin(t*2*np.pi*13))*fd(d,.05,.12)
def zap(d=.12): t=tt(d); return flt(nz(d),1500,9000)*np.exp(-t/.03)*(np.sin(t*2*np.pi*r.uniform(60,140))>0)*1.3
P=lambda *a,**k: put('sfx',*a,**k)


def zap2(d=.3,f0=2600,f1=300): t=tt(d); f=f1+(f0-f1)*np.exp(-t/(d*.22)); ph=2*np.pi*np.cumsum(f)/SR; return (np.tanh(2.2*np.sin(ph+1.6*np.sin(ph*.5)))*.8+flt(nz(d),2500,9000)*.35*np.exp(-t/(d*.2)))*np.exp(-t/(d*.42))*np.minimum(1,t/.002)
def lhum(d,f=92): t=tt(d); ph=2*np.pi*f*t; return (np.tanh(3*np.sin(ph+.8*np.sin(2*np.pi*7*t)))*.5+.35*np.sin(ph*4.02+2*np.sin(2*np.pi*31*t))+.25*np.sin(ph*8.03)+flt(nz(d),2500,8000)[:len(t)]*.12)*fd(d,.015,.05)
def ping(f=2400,d=.9): t=tt(d); return sum(g*np.sin(2*np.pi*f*k*t+r.uniform(0,6))*np.exp(-t/(d*c)) for k,g,c in((1,1,.30),(2.76,.6,.18),(5.4,.35,.10),(8.9,.2,.06)))*np.minimum(1,t/.001)
def glass(v=1.,n=46,d=1.5):
    x=np.zeros(int(d*SR)); c=flt(nz(.16),1800,14000)*np.exp(-tt(.16)/.022)*2.2; x[:len(c)]+=c; c=flt(nz(.4),700,5000)*np.exp(-tt(.4)/.06); x[:len(c)]+=c
    for i in range(n):
        q=ping(r.uniform(2300,7800),r.uniform(.15,.5))*r.uniform(.06,.34)*v; s0=int(min(d-.55,abs(r.normal(0,.28))+.01*(i>8))*SR); m=min(len(q),len(x)-s0); x[s0:s0+m]+=q[:m]
    return x*v
def lhit(q_,pw,pan=0.): h=VT(q_); P(h-.10,whoo(.11),.6,pan); P(h,punch(pw),1.3,pan); P(h,zap2(.28,3400,160),.55,pan)
v0=0.; P(0,lhum(VT(.62)),.75,0); P(0,ping(2900,.7),.5,.3); P(VT(.24),zap2(.22,1800,500),.6,.1); lhit(.50,1.25,-.2); P(VT(.50),boom(.8,130,34,2.6),.8)
for i,q_ in enumerate((1.10,1.35,1.60)): P(VT(q_-.2),zap2(.26,3000-200*i,420),.8,-.2); P(VT(q_),ping(2300+500*i,1.),.85,.25); P(VT(q_)+.01,zap2(.3,900,2600),.45,.1+.3*(i-1))
P(VT(1.62),glass(.35,10,.8),.3,.3); a,b=VT(2.36),VT(3.3); P(a,zap2(.2,300,1500),.6,-.1); P(a,lhum(b-a,118),.5,0); P(VT(2.56),whoo(.2,1.6),1.1,0); P(VT(2.58),zap2(.25,1500,300),.7,0)
h=VT(2.70); P(h,glass(1.2,60),1.15,.1); P(h,punch(.9),.8,.1); P(h,boom(.6,110,40,2.2),.5); P(VT(2.75),glass(.5,26,1.4),.4,-.2)
h=VT(3.45); P(h-.16,whoo(.17,1.3),.9,.1); P(h,punch(1.45),1.45,-.1); P(h,boom(1.,140,30,3.2),1.0); P(h,ping(1500,.5),.4); x=flt(nz(.5),300,3200)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); P(VT(3.5),x,.4,-.35)
P(VT(3.86),ping(1900,1.),.45,.2); P(VT(4.05),riser(.18,1200,5200),.35,.2)
for i,(q_,p_) in enumerate(((4.32,.1),(4.44,.4),(4.56,.0))): P(VT(q_),ping(1700+420*i,1.1),.6,p_); P(VT(q_),whoosh(.2,1500,8000,.3),.35,p_)
for i,(q_,p_) in enumerate(((4.85,.1),(5.35,.4),(5.85,.0))): h=VT(q_); P(VT(q_-.2),zap2(.34,3300,300),.9,-.1); P(h,glass(1.1,54),1.1,p_); P(h,punch(.8),.7,p_)
P(VT(5.92),whoo(max(.2,VT(6.33)-VT(5.92)),1.6),1.1,.1); h=VT(6.35); P(h,punch(1.5),1.7,-.1); P(h,boom(2.,165,24,3.4),1.4); P(h+.02,swp(1.6,72,22,1)*np.exp(-tt(1.6)/.8),.9); P(h,ping(1100,.8),.5); P(VT(6.45),whoo(.45,1.1),.6,-.2)
h=VT(6.95); P(h,punch(1.35),1.1,-.3); P(h,boom(1.1,120,28,3.),.9,-.2); P(h+.02,debris(.8,34),.45,-.3)
for i in range(5): P(VT(7.18+.06*i),ping(2000+260*i,.7),.32,.2+.05*i); P(VT(7.18+.06*i),whoosh(.2,900,6000,.3),.25,.2)
for k_,(th,nb) in enumerate(((8.40,2),(9.40,3),(10.40,5))):
    a,b=VT(th-.27),VT(th); P(a,zap2(.4,3400,260),1.0,-.3); P(a,lhum(max(.12,b-a+.09),100+12*k_),.7,0)
    for i in range(nb): q=a+(b-a)*(i+1)/(nb+1.); P(q,ping(2100+330*i,.8),.75,.1+.08*i)
    lhit(th,1.15+.15*k_,.3); P(b,boom(.8,130,34,2.6),.7,.2)
P(VT(10.42),glass(1.,60),.9,.3)
for q_,pw in((10.95,1.15),(11.50,1.25),(12.05,1.5)): lhit(q_,pw,.05)
P(VT(12.05),boom(1.,140,30,3.2),1.0); x=flt(nz(.5),300,3200)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); P(VT(12.1),x,.4,.35)
for i in range(13): q=VT(12.62+.034*i); P(q,ping(1300+150*i,.8),.38,-.5+i/13.); P(q,whoosh(.2,700,6000,.3),.3,-.5+i/13.)
h=VT(13.05); P(h,boom(1.2,90,32,2.8),.9); P(h,ping(800,1.6),.6)
a,b=VT(14.05),VT(15.28); P(a,riser(b-a-.05,60,2600),1.0); P(a,lhum(b-a-.05,70),.8)
for i in range(20): P(a+(b-a-.1)*(i/20)**.7,zap(r.uniform(.05,.12)),.2+.35*i/20,r.uniform(-.3,.3))
for j in range(26,31): P(j*.4689332,boom(.5,70,38,2.2),.55+.13*(j-26)); P(j*.4689332,ping(1200+200*(j-26),.6),.25)
x=flt(nz(.6),300,5000)*np.linspace(0,1,int(.6*SR))**2; P(VT(5.85)+.02,x[:int(max(.1,VT(6.33)-VT(5.85))*SR)],.5,.1)
q0=VT(16.72); x=tt(max(.1,VT(16.85)-q0)); P(q0,(np.sin(2*np.pi*np.cumsum(300+2600*(x/x[-1])**2)/SR)*.5+flt(nz(x[-1]+.01),1500,9000)[:len(x)]*.6)*np.minimum(1,x/.05),.9)
h=VT(15.30); P(h,zap2(.6,4200,120),1.3); P(h,boom(1.2,150,30,3.2),1.1); a,b=h,VT(16.84); P(a,lhum(b-a,96)*np.linspace(.6,1.3,int((b-a)*SR))[:len(tt(b-a))],.8); P(a,riser(b-a,180,3400),.8)
for n_ in range(1,34):
    tq=15.30+1.42*((n_/34.)**(1/2.2)); P(VT(tq),ping(1500+90*n_,.4),.30+.012*n_,r.uniform(-.6,.6))
for i in range(12): P(VT(15.9+i*.075),flt(nz(.06),2500,12000)*np.exp(-tt(.06)/.01),.5+.04*i,r.uniform(-.5,.5))
h=VT(16.85); P(h,punch(1.5),2.0); P(h,boom(2.8,190,22,3.8),1.8); P(h,zap2(.9,5000,70),1.3); P(h,glass(1.5,110,1.9),1.5,-.2); P(h+.03,glass(1.3,90,1.9),1.2,.4); P(h+.02,swp(2.2,80,20,1)*np.exp(-tt(2.2)/1.),1.1); P(VT(17.1),glass(.7,50,1.9),.6,0)
h=VT(17.75); P(h,punch(1.35),1.2,.3); P(h,boom(1.1,120,28,3.),.9,.2); P(h,glass(.7,34,1.2),.6,.3)
# ---- feet: every landing found in the movement itself
from scene5 import A,B,J
g=np.arange(0,18.5,1/240.); ns=0
for q,F_ in enumerate((A,B)):
    for s in'LR':
        z=np.array([-F_.at(t)[J['to'+s],1] for t in g]); lo=np.percentile(z,8); up=True; last=-1
        for i in range(3,len(g)):
            if z[i]>lo+14: up=True
            elif up and z[i]<lo+7 and g[i]-last>.12 and not(q==1 and (2.12<g[i]<2.7 or 4.0<g[i]<6.45 or g[i]>16.8)) and not(q==0 and (6.3<g[i]<9.6 or 14.0<g[i]<17.2)):
                up=False; last=g[i]; v=min(1.2,max(.35,(z[i-3]-z[i])/12)); 
                if g[i]>.15: put('ft',VT(g[i]),foot(r.uniform(.9,1.15),.25 if q==0 else .9,.6),.8*v,(-.25,.25)[q]); ns+=1
print('steps',ns)
# ---- the phonk he chose: its heaviest beat falls on the last kick
f=sys.argv[1]; m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
mono=m.mean(1); k_=flt(mono,hi=120); h_=512; e=np.array([np.sqrt((k_[i:i+1024]**2).mean()) for i in range(0,len(k_)-1024,h_)]); on=np.maximum(0,np.diff(e,prepend=e[0])); hit=VT(16.85); j1=VT(.12); best=None; w=lambda t:on[max(0,int(t*SR/h_)-1):int(t*SR/h_)+2].max()
best=(0,0)
for c in np.arange(0,0,1) if 1 else np.arange(hit+.2,len(mono)/SR-(TOT-hit)-.2,h_/SR):
    if on[int(c*SR/h_)]<np.percentile(on,97.5): continue
    v=2.2*w(c)+sum(w(c-hit+VT(t)) for t in(.12,1.10,3.36,4.36,6.90,8.72,9.30,10.10,11.42,12.12,13.22))
    if best is None or v>best[0]: best=(v,c)
off=float(sys.argv[2]); print('music from',round(off,3)); M_=m[int(off*SR):int(off*SR)+N].copy(); M_=np.pad(M_,((0,max(0,N-len(M_))),(0,0))); M_*=.28/np.sqrt((M_**2).mean())
ax=np.arange(N)/SR; du=np.ones(N)
for t,d in((.50,.35),(2.70,.35),(3.45,.4),(4.85,.3),(5.35,.3),(5.85,.3),(6.35,.5),(6.95,.3),(8.40,.35),(9.40,.35),(10.40,.4),(10.95,.3),(11.50,.3),(12.05,.4),(15.30,.4),(16.85,.5)): c=VT(t); du*=1-d*np.where(ax>=c,np.exp(-(ax-c)/.14),0)
lo=np.stack([flt(M_[:,c],hi=700,o=3) for c in(0,1)],1); k=np.interp(ax,[VT(14.0),VT(14.3),VT(15.25),VT(15.30)],[0,.5,.7,0]); k=np.maximum(k,np.interp(ax,[hit-.16,hit-.05,hit-.001,hit],[0,.6,.6,0])); M_=M_*(1-k[:,None])+lo*.8*k[:,None]
X=bus['sfx']; ft=bus['ft']; X=X[:N]; ft=ft[:N]; mix=X*.36+wet(X,1)[:N]*.06+ft*.9+M_*1.75*(1-(1-du[:,None])*.45); mix=mix[:N]; mix*=np.interp(ax,[0,hit-.06,hit-.055,hit-.004,hit],[1,1,.3,.3,1])[:,None]; mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.62); mix*=np.interp(ax,[0,.005,TOT-.35,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[3],SR,(mix*32767).astype(np.int16))
rm=lambda x:round(20*math.log10(np.sqrt((x**2).mean())+1e-9),1); print('mix',rm(mix),'music',rm(M_*1.75),'sfx',rm(X*.36),'feet',rm(ft*.5))
