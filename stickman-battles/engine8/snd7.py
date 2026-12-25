import re
src=open('/home/claude/studio/usb7/snd6.py').read()
src=src.replace("R1=json.load(open('r6.json')); TOT=R1['N']/60.; T=R1['T']","TOT=42.3; T=[i/60. for i in range(int(TOT*60))]")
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
# ---- hook
P(.16,slash(.22),1.3,.1); P(.33,shieldhit(1.1),1.5); P(.33,punch(1.2),1.0); P(1.02,whoo(.28,1.2),1.1,-.1); P(1.22,shing(.5),.25,.2); P(.80,whoo(.3,.9),.5,.3)
P(1.66,whoo(.3,1.),.5,.2); P(2.18,slash(.2),1.2,.1); P(2.34,clang(1.1),1.35); P(2.34,wood(1.),.8)
a=2.4; g_=flt(metal(.95,2600,22),1800)*np.interp(tt(.95),[0,.1,.8,.95],[0,.5,1,0])*(.6+.4*np.sin(tt(.95)*2*np.pi*21)); P(a,g_,.30,0); P(2.45,riser(.95,60,1200),.5)
P(3.46,shieldhit(1.2),1.4,0); P(3.46,boom(1.1,120,34,3.),1.1); P(3.40,whoo(.55,1.4),.9,.3); P(3.72,shing(.5),.45,.3); P(3.98,punch(.8),.7,.3)
# ---- arrows
from scene7 import SHOT
FL=[(s+.02,(s+.16 if i!=1 else 6.64)) for i,s in enumerate(SHOT)]
for i,(t0,t1) in enumerate(FL):
    P(t0-.40,creak(.36),.55,.3); P(t0,twang(1.),1.3,.3); P(t1,wood(1.1),1.3,-.15); P(t1,flt(metal(.35,700,10),300)*np.exp(-tt(.35)/.06),.6,-.15); t=tt(.3); P(t1,np.sin(2*np.pi*46*t+3*np.sin(2*np.pi*23*t))*np.exp(-t/.09),.5,-.15)
    if i!=1: P(t0,slash(.16),.7,0)
t=tt(.80); P(5.80,(flt(nz(.8),500,3800)[:len(t)]*(.45+.55*np.sin(2*np.pi*17*t)**2)*np.linspace(.35,1.3,len(t))),1.0,0); P(5.80,swp(.8,70,40,1),.4); P(6.64,punch(1.1),1.1,-.1); P(6.64,boom(.9,130,36,3.),.9)
P(10.12,ping(1900,.9),.55); P(10.44,whoo(.22,1.2),.9,0); P(10.55,wood(1.2),.9,0); P(10.55,flt(metal(.4,900,12),500)*np.exp(-tt(.4)/.07),.6)
for i in range(6): P(11.0+.05*i+.03*(i%2),wood(.5),.55,.2)

# ---- he closes in, eight feet of spear
P(12.44,shing(.9),.9,.3); P(12.0,riser(1.4,60,1100),.5); P(13.22,whoo(.26,1.4),1.2,-.1); P(13.47,clang(1.),1.35,.2); P(13.47,punch(1.),.9,.1); P(13.5,whoo(.3,1.),.5,.4);
for q in(15.46,16.14): P(q-.16,slash(.26),1.4,.2)
P(16.24,whoo(.22,1.2),1.,-.1); P(16.46,clang(.9),1.2,.2); P(16.46,punch(1.1),1.1,.2); P(17.38,whoo(.28,1.4),1.2,-.1); P(17.62,flt(metal(.4,1900,16),900)*np.exp(-tt(.4)/.10),.35,.2)
P(18.02,slash(.24),1.6,.1); P(18.22,snap(1.2),2.0); P(18.22,punch(1.4),1.4); P(18.22,boom(1.6,150,28,3.4),1.4); P(18.26,debris(.9,34),.6); P(19.08,wood(.9),.8,.4); P(19.20,wood(.5),.5,.4)
P(19.42,slash(.22),1.2,.1); P(19.60,shieldhit(1.),1.3); P(19.9,shieldhit(.8),.9); P(19.9,whoo(.3,1.1),.7,.3)
for i,q in enumerate((20.38,20.72,21.02,21.30)): P(q,whoo(.26,1.1),.85+.1*i,-.3+.2*i)
P(21.57,ping(2350,1.),.9,.1); P(21.57,wood(.7),.7); P(22.18,whoo(.26,1.5),1.2,-.1); P(22.42,clang(1.1),1.6,.2); P(22.42,punch(1.4),1.5,.1); P(22.42,boom(1.3,150,30,3.2),1.2); P(23.16,slash(.2),1.3,.1); P(23.32,snap(1.),1.6); P(23.32,punch(1.),.9); P(24.14,wood(.6),.5,.3)
P(24.36,whoo(.34,1.),.8,-.3); P(25.30,wood(.7),.7,-.5)
# ---- the 300
P(24.85,boom(2.2,70,34,2.2),.9); 
for i in range(5): 
    for j in range(6): P(25.05+i*.38+r.uniform(0,.03),foot(r.uniform(.85,1.1),.9,.8),.55,-.6+.24*j)
for i in range(6): P(26.98+.055*i,snap(.8),.85,-.6+.24*i)
for i in range(6): P(28.36+.03*i,shing(.6,1900+130*i),.33,-.6+.24*i)
P(28.30,shing(1.),1.0); P(28.46,ping(2100,.9),.5)
# ---- steel against bronze
P(29.62,ping(2700,1.),.6,.2)
for q,v,k in((30.05,1.,0),(30.88,1.1,1),(31.52,1.,0),(32.23,1.1,1),(33.24,1.1,1),(33.74,1.2,1)): P(q-.17,slash(.22),1.2,.15); P(q,shieldhit(v) if k else clang(v),1.35 if k else 1.3,0); P(q,punch(.9*v),.8)
P(34.02,riser(.29,120,1500),.6); P(34.12,whoo(.22,1.6),1.2,-.1); P(34.31,shieldhit(1.3),2.0); P(34.31,punch(1.6),2.0); P(34.31,boom(2.4,180,24,3.6),1.8); P(34.31,flt(nz(.9),90,2600)*np.exp(-tt(.9)/.2),1.0)
for i in range(6): P(34.40+.19*i,slash(.13),.42,.1+.08*i)
P(34.95,punch(1.2),1.2,.2); P(34.95,boom(1.,110,30,2.8),.9,.2); P(34.97,flt(metal(.6,1200,14),500)*np.exp(-tt(.6)/.10),.7,.2); P(35.62,clang(.6),.8,.4); P(35.62,wood(1.),.8,.4); t=tt(.5); P(35.63,np.sin(2*np.pi*210*t)*np.sin(2*np.pi*31*t)*np.exp(-t/.14),.35,.4)
P(36.38,whoo(.25,1.),.7,-.1); P(36.55,shing(.7),.5,-.1); P(37.20,whistle(),.55,.3)
# ---- hooves
q=37.62; i=0
while q<39.42:
    u=clamp((q-37.6)/1.8); 
    for d,v in((0,.8),(.085,.9),(.17,1.1)): P(q+d,hoof(v),.45+1.25*u,.7-.5*u)
    q+=.4255; i+=1
t=tt(1.9); P(37.6,flt(nz(1.9),40,160)[:len(t)]*np.linspace(.1,1.5,len(t)),1.0,.2); P(39.0,flt(nz(.5),300,2400)*np.interp(tt(.5),[0,.15,.5],[0,1,0]),.6,.2); P(39.42,neigh(),.62,.25); P(38.52,whoo(.3,.9),.6,-.3)
for d in(0,.07): P(40.60+d,hoof(1.4),1.7,.1)
P(40.62,boom(1.6,120,28,3.),1.4); P(40.62,punch(1.1),1.); P(40.40,whoo(.42,1.2),.8,.2); P(40.83,wood(.7),.8,.2); P(40.84,flt(metal(.5,1300,14),600)*np.exp(-tt(.5)/.08),.4,.2)
P(41.20,creak(.46),1.0,.2); P(41.25,riser(.95,80,1900),.8)
# ---- feet
from scene7 import A,B,J
g=np.arange(0,TOT,1/240.); ns=0
for q_,F_ in enumerate((A,B)):
    for s in'LR':
        z=np.array([-F_.at(t)[J['to'+s],1] for t in g]); lo=np.percentile(z,8); up=True; last=-1
        for i in range(3,len(g)):
            if z[i]>lo+14: up=True
            elif up and z[i]<lo+7 and g[i]-last>.12 and not(q_==1 and (34.3<g[i]<38.9 or g[i]>40.3)):
                up=False; last=g[i]; v=min(1.2,max(.35,(z[i-3]-z[i])/12))
                if g[i]>.1: put('ft',float(g[i]),foot(r.uniform(.9,1.15),.9 if q_==0 else .35,.6),.8*v,(-.25,.25)[q_]); ns+=1
print('steps',ns)
# ---- music
m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2); bt=lambda i:.0703+i*.60484
ax=np.arange(N)/SR; M_=m[int((bt(36)-.33)*SR):][:N].copy(); M_*=np.interp(ax,[0,37.5,37.95],[1,1,0])[:,None]; s2=int(40.62*SR); q=m[int(bt(75)*SR):][:N-s2]; M_[s2:s2+len(q)]+=q; M_*=.28/np.sqrt((M_[:int(37*SR)]**2).mean())
lo=np.stack([flt(M_[:,c],hi=600,o=3) for c in(0,1)],1); k=np.interp(ax,[24.7,24.9,26.9,26.98],[0,.7,.7,0]); k=np.maximum(k,np.interp(ax,[20.25,20.35,21.5,21.57],[0,.5,.5,0])); M_=M_*(1-k[:,None])+lo*.9*k[:,None]
du=np.ones(N)
for t_,d in((.33,.3),(3.46,.35),(6.64,.3),(18.22,.5),(22.42,.45),(34.31,.6),(40.62,.3)): du*=1-d*np.where(ax>=t_,np.exp(-(ax-t_)/.14),0)
# ---- the narrator
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','v/voice.wav','-af','highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=90:makeup=4','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); V=np.zeros(N); V[:min(N,len(v))]=v[:N]; on=np.abs(V)>.02; V*=.20/np.sqrt((V[on]**2).mean())
e=np.sqrt(np.convolve(V**2,np.ones(int(.06*SR))/int(.06*SR),'same')); e=np.minimum(1,e/.10); from scipy.ndimage import maximum_filter1d,uniform_filter1d; e=uniform_filter1d(maximum_filter1d(e,int(.22*SR)),int(.12*SR))
X=bus['sfx'][:N]; ft=bus['ft'][:N]; sx_=X*.30+wet(X,1)[:N]*.05; sx_=np.tanh(sx_*1.1); mix=sx_*(1-.42*e[:,None])+ft*.55*(1-.4*e[:,None])+M_*1.05*(du*(1-.52*e))[:,None]+V[:,None]*1.55
mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.80); mix*=np.interp(ax,[0,.004,TOT-.10,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[2],SR,(mix*32767).astype(np.int16))
rm=lambda x,k=slice(None):round(20*math.log10(np.sqrt((x[k]**2).mean())+1e-9),1); print('voice',rm(V[on]*1.55),'music under voice',rm((M_*1.05*(du*(1-.52*e))[:,None]).mean(1)[on]),'music alone',rm(M_*1.05,slice(0,int(37*SR))),'sfx',rm(sx_))
W_=int(.5*SR); print('level',[round(float(np.sqrt((mix[i:i+W_]**2).mean())),2) for i in range(0,N-W_,W_)])
