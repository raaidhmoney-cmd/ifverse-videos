import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; DUR=558/24; N=int(DUR*SR); r=np.random.RandomState(1)
bus={k:np.zeros((N+SR*4,2),np.float32) for k in('sfx','mus','amb')}
def flt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
def put(b,t,x,g=1.,pan=0.):
    i=int(max(0,t)*SR); x=np.asarray(x,np.float32); a=(pan+1)*np.pi/4; n=min(len(x),len(bus[b])-i); bus[b][i:i+n,0]+=x[:n]*g*np.cos(a)*1.2; bus[b][i:i+n,1]+=x[:n]*g*np.sin(a)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
nz=lambda d:r.normal(0,1,int(d*SR))
def swp(d,f0,f1,k=1): t=tt(d); f=f1+(f0-f1)*np.exp(-t/d*k*4); return np.sin(2*np.pi*np.cumsum(f)/SR)
def boom(d=1.6,f0=120,f1=34,dr=1.6): t=tt(d); x=swp(d,f0,f1,2.2)*np.exp(-t/d*4.2)+flt(nz(d),hi=260)*np.exp(-t/.09)*1.2; return np.tanh(x*dr)
def taiko(v=1,f=78): t=tt(.7); return np.tanh((swp(.7,f*1.9,f,5)*np.exp(-t/.17)+flt(nz(.7),180,1500)*np.exp(-t/.022)*.7)*1.5*v)
def whoosh(d=.35,lo=300,hi=3800,pk=.6):
    n=int(d*SR); x=np.zeros(n); u=np.linspace(0,1,n); e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.4); w=nz(d)
    for c in np.geomspace(lo,hi,6): b=flt(w,c*.75,c*1.3); p=np.exp(-((np.log(c)-np.log(lo+(hi-lo)*e))/.55)**2); x+=b*p
    return x*e*1.7
def metal(d=1.4,base=620,n=22,br=1.):
    t=tt(d); x=np.zeros_like(t)
    for i in range(n): f=base*(1+i*.73+r.uniform(-.18,.18)*(1+i*.2)); 
    for i in range(n):
        f=base*(1+i*.61)*r.uniform(.94,1.06)
        if f<15000: x+=np.sin(2*np.pi*f*t+r.uniform(0,6))*np.exp(-t/(d*.26/(1+i*.10)))*r.uniform(.4,1)/(1+i*.09)
    return x/6*br+flt(nz(d),2500)*np.exp(-t/.012)*.9
def clash(big=1.): m=metal(1.8,520,26); b=boom(1.8,150,36,2.)*big; x=m*.55; x[:len(b)]+=b[:len(x)]*.85; return np.tanh(x*1.25)
def fire(d,a=.1,rl=.4): t=tt(d); x=flt(nz(d),hi=420)*2.4+flt(nz(d),500,3200)*.5; am=flt(np.abs(nz(d)),hi=9)*7; cr=flt(nz(d)*(r.rand(len(t))>.9988)*9,900); e=np.clip(t/a,0,1)*np.clip((d-t)/rl,0,1); return np.tanh((x*(.5+am*.4)+cr)*e*.75)
def ice(d,n=60,inc=True):
    x=np.zeros(int((d+.5)*SR)); 
    for i in range(n): p=(r.rand()**(.6 if inc else 1.8))*d; q=.02+r.rand()*.12; t=tt(q); f=r.uniform(1800,8500); k=int(p*SR); s=np.sin(2*np.pi*f*t)*np.exp(-t/(q*.25))*r.uniform(.15,.6)+flt(nz(q),3000)*np.exp(-t/.004)*.5; x[k:k+len(s)]+=s[:len(x)-k]
    return x
def riser(d,f0=90,f1=700): t=tt(d); u=t/d; f=f0*(f1/f0)**(u**1.6); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.5*np.sin(ph*1.498)+flt(nz(d),900)*.5)*u**2.2*np.clip((d-t)/.03,0,1)*.5
def horn(f,d,a=.10,br=1.):
    t=tt(d); x=0
    for dt in(-.004,.0,.0045): 
        ph=2*np.pi*np.cumsum(f*(1+dt)*(1+.004*np.sin(2*np.pi*5*t)*np.clip(t-.3,0,1)))/SR; x=x+sum(np.sin(ph*k)*(1/k**(1.05 if br>1 else 1.35)) for k in range(1,14))
    e=np.clip(t/a,0,1)*np.clip((d-t)/.18,0,1); return np.tanh(flt(x,hi=500+1500*br)*e*.75)
def strn(f,d=.17): t=tt(d); x=sum(((f*k_*t)%1*2-1) for k_ in(1,1.006,.995)); return flt(x,hi=1700)*np.exp(-t/(d*.55))*np.clip(t/.006,0,1)*.4
def choir(f,d):
    t=tt(d); x=np.zeros_like(t)
    for dt in(-.007,-.003,.002,.008): ph=2*np.pi*np.cumsum(f*(1+dt)*(1+.006*np.sin(2*np.pi*(5+dt*60)*t+dt*900)))/SR; x+=sum(np.sin(ph*k)/k for k in range(1,16))
    y=flt(x,560,880)*1.+flt(x,1000,1400)*.55+flt(x,2500,3200)*.25; return y*np.clip(t/.25,0,1)*np.clip((d-t)/.35,0,1)*.32
def roar(d):
    x=np.zeros(int(d*SR)); t=tt(d)
    for i in range(26): f=r.uniform(105,270)*(1+.18*np.sin(np.pi*np.clip(t/d,0,1)))*(1+.02*np.sin(2*np.pi*r.uniform(4,8)*t+i)); ph=2*np.pi*np.cumsum(f)/SR+i; y=((ph/6.283)%1*2-1); x+=y*np.clip((t-r.uniform(0,.2))/.15,0,1)
    n_=nz(d)*6; x=x+n_; y=flt(x,480,950)+flt(x,1050,1600)*.7+flt(x,2300,3000)*.3; return np.tanh(y*np.clip((d-t)/.4,0,1)*.13)
def step(v=1): t=tt(.14); return (swp(.14,130,55,4)*np.exp(-t/.035)+flt(nz(.14),500,3500)*np.exp(-t/.03)*.35)*v
# ambience
t=np.arange(N)/SR; w=flt(nz(DUR),180,900)*(.6+.4*np.sin(t*1.9))*(.55+.45*np.sin(t*.73+1)); amb=np.interp(t,[0,.1,3.6,4.2,23.2],[.9,1,.9,.35,.35]); put('amb',0,(w*amb*.30)[:N],1,-.4); put('amb',.0,np.roll(w*amb*.30,9000)[:N],1,.4)
bt=np.interp(t,[0,5.0,5.3,11.7,22.3,22.5],[0,0,1,1,.8,0]); 
for i in range(150):
    p=r.uniform(4.9,22.); put('amb',p,flt(metal(.5,r.uniform(900,2200),8),900,5200),.035*r.uniform(.4,1),r.uniform(-.9,.9))
crowd=np.concatenate([roar(3.) for _ in range(6)])[:int(17.3*SR)]; put('amb',5.,crowd*np.interp(np.arange(len(crowd))/SR,[0,.4,16,17.3],[0,1,1,0]),.07)
# hook
put('sfx',0,boom(2.4,90,30,1.8),.75); put('sfx',.08,horn(73.4,1.45,.12,1.2),.42,-.25); put('sfx',.12,horn(110,1.4,.16,1.),.30,.3)
for p in(.55,1.1): put('sfx',p,taiko(.8,52),.55); put('sfx',p+.16,taiko(.5,52),.35)
def cue(t0,g=1.): put('sfx',t0,boom(1.,110,38,1.6),.62*g)
cue(1.58,.8); put('sfx',1.60,whoosh(.22,400,5000,.85),.35); put('sfx',1.79,metal(1.1,1500,14),.20); put('sfx',1.79,fire(.95,.04,.3),.55); put('sfx',2.15,fire(.62,.05,.15),.75); put('sfx',2.2,whoosh(.4,250,2500,.4),.5)
cue(2.75,.8); put('sfx',2.96,metal(1.2,2300,14),.20); put('sfx',2.96,ice(.8,50),.32); put('sfx',3.18,whoosh(.4,900,7000,.4),.42); put('sfx',3.21,metal(.9,1900,12),.16)
put('sfx',3.55,riser(.28,200,900),.3)
# charge
cue(3.83,1.15); put('sfx',3.83,roar(1.35),.50,-.35); put('sfx',3.86,roar(1.3),.50,.35)
for i in range(64): p=3.83+i*.019+r.uniform(0,.012); put('sfx',p,step(r.uniform(.4,1)),.30,r.uniform(-.8,.8))
put('sfx',4.7,whoosh(.36,250,3500,.9),.55)
# v1
cue(5.04,.5); put('sfx',5.12,whoosh(.45,180,1800,.85),.7,-.4); put('sfx',5.58,clash(1.2),.95,.05); put('sfx',5.60,ice(.35,34,False),.35); put('sfx',5.62,swp(.85,78,27,1)*np.exp(-tt(.85)/.6),.75)
put('sfx',6.36,whoosh(.2,300,3000,.8),.45); put('sfx',6.54,clash(.9),.70,-.1); put('sfx',6.60,whoosh(.45,200,1700,.3),.6,-.5); put('sfx',7.02,boom(.7,120,42),.55,-.6); put('sfx',7.02,flt(nz(.4),300,2500)*np.exp(-tt(.4)/.14),.16,-.6)
# v2
put('sfx',7.40,whoosh(.26,600,5200,.7),.55,-.2); put('sfx',7.62,whoosh(.4,350,3000,.5),.5,.3); 
for k in range(3): put('sfx',7.80+k*.12,whoosh(.17,700,4800,.5),.38,-.2+.2*k)
put('sfx',8.02,whoosh(.22,900,7000,.85),.5,.2); put('sfx',8.21,clash(1.),.95,.0); put('sfx',8.24,metal(1.4,1250,16),.25); put('sfx',8.24,swp(.85,82,28,1)*np.exp(-tt(.85)/.6),.75); put('sfx',9.08,whoosh(.36,350,3600,.4),.55,.3)
# v3
c_=tt(.42); put('sfx',9.52,flt(nz(.42),350,1400)*(np.sin(2*np.pi*np.cumsum(22+60*c_)/SR)>.55)*.8*np.clip(c_/.1,0,1),.22,.45)
t_=tt(.5); put('sfx',9.99,(np.sin(2*np.pi*150*t_*(1-.1*t_))+.5*np.sin(2*np.pi*304*t_))*np.exp(-t_/.09),.55,.5); put('sfx',10.0,whoosh(.42,2200,7500,.7),.45,.1)
put('sfx',10.30,whoosh(.18,500,4500,.85),.5,-.2); put('sfx',10.46,clash(.9),.85,-.1); put('sfx',10.47,ice(.7,90,False),.6,.1); put('sfx',10.5,swp(.7,84,30,1)*np.exp(-tt(.7)/.5),.7); put('sfx',11.05,whoosh(.6,220,3200,.75),.62,-.1); put('sfx',11.1,fire(.6,.05,.2),.55); put('sfx',11.18,riser(.52,120,800),.42)
# kings
cue(11.71,1.1); put('sfx',11.71,horn(73.4,1.5,.05,1.5),.40,-.2); put('sfx',11.71,horn(146.8,1.5,.05,1.2),.24,.25)
for i in range(9): put('sfx',11.76+i*.176,step(1.),.62,-.5+i*.05); put('sfx',11.84+i*.176,step(1.),.62,.5-i*.05)
put('sfx',11.8,fire(1.9,.2,.2),.34,-.45); put('sfx',13.35,whoosh(.55,200,4200,.92),.75)
put('sfx',13.88,clash(1.5),1.15); put('sfx',13.88,boom(2.2,140,28,2.6),.85); put('sfx',13.92,swp(1.2,70,24,1)*np.exp(-tt(1.2)/.9),.85); put('sfx',13.9,ice(.8,60,False),.40,.4)
sc=flt(nz(1.0),1800,7000)*(.5+.5*np.sin(2*np.pi*37*tt(1.0)))*np.interp(tt(1.0),[0,.1,.8,1],[0,1,1,0]); put('sfx',15.12,sc,.22); put('sfx',15.12,fire(1.0,.1,.2),.45)
put('sfx',16.02,whoosh(.3,300,3600,.5),.5); put('sfx',16.50,whoosh(.25,400,5000,.6),.55,.3); put('sfx',16.74,whoosh(.22,400,4500,.5),.5,-.2); put('sfx',17.06,whoosh(.3,300,5000,.9),.65)
put('sfx',17.33,clash(1.3),1.05); put('sfx',17.35,swp(.9,76,26,1)*np.exp(-tt(.9)/.6),.8); put('sfx',18.16,whoosh(.35,250,2600,.35),.55,.4); put('sfx',18.50,boom(.9,120,38),.7,.5); put('sfx',18.52,flt(nz(.6),300,2600)*np.exp(-tt(.6)/.2),.20,.6)
cue(19.17,.6); put('sfx',19.2,riser(.45,90,420),.4); put('sfx',19.62,fire(.66,.03,.1),1.0,-.15); put('sfx',19.62,boom(1.1,100,36),.75); cue(20.21,.6); put('sfx',20.24,ice(.7,90),.5,.15); put('sfx',20.54,metal(1.1,1700,16),.28,.1); put('sfx',20.54,boom(1.1,130,44),.6)
for i in range(4): put('sfx',21.02+i*.13,step(1.1),.6,-.3); put('sfx',21.08+i*.13,step(1.1),.6,.3)
put('sfx',21.0,riser(1.36,110,1300),.62); put('sfx',21.5,whoosh(.88,160,4200,.96),.8)
put('sfx',22.38,clash(1.6),1.25); put('sfx',22.38,boom(2.4,170,26,3.),1.1); put('sfx',22.70,boom(1.6,60,24,2.),.7)
# music: D minor, 144 bpm feel; silent in slow motion
b=60/144/2; slow=[(5.60,6.44),(8.23,9.05),(10.48,11.05),(13.90,15.1),(17.35,18.14)]
insl=lambda p:any(a<=p<c for a,c in slow)
prog=[(73.42,'m'),(58.27,'M'),(87.31,'M'),(65.41,'M')]
def ch(p): return prog[int((p-3.83)/(b*16))%4]
p=3.83; k=0; pat=[0,0,12,0,0,7,0,10]
while p<21.35:
    if not insl(p) :
        f,_=ch(p); acc=k%4==0
        for o in(1,2): put('mus',p,strn(f*o*2**(pat[k%8]/12.)),(.42 if acc else .27),-.3 if o==1 else .3)
        if k%8 in(0,3,6): put('mus',p,taiko(1.,62),.62 if k%8==0 else .42)
        if k%4==2 and p>11.7: put('mus',p,taiko(.7,120),.26,.3)
        if k%16>=12: put('mus',p,taiko(.6,98),.24,-.3)
    p+=b; k+=1
p=3.83
while p<21.3:
    f,q=ch(p); th=3 if q=='m' else 4; d=min(b*16+.3,21.7-p)
    if d>.6:
        for s,g,pn in((0,.32,-.4),(th,.26,.1),(7,.26,.4)): put('mus',p,choir(f*4*2**(s/12.),d),g*(1. if p<11 else 1.35),pn); 
        put('mus',p,horn(f,d,.08,.9),.24)
        if p>=11.: put('mus',p,horn(f*2*2**(7/12.),d,.08,1.3),.16,.3)
    p+=b*16
dr=horn(36.7,3.8,.6,.5); put('mus',0,dr,.42); put('mus',.2,choir(293.7,3.5),.16,.3); put('mus',.2,choir(311.1,3.4),.06,-.3)
M=bus['mus']; ax=np.arange(len(M))/SR; g=np.ones(len(M))
for a,c in slow: g*=np.interp(ax,[a-.02,a+.05,c-.12,c],[1,.16,.22,1])
g*=np.interp(ax,[21.3,21.7,21.75],[1,.0,0]); M=M*g[:,None]; 
# side-chain from impacts
sc=np.ones(len(M)); 
for h in(5.58,6.54,8.21,10.46,13.88,17.33,22.38): sc*=1-.55*np.where(ax>=h,np.exp(-(ax-h)/.22),0)
M*=sc[:,None]
def ir(d,s,hi): q=np.random.RandomState(s).normal(0,1,int(d*SR))*np.exp(-tt(d)/(d*.17)); return flt(flt(q,160),hi=hi)*.035
S=bus['sfx']; wet=lambda x,k:np.stack([fftconvolve(x[:,c],ir(2.8,c+k,5200))[:len(x)] for c in(0,1)],1)
mix=S*.80+wet(S,1)*.32+M*.72+wet(M,5)*.26+bus['amb']*.9; mix=mix[:N]
mix=np.stack([flt(mix[:,c],28) for c in(0,1)],1); mix*=np.interp(np.arange(N)/SR,[0,1.5,2.0,3.7,3.83,14.4,15.0,21.2,21.7,22.3,22.36],[.62,.55,.72,.6,1,1,.85,1,.6,.8,1.1])[:,None]; mix=np.tanh(mix*.60); e=np.interp(np.arange(N)/SR,[0,.004,DUR-.12,DUR],[0,1,1,0]); mix*=e[:,None]; mix/=np.abs(mix).max()*1.06
wavfile.write('snd.wav',SR,(mix*32767).astype(np.int16)); print('ok')
