import numpy as np, json
from scipy.io import wavfile as wf
ORD=['R0','LF','LI','WF','WI','A','B','AR','AF','HT','C1','C2','D','MW','V1','V2','V3','KC','KP1','KP2','KR','DR','RV','LO','DM','DK','T']
import re; cs=open('compf.py').read(); NFR=eval('dict('+re.search(r'NFR=dict\((.*?)\)',cs).group(1)+')'); NFR['T']=45
S={};c_=0
for k in ORD: S[k]=c_/24.; c_+=NFR[k]
TOT=c_; print(TOT,TOT/24.)
src=open('/home/claude/studio/usb2/snd.py').read().split('# ambience')[0].replace('558/24',f'{TOT}/24'); exec(src); r=np.random.RandomState(5)
SF=lambda k,f=0:S[k]+f/24.
def tl(*Q): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in Q]; return T
at=lambda T,l: min(i for i,v in enumerate(T) if v>=l)
V1h=at(tl((0,14,12),(14,19,12),(19,41,19)),14); V2h=at(tl((0,25,21),(25,30,12),(30,41,10)),25); V3a=at(tl((0,12,11),(12,17,14),(17,35,17)),12); V3h=at(tl((0,12,11),(12,17,14),(17,35,17)),16)
t=np.arange(N)/SR; C1=S['C1']; HITD=SF('D',21); BLAST=SF('KR',23); WAR=SF('HT',36)
def pad(b,t0,t1,x,g,pan=0,fi=.4,fo=.5): n=int((t1-t0)*SR); x=x[:n]; e=np.interp(np.arange(len(x))/SR,[0,fi,max(fi,len(x)/SR-fo),len(x)/SR],[0,1,1,0]); put(b,t0,x*e,g,pan)
# ------------------------------------------------ air of the place
w=flt(nz(DUR),160,850)*(.6+.4*np.sin(t*1.7))*(.55+.45*np.sin(t*.66+1)); wh=flt(nz(DUR),700,1500)*np.clip(np.sin(t*.9+.4),0,1)**2*.4
e=np.interp(t,[0,.4,S['AR'],S['AF'],S['HT'],C1-.2,C1+.2,BLAST,BLAST+.05,S['RV'],S['LO'],S['DM'],S['T'],DUR],[.5,1,1,.6,.8,.8,.25,.25,0,.25,.5,1.,.8,.4]); x=(w+wh)*e*.30; put('amb',0,x[:N],1,-.45); put('amb',0,np.roll(x,9000)[:N],1,.45)
for i in range(46):
    p=r.uniform(3.3,S['AR']); q=flt(nz(.12),150,1400)*np.exp(-tt(.12)/.03)*np.clip(tt(.12)/.004,0,1); put('amb',p,q,.15*r.uniform(.4,1),r.choice([-.7,.7]))
for i in range(90): put('amb',r.uniform(3.4,S['AR']),flt(metal(.5,r.uniform(900,2200),8),900,5200),.022*r.uniform(.4,1),r.uniform(-.9,.9))
def vo(n,p,g=1.05,pan=0): x=wf.read(f'v_{n}.wav')[1]/32768.; put('sfx',p,x,g,pan)
# ------------------------------------------------ the dead river
put('sfx',0.02,boom(3.,74,26,1.5),.55); vo('n1',.45); vo('n1b',1.85); vo('n2',SF('LF',3))
put('mus',0,horn(36.7,10.6,1.2,.45),.42); put('mus',.2,choir(146.8,6.),.10,-.3); put('mus',1.2,choir(220.2,5.4),.09,.3); put('mus',SF('LF'),choir(293.7,6.6),.13,.35); put('mus',SF('LI'),choir(349.2,5.),.10,-.35)
for i in range(5): p=.15+i*.62; put('mus',p,taiko(.8,44),.42); put('mus',p+.2,taiko(.6,44),.26)
put('sfx',SF('R0',40),whoosh(1.5,120,900,.75),.35)
# the armies stamp as one
def stamp(p,pan,g=1.):
    put('sfx',p,boom(.8,95,36,2.),.55*g,pan*.3)
    for i in range(26): put('sfx',p+abs(r.normal(0,.012)),step(r.uniform(.6,1.1)),.30*g,np.clip(pan+r.normal(0,.5),-1,1))
    x=roar(.34)*np.exp(-tt(.34)/.10); put('sfx',p-.02,x,.55*g,pan)
    for i in range(6): put('sfx',p+r.uniform(0,.05),flt(metal(.3,r.uniform(700,2200),8),700,6000),.05*g,r.uniform(-.9,.9))
for f in(6,18,30,42): stamp(SF('LF',f),-.35,.85); stamp(SF('LI',f),.35,.95)
# two kings walk
for i in range(3): p=SF('WF',2+i*15.7); put('sfx',p,step(1.6),1.0,-.15); put('sfx',p,boom(.6,85,40,1.6),.42,-.1); put('sfx',p+.02,fire(.35,.02,.25),.34,-.1); put('sfx',p+.03,flt(metal(.4,900,10),800,6000),.10,-.1)
for i in range(3): p=SF('WI',6+i*15.7); put('sfx',p,step(1.6),1.0,.15); put('sfx',p,boom(.6,95,42,1.6),.42,.1); put('sfx',p+.02,ice(.35,34,False),.30,.15); put('sfx',p+.03,flt(metal(.4,1500,10),900,8000),.10,.1)
put('sfx',S['WF'],fire(1.9,.3,.4),.20,-.2); put('mus',S['WF'],horn(73.4,1.8,.25,1.),.34,-.2); put('mus',S['WI'],horn(87.3,1.9,.25,1.),.32,.2); put('mus',S['WF'],taiko(1.,48),.55); put('mus',S['WI'],taiko(1.,48),.55)
# face to face
A,B=S['A'],S['B']; put('sfx',A,boom(2.4,82,28,1.6),.45); put('mus',A,horn(36.7,6.3,.8,.45),.36); put('mus',A+.3,choir(293.7,5.4),.12,.35); put('mus',A+.9,choir(311.1,4.8),.05,-.35)
for i in range(6): p=A+.5+i*.92; put('mus',p,taiko(.8,46),.50); put('mus',p+.23,taiko(.6,46),.32)
put('sfx',B+.12,wf.read('v_fire.wav')[1]/32768.,1.05,-.12); put('sfx',B+1.92,wf.read('v_ice.wav')[1]/32768.,1.05,.12); put('sfx',B+.10,fire(1.3,.1,.5),.16,-.3); put('sfx',B+1.95,ice(1.1,40),.13,.3)
put('sfx',B+1.95,step(1.1),.5,-.3); put('sfx',B+2.12,step(1.1),.5,.3); put('sfx',B+2.42,whoosh(.42,500,5200,.7),.34,-.25); put('sfx',B+2.62,metal(1.5,1500,18),.26,-.25); put('sfx',B+2.5,metal(1.6,1750,20),.20); put('sfx',B+2.62,fire(.85,.06,.3),.42,-.3); put('sfx',B+2.55,whoosh(.42,900,7000,.7),.28,.25); put('sfx',B+2.80,metal(1.5,2100,18),.24,.25); put('sfx',B+2.80,ice(.6,50),.24,.3)
# the slip
Q=S['AR']; ct=tt(1.45); cr=flt(nz(1.45),300,1500)*(np.sin(2*np.pi*np.cumsum(16+26*ct)/SR)>.5)*.9*np.clip(ct/.3,0,1); put('sfx',Q+.04,cr,.22,.2)
for i in range(6): p=Q+.05+i*.25; put('mus',p,taiko(.7,40),.34+.03*i); put('mus',p+.10,taiko(.5,40),.22)
put('mus',Q,choir(622.,1.5),.05,.3); put('mus',Q,choir(587.,1.5),.05,-.3)
br=flt(nz(.35),500,2600)*np.sin(np.pi*np.linspace(0,1,int(.35*SR)))**2; put('sfx',Q+.25,br,.05,.2); put('sfx',Q+.95,br,.06,.2)
p=SF('AR',36); q=tt(.6); put('sfx',p,(np.sin(2*np.pi*155*q*(1-.1*q))+.6*np.sin(2*np.pi*311*q))*np.exp(-q/.10),.75,.1); put('sfx',p,flt(nz(.12),900,6000)*np.exp(-tt(.12)/.02),.35,.1); put('sfx',p+.02,whoosh(.5,1500,7000,.3),.5,.1)
Q=S['AF']; fl=flt(nz(1.5),900,4200)*(.55+.45*np.sin(2*np.pi*27*tt(1.5))); pad('sfx',Q,Q+1.5,fl,.15,.0,.1,.1); pad('mus',Q,Q+1.55,horn(36.7,1.6,.2,.8),.55,0,.1,.05); put('sfx',Q,riser(1.95,60,900),.42); put('sfx',Q+.45,whoosh(.7,200,1500,.5),.45,.4); put('sfx',Q+1.15,whoosh(.35,300,2600,.6),.3,-.3)
H=SF('HT',10); put('sfx',H,metal(2.6,2350,18)*1.,.60,.0); put('sfx',H,metal(1.6,3900,8),.30); put('sfx',H,boom(.7,150,60),.35); put('sfx',H+.05,ice(.4,30,False),.25,.2)
for i in range(4): put('sfx',H+.55+i*.17,metal(.4,2600+i*200,6),.05*(1-i*.2),.3)      # the arrow clatters away
put('sfx',H+.6,fire(.6,.35,.05),.45); put('sfx',H+.55,riser(.55,80,700),.45); vo('war',WAR,1.35); x=roar(.9); put('sfx',WAR+.02,x*np.exp(-tt(.9)/.5),.40); put('sfx',WAR,boom(1.8,140,30,2.6),.95); put('sfx',WAR,fire(.9,.02,.3),.95); put('sfx',WAR+.02,horn(55,.8,.03,1.6),.45)
# ------------------------------------------------ war
def army(t0,pan,g=1.):
    put('sfx',t0,boom(1.4,130,34,2.2),.75*g); put('sfx',t0,horn(110 if pan<0 else 146.8,1.25,.05,1.6),.42,pan); put('sfx',t0,horn(55 if pan<0 else 73.4,1.25,.05,1.4),.34,-pan); put('sfx',t0,roar(1.5),.62*g,pan); put('sfx',t0+.04,roar(1.45),.52*g,-pan*.4)
    for i in range(70): u=i/70; put('sfx',t0+u*1.24+r.uniform(0,.012),step(r.uniform(.4,1)),(.16+.42*u**1.6)*g,r.uniform(-.9,.9))
    for i in range(18): put('sfx',t0+r.uniform(0,1.2),flt(metal(.35,r.uniform(700,2400),9),700,6000),.05*r.uniform(.4,1),r.uniform(-.9,.9))
army(C1,-.45); army(S['C2'],.45); put('sfx',C1,fire(1.25,.05,.2),.26,-.4); put('sfx',S['C2'],ice(1.1,60),.20,.4); put('sfx',C1+.95,whoosh(.32,250,3500,.85),.5,-.3); put('sfx',S['C2']+.95,whoosh(.32,400,5000,.85),.5,.3)
D=S['D']; put('sfx',D,roar(.95),.42)
for i in range(40): put('sfx',D+i*.021,step(r.uniform(.5,1)),.40,r.uniform(-.9,.9))
for f in(1,6): put('sfx',SF('D',f),step(1.6),.8,-.3); put('sfx',SF('D',f+2),step(1.6),.8,.3)
put('sfx',SF('D',7),whoosh(.54,160,4200,.93),.9,-.1); put('sfx',HITD-.5,riser(.5,120,1300),.42); put('sfx',HITD-.45,fire(.45,.05,.05),.5,-.2)
def big(h,g=1.):
    put('sfx',h,clash(1.7),1.35*g); put('sfx',h,boom(2.6,170,25,3.),1.2*g); put('sfx',h+.02,swp(2.0,72,23,1)*np.exp(-tt(2.0)/1.0),.9*g); put('sfx',h+.01,ice(1.1,120,False),.55*g,.35); put('sfx',h+.02,fire(1.5,.02,.9),.75*g,-.3)
big(HITD); put('sfx',HITD+.05,metal(2.6,1180,16),.26,.1)
for i in range(3): put('sfx',HITD+.38+i*.34,taiko(1.,42),.70)
SD=HITD+1.25; put('sfx',SD-.30,whoosh(.36,200,5000,.9),.55); put('sfx',SD,roar(1.05),.55,-.4); put('sfx',SD+.03,roar(1.02),.55,.4)
def battle(t0,t1,g=1.,k=11):   # steel, shields, shouts and falling grit, never the same twice
    p=t0
    while p<t1:
        s=r.uniform(.25,1.)*g; pan=r.uniform(-.95,.95); ty=r.randint(0,6)
        if ty<3: put('sfx',p,flt(metal(r.uniform(.5,1.1),r.uniform(480,1900),16),400,7500),.24*s,pan)
        elif ty==3: put('sfx',p,boom(.4,r.uniform(120,210),60,2.),.30*s,pan)
        elif ty==4: x=roar(r.uniform(.3,.6)); put('sfx',p,x*np.exp(-np.arange(len(x))/SR/.25),.30*s,pan)
        else: put('sfx',p,whoosh(r.uniform(.15,.3),300,4000,.6),.28*s,pan)
        p+=r.exponential(1./k)
M0=S['MW']; battle(M0,S['V1'],1.,17); pad('sfx',M0,S['KP1'],np.concatenate([roar(3.) for _ in range(5)]),.16,0,.2,.4); put('sfx',M0,whoosh(1.1,120,1200,.4),.5); battle(S['V1'],S['KP1'],.42,9)
h=SF('V1',V1h); put('sfx',SF('V1',5),whoosh(.30,140,1500,.9),.8,-.3); put('sfx',h,clash(1.3),1.0); put('sfx',h,boom(1.5,125,30,2.8),.95); put('sfx',h+.02,ice(.4,40,False),.35,.2); put('sfx',SF('V1',27),whoosh(.3,250,2600,.6),.5,.3); put('sfx',SF('V1',30),clash(.9),.7,-.1); put('sfx',SF('V1',38),boom(.7,120,42),.6,-.5)
h=SF('V2',V2h); put('sfx',SF('V2',1),whoosh(.25,600,5200,.7),.5,-.2)
for k in range(3): put('sfx',SF('V2',9)+k*.12,whoosh(.17,700,4800,.5),.40,-.2+.2*k)
put('sfx',h-.22,whoosh(.22,900,7000,.85),.5,.2); put('sfx',h,clash(1.),1.0); put('sfx',h+.02,metal(1.4,1250,16),.28); put('sfx',h+.02,swp(.85,82,28,1)*np.exp(-tt(.85)/.6),.7); put('sfx',SF('V2',36),whoosh(.32,350,3600,.4),.5,.3)
h=SF('V3',V3a); q=tt(.5); put('sfx',h-.4,cr[:int(.4*SR)],.22,.4); put('sfx',h,(np.sin(2*np.pi*150*q*(1-.1*q))+.5*np.sin(2*np.pi*304*q))*np.exp(-q/.09),.6,.4); put('sfx',h,whoosh(.42,2200,7500,.7),.5,.1); h=SF('V3',V3h); put('sfx',h-.18,whoosh(.18,500,4500,.85),.5,-.2); put('sfx',h,clash(.9),.9,-.1); put('sfx',h,ice(.7,90,False),.65,.1); put('sfx',SF('V3',29),whoosh(.6,220,3200,.75),.62,-.1); put('sfx',SF('V3',29),fire(.5,.05,.2),.5)
K0=S['KC']; put('sfx',K0+.02,whoosh(.28,300,5000,.9),.7); h=SF('KC',7); put('sfx',h,clash(1.4),1.15); put('sfx',h,boom(1.8,140,28,2.6),.8); put('sfx',SF('KC',17),whoosh(.28,250,4500,.92),.75,-.1); h=SF('KC',24); put('sfx',h,clash(1.6),1.25); put('sfx',h,boom(2.2,150,26,3.),1.05); put('sfx',h+.02,ice(.9,100,False),.55,.3)
sl=flt(nz(.9),900,6000)*np.interp(tt(.9),[0,.1,.9],[0,1,0]); put('sfx',SF('KC',38),sl,.22,.4); put('sfx',SF('KC',38),boom(.9,110,38),.6,.4)
P1,P2,KR=S['KP1'],S['KP2'],S['KR']; put('sfx',P1,riser(1.4,70,520),.55); put('sfx',P1+.15,fire(1.5,.4,.2),1.05,-.1); put('sfx',P1+.55,boom(1.6,110,32,2.6),.85); put('sfx',P1+.55,horn(73.4,.95,.04,1.6),.45,-.2); put('sfx',P2,riser(1.15,110,900),.55); put('sfx',P2+.1,ice(1.1,160),.70,.1); put('sfx',P2+.42,boom(1.6,130,36,2.6),.85); put('sfx',P2+.42,metal(1.4,1700,18),.35,.1); put('sfx',P2+.42,horn(87.3,.8,.04,1.6),.42,.2)
for i in range(6): put('sfx',KR+.05+i*.105,step(1.5),.85,(-.4,.4)[i%2]); put('sfx',KR+.05+i*.105,boom(.35,110,50,1.6),.35,(-.4,.4)[i%2])
put('sfx',KR,riser(.93,110,1700),.85); put('sfx',KR+.42,whoosh(.55,160,5200,.96),.95); big(BLAST,1.15); put('sfx',BLAST+.1,boom(3.2,60,20,2.4),1.0)
rg=tt(3.4); put('sfx',BLAST+.25,(np.sin(2*np.pi*3150*rg)+.5*np.sin(2*np.pi*3163*rg))*np.clip(rg/.5,0,1)*np.exp(-rg/1.1),.030)
# music of the war
b=60/149/2; pat=[0,0,12,0,0,7,0,10]; prog=[73.42,58.27,87.31,65.41]; p=C1; k=0; quiet=[(HITD-.03,SD),(SF('V1',V1h),SF('V1',V1h+11)),(SF('V2',V2h),SF('V2',V2h+11)),(SF('V3',V3a),SF('V3',V3h)),(SF('KC',24),SF('KC',31))]
while p<BLAST-.10:
    if not any(a<=p<z for a,z in quiet):
        f=prog[(k//8)%4]*(1 if p<S['KP1'] else 2**(2/12.))
        for o in(1,2): put('mus',p,strn(f*o*2**(pat[k%8]/12.)),(.50 if k%4==0 else .32),-.3 if o==1 else .3)
        if p>S['MW']: put('mus',p,strn(f*4*2**(pat[(k*3)%8]/12.),.11),.16,.5*(-1)**k)
        if k%8 in(0,3,6): put('mus',p,taiko(1.1,60),.80 if k%8==0 else .55)
        if k%2==1: put('mus',p,taiko(.6,120),.22,.3)
        if k%16>=12: put('mus',p+b/2,taiko(.6,98),.22,-.3)
    p+=b; k+=1
p=C1; k=0
while p<BLAST-.3:
    d=min(b*8,BLAST-.1-p); f=prog[k%4]*(1 if p<S['KP1'] else 2**(2/12.)); mn=k%4==0; ok=not(HITD-.1<p<SD-.3)
    if d>.3 and ok:
        for s_,g,pn in((0,.34,-.4),(3 if mn else 4,.27,.1),(7,.27,.4)): put('mus',p,choir(f*4*2**(s_/12.),d+.12),g*(1 if p<S['MW'] else 1.2),pn)
        put('mus',p,horn(f,d+.1,.05,1.1),.30)
        if p>S['MW']: put('mus',p,horn(f*2*2**(7/12.),d+.1,.06,1.3),.17,.3)
    p+=b*8; k+=1
# ------------------------------------------------ silence, one drop, the river
dr=SF('DR',13); q=tt(1.6); pl=(np.sin(2*np.pi*np.cumsum(620+900*np.exp(-q/.018)+260*(1-np.exp(-q/.05)))/SR)*np.exp(-q/.075)+.35*np.sin(2*np.pi*1650*q)*np.exp(-q/.05)); put('sfx',dr,pl,.70); put('sfx',dr+.14,pl[:int(.5*SR)],.16,.3); put('sfx',dr+.27,pl[:int(.5*SR)],.10,-.3)
def stream(d,lo,hi): x=flt(nz(d),lo,hi); m=flt(np.abs(nz(d)),hi=6)*6; return x*(.6+.4*m)
RV,LO,DM,DK,T=S['RV'],S['LO'],S['DM'],S['DK'],S['T']
pad('sfx',SF('DR',30),RV+.4,stream(2.5,900,5200),.05,0,.8,.3); d=LO-RV+.6; q=np.arange(int(d*SR))/SR; x=stream(d,90,900)*1.6+stream(d,700,6500)*.7; g=np.interp(q,[0,1.4,2.6,LO-RV,d],[.10,.5,1.,.75,.2]); put('sfx',RV,x*g,.42,-.25); x=stream(d,120,1100)*1.5+stream(d,900,7000)*.7; put('sfx',RV,x*g,.42,.25); put('sfx',RV,boom(3.,58,24,1.6)*.8,.5); pad('sfx',LO,DM+.2,stream(DM-LO+.2,300,4200),.11,0,.1,.3)
for t0,d,ch in((dr+.35,1.7,(146.8,220.,293.7)),(RV+.1,1.65,(146.8,220.,370.)),(RV+1.65,1.6,(196.,246.9,392.)),(LO,1.5,(146.8,220.,370.)),(LO+1.4,1.5,(220.,277.2,440.))):
    for i,f in enumerate(ch): put('mus',t0,choir(f,d+.4),.17 if t0>RV else .08,(-.4,.1,.4)[i])
    put('mus',t0,horn(ch[0]/2,d+.3,.35,.7),.20 if t0>RV else .08)
for i,f in enumerate((587.3,740.,880.,740.,1174.7,880.,740.,587.3,880.,1174.7)): p=RV+.2+i*.42; q=tt(1.2); put('mus',p,(np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q))*np.exp(-q/.42),.10,(-1)**i*.4)
vo('back',LO+.62,1.05,.12); put('sfx',LO+.35,metal(1.,1300,12),.08,-.2); put('sfx',LO+.55,metal(1.,1800,12),.08,.2); x=flt(nz(1.6),2500,9000)*np.exp(-tt(1.6)/.6); put('sfx',LO,x,.05)
# ------------------------------------------------ the one who took it
put('sfx',DM,boom(3.2,90,24,2.4),1.0); put('mus',DM,horn(36.7,DK-DM+3.,.10,1.4),.55); put('mus',DM,horn(51.9,DK-DM+2.9,.4,1.2),.28,.3); put('mus',DM,choir(146.8,4.9),.22,-.3); put('mus',DM+.1,choir(155.6,4.8),.18,.3); put('mus',DM,choir(73.4*3,4.8),.14)
pad('sfx',DM,DK+.3,stream(DK-DM+.3,80,1400),.40,0,.15,.3); pad('sfx',DK,T,stream(T-DK,80,700),.10,0,.1,.1)
for i in range(5): put('mus',DM+.0+i*.98,taiko(1.1,40),.75); put('mus',DM+.24+i*.98,taiko(.8,40),.4)
put('sfx',DK+1.0,fire(.9,.25,.3),.35); put('sfx',DK+.95,riser(.42,200,900),.28); put('sfx',DK+1.33,boom(1.,90,30,2.),.55); vo('turn',DK+1.40,1.2)
x=wf.read('v_turn.wav')[1]/32768.; y=resample=np.interp(np.arange(0,len(x),.5),np.arange(len(x)),x); put('sfx',DK+1.42,flt(y,hi=600),.0)
put('sfx',T-.55,riser(.55,90,1300),.55); put('sfx',T,boom(3.4,150,22,3.),1.3); put('sfx',T,clash(1.2),.42); put('sfx',T+.01,horn(36.7,1.8,.03,1.5),.5); put('sfx',T+.01,horn(73.4,1.8,.03,1.3),.38,.2); put('sfx',T+.02,choir(293.7,1.8),.18); put('sfx',T+.02,choir(311.1,1.7),.10,-.3)
# ------------------------------------------------ mix
def ir(d,s,hi): q=np.random.RandomState(s).normal(0,1,int(d*SR))*np.exp(-tt(d)/(d*.17)); return flt(flt(q,160),hi=hi)*.035
wet=lambda x,k:np.stack([fftconvolve(x[:,c],ir(2.8,c+k,5200))[:len(x)] for c in(0,1)],1)
M=bus['mus']; ax=np.arange(len(M))/SR; duck=np.ones(len(M))
for h,d_ in((C1,.35),(S['C2'],.3),(HITD,.6),(SF('V1',V1h),.5),(SF('V2',V2h),.5),(SF('V3',V3h),.5),(SF('KC',7),.5),(SF('KC',24),.6),(T,.6),(WAR,.5)): duck*=1-d_*np.where(ax>=h,np.exp(-(ax-h)/.25),0)
for a,z in((.4,3.),(SF('LF',3),SF('LF',56)),(B+.1,B+1.35),(B+1.9,B+3.2),(LO+.6,LO+2.4),(DK+1.35,DK+3.3)): duck*=np.interp(ax,[a-.1,a,z,z+.2],[1,.55,.55,1])
M=M*duck[:,None]*np.interp(ax,[BLAST-.05,BLAST,BLAST+.02],[1,0,1])[:,None]
X=bus['sfx']; mix=X*.80+wet(X,1)*.36+M*.78+wet(M,5)*.30+bus['amb']*.9; mix=mix[:N]
k_=np.zeros(N)
def muf(a,b_,v,fi=.3,fo=.15): global k_; k_=np.maximum(k_,np.interp(t,[a,a+fi,b_-fo,b_],[0,v,v,0]))
muf(HITD+.10,SD,.72); muf(S['AF'],S['HT'],.45,.1,.05); muf(SF('V1',V1h)+.05,SF('V1',V1h+11),.55,.1,.1); muf(SF('V2',V2h)+.05,SF('V2',V2h+11),.55,.1,.1); muf(BLAST+.12,SF('DR',12),.93,.25,.1)
m=np.stack([flt(mix[:,c],hi=420,o=3) for c in(0,1)],1); mix=mix*(1-k_[:,None])+m*.85*k_[:,None]
lv=np.interp(t,[0,S['A'],S['AR'],C1-.01,C1,HITD-.045,HITD-.04,HITD-.003,HITD,S['MW'],S['V1'],BLAST-.055,BLAST-.05,BLAST-.003,BLAST,BLAST+.9,S['DR'],S['RV'],LO,DM,T-.05,T-.045,T-.003,T],[1.2,1.2,1.2,1.15,.85,.85,.10,.10,1.05,1.05,.88,.85,.06,.06,1.15,.55,.5,1.05,1.1,.95,.85,.10,.10,.85]); mix*=lv[:,None]
mix=np.stack([flt(mix[:,c],28) for c in(0,1)],1); mix=np.tanh(mix*.60); mix*=np.interp(t,[0,.05,DUR-.8,DUR],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05
wf.write('film.wav',SR,(mix*32767).astype(np.int16)); json.dump(S,open('S.json','w'))
rms=lambda a,z: 20*np.log10(np.sqrt((mix[int(a*SR):int(z*SR)]**2).mean())+1e-9)
for i,k in enumerate(ORD): print(k,round(S[k],2),round(rms(S[k],S[ORD[i+1]] if i+1<len(ORD) else DUR),1),end=' | ')
for n,a,z in(('n1',.5,1.6),('n2',SF('LF',6),SF('LF',45)),('fire',B+.15,B+1.2),('war',WAR,WAR+.6),('back',LO+.65,LO+2.),('turn',DK+1.45,DK+3)): print('\nVO',n,round(rms(a,z),1),end='')
