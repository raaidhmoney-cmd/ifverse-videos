import numpy as np, subprocess, os
exec(open('../snd.py').read().split("# ambience")[0].replace("DUR=558/24","DUR=666/30"))
S0=bus['sfx']
def cartoon_boing(f=180,d=.35): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*t/d)*(1+.12*np.sin(2*np.pi*22*t)*np.exp(-t/.12)))/SR)*np.exp(-t/.12)
def rock(v=1.): x=boom(.8,130,40,1.8)*.8; t=tt(.6); y=flt(nz(.6),160,1800)*np.exp(-t/.10)*1.2; 
def rock(v=1.):
    x=boom(.9,130,40,1.8)*.8; 
    for i in range(9): k=int(r.uniform(0,.30)*SR); t=tt(.12); y=flt(nz(.12),200,2200)*np.exp(-t/.022)*r.uniform(.3,.9); x[k:k+len(y)]+=y
    return np.tanh(x*v)
def sizz(d,a=.02): t=tt(d); return flt(nz(d),2600,9000)*np.clip(t/a,0,1)*np.exp(-t/(d*.40))*.7
def lavabed(d): t=tt(d); x=flt(nz(d),50,240)*2.2*(1+.4*np.sin(t*3.3)); 
def bub(f): t=tt(.16); return np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/.16))/SR)*np.exp(-t/.05)*np.clip(t/.008,0,1)
def yell(d,f0,f1,v=1.): # cartoon vocal swoop, no words
    t=tt(d); f=f0*(f1/f0)**(t/d); ph=np.cumsum(f*(1+.03*np.sin(2*np.pi*7*t)))/SR; x=(ph%1)*2-1; y=flt(x,500,1000)*1.2+flt(x,1100,1800)*.8+flt(x,2400,3200)*.3; return y*np.clip(t/.03,0,1)*np.clip((d-t)/.12,0,1)*v
def ding(f): t=tt(.5); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t/.10)
def out_(t): put('sfx',t,boom(.7,170,60,2.),.6); put('sfx',t,metal(.7,900,12),.22)
# lava bed
tl=np.arange(N)/SR; x=flt(nz(DUR),45,260)*2.*(1+.35*np.sin(tl*2.9))*np.interp(tl,[0,6.4,17,19,20,20.8,21.4,DUR],[0]*8); wnd=flt(nz(DUR),250,1100)*(.6+.4*np.sin(tl*1.7)); put('amb',0,wnd[:N],.10)
# 0 brawl
put('sfx',0,fire(1.05,.005,.1),.75,.25); put('sfx',0,flt(nz(1.05),2500,8000)*.35*np.clip((1.05-tt(1.05))/.1,0,1),.45,-.3); put('sfx',0,ice(.95,44),.30,-.35); put('sfx',0,clash(.9),.65); put('sfx',.02,rock(1.),.6,.4); put('sfx',.52,whoosh(.2,300,3500,.7),.5,.4); put('sfx',.62,whoosh(.5,500,5200,.5),.45,.3)
put('sfx',1.0,clash(1.3),.95); put('sfx',1.0,ice(.6,60,False),.45); put('sfx',1.40,step(1.2),.7,-.3); put('sfx',1.42,step(1.2),.7,.2)
# wind
put('sfx',1.78,whoosh(.42,250,1600,.9),.45); w=flt(nz(1.0),350,2600)*(.7+.3*np.sin(tt(1.0)*40))*np.clip(tt(1.0)/.08,0,1)*np.clip((1.0-tt(1.0))/.2,0,1); put('sfx',2.18,w,.42); put('sfx',2.18,whoosh(.95,250,3000,.35),.6); put('sfx',2.35,flt(nz(.65),700,3000)*np.exp(-tt(.65)/.6),.14,.2)
put('sfx',3.02,yell(.34,330,560),.22,.4); put('sfx',3.0,whoosh(.34,900,250,.6),.4,.4); put('sfx',3.36,rock(.7),.45,.4); put('sfx',3.92,step(.9),.5,.3); put('sfx',3.90,yell(.18,420,330),.16,.3)
for i in range(6): put('sfx',3.40+i*.11,step(.9),.42,-.2+i*.08)
put('sfx',4.12,riser(.18,300,1200),.3); put('sfx',4.28,whoosh(.3,900,7500,.3),.5); put('sfx',4.30,flt(nz(.66),2600,9000)*np.clip((.66-tt(.66))/.12,0,1),.24,.1); put('sfx',4.40,ice(.62,80),.55,.3); put('sfx',4.40,sizz(.8),.35,.3)
put('sfx',5.12,step(1.3),.8,.3); put('sfx',5.12,ice(.2,14,False),.35,.3); put('sfx',5.30,ding(880),.22,.2); put('sfx',5.40,ding(1175),.22,.2)
put('sfx',5.72,sizz(.7,.2),.45,.3); 
for i in range(6): put('sfx',5.82+i*.075,ice(.05,7,False),.30+.05*i,.3)
put('sfx',6.18,yell(.16,380,620),.18,.3); put('sfx',6.36,clash(.8),.7,.3); put('sfx',6.30,ice(.7,110,False),.65,.3); put('sfx',6.34,sizz(1.1),.65,.3); put('sfx',6.36,boom(1.2,110,32,2.2),.8); put('sfx',6.45,whoosh(.4,300,3600,.6),.5,.1); put('sfx',6.82,clash(.7),.75,.1); put('sfx',6.84,cartoon_boing(150),.25)
# pillar
put('sfx',6.95,whoosh(.2,200,1500,.8),.5,-.3); put('sfx',7.12,rock(1.6),1.05,-.2); put('sfx',7.12,boom(1.6,120,30,2.6),.9); g_=flt(nz(1.0),60,700)*(1+.6*np.sin(tt(1.0)*2*np.pi*24))*np.clip((1.0-tt(1.0))/.25,0,1); put('sfx',7.16,g_,.55,-.2)
put('sfx',8.30,fire(.55,.02,.08),.7,.3); put('sfx',8.34,ice(.5,46),.5,0); put('sfx',8.32,flt(nz(.5),2400,8500),.16,-.1); put('sfx',8.42,clash(.7),.5,-.2); put('sfx',8.2,yell(.12,170,210),.2,-.2)
put('sfx',8.86,rock(.6),.4,-.2); put('sfx',9.22,whoosh(.42,180,1700,.5),.65,.1); put('sfx',9.40,whoosh(.25,600,5000,.6),.45,.3); put('sfx',9.76,whoosh(.62,250,3000,.3),.65); put('sfx',9.78,flt(nz(.6),350,2600)*np.clip((.6-tt(.6))/.15,0,1),.36)
put('sfx',9.95,flt(nz(.5),80,500)*(np.sin(2*np.pi*13*tt(.5))>0)*1.2,.4,-.2); put('sfx',10.22,whoosh(.36,140,1700,.92),.85); put('sfx',10.56,clash(1.3),1.05,.2); put('sfx',10.56,rock(1.6),1.0); put('sfx',10.6,yell(.55,520,1300),.20,.6); put('sfx',10.62,whoosh(.5,400,6000,.3),.5,.6)
for i in range(6): put('sfx',10.72+i*.09+r.uniform(0,.03),rock(.6),.30,r.uniform(-.5,.7))
put('sfx',11.04,ding(1760),.25,.7); out_(11.0); put('sfx',11.14,step(1.5),.9); put('sfx',11.14,boom(.7,110,40),.6)
put('sfx',11.76,yell(.16,300,480),.18)
# twin beams
put('sfx',11.70,riser(.27,200,1100),.4); put('sfx',11.98,fire(1.12,.02,.08),.95,.45); put('sfx',11.98,flt(nz(1.1),2400,9000),.26,-.5); put('sfx',11.98,ice(1.0,80),.42,-.5); put('sfx',11.98,clash(.9),.75); put('sfx',12.2,riser(.85,90,900),.6)
put('sfx',13.05,clash(1.6),1.15); put('sfx',13.05,boom(2.,170,28,3.),1.); put('sfx',13.08,whoosh(.6,300,7000,.3),.7); put('sfx',13.10,yell(.5,260,900),.20); out_(13.45)
put('sfx',13.70,rock(1.2),.85,-.6); put('sfx',13.78,rock(1.2),.85,.6); put('sfx',13.98,whoosh(.4,300,3200,.5),.55); put('sfx',14.15,boom(1.2,100,32,2.2),.75); put('sfx',14.45,step(1.5),.9)
# duel
for p_,g in((14.97,.9),(15.31,.9),(15.63,1.05)): put('sfx',p_-.14,whoosh(.17,500,4500,.85),.5); put('sfx',p_,clash(.9),g)
put('sfx',16.02,clash(1.),.85); t=tt(1.72); put('sfx',16.03,fire(1.72,.05,.05),.62,.4); put('sfx',16.03,flt(nz(1.72),2400,8500)*np.interp(t,[0,1.7],[.3,.9]),.22,-.4); put('sfx',16.3,riser(1.44,70,1000),.7)
put('sfx',17.76,clash(1.5),1.1); put('sfx',17.76,boom(1.8,160,28,3.),.95)
put('sfx',18.05,step(1.4),.8,-.2); put('sfx',18.07,step(1.4),.8,.2); put('sfx',18.36,riser(.27,200,1000),.45); put('sfx',18.62,clash(1.),.8,.2); put('sfx',18.62,fire(1.02,.02,.05),1.15,.35); put('sfx',18.62,boom(1.2,130,34,2.4),.6); put('sfx',18.62,flt(nz(1.0),2400,8500)*np.clip((1.0-tt(1.0))/.1,0,1),.22,-.4); put('sfx',18.7,riser(.70,80,1100),.75)
put('sfx',19.40,ice(.42,150),1.1); put('sfx',19.40,metal(1.2,2100,18),.32); put('sfx',19.40,flt(nz(.35),3000,10000)*np.exp(-tt(.35)/.15),.45); put('sfx',19.72,boom(1.2,120,32,2.6),.95,.2); put('sfx',19.72,ice(.35,90,False),.8,.3); put('sfx',19.72,metal(1.4,1500,16),.26,.3)
for i in range(4): put('sfx',19.98+i*.11,ice(.05,5,False),.22,.3)
put('sfx',20.22,yell(.12,240,320),.15,-.1); put('sfx',20.54,whoosh(.14,500,5000,.85),.5); put('sfx',20.66,clash(1.2),1.0,.1); put('sfx',20.66,ice(.6,110,False),.7); put('sfx',20.66,boom(1.,150,38,2.4),.7)
put('sfx',20.70,flt(nz(.4),200,1800)*np.exp(-tt(.4)/.25),.35,.4); t=tt(.75); put('sfx',21.0,np.sin(2*np.pi*np.cumsum(1500*(1-t/.75)+260)/SR)*np.exp(-t/.6)*np.clip(t/.05,0,1),.10,.5); out_(21.05)
put('sfx',21.42,clash(1.),.85); put('sfx',21.42,boom(1.6,150,36,2.6),.9); put('sfx',21.46,ding(1318),.25); put('sfx',21.54,ding(1760),.25)
for n in range(1,20): put('sfx',float(n),ding(1318 if n<15 else 1760)*(1 if n<15 else 1.4),.045 if n<15 else .13)
# music: owner's phonk
import scipy.io.wavfile as wv
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/claude/music_library/6cd87ae9-kiravale-phonk-songs-593656.mp3','-ar','48000','-ac','2','m.wav'],check=True); m=wv.read('m.wav')[1].astype(np.float32)/32768
hop=2400; e=np.array([np.sqrt((flt(m[i:i+hop].mean(1),hi=160)**2).mean()) for i in range(0,len(m)-hop,hop)]); cs=np.convolve(e,np.ones(int(DUR*20)),'valid'); st=int(np.argmax(cs))
d_=np.diff(e,prepend=e[0]); st=max(0,st-20)+int(np.argmax(d_[max(0,st-20):st+20])); print('music start s',st*hop/SR); M=m[st*hop:st*hop+N]; M=np.pad(M,((0,max(0,N-len(M))),(0,0)))
ax=np.arange(N)/SR; g=np.interp(ax,[0,17.7,17.76,18.0,19.36,19.42,19.74,19.80,20.60,20.66,21.40,21.42,DUR],[1,1,.35,.95,.95,.35,.30,.05,.05,.35,.45,1,1])
for h,k in((1.0,.5),(3.36,.35),(6.36,.5),(7.12,.55),(10.56,.6),(13.05,.65),(14.97,.35),(15.31,.35),(15.63,.35),(17.76,.6),(18.62,.3)): g*=1-k*np.where(ax>=h,np.exp(-(ax-h)/.22),0)
M=M*g[:,None]/max(1e-3,np.sqrt((M**2).mean()))*.165
def ir(d,s,hi): q=np.random.RandomState(s).normal(0,1,int(d*SR))*np.exp(-tt(d)/(d*.15)); return flt(flt(q,200),hi=hi)*.03
S1=bus['sfx']; wet=np.stack([fftconvolve(S1[:,c],ir(1.3,c+1,6000))[:len(S1)] for c in(0,1)],1)
mix=(S1*.48+wet*.13+bus['amb']*.5)[:N]+M; mix=np.stack([flt(mix[:,c],30) for c in(0,1)],1); mix=np.tanh(mix*.85); mix*=np.interp(ax,[0,.003,DUR-.05,DUR],[0,1,1,0])[:,None]; mix=np.nan_to_num(mix); mix/=np.abs(mix).max()*1.05; wavfile.write('s2.wav',SR,(mix*32767).astype(np.int16))
def rms(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('sfx',rms(S1[:N]*.62),'music',rms(M),'amb',rms(bus['amb'][:N]*.5))
