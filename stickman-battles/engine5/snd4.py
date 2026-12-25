import sys,types,json,os,math,random,subprocess,numpy as np; sys.path.insert(0,'/home/claude/studio/usb4')
R1=json.load(open('r4.json')); TOT=R1['N']/60.; T=R1['T']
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

def sprg(d=.45,f0=180,f1=620,wb=14,dep=.18): t=tt(d); f=(f0+(f1-f0)*(t/d)**.7)*(1+dep*np.sin(2*np.pi*wb*t)*np.exp(-t/.2)); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.45*np.sin(2*ph)+.2*np.sin(3.01*ph))*np.exp(-t/(d*.45))*np.minimum(1,t/.004)
def boing(v=1.): t=tt(.75); f=(150+190*np.exp(-t/.05))*(1+.16*np.sin(2*np.pi*(11+7*t)*t)*np.exp(-t/.35)); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.6*np.sin(2.01*ph)+.25*np.sin(3.98*ph))*np.exp(-t/.20)*v
def strch(d,f0=160,f1=900): t=tt(d); f=f0+(f1-f0)*(t/d)**1.5; ph=2*np.pi*np.cumsum(f*(1+.04*r.randn(len(t)).cumsum()/60))/SR; return (np.tanh(2.5*np.sin(ph))*.4+flt(nz(d),700,3200)*.5)*np.minimum(1,t/.02)*fd(d,.02,.03)
def slap(pw=1.): return np.tanh(1.3*punch(pw))+0*0
def rhit(q_,pw,pan=0.,bo=.55): h=VT(q_); P(h-.12,whoo(.13),.7,pan); P(h,punch(pw),1.25,pan); P(h,flt(nz(.12),900,7000)*np.exp(-tt(.12)/.02),.9,pan); P(h+.02,boing(),bo,pan)
def gdrop(d=1.4,v=1.): t=tt(d); f=34+90*np.exp(-t/.10); return np.tanh(2.6*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t/(d*.35))*v
def ghum(d): t=tt(d); f=46+5*np.sin(t*4); ph=2*np.pi*np.cumsum(f)/SR; return (np.tanh(2*np.sin(ph))+.4*np.sin(ph*3.01+2*np.sin(t*19))+flt(nz(d),150,900)[:len(t)]*.25)*(.8+.2*np.sin(t*2*np.pi*7))*fd(d,.06,.12)
P(0,strch(.12,300,700),.5,.2); rhit(.12,1.15,-.1); P(VT(.36),strch(.16,260,800),.5,.2); rhit(.52,1.2,-.1)
P(VT(.82),strch(.16,260,800),.55,.2); h=VT(1.0); P(h,gdrop(1.),1.0,-.1); P(h,boom(.7,95,36,2.4),.8); a,b=VT(1.0),VT(1.6); P(a,ghum(b-a),.6,-.1); h=VT(1.34); P(h,punch(1.2),1.1); P(h,gdrop(1.),.9); P(h+.02,debris(.6,24),.5,.1); P(VT(1.62),strch(.18,900,220),.5,.2)
a,b=VT(1.78),VT(2.36); P(a,ghum(b-a),.7); P(a,riser(b-a,80,800),.55,.2); h=VT(2.46); P(h-.2,whoo(.21,1.4),1.,.2); P(h,punch(1.4),1.4,.2); P(h,gdrop(1.6),1.3); P(h,boom(1.2,130,28,3.),1.); P(h+.03,debris(.9,44),.6,.2); P(VT(2.54),boing(1.2),1.0,.2); P(VT(2.62),whoo(.4,1.2),.7,.1)
rhit(3.06,1.5,-.1,.7); P(VT(3.06),boom(1.1,140,30,3.2),1.0); x=flt(nz(.5),300,3200)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); P(VT(3.12),x,.4,-.35)
P(VT(3.66),riser(max(.15,VT(4.0)-VT(3.66)),90,1300),.6); h=VT(4.02); P(h,punch(1.5),1.5,.2); P(h,gdrop(2.),1.5); P(h,boom(1.6,150,24,3.4),1.2); P(h+.03,debris(1.1,60),.6,.2); a,b=VT(4.06),VT(4.29); P(a,strch(b-a,120,420),.7,.2); P(VT(4.30),boing(1.4),1.2,.2); P(VT(4.32),whoo(.5,1.4),1.0,.1)
a,b=VT(4.75),VT(5.32); x=tt(b-a); P(a,np.sin(2*np.pi*np.cumsum(1500-900*x/(b-a))/SR)*np.minimum(1,x/.1),.22,-.1); P(b-.3,whoo(.3,1.6),1.1,-.1); rhit(5.34,1.5,-.1,.9); h=VT(5.34); P(h,boom(2.,165,24,3.4),1.4); P(h+.02,swp(1.6,72,22,1)*np.exp(-tt(1.6)/.8),.9)
P(VT(5.46),whoo(.45,1.1),.7,-.2); h=VT(5.98); P(h,punch(1.4),1.2,-.3); P(h,boom(1.1,120,28,3.),.9,-.2); P(h+.02,debris(.9,40),.5,-.3); P(h+.01,sprg(.35,150,330),.6,.3)
for q_ in(6.32,6.86): P(VT(q_),sprg(.38,170,520),.6,.3)
for q_ in(6.74,7.34): P(VT(q_),sprg(.25,300,140),.5,.3)
a,b=VT(7.10),VT(7.98); P(a,ghum(b-a),.6,-.15); P(a+.03,debris(.8,26),.5,-.1); x=flt(nz(.6),60,400)*np.exp(-tt(.6)/.25); P(a,x,.9)
for i,(q0,q1,q2) in enumerate(((7.72,8.05,8.30),(7.97,8.29,8.55))): P(VT(q0),whoo(max(.2,VT(q1)-VT(q0)),1.2),1.0,.1); P(VT(q1),boing(1.2),1.15,.3); P(VT(q1),punch(.7),.6,.3); h=VT(q2); P(h,punch(1.2),1.2,-.2); P(h,flt(nz(.4),200,2600)*np.exp(-tt(.4)/.07),.9,-.2); P(h+.01,debris(.8,40),.8,-.2)
P(VT(8.62),sprg(.25,420,160),.7,.3)
for q_,pn in((8.70,.3),(8.90,.4),(9.28,.3),(9.38,.1),(9.62,-.4),(9.76,.1)): P(VT(q_),boing(1.),.75,pn); P(VT(q_),punch(.5),.35,pn); P(VT(q_)+.02,whoo(.16,1.2),.5,pn*.5)
for q_ in(9.10,9.50,9.90): rhit(q_,1.2,-.1,.7)
# weight is gone
h=VT(10.25); P(h,boom(1.8,60,150,2.4),1.1); P(h,swp(1.4,40,160,1)*np.exp(-tt(1.4)/.6),.9); a,b=VT(10.3),VT(12.6); t=tt(b-a); P(a,(np.sin(2*np.pi*(196*t+.8*np.sin(t*3)))+.6*np.sin(2*np.pi*294*t+np.sin(t*2.1))+.4*np.sin(2*np.pi*392*t))*fd(b-a,.3,.3)*(.7+.3*np.sin(t*5)),.20); P(VT(10.45),sprg(.5,420,200),.4,.3)
for q_,pw in((11.62,1.1),(11.94,1.2),(12.30,1.45)): h=VT(q_); P(h-.13,whoo(.14),.8,-.1); P(h,punch(pw),1.35); P(h,gdrop(.7),.6)
P(VT(12.30),boom(1.0,130,30,3.),.9)
a,b=VT(13.0),VT(14.54); P(a,ghum(b-a),1.0); P(a,riser(b-a,45,1900),1.0); t=tt(b-a); P(a,strch(b-a,90,1100)*(t/(b-a))**1.5,.9,.1); P(a,gdrop(1.6),1.0)
for i in range(26): u=(i/26)**.7; P(a+(b-a)*u,zap(r.uniform(.05,.12)),.2+.4*u,r.uniform(-.4,.4)); P(a+(b-a)*u,flt(nz(.15),200,1600)*np.exp(-tt(.15)/.03),.3+.5*u,r.uniform(-.4,.4))
h=VT(14.55); P(h,boing(1.6),1.5,.1); P(h,boom(1.2,200,40,3.),1.2); P(h+.02,strch(max(.1,VT(14.79)-h-.02),150,1000),.8,.1); P(VT(14.62),whoo(max(.15,VT(14.80)-VT(14.62)),1.8),1.3)
h=VT(14.80); P(h,punch(1.5),2.0); P(h,boom(2.8,190,22,3.8),1.8); P(h,flt(nz(.25),700,8000)*np.exp(-tt(.25)/.03),1.2); P(h+.03,boing(1.5),1.2); P(h+.02,swp(2.2,80,20,1)*np.exp(-tt(2.2)/1.),1.1); P(h+.05,debris(1.4,60),.6,.2)
a,b=VT(14.92),VT(15.84); x=tt(b-a); P(a,np.sin(2*np.pi*np.cumsum(500+1300*(x/(b-a))**.6)/SR)*np.interp(x,[0,.08,b-a],[0,1,.12]),.28,-.3); P(VT(15.05),strch(.25,900,220),.5,.2)
h=VT(15.84); x=tt(1.2); P(h,(np.sin(2*np.pi*2637*x)+.6*np.sin(2*np.pi*3951*x)+.4*np.sin(2*np.pi*5274*x))*np.exp(-x/.28),.45,-.4); P(VT(15.92),sprg(.4,170,540),.6,.3); P(VT(16.33),sprg(.25,300,140),.5,.3)
# ---- feet: every landing found in the movement itself
from scene4 import A,B,J
g=np.arange(.06,16.7,1/240.); ns=0
for q,F_ in enumerate((A,B)):
    for s in'LR':
        z=np.array([-F_.at(t)[J['to'+s],1] for t in g]); lo=np.percentile(z,8); up=True; last=-1
        for i in range(3,len(g)):
            if z[i]>lo+14: up=True
            elif up and z[i]<lo+7 and g[i]-last>.12 and not(q==1 and (1.75<g[i]<3.4 or 3.95<g[i]<6.4 or 8.5<g[i]<15.3)) and not(q==0 and (5.3<g[i]<6.6 or g[i]>14.7)):
                up=False; last=g[i]; v=min(1.2,max(.35,(z[i-3]-z[i])/12)); 
                if g[i]>.15: put('ft',VT(g[i]),foot(r.uniform(.9,1.15),.25 if q==0 else .9,.6),.8*v,(-.25,.25)[q]); ns+=1
print('steps',ns)
# ---- the phonk he chose: its heaviest beat falls on the last kick
f=sys.argv[1]; m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
mono=m.mean(1); k_=flt(mono,hi=120); h_=512; e=np.array([np.sqrt((k_[i:i+1024]**2).mean()) for i in range(0,len(k_)-1024,h_)]); on=np.maximum(0,np.diff(e,prepend=e[0])); hit=VT(14.80); j1=VT(.12); best=None; w=lambda t:on[max(0,int(t*SR/h_)-1):int(t*SR/h_)+2].max()
best=(0,0)
for c in np.arange(0,0,1) if 1 else np.arange(hit+.2,len(mono)/SR-(TOT-hit)-.2,h_/SR):
    if on[int(c*SR/h_)]<np.percentile(on,97.5): continue
    v=2.2*w(c)+sum(w(c-hit+VT(t)) for t in(.12,1.10,3.36,4.36,6.90,8.72,9.30,10.10,11.42,12.12,13.22))
    if best is None or v>best[0]: best=(v,c)
off=float(sys.argv[2]); print('music from',round(off,3)); M_=m[int(off*SR):int(off*SR)+N].copy(); M_=np.pad(M_,((0,max(0,N-len(M_))),(0,0))); M_*=.28/np.sqrt((M_**2).mean())
ax=np.arange(N)/SR; du=np.ones(N)
for t,d in((.12,.35),(.52,.35),(2.46,.45),(3.06,.45),(4.02,.45),(5.34,.5),(5.98,.35),(8.30,.3),(8.55,.3),(9.10,.3),(9.50,.3),(9.90,.35),(10.25,.4),(11.62,.3),(11.94,.3),(12.30,.4),(14.55,.4),(14.80,.5)): c=VT(t); du*=1-d*np.where(ax>=c,np.exp(-(ax-c)/.14),0)
lo=np.stack([flt(M_[:,c],hi=700,o=3) for c in(0,1)],1); k=np.interp(ax,[VT(10.22),VT(10.3),VT(11.0),VT(11.4)],[0,.75,.75,0]); k=np.maximum(k,np.interp(ax,[hit-.16,hit-.05,hit-.001,hit],[0,.6,.6,0])); M_=M_*(1-k[:,None])+lo*.8*k[:,None]
X=bus['sfx']; ft=bus['ft']; X=X[:N]; ft=ft[:N]; mix=X*.36+wet(X,1)[:N]*.06+ft*.9+M_*1.75*(1-(1-du[:,None])*.45); mix=mix[:N]; mix*=np.interp(ax,[0,hit-.06,hit-.055,hit-.004,hit],[1,1,.3,.3,1])[:,None]; mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.62); mix*=np.interp(ax,[0,.005,TOT-.35,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[3],SR,(mix*32767).astype(np.int16))
rm=lambda x:round(20*math.log10(np.sqrt((x**2).mean())+1e-9),1); print('mix',rm(mix),'music',rm(M_*1.75),'sfx',rm(X*.36),'feet',rm(ft*.5))
