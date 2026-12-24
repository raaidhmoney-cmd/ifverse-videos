# sound for the clip: every step on the frame the foot lands, every blow on its frame, real orchestra samples
import sys,types,json,os,math,random,pickle,numpy as np; sys.modules['pyaudio']=types.ModuleType('pyaudio'); import tinysoundfont
from scipy.signal import resample_poly
os.chdir('/home/claude/studio/usb2/f3'); RD=sys.argv[1] if len(sys.argv)>1 else 'f5'
EDL=[('WP',1,30),('RH',2,25),('RS',0,20),('FT',0,15),('TP',3,25),('V1a',5,50),('KS',0,30),('CS',0,20),('V1b',0,42)]
S={};c_=0
for k,a,n in EDL: S[k]=(c_,a,n); c_+=n
TOT=c_+8; json.dump(EDL,open('edl5.json','w'))
src=open('/home/claude/studio/usb2/snd.py').read().split('# ambience')[0].replace('558/24',f'{TOT}/24'); exec(src); r=np.random.RandomState(5); from scipy.io import wavfile as wf
F_=lambda k,f: (S[k][0]+f-S[k][1])/24.
inn=lambda k,f: S[k][1]-.5<=f<S[k][1]+S[k][2]
def js(k,f):
    for q in(f,f-1,f+1,f-2,f+2):
        p=f'{RD}/{k}{q:03d}.json'
        if os.path.exists(p): return json.load(open(p))
CP={k:pickle.load(open(f'c5_{k}.pkl','rb')) for k in('WP','V1a','KS','V1b')}
fr_at=lambda k,t: next((i for i,v in enumerate(CP[k]['T']) if v>=t-1e-6),None)
# ------------------------------------------------ foley
def foot(v=1.,arm=.5,big=0.):
    d=.30; t=tt(d); x=swp(d,105-20*big,46,5)*np.exp(-t/(.045+.03*big))*1.1; hl=flt(nz(d),1400,5200)*np.exp(-t/.007)*.55; n2=int(.028*SR); toe=np.zeros(len(t)); w=flt(nz(d),420,2600)*np.exp(-t/.030)*.5; toe[n2:]=w[:-n2]; gr=flt(nz(d)*(r.rand(len(t))>.985)*4,1800,7500)*np.exp(-t/.07)*.35
    j=np.zeros(len(t)); m=flt(metal(d,r.uniform(1500,2600),7),1200,9000); k=int(r.uniform(.0,.03)*SR); j[k:]=m[:len(t)-k]; return np.tanh((x+hl+toe+gr)*1.3)*v+j*.10*arm
def plate(d=.5): return flt(metal(d,r.uniform(700,1500),12),600,8000)
def hitS(big=1.):    # hammer or blade into a shield
    x=np.zeros(int(2.2*SR)); a=metal(2.2,410*r.uniform(.94,1.06),26); x+=a*.55; b=boom(1.6,165,34,2.6)*big; x[:len(b)]+=b*.9; c=flt(nz(.09),900,9000)*np.exp(-tt(.09)/.012)*1.4; x[:len(c)]+=c; q=metal(1.2,1900,12)*.22; x[:len(q)]+=q; return np.tanh(x*1.35)
def debris(d=1.1,n=60):
    x=np.zeros(int((d+.3)*SR))
    for i in range(n): p=int((r.rand()**1.7)*d*SR); q=.02+.05*r.rand(); g=flt(nz(q),r.uniform(400,1800),r.uniform(2500,7000))*np.exp(-tt(q)/(q*.3))*r.uniform(.2,1); x[p:p+len(g)]+=g
    return x
def whoo(d,heavy=1.): a=whoosh(d,90,1500,.72)*1.1*heavy; b=whoosh(d,500,5200,.72)*.6; return a+b
V=lambda n,pit=1.: (lambda q:(q[1].astype(np.float32)/(32768. if q[1].dtype==np.int16 else 1),q[0]))(wf.read(f'/home/claude/tts/out/{n}.wav'))
def vo(n,t0,g=1.,pan=0.,pit=1.,cut=None):
    x,sr=V(n); x=x/abs(x).max(); y=np.interp(np.arange(0,len(x)/sr*SR/pit)/SR*pit,np.arange(len(x))/sr,x); y=flt(y,70); y=y+flt(y,90,240)*.35+flt(y,2200,5200)*.30; y=np.tanh(y*1.5)*.8
    if cut: m=int(cut*SR); y=y[:m]*np.clip((m-np.arange(min(m,len(y))))/(.08*SR),0,1)
    put('vo',t0,y,g,pan)
bus['vo']=np.zeros_like(bus['sfx']); bus['ft']=np.zeros_like(bus['sfx'])
AN=dict(axe=0,archer=1,spear=2,twin=3,hammer=4,shield=5)
def contacts(k): a=AN[k]*1.1; return [math.ceil(((2*math.pi*q+o-a)/.63)-11-1e-6)%10 for q,o in((3,0),(3,math.pi))]
KSD={-1:('spear','axe','hammer'),1:('shield','twin','archer')}; RNS=[]
for side in(-1,1):
    q=random.Random(31+side)
    for col in range(9):
        for ln,y0 in enumerate((1.62,.55,-.50,-1.55)): k=KSD[side][(col*2+ln)%3]; off=col*1.55+(0,.75,.3,1.0)[ln]+q.uniform(-.15,.15); y=y0+q.uniform(-.12,.12); ph=q.randrange(10); q.uniform(0,1); v=q.uniform(.95,1.05); RNS.append((k,side,off,y,ph,v))
def pan_d(I,p):
    loc,rot,_=I['cam']; v=np.array(p)-np.array(loc); d=float(np.linalg.norm(v)); cz,sz=math.cos(rot[2]),math.sin(rot[2]); return max(-1,min(1,(v[0]*cz+v[1]*sz)/max(d,.5)*1.1)),d
nst=0
for k,fr0,hero in(('RH',6.7,'hammer'),('RS',6.7,'shield'),('FT',1.15,None),('TP',4.7,None)):
    st,a,n=S[k]
    for f in range(a,a+n):
        I=js(k,f)
        if not I: continue
        for kd,side,off,y,ph,v in RNS:
            if (k in('RH','FT') and side>0) or (k=='RS' and side<0) or (k in('RH','RS') and abs(y+.35)<.62 and off<1.6): continue
            if int(ph+f+100)%10 not in contacts(kd): continue
            x=side*(fr0+off-.166*v*f); pn,d=pan_d(I,(x,y,0)); g=.95/(1+(d/1.5)**1.6)*(1.25 if k=='FT' else 1.); 
            if g>.02: put('ft',F_(k,f)+r.uniform(-.004,.004),foot(r.uniform(.7,1.),r.uniform(.3,1),.4 if d<2 else 0),g,pn); nst+=1
        if hero and f%10 in contacts(hero): put('ft',F_(k,f),foot(1.25,.9,1.),1.0,(-1)**(f//5)*.12)
print('steps',nst)
def lands(k,g=.9):
    G=CP[k]
    for L in G['lands']:
        for t,ft,x in L:
            if t<G['T'][0]-.01 or t>G['T'][-1]: continue
            i=fr_at(k,t)
            if i is not None and inn(k,i): put('ft',F_(k,i),foot(r.uniform(.9,1.1),.6,.7),g,np.clip((x-900)/900,-.6,.6))
lands('V1a'); lands('V1b'); lands('KS',.75)
# ------------------------------------------------ 1 the hammer wakes
p=F_('WP',1); put('sfx',p,fire(1.25,.25,.3),.42,-.1); put('sfx',p+.05,boom(1.6,70,30,1.4),.55); put('sfx',p+.1,plate(.7)*.5,.25,.1)
i=F_('WP',10); put('sfx',i,flt(nz(.45),300,1600)*np.sin(np.pi*np.linspace(0,1,int(.45*SR)))**2,.22,-.1); put('sfx',i+.05,whoo(.5,1.2),.75); put('sfx',i+.30,fire(.7,.05,.35),.7,.15); put('sfx',F_('WP',15),foot(1.4,.6,1.),1.,0); put('sfx',F_('WP',17),plate(.8),.28,.2); put('sfx',F_('WP',21),boom(.9,95,36,2.),.65); put('sfx',F_('WP',22),fire(.45,.03,.3),.8)      # eyes burn
# ------------------------------------------------ 2 he runs and screams
vo('charge_2',F_('RH',6),1.15,-.05); put('sfx',F_('RH',2),whoo(.35),.6,-.3); put('sfx',F_('RH',4),roar(1.5),.55,-.4); put('sfx',F_('RH',6),roar(1.4),.5,.4); put('sfx',F_('RH',2),fire(1.0,.05,.3),.30,-.2)
# ------------------------------------------------ 3 the ice shield bearer
vo('shields_0',F_('RS',2)-.04,1.05,.08,1.03); put('sfx',F_('RS',0),whoosh(.5,300,4200,.3),.5,.2); put('sfx',F_('RS',0),roar(1.2),.35,.5); put('sfx',F_('RS',12),plate(.6),.25,.3)
# ------------------------------------------------ 4 feet, 5 from above
put('sfx',F_('FT',0),boom(.9,85,30,2.),.7); put('sfx',F_('FT',0),roar(.9),.32,0)
put('sfx',F_('TP',3),whoosh(.9,140,1500,.35),.7); put('sfx',F_('TP',4),roar(1.2),.42,-.7); put('sfx',F_('TP',4),roar(1.2),.42,.7); put('sfx',F_('TP',3)+.35,riser(.66,90,1300),.42)
T5=(S['V1a'][0]/24.); put('sfx',T5-.02,hitS(.9),.55,-.4); put('sfx',T5+.03,hitS(.8),.45,.5); put('sfx',T5,boom(1.6,130,30,2.6),.8)
def battle(t0,t1,g=1.,k=11):
    p=t0
    while p<t1:
        s=r.uniform(.25,1.)*g; pn=r.uniform(-.95,.95); ty=r.randint(0,6)
        if ty<3: put('sfx',p,flt(metal(r.uniform(.4,.9),r.uniform(480,1900),16),400,6500),.20*s,pn)
        elif ty==3: put('sfx',p,boom(.4,r.uniform(120,210),60,2.),.28*s,pn)
        elif ty==4: x=roar(r.uniform(.3,.6)); put('sfx',p,x*np.exp(-np.arange(len(x))/SR/.25),.26*s,pn)
        else: put('sfx',p,whoo(r.uniform(.15,.3)),.22*s,pn)
        p+=r.exponential(1./k)
battle(T5,F_('KS',0),.42,10); battle(F_('KS',0),(S['CS'][0]/24.),.34,8); battle((S['CS'][0]/24.),F_('V1b',0),.75,16); battle(F_('V1b',0),F_('V1b',12),.4,10)
for k in('CS',): put('amb',F_(k,0),roar(1.0),.22,-.4); put('amb',F_(k,0),roar(1.0),.22,.4)
# ------------------------------------------------ 6 hammer against shield
at=lambda k,t:F_(k,fr_at(k,t))
def ev(k):
    G=CP[k]
    for t,ty,p in G['hits']:
        i=fr_at(k,t)
        if i is None or (i==0 and G['T'][0]>t+.01) or not inn(k,i): continue
        yield t,ty,F_(k,i),float(np.clip((p[0]-900)/900,-.4,.4))
vo('grunt1_2',at('V1a',7),.85,-.15); vo('grunt1_0',at('V1a',36.5),.95,-.1,.96,1.0)
for t,ty,h,pn in ev('V1a'):
    if ty=='big': put('sfx',h-.26,whoo(.30,1.3),.95,pn-.2); put('sfx',h,hitS(1.1),1.15,pn); put('sfx',h+.01,ice(.5,46,False),.35,pn+.2); put('sfx',h+.02,fire(.5,.01,.3),.45,pn-.2); put('sfx',h+.02,debris(.5,24),.2,pn)
    if ty=='ground': put('sfx',h-.42,whoo(.44,1.5),1.05,pn); put('sfx',h,boom(2.4,150,24,3.2),1.35); put('sfx',h,flt(nz(.5),90,900)*np.exp(-tt(.5)/.10),1.2); put('sfx',h+.01,debris(1.2,90),.65,pn); put('sfx',h,hitS(.6),.35,pn); put('sfx',h+.02,fire(.8,.01,.6),.6)
put('sfx',at('V1a',37.5),whoo(.5,1.),.5,-.2)
# ------------------------------------------------ 7 the kings, blade on blade
for t,ty,h,pn in ev('KS'):
    if ty=='big': put('sfx',h-.12,whoo(.14),.6); put('sfx',h,hitS(1.1),1.1); put('sfx',h,metal(2.4,1180,18),.40,.1); put('sfx',h+.02,ice(.8,70,False),.4,.3); put('sfx',h+.02,fire(.9,.02,.5),.55,-.3)
    if ty=='kick': put('sfx',h-.14,whoo(.16),.7); put('sfx',h,boom(.9,150,44,3.),1.05); put('sfx',h,flt(nz(.12),200,1800)*np.exp(-tt(.12)/.03),.8); put('sfx',h+.02,plate(.8),.35); vo('grunt1_1',h+.01,.7,-.2,.88,.5)
g0,g1=at('KS',50),at('KS',66); d=g1-g0; gr=flt(nz(d),1800,8200)*(.5+.5*np.abs(np.sin(tt(d)*41+3*np.sin(tt(d)*7))))+flt(metal(d+.4,2300,14)[:int(d*SR)],1500,9000)*1.2; m=min(len(gr),int(d*SR)); put('sfx',g0,gr[:m]*np.interp(np.arange(m)/m,[0,.1,.9,1],[.3,1,1.3,0]),.24); put('sfx',g0,fire(d,.05,.1),.35,-.3); put('sfx',g0,ice(d,40),.25,.3)
s_=at('KS',70); x=flt(nz(.5),500,5000)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); put('sfx',s_,x,.24,-.3)
# ------------------------------------------------ 8 the castle, 9 the last blow
put('sfx',(S['CS'][0]/24.),boom(1.8,88,28,1.8),.75); w_=flt(nz(1.2),200,900)*np.interp(tt(1.2),[0,.3,.9,1.2],[0,1,1,0]); put('sfx',(S['CS'][0]/24.),w_,.18)
for t,ty,h,pn in ev('V1b'):
    if ty=='bash': put('sfx',h-.02,whoo(.12),.5); put('sfx',h,hitS(1.),1.05,-.1); put('sfx',h,boom(1.,140,40,3.),.7); vo('grunt1_1',h+.02,.75,-.25,.9,.45)
    if ty=='finish': vo('grunt1_2',h-.42,1.0,.2,1.05); put('sfx',h-.40,whoo(.42,1.6),1.2,.2); put('sfx',h,hitS(1.3),1.35); put('sfx',h,boom(3.2,170,22,3.4),1.5); put('sfx',h+.01,ice(1.,110,False),.6,.3); put('sfx',h+.02,debris(1.2,50),.35); put('sfx',h+.03,swp(2.2,66,21,1)*np.exp(-tt(2.2)/1.1),.9)
    if ty=='fall': put('sfx',h,boom(1.6,120,30,3.),1.1,-.3); put('sfx',h,plate(1.1),.55,-.3); put('sfx',h+.05,debris(.9,50),.5,-.3); put('sfx',h+.12,plate(.8),.3,-.4); put('sfx',h,flt(nz(.3),100,900)*np.exp(-tt(.3)/.07),.9,-.3)
# ------------------------------------------------ the orchestra (sampled players, GeneralUser GS), 144 bpm: one beat = 10 frames
SY=tinysoundfont.Synth(samplerate=SR); sf=SY.sfload('/home/claude/studio/usb2/au/GeneralUser.sf2',gain=-8.)
class Part:
    def __init__(s,preset,bank=0,drum=False): s.p,s.b,s.d,s.E=preset,bank,drum,[]
    def n(s,t,key,vel,dur): t=max(0,t+r.uniform(-.006,.006)); s.E+=[(t,1,key,int(np.clip(vel+r.uniform(-6,6),1,127))),(t+dur,0,key,0)]; return s
    def ren(s,L=None):
        Y=tinysoundfont.Synth(samplerate=SR); q=Y.sfload('/home/claude/studio/usb2/au/GeneralUser.sf2',gain=-8.); Y.program_select(0,q,s.b,s.p,s.d); out=[]; c=0
        for t,on,k,v in sorted(s.E,key=lambda e:(e[0],e[1])):
            i=int(t*SR)
            if i>c: out.append(np.frombuffer(bytes(Y.generate(i-c)),np.float32).copy()); c=i
            Y.noteon(0,k,v) if on else Y.noteoff(0,k)
        out.append(np.frombuffer(bytes(Y.generate(N+SR*4-c)),np.float32).copy()); return np.concatenate(out).reshape(-1,2)
bt=10/24.; e8=5/24.; T0=lambda k:S[k][0]/24.
STR,CEL,BAS,TRE=Part(48),Part(42),Part(43),Part(44); HRN,TBN,TPT,TUB=Part(60),Part(57),Part(56),Part(58); CHO=Part(52); TIM,TAI=Part(47),Part(116); HITP=Part(55); CYM=Part(48,0 if 0 else 128,True)
D=38   # D2
# wake
TRE.n(0,50,58,1.3).n(0,57,48,1.3).n(.35,62,58,.95).n(.7,63,70,.6); BAS.n(0,26,90,1.25).n(0,38,80,1.25); CEL.n(.0,38,70,1.2)
for i,v in((0,96),(3,62),(4,84),(5,100)): TIM.n(i*e8,38 if i!=3 else 33,v,.5)
for i in range(6): TIM.n(T0('RH')-.25+i*.042,38,50+12*i,.1)
CYM.n(T0('RH')-.02,49,105,2.)
prog=[(38,'m'),(34,'M'),(41,'M'),(36,'M')]; ch=lambda q:[0,3,7] if q=='m' else [0,4,7]
w0,w1=T0('RH'),T0('KS'); f16=e8/2; k=0; t_=w0; hush=T0('TP')+20/24.
pat=[0,0,12,0,0,7,0,10,0,0,12,0,7,0,10,7]
while t_<T0('V1b')+15/24.-.01:
    bar=int((t_-w0)/(bt*2+1e-6)); rt,q=prog[bar%4]; quiet=(hush<=t_<T0('V1a')-.01); ks=T0('KS')<=t_<T0('CS')
    if not quiet:
        a=pat[k%16]; a=a if q=='m' or a not in(3,10) else a
        for o,P_,v in((0,CEL,100),(12,STR,92 if not ks else 70)): P_.n(t_,rt+o+a,v+(14 if k%4==0 else 0),f16*.72)
        if k%2==0: BAS.n(t_,rt-12+ (0),104 if k%4==0 else 78,f16*1.3)
        if k%8 in(0,3,6): TAI.n(t_,43 if k%8==0 else 48,122 if k%8==0 else 98,.6); 
        if k%16==0: TIM.n(t_,rt if rt>=36 else rt+12,118,.8)
        if k%4==2: TAI.n(t_,55,66,.4)
    if k%16==0 and not quiet:
        for i in ch(q): TBN.n(t_,rt+12+i,96,bt*1.7); 
        TUB.n(t_,rt-12+12,104,bt*1.8)
        if not ks:
            for i in ch(q): CHO.n(t_,rt+24+i,92,bt*2.)
    t_+=f16; k+=1
# the war theme on horns: D A Bb A F G A D'
mel=[(0,62,1.5),(1.5,65,.5),(2,69,1.5),(3.5,67,.5),(4,65,1.),(5,64,.5),(5.5,65,.5),(6,60,1.6)]
for b0,o,P_ in((w0,0,HRN),):
    for b,n_,d in mel: P_.n(b0+b*bt,n_,118,d*bt*.95); HRN.n(b0+b*bt,n_-12,104,d*bt*.95)
b0=T0('V1a')
for b,n_,d in((0,74,1.),(1,69,.5),(1.5,70,.5),(2,72,1.),(3,70,.5),(3.5,69,.5),(4,74,1.)): TPT.n(b0+b*bt,n_,112,d*bt*.9); HRN.n(b0+b*bt,n_-12,118,d*bt*.95)
for i in range(8): TIM.n(T0('V1a')-8*.0417+i*.0417,38,46+10*i,.08)
HITP.n(b0,50,112,.5); HITP.n(b0,38,112,.5); CYM.n(b0,49,118,2.); CYM.n(b0,57,100,2.)
# kings: a high cluster over one low note; castle: the brass opens wide
b0=T0('KS'); TRE.n(b0,74,96,1.2).n(b0,75,84,1.2).n(b0,81,80,1.2); CHO.n(b0,62,104,1.15).n(b0,63,92,1.15).n(b0,69,92,1.15); HITP.n(b0+4/24.,38,108,.5)
b0=T0('CS'); CYM.n(b0,49,112,2.)
for n_ in(58,62,65,70): HRN.n(b0,n_,120,bt*1.95); CHO.n(b0,n_+12,108,bt*1.95)
for n_ in(70,74,77): TPT.n(b0,n_,110,bt*1.9)
for n_ in(34,46,53): TBN.n(b0,n_,114,bt*1.9)
STR.n(b0,82,96,bt*2).n(b0,77,90,bt*2); TIM.n(b0,34,120,1.)
FIN=at('V1b',71); b0=T0('V1b')
for n_ in(57,61,64): TBN.n(b0,n_,108,FIN-b0-.06); HRN.n(b0,n_+12,112,FIN-b0-.06)
for i in range(12): TIM.n(FIN-.55+i*.042,33,44+6*i,.08)
for n_ in(26,38,50,57,62,65): TBN.n(FIN,n_ if n_>30 else 38,112,1.5)
for n_ in(50,57,62,65,69): HRN.n(FIN,n_,112,1.6); CHO.n(FIN,n_+12,112,1.9)
STR.n(FIN,74,90,1.9).n(FIN,62,90,1.9).n(FIN,50,96,1.9); BAS.n(FIN,26,118,1.9).n(FIN,38,110,1.9); CYM.n(FIN,49,124,2.5).n(FIN,57,118,2.5); HITP.n(FIN,38,120,.7); TAI.n(FIN,38,127,1.).n(FIN,43,127,1.); TIM.n(FIN,38,125,1.2)
from scipy.signal import fftconvolve
MU=np.zeros((N+SR*4,2),np.float32)
for P_,g,pn in((STR,.75,-.35),(CEL,.95,.30),(BAS,1.1,.1),(TRE,.55,-.2),(HRN,1.15,-.25),(TBN,.80,.35),(TPT,.55,.15),(TUB,.9,.1),(CHO,.80,0),(TIM,1.15,.05),(TAI,1.3,0),(HITP,.55,0),(CYM,.45,.1)):
    x=P_.ren(); m=np.array([1-max(0,pn),1+min(0,pn)]); MU+=x*g*m
MU/=np.abs(MU).max()+1e-9
# ------------------------------------------------ mix
def ir(d,s,hi): q=np.random.RandomState(s).normal(0,1,int(d*SR))*np.exp(-tt(d)/(d*.17)); return flt(flt(q,160),hi=hi)*.035
wet=lambda x,k,d=2.4,hi=5200:np.stack([fftconvolve(x[:,c],ir(d,c+k,hi))[:len(x)] for c in(0,1)],1)
ax=np.arange(N+SR*4)/SR; duck=np.ones(len(ax))
HT=[h for k in('V1a','KS','V1b') for _,ty,h,_ in ev(k) if ty in('big','ground','bash','finish')]
for h in HT: duck*=1-.45*np.where(ax>=h,np.exp(-(ax-h)/.18),0)
for a_,z in((F_('RH',6),F_('RH',6)+.9),(F_('RS',2),F_('RS',2)+1.4)): duck*=np.interp(ax,[a_-.08,a_,z,z+.2],[1,.55,.55,1])
MX=np.tanh((MU+wet(MU,5,2.8)*.55)*3.2)*.62*duck[:,None]
rms=lambda x: np.sqrt((x**2).mean())+1e-9
X=bus['sfx']; ft=bus['ft']; vo_=bus['vo']; mix=X*.52+wet(X,1)*.20+ft*.55+wet(ft,9,1.2)*.10+vo_*1.0+wet(vo_,3,1.8)*.28+MX*1.05+bus['amb']*.8
mix=mix[:N]; t=np.arange(N)/SR
# the world goes dull and slow while the last blow hangs in the air
k_=np.interp(t,[FIN+.10,FIN+.30,at('V1b',75),at('V1b',76.5)],[0,.80,.80,0]); m=np.stack([flt(mix[:,c],hi=480,o=3) for c in(0,1)],1); mix=mix*(1-k_[:,None])+m*.9*k_[:,None]
lv=np.interp(t,[0,FIN-.050,FIN-.045,FIN-.004,FIN],[1,1,.12,.12,1.05]); mix*=lv[:,None]; mix=np.stack([flt(mix[:,c],30) for c in(0,1)],1); mix=np.tanh(mix*.85); E=(TOT)/24.; mix*=np.interp(t,[0,.02,E-.5,E],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05
wf.write('clip5.wav',SR,(mix*32767).astype(np.int16)); db=lambda x:round(20*math.log10(rms(x)),1)
for k,(s0,a,n) in S.items(): i,j=int(s0/24*SR),int((s0+n)/24*SR); print(k,round(s0/24,2),'mix',db(mix[i:j]),'mus',db(MX[i:j]*1.05),'sfx',db(X[i:j]*.62),'ft',db(ft[i:j]*.85),'vo',db(vo_[i:j]))
print('total',TOT/24)
