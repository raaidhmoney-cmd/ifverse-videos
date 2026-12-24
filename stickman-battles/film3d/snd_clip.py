import numpy as np
src=open('/home/claude/studio/usb2/snd.py').read().split('# ambience')[0].replace('558/24','310/24'); exec(src)
A,B,C1,C2,D,TI,EN=0,62/24,144/24,173/24,202/24,271/24,310/24; HIT=D+13/24
from scipy.io import wavfile as wf
def lpv(x,pts): # moving low pass for the slow motion: crossfade between open and muffled
    t=np.arange(len(x))/SR; k=np.interp(t,*zip(*pts))[:,None]; m=np.stack([flt(x[:,c],hi=420,o=3) for c in(0,1)],1); return x*(1-k)+m*.85*k
t=np.arange(N)/SR
# --- the place: wind, cloth, chains
w=flt(nz(DUR),160,850)*(.6+.4*np.sin(t*1.7))*(.55+.45*np.sin(t*.66+1)); wh=flt(nz(DUR),700,1500)*np.clip(np.sin(t*.9+.4),0,1)**2*.35; e=np.interp(t,[0,.3,5.6,6.1,11.2,11.6,12.9],[.6,1,1,.3,.3,.9,.5]); x=(w+wh)*e*.30; put('amb',0,x[:N],1,-.45); put('amb',0,np.roll(x,9000)[:N],1,.45)
for i in range(16):   # banners snapping
    p=r.uniform(.1,5.6); q=flt(nz(.12),150,1400)*np.exp(-tt(.12)/.03)*np.clip(tt(.12)/.004,0,1); put('amb',p,q,.16*r.uniform(.4,1),r.choice([-.7,.7])); put('amb',p+.09,q,.08,r.choice([-.7,.7]))
for i in range(40): put('amb',r.uniform(.2,5.8),flt(metal(.5,r.uniform(900,2200),8),900,5200),.022*r.uniform(.4,1),r.uniform(-.9,.9))
# --- A: one low hit, then nothing but tension
put('sfx',0.02,boom(2.6,82,28,1.6),.55); put('mus',0,horn(36.7,6.3,.8,.45),.40); put('mus',.3,choir(293.7,5.6),.13,.35); put('mus',.9,choir(311.1,4.9),.05,-.35); put('mus',.2,horn(73.4,5.9,1.6,.5),.18)
for i in range(6): p=.62+i*.92; put('mus',p,taiko(.8,46),.62); put('mus',p+.23,taiko(.6,46),.40)
# --- B: voices, swords
fv,iv=[wf.read(n)[1]/32768. for n in('v_fire.wav','v_ice.wav')]; put('sfx',B+.12,fv,1.05,-.12); put('sfx',B+1.92,iv,1.05,.12)
bus['vo']=np.zeros_like(bus['sfx']); 
put('sfx',B+.10,fire(1.3,.1,.5),.16,-.3); put('sfx',B+1.95,ice(1.1,40),.13,.3)
put('sfx',B+.0,boom(.9,90,34,1.4),.28)
put('sfx',B+2.42,whoosh(.42,500,5200,.7),.32,-.25); put('sfx',B+2.62,metal(1.5,1500,18),.26,-.25); put('sfx',B+2.62,fire(.85,.06,.3),.42,-.3); put('sfx',B+2.55,whoosh(.42,900,7000,.7),.28,.25); put('sfx',B+2.80,metal(1.5,2100,18),.24,.25); put('sfx',B+2.80,ice(.6,50),.24,.3)
put('sfx',B+2.50,metal(1.6,1750,20),.20,.0); put('sfx',B+1.95,step(1.1),.5,-.3); put('sfx',B+2.12,step(1.1),.5,.3); put('sfx',B+2.3,riser(1.1,80,900),.42)
# --- C: the armies
def army(t0,pan,g=1.):
    put('sfx',t0,boom(1.4,130,34,2.2),.75*g); put('sfx',t0,horn(110 if pan<0 else 146.8,1.25,.05,1.6),.42,pan); put('sfx',t0,horn(55 if pan<0 else 73.4,1.25,.05,1.4),.34,-pan)
    put('sfx',t0+.0,roar(1.5),.62*g,pan); put('sfx',t0+.04,roar(1.45),.52*g,-pan*.4)
    for i in range(70): u=i/70; put('sfx',t0+u*1.24+r.uniform(0,.012),step(r.uniform(.4,1)),(.16+.42*u**1.6)*g,r.uniform(-.9,.9))
    for i in range(18): put('sfx',t0+r.uniform(0,1.2),flt(metal(.35,r.uniform(700,2400),9),700,6000),.05*r.uniform(.4,1),r.uniform(-.9,.9))
army(C1,-.45); army(C2,.45); put('sfx',C1,fire(1.25,.05,.2),.26,-.4); put('sfx',C2,ice(1.1,60),.20,.4); put('sfx',C1+.95,whoosh(.32,250,3500,.85),.5,-.3); put('sfx',C2+.95,whoosh(.32,400,5000,.85),.5,.3)
# --- D: the clash
put('sfx',D,roar(.62),.42); 
for i in range(26): put('sfx',D+i*.021,step(r.uniform(.5,1)),.42,r.uniform(-.9,.9))
put('sfx',D,boom(.6,110,40),.45); put('sfx',D+.03,whoosh(.52,160,4200,.93),.9,-.1); put('sfx',D+.02,riser(.5,120,1300),.42); put('sfx',D+.1,fire(.45,.05,.05),.5,-.2)
put('sfx',HIT,clash(1.7),1.35); put('sfx',HIT,boom(2.6,170,25,3.),1.25); put('sfx',HIT+.02,swp(2.0,72,23,1)*np.exp(-tt(2.0)/1.0),.95); put('sfx',HIT+.01,ice(1.1,120,False),.55,.35); put('sfx',HIT+.02,fire(1.5,.02,.9),.75,-.3)
put('sfx',HIT+.05,metal(2.6,1180,16)*1.,.26,.1)
sc=flt(nz(1.2),1800,7000)*(.5+.5*np.sin(2*np.pi*31*tt(1.2)))*np.interp(tt(1.2),[0,.15,1.0,1.2],[0,1,1,0]); put('sfx',HIT+.35,sc,.10)
for i in range(3): put('sfx',HIT+.38+i*.34,taiko(1.,42),.70)
S1=HIT+1.25   # back to full speed
put('sfx',S1-.30,whoosh(.36,200,5000,.9),.55); put('sfx',S1,roar(1.05),.62,-.4); put('sfx',S1+.03,roar(1.02),.62,.4); put('sfx',S1,fire(1.0,.05,.1),.70,-.3); put('sfx',S1,ice(.9,90),.45,.3); put('sfx',S1,riser(1.08,90,1500),.75)
for i in range(46): put('sfx',S1+i*.022+r.uniform(0,.01),step(r.uniform(.5,1)),.40,r.uniform(-.9,.9))
# --- title
put('sfx',TI,boom(3.,150,24,3.),1.25); put('sfx',TI,clash(1.2),.40); put('sfx',TI+.01,horn(36.7,1.5,.03,1.5),.50); put('sfx',TI+.01,horn(73.4,1.5,.03,1.3),.38,.2); put('sfx',TI+.02,choir(293.7,1.5),.16)
# --- music from the horn on
b=60/149/2; pat=[0,0,12,0,0,7,0,10]; prog=[73.42,58.27,87.31,65.41]; p=C1; k=0
while p<TI-.05:
    if not(HIT-.03<p<S1):
        f=prog[(k//8)%4]
        for o in(1,2): put('mus',p,strn(f*o*2**(pat[k%8]/12.)),(.50 if k%4==0 else .32),-.3 if o==1 else .3)
        if k%8 in(0,3,6): put('mus',p,taiko(1.1,60),.80 if k%8==0 else .55)
        if k%2==1: put('mus',p,taiko(.6,120),.22,.3)
    p+=b; k+=1
for i,(p0,p1) in enumerate(((C1,C2),(C2,HIT),(S1,TI))):
    d=p1-p0+.1; f=(73.42,87.31,65.41)[i]
    for s,g,pn in((0,.36,-.4),(4 if i else 3,.28,.1),(7,.28,.4)): put('mus',p0,choir(f*4*2**(s/12.),d),g,pn)
    put('mus',p0,horn(f,d,.05,1.1),.30)
def ir(d,s,hi): q=np.random.RandomState(s).normal(0,1,int(d*SR))*np.exp(-tt(d)/(d*.17)); return flt(flt(q,160),hi=hi)*.035
wet=lambda x,k:np.stack([fftconvolve(x[:,c],ir(2.8,c+k,5200))[:len(x)] for c in(0,1)],1)
M=bus['mus']; ax=np.arange(len(M))/SR; duck=np.ones(len(M))
for h,d_ in((C1,.35),(C2,.3),(HIT,.6),(TI,.6)): duck*=1-d_*np.where(ax>=h,np.exp(-(ax-h)/.25),0)
for a,c in((B+.1,B+1.35),(B+1.9,B+3.2)): duck*=np.interp(ax,[a-.1,a,c,c+.2],[1,.6,.6,1])
M=M*duck[:,None]
S=bus['sfx']; mix=S*.80+wet(S,1)*.34+M*.78+wet(M,5)*.28+bus['amb']*.9; mix=mix[:N]
mix=lpv(mix,[(0,0),(HIT+.10,0),(HIT+.45,.72),(S1-.35,.72),(S1-.02,0),(DUR,0)])
mix*=np.interp(t,[0,D+.47,HIT-.045,HIT-.040,HIT-.003,HIT,TI-.05,TI-.045,TI-.003,TI],[.85,.85,.85,.10,.10,1.1,.72,.10,.10,.85])[:,None]   # a breath of silence before each hit
mix*=np.interp(t,[0,5.6,6.0],[1.15,1.15,.9])[:,None]
mix=np.stack([flt(mix[:,c],28) for c in(0,1)],1); mix=np.tanh(mix*.60); mix*=np.interp(t,[0,.01,DUR-.7,DUR],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05
wf.write('clip.wav',SR,(mix*32767).astype(np.int16)); 
rms=lambda a,b_: 20*np.log10(np.sqrt((mix[int(a*SR):int(b_*SR)]**2).mean()))
for n,a,b_ in(('A',0,B),('voice1',B+.15,B+1.2),('voice2',B+2.4,B+3.2),('C1',C1,C2),('C2',C2,D),('pre',D,HIT),('hit',HIT,HIT+.3),('slow',HIT+.4,S1-.3),('end',S1,TI),('title',TI,EN)): print(n,round(rms(a,b_),1))
