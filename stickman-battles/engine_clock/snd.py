import sys,os,numpy as np,soundfile as sf,subprocess,imageio_ffmpeg
sys.path.insert(0,os.getcwd()); os.environ['KIT']='1'; import fi
from scipy.signal import butter,sosfilt
_s=open('/home/claude/studio/usb16/sound.py').read()
SR=44100; NF=fi.NF; N=int(NF/60*SR); fx=np.zeros(N); vo=np.zeros(N); ff=imageio_ffmpeg.get_ffmpeg_exe(); rng=np.random.default_rng(fi.SEED)
exec(_s[_s.index('def load('):_s.index("boom=filt")])
boom=filt(noise(1.4),'lowpass',350)*env(int(1.4*SR),.005,.4)
def chime(d,f=1900):
    t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t/(.18/k**.3)) for k in (1,1.51,2.27,3.1))/4*np.minimum(1,t/.004)
def sweep(d,f0,f1):
    t=np.arange(int(d*SR))/SR; f=f0+(f1-f0)*t/d; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)
def voice(el,d=.35):
    if el=='sun': return chime(d,1500)+zap(d,.5)*.4
    if el=='light': return chime(d,2300)+zap(d,.4)*.3
    if el=='sea': x=filt(noise(d),'lowpass',1400); t=np.linspace(0,1,len(x)); return (x*np.sin(np.pi*t)**.6)*1.4
    if el=='dark': return hum(d,52)*.8+zap(d,.5)*.3
    if el=='crystal': return chime(d,1750)+zap(d,.35)*.35
    if el=='sand': x=filt(noise(d),'bandpass',[700,4200]); t=np.linspace(0,1,len(x)); return x*np.sin(np.pi*t)**.7
    if el=='echo': return sweep(d,620,140)*.9+sweep(d,1240,280)*.4
    if el=='magnet': return hum(d,95)*.6+sweep(d,90,420)*.5
    return roar_fire(d)
o_=fi.out_t
for h in fi.HITS:
    o=o_(h[0]); th,a,limb,v_,tgt,p,kind=h[:7]; el=fi.EL[a]
    put(fx,whoosh(.2),o-.19,.9)
    if kind=='clash': put(fx,boom*3,o,.55); put(fx,thud(2.),o-.005,.9); put(fx,voice(fi.EL['S'],.6),o,.5); put(fx,voice(fi.EL['G'],.6),o,.5)
    elif kind=='block': put(fx,thud(.8),o-.005,.8); put(fx,clang(.8),o,.35)
    else:
        put(fx,thud(min(1.8,p*.75)),o-.005,1.0); put(fx,voice(el,.3),o-.05,.45)
        if p>=2.4: put(fx,boom*2.6,o,.4)
for t0,el,d,g in fi.SFX:
    dd=max(.12,o_(t0+d)-o_(t0))
    if el=='whoosh': put(fx,whoosh(.35),o_(t0),g)
    elif el=='boom': put(fx,boom*3,o_(t0),g*.6); put(fx,thud(2.),o_(t0),g*.9)
    elif el=='shatter': put(fx,chime(.6,2400),o_(t0),g); put(fx,chime(.5,3300),o_(t0)+.04,g*.7); put(fx,filt(noise(.4),'highpass',3000)*env(int(.4*SR),.003,.1),o_(t0),g)
    else: put(fx,voice(el,dd),o_(t0),g)
for t0,x,s_ in fi.DUSTS: put(fx,thud(.7)*.7,o_(t0),.35*min(1.6,s_))
# our own funk beat, synthesised here (no downloaded music)
BPM=130; beat=60/BPM; st=beat/4
def place(buf,x,t,g):
    i=int(t*SR)
    if 0<=i<len(buf): x=x[:len(buf)-i]; buf[i:i+len(x)]+=x*g
def tt(d): return np.arange(int(d*SR))/SR
def kick(): t=tt(.28); return np.tanh(2.2*np.sin(2*np.pi*(48*t+(110/28)*(1-np.exp(-28*t))))*np.exp(-t/.13))
def clap(): return filt(noise(.18),'bandpass',[900,3500])*np.exp(-tt(.18)/.05)
def hat(): return filt(noise(.05),'highpass',7000)*np.exp(-tt(.05)/.012)
def bell(f): t=tt(.2); x=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.504*t)); return filt(x,'bandpass',[600,6000])*np.exp(-t/.07)*.5
def bass(f): t=tt(st*3); return np.tanh(3*np.sin(2*np.pi*f*t))*np.exp(-t/.22)*np.minimum(1,t/.004)
mus=np.zeros(N); notes=[587,587,698,587,523,587,440,523]; roots=[55,55,65.4,49]
for i in range(int(N/SR/st)+1):
    t=i*st; p=i%16; bar=i//16
    if p in (0,6,10): place(mus,kick(),t,1.0)
    if p in (4,12): place(mus,clap(),t,.8)
    place(mus,hat(),t,.22 if p%2 else .34)
    if p in (0,3,6,8,11,14): place(mus,bell(notes[(bar*3+(0,3,6,8,11,14).index(p))%8]),t,.5)
    if p in (0,6,10): place(mus,bass(roots[bar%4]),t,.55)
mus=mus/np.sqrt(np.mean(mus**2))*.2
mix=fx*.5+mus
mix[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))
mix=np.tanh(mix*1.1)*.95
sf.write('a.wav',mix,SR); print(round(N/SR,2),np.abs(mix).max())
