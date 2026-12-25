import sys,types,json,os,math,random,subprocess,numpy as np; sys.path.insert(0,'/home/claude/studio/usb7')
R1=json.load(open('r6.json')); TOT=R1['N']/60.; T=R1['T']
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


def ping(f=2400,d=.9): t=tt(d); return sum(g*np.sin(2*np.pi*f*k*t+r.uniform(0,6))*np.exp(-t/(d*c)) for k,g,c in((1,1,.30),(2.76,.6,.18),(5.4,.35,.10),(8.9,.2,.06)))*np.minimum(1,t/.001)

PB_=.46875
def ghum0(d): t=tt(d); f=46+5*np.sin(t*4); ph=2*np.pi*np.cumsum(f)/SR; return (np.tanh(2*np.sin(ph))+flt(nz(d),150,900)[:len(t)]*.25)*(.8+.2*np.sin(t*2*np.pi*7))*fd(d,.06,.12)

def scr(d,v=1.):      # graphite on paper: quick back-and-forth strokes
    t=tt(d); n=len(t); x=flt(nz(d),1700,7500)[:n]*1.2+flt(nz(d),500,1500)[:n]*.5; k=np.zeros(n); p=0.
    while p<d: L=r.uniform(.045,.095); i0,i1=int(p*SR),min(n,int((p+L)*SR)); k[i0:i1]=np.sin(np.pi*np.linspace(0,1,max(1,i1-i0)))**.7*r.uniform(.55,1.); p+=L*r.uniform(.95,1.2)
    return x*k*v*fd(d,.01,.03)
def rubb(d,f=11,v=1.):  # rubber on paper: soft, low, with a squeak
    t=tt(d); n=len(t); k=np.abs(np.sin(np.pi*f*t))**.6; x=flt(nz(d),250,2200)[:n]*1.5*k; q=620+260*np.sin(2*np.pi*f*.5*t); x+=.28*np.tanh(2*np.sin(2*np.pi*np.cumsum(q)/SR))*k**2; return x*v*fd(d,.008,.04)
def popp(v=1.): t=tt(.22); f=240+900*np.exp(-t/.018); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.05)+flt(nz(.22),900,7000)*np.exp(-t/.012)*.8)*v
def chime(f0=1050): x=np.zeros(int(.8*SR)); [x.__setitem__(slice(int(i*.045*SR),int(i*.045*SR)+int(.6*SR)),x[int(i*.045*SR):int(i*.045*SR)+int(.6*SR)]+np.sin(2*np.pi*f0*m*tt(.6))*np.exp(-tt(.6)/.14)) for i,m in enumerate((1,1.26,1.5,2))]; return x*.5
def thud(q_,pw,pan=0.,bs_=.9): h=VT(q_); P(h-.13,whoo(.14),.8,pan); P(h,punch(pw),1.35,pan); P(h,boom(.9+pw*.3,140,30,3.),bs_,pan)
def magic(q_,pan=0.,v=1.): h=VT(q_); P(h,popp(),1.1*v,pan); P(h+.01,chime(r.choice([880,990,1174])),.45*v,pan); P(h,boom(.5,110,45,2.),.5*v,pan)
def wipeS(q0,q1,f=13,v=1.,pan=0.): a,b=VT(q0),VT(q1); P(a,rubb(max(.12,b-a+.05),f),1.15*v,pan)
# hook: the hammer comes down and is gone
P(0,whoo(max(.2,VT(.44)),1.8),1.4,-.1); wipeS(.40,.62,18,1.3,.2); P(VT(.50),punch(.9),.8,.2); P(VT(.50),boom(.7,120,40,2.4),.7); P(VT(.50),popp(),.8,.2); P(VT(.62),whoo(.2,.8),.5,-.1)
wipeS(.95,1.16,18,1.4,0); P(VT(1.05),popp(),.9); P(VT(1.05),boom(.8,95,36,2.6),.9); x=tt(.3); P(VT(1.14),np.sin(2*np.pi*np.cumsum(700-420*x/.3)/SR)*np.exp(-x/.12),.4,-.2)
P(VT(1.20),whoo(.4,1.1),.6,.3); a,b=VT(1.32),VT(1.96); P(a,scr(b-a),1.5,-.2); magic(2.0,-.2,1.2)
a=VT(2.1); P(a,riser(max(.1,VT(2.5)-a),200,1800),.6,-.1); thud(2.55,1.5,.1,1.4); P(VT(2.55),swp(1.3,80,26,1)*np.exp(-tt(1.3)/.6),.9); P(VT(2.57),flt(nz(.5),300,3000)*np.interp(tt(.5),[0,.05,.5],[0,1,0]),.4,.35); P(VT(3.0),popp(),.5,-.2)
a,b=VT(3.0),VT(3.37); P(a,scr(b-a),1.5,-.1); magic(3.40,-.1)
for i,(q0,q1) in enumerate(((3.62,3.95),(3.89,4.22),(4.17,4.50))): h=VT(q0); P(h,punch(1.),1.0,-.1); P(h,boom(.8,170,38,3.),1.1,-.1); P(h,flt(nz(.35),200,2600)*np.exp(-tt(.35)/.07),.8,-.1); wipeS(q1-.06,q1+.12,20,1.2,.3); P(VT(q1),popp(),.9,.3)
P(VT(4.58),whoo(.3,1.),.6,.1); wipeS(4.97,5.22,18,1.3,0); P(VT(5.07),popp(),.8,0)
wipeS(5.38,5.62,20,1.4,-.1); h=VT(5.62); P(h,boom(.6,80,38,2.),.6); x=tt(max(.3,VT(6.4)-VT(5.82))); P(VT(5.82),np.sin(2*np.pi*np.cumsum(1300-1000*(x/x[-1])**.8)/SR)*np.linspace(1,.1,len(x)),.40,-.2)
magic(6.44,-.4,.8); a,b=VT(6.46),VT(7.19); t=tt(b-a); P(a,(flt(nz(b-a),90,1400)[:len(t)]*1.6+flt(nz(b-a),2000,7000)[:len(t)]*.3)*np.linspace(.25,1.2,len(t)),1.0,-.2); P(a,np.sin(2*np.pi*np.cumsum(500+700*(t/t[-1])**2)/SR)*np.linspace(.1,.8,len(t)),.25,-.2)
h=VT(7.20); P(h,punch(1.5),1.8); P(h,boom(2.4,180,24,3.6),1.7); P(h,flt(nz(1.2),80,2400)*np.exp(-tt(1.2)/.28),1.3); P(h+.03,debris(1.2,50),.6); P(VT(7.35),whoo(.45,1.1),.6,-.2); h=VT(7.85); P(h,punch(1.3),1.1,.3); P(h,boom(1.,120,30,3.),.8,.2)
P(VT(8.70),whoo(.35,1.3),.9,-.1); P(VT(8.70),sprg(.3,200,560) if 'sprg' in globals() else popp(),.4,0)
for q_ in(9.05,9.55): wipeS(q_-.10,q_+.18,20,1.4,-.4); P(VT(q_),punch(.9),.8,-.4); P(VT(q_),flt(metal(.4,900,14),400)*np.exp(-tt(.4)/.08),.6,-.4); P(VT(q_)+.03,debris(.5,16),.35,-.4)
P(VT(9.78),whoo(.3,1.),.6,.1); a,b=VT(9.98),VT(10.56); P(a,scr(b-a),1.5,-.1)
for i in range(3): P(VT(10.60)+.045*i,popp(),.9,-.2+.2*i)
P(VT(10.60)+.05,chime(990),.5); 
for i in range(9): P(VT(10.72+.15*i),foot(r.uniform(.9,1.1),.5,.6),.5,-.1)
for q_ in(11.15,11.65,12.15): wipeS(q_-.08,q_+.18,18,1.35,.2); P(VT(q_),popp(),1.0,.2); P(VT(q_),punch(.8),.6,.2)
h=VT(12.75); P(h,boom(1.6,60,30,2.6),1.2); P(h,flt(metal(1.,300,12),150)*np.exp(-tt(1.)/.3),.5); a,b=VT(13.04),VT(13.58); P(a,scr(b-a),1.6,-.1); a,b=VT(13.2),VT(13.75); x=tt(b-a); P(a,(flt(nz(b-a),60,900)[:len(x)]*1.5)*np.linspace(.1,1.3,len(x))**2,1.2); h=b; P(h,punch(1.4),1.5); P(h,boom(1.8,140,26,3.4),1.6); P(h+.03,debris(.9,40),.5)
a,b=VT(14.25),VT(14.85); P(a,rubb(b-a,9),1.0); P(a,debris(1.,60),.6)
# the giant one: the music drops out, only the pencil is heard
a,b=VT(14.55),VT(16.02); P(a,scr(b-a),1.9,.1); P(a,scr(b-a),1.0,-.2); P(a,riser(b-a,50,2200),.8); P(a+.1,ghum0(b-a-.1),.5)
magic(16.10,.2,1.3); h=VT(16.10); P(h,boom(1.4,130,30,3.2),1.4); a,b=VT(16.18),VT(16.65); x=tt(b-a); P(a,flt(nz(b-a),70,1100)[:len(x)]*np.linspace(.1,1.4,len(x))**2,1.2,.2); h=b; P(h,punch(1.3),1.4,.2); P(h,boom(1.4,150,28,3.2),1.2,.1)
a,b=VT(16.66),VT(18.68); P(a,rubb(b-a,22),1.3,.2); P(a,riser(b-a,70,1500),.9); P(a,ghum0(b-a),.8)
for i in range(18): P(a+(b-a)*i/18.,flt(nz(.12),200,1500)*np.exp(-tt(.12)/.03),.5,.2)
h=VT(18.70); P(h,punch(1.5),2.0); P(h,boom(2.8,190,22,3.8),1.8); P(h+.02,swp(2.2,80,20,1)*np.exp(-tt(2.2)/1.),1.2); P(h+.03,debris(1.5,90),.9); P(h,flt(nz(.9),100,3000)*np.exp(-tt(.9)/.2),1.0)
a,b=VT(19.25),VT(19.93); P(a,scr(b-a),1.4,.1); magic(20.0,.2,.9); P(VT(20.10),ping(1500,.8),.8,.2); P(VT(20.10),punch(.6),.5,.2)
for i in range(3): P(VT(19.15)+.0+i*.11,np.sin(2*np.pi*(1500+300*(i%2))*tt(.07))*np.exp(-tt(.07)/.03),.22,.3)
for j in(42,42.5): P(j*PB_,ping(2100,.7),.9,.2); P(j*PB_,popp(),.4,.2)
# ---- feet: every landing found in the movement itself
from scene6 import A,B,J
g=np.arange(0,21.2,1/240.); ns=0
for q,F_ in enumerate((A,B)):
    for s in'LR':
        z=np.array([-F_.at(t)[J['to'+s],1] for t in g]); lo=np.percentile(z,8); up=True; last=-1
        for i in range(3,len(g)):
            if z[i]>lo+14: up=True
            elif up and z[i]<lo+7 and g[i]-last>.12 and not(q==1 and (1.2<g[i]<1.6 or 7.1<g[i]<8.6 or 8.7<g[i]<10. or g[i]>14.3)) and not(q==0 and (5.6<g[i]<7.7)):
                up=False; last=g[i]; v=min(1.2,max(.35,(z[i-3]-z[i])/12)); 
                if g[i]>.15: put('ft',VT(g[i]),foot(r.uniform(.9,1.15),.25 if q==0 else .9,.6),.8*v,(-.25,.25)[q]); ns+=1
print('steps',ns)
# ---- the phonk he chose: its heaviest beat falls on the last kick
f=sys.argv[1]; m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
mono=m.mean(1); k_=flt(mono,hi=120); h_=512; e=np.array([np.sqrt((k_[i:i+1024]**2).mean()) for i in range(0,len(k_)-1024,h_)]); on=np.maximum(0,np.diff(e,prepend=e[0])); hit=VT(18.70); j1=VT(.12); best=None; w=lambda t:on[max(0,int(t*SR/h_)-1):int(t*SR/h_)+2].max()
best=(0,0)
for c in np.arange(0,0,1) if 1 else np.arange(hit+.2,len(mono)/SR-(TOT-hit)-.2,h_/SR):
    if on[int(c*SR/h_)]<np.percentile(on,97.5): continue
    v=2.2*w(c)+sum(w(c-hit+VT(t)) for t in(.12,1.10,3.36,4.36,6.90,8.72,9.30,10.10,11.42,12.12,13.22))
    if best is None or v>best[0]: best=(v,c)
off=float(sys.argv[2]); print('music from',round(off,3)); M_=m[int(off*SR):int(off*SR)+N].copy(); M_=np.pad(M_,((0,max(0,N-len(M_))),(0,0))); M_*=.28/np.sqrt((M_**2).mean())
ax=np.arange(N)/SR; du=np.ones(N)
for t,d in((.50,.3),(1.05,.3),(2.55,.45),(3.62,.2),(3.89,.2),(4.17,.2),(7.20,.5),(9.05,.25),(9.55,.25),(11.15,.2),(11.65,.2),(12.15,.2),(13.75,.45),(16.65,.35),(18.70,.55)): c=VT(t); du*=1-d*np.where(ax>=c,np.exp(-(ax-c)/.14),0)
lo=np.stack([flt(M_[:,c],hi=700,o=3) for c in(0,1)],1); k=np.interp(ax,[VT(5.8),VT(5.9),VT(6.35),VT(6.45)],[0,.6,.6,0]); k=np.maximum(k,np.interp(ax,[hit-.16,hit-.05,hit-.001,hit],[0,.6,.6,0])); M_=M_*(1-k[:,None])+lo*.8*k[:,None]
X=bus['sfx']; ft=bus['ft']; X=X[:N]; ft=ft[:N]; mix=X*.36+wet(X,1)[:N]*.06+ft*.9+M_*1.75*(1-(1-du[:,None])*.45); mix=mix[:N]; mix*=np.interp(ax,[0,hit-.06,hit-.055,hit-.004,hit],[1,1,.3,.3,1])[:,None]; mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.62); mix*=np.interp(ax,[0,.005,TOT-.35,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[3],SR,(mix*32767).astype(np.int16))
rm=lambda x:round(20*math.log10(np.sqrt((x**2).mean())+1e-9),1); print('mix',rm(mix),'music',rm(M_*1.75),'sfx',rm(X*.36),'feet',rm(ft*.5))
