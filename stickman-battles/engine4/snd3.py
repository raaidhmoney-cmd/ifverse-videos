import sys,types,json,os,math,random,subprocess,numpy as np; sys.path.insert(0,'/home/claude/studio/usb3')
R1=json.load(open('r3.json')); TOT=R1['N']/60.; T=R1['T']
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
# ---- blows on steel
h=VT(.12); P(max(0,h-.10),whoo(.10),.7,-.1); P(h,clang(1.),1.05,.05); h=VT(.52); P(h-.14,whoo(.15),.8,-.1); P(h,clang(1.1),1.1,.05)
h=VT(1.10); P(h-.20,whoo(.21,1.3),1.0,.2); P(h,punch(1.3),1.45,-.05); P(h,plate(.7),.45); P(h+.02,swp(.9,80,30,1)*np.exp(-tt(.9)/.4),.5); x=flt(nz(.6),300,3200)*np.interp(tt(.6),[0,.05,.6],[0,1,0]); P(VT(1.16),x,.42,-.35)
# ---- blades
for i in range(3): P(VT(1.60+i*.05),shing(1.0,2100+260*i),.50,.3); 
P(VT(1.62),riser(.35,200,1500),.22,.3); P(VT(1.90),whoosh(.35,700,6000,.6),.5,.3)
for i in range(3): P(VT(2.27+i*.03)-.02,whoosh(.26,900,9000,.3),.95,.25-.2*i)
s0,s1=VT(2.42),VT(3.30); P(s0,hum(s1-s0),.62,-.15); P(VT(2.50),boom(1.,95,34,2.6),.95,-.1); P(VT(2.50),flt(metal(1.2,3100,14),1500)*np.exp(-tt(1.2)/.4),.35,.1)
for i in range(16): P(r.uniform(s0+.05,s1-.05),zap(r.uniform(.06,.14)),r.uniform(.25,.55),r.uniform(-.3,.2))
for i in range(12): P(r.uniform(VT(2.55),VT(3.0)),plate(.10)*np.exp(-tt(.10)/.02),r.uniform(.12,.3),.1)
P(VT(3.03),whoosh(.4,500,5200,.6),.7,0); P(VT(3.06),shing(.8,2600),.4,0); P(VT(3.22)-.05,whoosh(.30,700,9500,.5),1.25,.1); P(VT(3.22),boom(.7,130,40,2.6),.7)
h=VT(3.36)
for i in range(3): P(h+i*.028,clang(1.2),1.0,.25)
P(h+.05,shing(1.2,1700),.35,.3)
for i in range(4): P(VT(3.62)+i*.07+r.uniform(0,.03),plate(.35)*np.exp(-tt(.35)/.07),.4,.35)
# ---- pulled in, and the kick
a,b=VT(3.70),VT(4.36); P(a,hum(b-a),.75,-.1); P(a,riser(b-a-.03,70,1300),.75); n_=int((b-a)*SR); sc_=flt(nz(b-a),1200,7000)[:n_]*(.6+.4*np.sin(tt(b-a)[:n_]*2*np.pi*47))*np.interp(np.arange(n_)/SR,[0,.1,b-a-.1,b-a],[0,1,.8,0]); P(a+.08,sc_,.38,.25)
for i in range(12): P(r.uniform(a,b-.1),zap(),r.uniform(.2,.5),r.uniform(-.3,.3))
P(b-.42,whoo(.42,1.6),1.2,-.1); P(b,punch(1.5),1.8); P(b,clang(1.4),1.0); P(b,boom(2.4,170,24,3.4),1.5); P(b+.02,swp(1.8,72,22,1)*np.exp(-tt(1.8)/.9),1.); P(b,shing(1.6,1300),.45)
P(VT(4.46),whoo(.55,1.1),.8,.3); h=VT(5.16); P(h,punch(1.4),1.35,.25); P(h,boom(1.6,130,28,3.2),1.15,.2); P(h,plate(1.2),.8,.25); P(h+.02,debris(1.2,60),.6,.25); P(h+.09,clang(.8),.45,.3); x=flt(nz(.5),400,3200)*np.interp(tt(.5),[0,.04,.5],[0,1,0]); P(h+.08,x,.4,.35)

# ======== second half
h=VT(6.90); P(h-.12,whoo(.13),.8,.3); P(h,punch(1.3),1.2,.3); P(h,boom(1.0,110,34,2.8),.9,.2)
for i in range(9): u=i/8; q=VT(6.94+u*.34); P(q,shing(.35,1500+170*i)*np.exp(-tt(.35)/.09),.55,.35-.7*u); P(q,plate(.25)*np.exp(-tt(.25)/.05),.5,.35-.7*u)
P(VT(7.10),whoo(.45,1.2),.95,-.3); P(VT(7.86),flt(metal(.6,2600,14),900)*np.exp(-tt(.6)/.14),.4,0)
def grip(a,b,v=.62): d=b-a; P(a,hum(d),v,0); [P(r.uniform(a,b-.1),zap(r.uniform(.06,.14)),r.uniform(.25,.5),r.uniform(-.3,.3)) for _ in range(int(d*9))]
grip(VT(8.02),VT(10.14)); P(VT(8.05),riser(max(.2,VT(8.44)-VT(8.05)),90,900),.6,.2)
for q_,pw in((8.72,1.2),(9.30,1.4)): h=VT(q_); P(h-.24,whoo(.25,1.4),1.,.2); P(h,punch(min(1.5,pw)),1.4,.2); P(h,boom(1.3,140,30,3.),1.0,.1); P(h,clang(1.2),.8,.2); P(h+.03,debris(.9,40),.5,.2)
# red hot: the pull breaks
a,b=VT(9.70),VT(10.10); P(a,riser(b-a,120,2600),.8,0); x=flt(nz(b-a+.3),200,2600)*np.interp(tt(b-a+.3),[0,b-a,b-a+.3],[0,1,0]); P(a,x,.8,0)
P(b,boom(1.6,150,30,3.2),1.2); P(b+.02,flt(nz(1.0),500,7000)*np.exp(-tt(1.0)/.28),.7); P(VT(10.22),flt(metal(.7,900,16),500)*np.exp(-tt(.7)/.12),.6); h=VT(10.62); P(h,punch(1.2),1.1,.2); P(h,boom(.9,110,32,2.6),.8,.2)
fr=tt(VT(17.7)-VT(10.1)); x=flt(nz(VT(17.7)-VT(10.1)),120,1500)[:len(fr)]*(.7+.3*np.sin(fr*37)*np.sin(fr*13)); P(VT(10.1),x*np.minimum(1,fr/.2),.10,.2)
def fhit(q_,pw,pan=0.): h=VT(q_); P(h-.13,whoo(.14),.8,pan); P(h,punch(pw),1.25,pan); P(h,flt(nz(.5),250,5200)*np.exp(-tt(.5)/.10),.75,pan); P(h,clang(.9),.55,pan)
fhit(11.42,1.1,-.1); fhit(11.74,1.2,-.1); fhit(12.12,1.4,-.1); P(VT(12.12),boom(1.0,130,32,3.),.9)
P(VT(12.45),shing(.9,1900),.7,.3); P(VT(12.80),whoo(.30,1.5),1.2,.3); a,b=VT(12.98),VT(13.22); P(a,flt(nz(b-a+.15),200,4200)*np.interp(tt(b-a+.15),[0,b-a,b-a+.15],[.4,1.2,0]),1.3,.1)
fhit(13.22,1.5,-.1); P(VT(13.22),boom(1.8,160,26,3.4),1.35); P(VT(13.4),whoo(.45,1.1),.7,-.2); h=VT(14.02); P(h,punch(1.4),1.2,-.3); P(h,boom(1.2,120,28,3.),.9,-.2); P(h+.02,debris(1.0,45),.5,-.3)
a,b=VT(13.95),VT(16.6); x=flt(metal(b-a,2900,20),1800)*.3+flt(nz(b-a),2500,8000)*.5; x=x[:int((b-a)*SR)]; P(a,x*np.interp(tt(b-a)[:len(x)],[0,.1,b-a-.1,b-a],[0,1,1,0]),.16,.35)
# the last power: every piece of metal comes
a,b=VT(15.62),VT(17.70); grip(a,b,.85); P(a,riser(b-a,50,1500),.9); P(a,boom(1.4,80,30,2.6),.9)
for i in range(46): q=a+(b-a)*(.12+.72*i/46)+r.uniform(-.02,.02); P(q,plate(.3)*np.exp(-tt(.3)/r.uniform(.03,.08)),r.uniform(.25,.55)*(1+.5*i/46),r.uniform(-.5,.5))
P(VT(16.05),flt(metal(.9,700,18),300)*np.exp(-tt(.9)/.25),.8,.4); P(VT(17.45)-.05,whoo(max(.2,VT(17.72)-VT(17.45)),1.8),1.4)
h=VT(17.72); P(h,punch(1.5),2.0); P(h,boom(2.8,190,22,3.8),1.9); P(h,clang(1.5),1.3); P(h+.02,swp(2.2,80,20,1)*np.exp(-tt(2.2)/1.),1.2); P(h+.03,debris(1.6,110),1.0); P(h+.06,plate(1.4),.9)
for i in range(40): q=VT(18.0)+r.uniform(0,1.3)**1.2; P(q,plate(.3)*np.exp(-tt(.3)/r.uniform(.03,.10)),r.uniform(.15,.45)*(1 if q<TOT-.5 else .5),r.uniform(-.6,.6))
# ---- feet: every landing found in the movement itself
from scene2 import A,B,J
g=np.arange(0,19.4,1/240.); ns=0
for q,F_ in enumerate((A,B)):
    for s in'LR':
        z=np.array([-F_.at(t)[J['to'+s],1] for t in g]); lo=np.percentile(z,8); up=True; last=-1
        for i in range(3,len(g)):
            if z[i]>lo+14: up=True
            elif up and z[i]<lo+7 and g[i]-last>.12 and not(q==1 and (4.3<g[i]<6.4 or 8.<g[i]<10.5 or g[i]>17.6)) and not(q==0 and 13.1<g[i]<15.2):
                up=False; last=g[i]; v=min(1.2,max(.35,(z[i-3]-z[i])/12)); 
                if g[i]>.15: put('ft',VT(g[i]),foot(r.uniform(.9,1.15),.25 if q==0 else .9,.6),.8*v,(-.25,.25)[q]); ns+=1
print('steps',ns)
# ---- the phonk he chose: its heaviest beat falls on the last kick
f=sys.argv[1]; m=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
mono=m.mean(1); k_=flt(mono,hi=120); h_=512; e=np.array([np.sqrt((k_[i:i+1024]**2).mean()) for i in range(0,len(k_)-1024,h_)]); on=np.maximum(0,np.diff(e,prepend=e[0])); hit=VT(17.72); j1=VT(.12); best=None; w=lambda t:on[max(0,int(t*SR/h_)-1):int(t*SR/h_)+2].max()
best=(0,0)
for c in np.arange(0,0,1) if 1 else np.arange(hit+.2,len(mono)/SR-(TOT-hit)-.2,h_/SR):
    if on[int(c*SR/h_)]<np.percentile(on,97.5): continue
    v=2.2*w(c)+sum(w(c-hit+VT(t)) for t in(.12,1.10,3.36,4.36,6.90,8.72,9.30,10.10,11.42,12.12,13.22))
    if best is None or v>best[0]: best=(v,c)
off=float(sys.argv[2]); print('music from',round(off,3)); M_=m[int(off*SR):int(off*SR)+N].copy(); M_=np.pad(M_,((0,max(0,N-len(M_))),(0,0))); M_*=.28/np.sqrt((M_**2).mean())
ax=np.arange(N)/SR; du=np.ones(N)
for t,d in((.12,.35),(.52,.35),(1.10,.45),(2.50,.35),(3.36,.45),(4.36,.35),(5.16,.4),(8.72,.4),(9.30,.4),(10.10,.4),(11.42,.3),(11.74,.3),(12.12,.35),(13.22,.45),(17.72,.5)): c=VT(t); du*=1-d*np.where(ax>=c,np.exp(-(ax-c)/.14),0)
lo=np.stack([flt(M_[:,c],hi=700,o=3) for c in(0,1)],1); k=np.interp(ax,[VT(2.46),VT(2.52),VT(3.0),VT(3.2)],[0,.35,.35,0]); k=np.maximum(k,np.interp(ax,[hit-.16,hit-.05,hit-.001,hit],[0,.6,.6,0])); M_=M_*(1-k[:,None])+lo*.8*k[:,None]
X=bus['sfx']; ft=bus['ft']; X=X[:N]; ft=ft[:N]; mix=X*.36+wet(X,1)[:N]*.06+ft*.9+M_*1.75*(1-(1-du[:,None])*.45); mix=mix[:N]; mix*=np.interp(ax,[0,hit-.06,hit-.055,hit-.004,hit],[1,1,.3,.3,1])[:,None]; mix=np.stack([flt(mix[:,c],32) for c in(0,1)],1); mix=np.tanh(mix*.62); mix*=np.interp(ax,[0,.005,TOT-.35,TOT],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write(sys.argv[3],SR,(mix*32767).astype(np.int16))
rm=lambda x:round(20*math.log10(np.sqrt((x**2).mean())+1e-9),1); print('mix',rm(mix),'music',rm(M_*1.75),'sfx',rm(X*.36),'feet',rm(ft*.5))
