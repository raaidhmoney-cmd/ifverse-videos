import sys,types,json,os,math,random,pickle,numpy as np; sys.modules['pyaudio']=types.ModuleType('pyaudio'); import tinysoundfont
os.chdir('/home/claude/studio/usb2/f3'); D9=pickle.load(open('duel9.pkl','rb')); ORD=['I1','I2','S1','S2','S3','S4','B1','C1','C2','S5','S6']; S0={};c_=0
for k in ORD: S0[k]=c_; c_+=len(D9[k]['T'])
TOT=c_; src=open('/home/claude/studio/usb2/snd.py').read().split('# ambience')[0].replace('558/24',f'{TOT}/24'); exec(src); r=np.random.RandomState(5); from scipy.io import wavfile as wf; from scipy.signal import fftconvolve
s5=open('snd5.py').read(); exec(s5[s5.index("def foot("):s5.index("AN=dict(")]); exec(s5[s5.index("class Part:"):s5.index("bt=10/24.")]); exec(s5[s5.index("def ir("):s5.index("ax=np.arange")])
def F_(k,f): return (S0[k]+f)/24.
def at(k,t): T=D9[k]['T']; return F_(k,next(i for i,v in enumerate(T) if v>=t-1e-6))
def fd(d,a=.02,b=.1): t=tt(d); return np.clip(t/a,0,1)*np.clip((d-t)/b,0,1)
def ign(d=1.4): x=fire(d,.01,d*.7)*1.2; b=boom(1.1,120,34,2.4); m=min(len(x),len(b)); x[:m]+=b[:m]*.8; w=whoosh(.5,120,2600,.12)*1.1; m=min(len(x),len(w)); x[:m]+=w[:m]; return np.tanh(x)
def punch(big=1.): b=boom(.8+.5*big,190,46,3.2); x=np.zeros(int(1.6*SR)); x[:len(b)]+=b; c=flt(nz(.16),260,3600)*np.exp(-tt(.16)/.022)*1.5; x[:len(c)]+=c; m=plate(.5)*.35; x[:len(m)]+=m; return np.tanh(x*1.4)
def freeze(d): x=ice(d,int(130*d)); y=flt(nz(d+.5),2600,9500)*np.interp(tt(d+.5),[0,d*.8,d+.5],[0,.35,0]); cr=np.zeros(len(x)); 
def frz(d):
    x=ice(d,int(150*d)); n=len(x); g=np.interp(np.arange(n)/SR,[0,d,d+.5],[.4,1.,0]); y=flt(nz(d+.5),2600,9500)[:n]*np.interp(np.arange(n)/SR,[0,d*.9,d+.5],[0,.22,0])
    for i in range(int(16*d)): p=int(r.uniform(0,d)*SR); q=flt(nz(.05),700,4200)*np.exp(-tt(.05)/.008)*r.uniform(.4,1.2); x[p:p+len(q)]+=q[:n-p]
    return x*g+y
def shat(big=1.):
    x=np.zeros(int(2.4*SR)); a=ice(1.6,int(190*big),False); x[:len(a)]+=a*.9; c=flt(nz(.25),1500,11000)*np.exp(-tt(.25)/.05)*1.4; x[:len(c)]+=c; b=boom(1.4,150,36,2.6)*big; x[:len(b)]+=b*.8; d=debris(1.8,int(80*big))*.7; m=min(len(x),len(d)); x[:m]+=d[:m]; return np.tanh(x*1.1)
# ---- the air of the place: wind, lava far below
t=np.arange(N)/SR; w=flt(nz(DUR),120,700)*(.6+.4*np.sin(t*1.3)); put('amb',0,w[:N]*.18,1,-.4); put('amb',0,np.roll(w,11000)[:N]*.18,1,.4); put('amb',0,(flt(nz(DUR),hi=120)*.5)[:N],.35)
# ---- feet, exactly where they land
nst=0
for k in ORD:
    T=D9[k]['T']; 
    for q in(0,1):
        for lt,ft,x in D9['lands'][q]:
            if T[0]<lt<=T[-1] and lt not in(51,138) and not(k in('I1','I2')): put('ft',at(k,lt),foot(r.uniform(.9,1.15),.5,.8),.95,(-.25,.25)[q]); nst+=1
print('steps',nst)
# ---- fire wakes
p=at('I1',9); put('sfx',F_('I1',0),flt(nz(.5),200,900)*fd(.5,.2,.2),.25); put('sfx',p-.22,whoo(.24),.6); put('sfx',p,punch(.7),.8); put('sfx',p,ign(1.3),1.15,-.1); put('sfx',p,plate(1.),.35)
# ---- ice wakes
p=F_('I2',0); put('sfx',p,frz(.75),.85,.1); put('sfx',p+.1,metal(1.4,2300,12),.12,.2); put('sfx',p,whoosh(.8,300,3000,.8),.35,.2)
# ---- the lance, the burning sweep
p=at('S1',24); put('sfx',p,whoosh(.32,700,7500,.35),.9,.3); put('sfx',p,ice(.35,40),.6,.2); h=at('S1',28.5); put('sfx',h-.12,whoo(.16),.7,-.2); put('sfx',h,shat(.55),.85); put('sfx',h,ign(.7),.8,-.2)
h=at('S1',36); put('sfx',h-.13,whoo(.15),.8,-.1); put('sfx',h,punch(.55),1.05); put('sfx',h,ign(.4),.45)
h=at('S1',41.2); put('sfx',h-.13,whoo(.15),.85,-.1); put('sfx',h,punch(.9),1.2); put('sfx',h,ign(.6),.6); put('sfx',h+.02,ice(.3,26,False),.3)
h=at('S1',51); put('sfx',h-.40,whoo(.42,1.4),1.05,-.1); put('sfx',h-.38,fire(.9,.2,.4),.9); put('sfx',h,punch(1.3),1.35); put('sfx',h,ign(1.1),1.0); put('sfx',h+.02,debris(.6,26),.3)
x=flt(nz(.5),380,4200)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); put('sfx',at('S1',53.5),x,.40,.3); put('sfx',at('S1',62),whoo(.26,1.3),.8,-.2)
# ---- caught
h=at('S2',66.4); put('sfx',h,punch(.9),1.1); put('sfx',h,shat(.35),.55,.1); put('sfx',h+.03,frz(1.35),1.05); put('sfx',h+.05,metal(2.2,1750,16),.16)
for i in range(4): p=F_('S2',8)+i*.40; put('sfx',p,boom(.45,64,40,2.),.55); put('sfx',p+.14,boom(.4,56,38,1.6),.35)
put('sfx',F_('S3',0),frz(.7),.7,.2); put('sfx',F_('S3',0),fire(.75,.1,.3),.25,-.2)
# ---- the uppercut
h=at('S4',86); put('sfx',at('S4',82),whoo(.30),.55); put('sfx',h-.26,whoo(.27,1.4),.95,.1); put('sfx',h,punch(1.2),1.4); put('sfx',h,shat(.6),.7); put('sfx',h+.03,swp(1.2,74,26,1)*np.exp(-tt(1.2)/.6),.6)
put('sfx',at('B1',98.6),whoo(.42,1.1),.8,.2); put('sfx',at('B1',107),plate(.6),.25,.3)
# ---- all his fire
p=at('C1',109); g=at('C1',111.5); d=F_('C2',5)-p; put('sfx',p-.12,riser(.34,70,600),.6); put('sfx',g,ign(1.6),1.4); put('sfx',g,boom(1.8,110,24,3.),1.2); q=int(d*SR); x=(fire(d,.12,.1)+.6*flt(nz(d),hi=170)*2)[:q]; put('sfx',p,x*np.interp(np.arange(len(x))/SR,[0,.2,d],[.4,1,1.2]),.80,-.1); put('sfx',g,debris(1.0,50),.35); put('sfx',g+.25,riser(d-.4,90,900),.45)
# ---- the torrent against the wall
u=at('C2',120.6); put('sfx',u,boom(1.1,130,30,3.),1.0,.3); put('sfx',u,shat(.6),.9,.3); put('sfx',u,frz(.5),.6,.3); p=at('C2',121.4); d=F_('C2',33)-p; put('sfx',p-.05,whoo(.22,1.4),.9,-.3); x=fire(d,.05,.08)*1.1+flt(nz(d),90,520)*1.1+flt(nz(d),900,3600)*.35*(.6+.4*np.sin(tt(d)*63)); put('sfx',p,np.tanh(x),1.05); h=at('C2',123.6); put('sfx',h,punch(1.),.95,.2); x=flt(nz(d),2600,9500)*.5*(.7+.3*np.sin(tt(d)*37)); put('sfx',h,x[:int((d-.3)*SR)],.30,.3); put('sfx',h+.4,frz(.7),.5,.3)
for i in range(5): put('sfx',h+.25+i*.16,flt(nz(.12),500,5000)*np.exp(-tt(.12)/.015),.6,.3)
# ---- through the ice, the last kick
h=at('S5',131.6); put('sfx',h,shat(1.3),1.3); put('sfx',h,boom(1.6,140,28,3.),.9); put('sfx',h+.05,whoo(.50,1.5),.9,.2); s=at('S5',138); put('sfx',s-.34,whoo(.35,1.6),1.2,.1); put('sfx',s-.33,riser(.32,160,1700),.5); put('sfx',s,punch(1.6),1.6); put('sfx',s,shat(1.4),1.3); put('sfx',s,boom(3.,170,22,3.4),1.5); put('sfx',s+.02,swp(2.2,70,21,1)*np.exp(-tt(2.2)/1.),1.); put('sfx',s,ign(.8),.6,-.2)
h=at('S6',147); put('sfx',h,boom(1.2,120,32,3.),.9,.3); put('sfx',h,shat(.6),.6,.3); put('sfx',h+.03,frz(.8),.8,.3); h=at('S6',150); put('sfx',h,punch(1.),1.0,-.3); put('sfx',h,plate(.9),.4,-.3); x=flt(nz(.6),300,3000)*np.interp(tt(.6),[0,.05,.6],[0,1,0]); put('sfx',h+.05,x,.35,-.3); put('sfx',h+.02,debris(.7,30),.35,-.3)
# ---- voices
V9=dict(burn='burn_0',freeze='freeze_0',hurt='hurt_0'); V9.update(json.load(open('v9.json')) if os.path.exists('v9.json') else {})
def sv(n,*a,**k):
    if os.path.exists(f'/home/claude/tts/out/{n}.wav'): vo(n,*a,**k)
sv(V9['burn'],at('I1',9)+.10,1.1,-.1); sv('grunt1_1',at('S1',35),.55,-.15,.95,.35); sv('grunt1_2',at('S1',48),.85,-.15,.95,.7); sv(V9['freeze'],F_('S2',10),1.25,.1); sv(V9['hurt'],at('S4',86)+.03,.85,-.15,1.05,.8); sv('war_3',at('C1',111.5)-.02,1.15,-.05,.92); sv('grunt1_0',at('S5',134),.85,.15,1.06,.8); sv(V9['hurt'],at('S5',138)+.06,1.,-.1,.9,1.1)
# ---- score
D=38; bt=10/24.; f16=bt/4; STR,CEL,BAS,TRE=Part(48),Part(42),Part(43),Part(44); HRN,TBN,TPT,TUB=Part(60),Part(57),Part(56),Part(58); CHO=Part(52); TIM,TAI=Part(47),Part(116); HITP=Part(55); CYM=Part(48,128,True); SB=Part(38); GT=Part(30)
b0=0.; TRE.n(b0,38,64,1.6).n(b0,45,56,1.6); BAS.n(b0,26,100,1.6); CHO.n(F_('I2',0),62,70,.8).n(F_('I2',0),63,60,.8); TAI.n(at('I1',9),38,120,1.); HITP.n(at('I1',9),38,96,.4)
for i in range(10): TIM.n(F_('S1',0)-.42+i*.042,38,40+8*i,.08)
CYM.n(F_('S1',0)-.01,49,112,2.)
prog=[(38,3),(34,4),(41,4),(36,4)]; pat=[0,0,12,0,0,7,0,10,0,0,12,0,7,0,10,7]
def war(t0,t1,lv=1.,br=True):
    t_=t0; k=0
    while t_<t1-.02:
        rt,th=prog[int(k//16)%4]; a=pat[k%16]; a=a if th==3 or a not in(3,10) else a
        CEL.n(t_,rt+a,int(104*lv)+(12 if k%4==0 else 0),f16*.72); STR.n(t_,rt+12+a,int(96*lv),f16*.72); 
        if k%4 in(0,3): GT.n(t_,rt-(12 if rt>40 else 0),int(100*lv),f16*.8); SB.n(t_,rt-12+(12 if rt<36 else 0),int(110*lv),f16*1.2)
        if k%8 in(0,3,6): TAI.n(t_,41 if k%8==0 else 47,int((124 if k%8==0 else 102)*lv),.6)
        if k%8==4: CYM.n(t_,38,int(116*lv),.4); CYM.n(t_,40,int(90*lv),.4)
        if k%2==0: CYM.n(t_,42,int(58*lv),.1)
        if k%16==0:
            TIM.n(t_,rt if rt>=36 else rt+12,int(122*lv),.8); TUB.n(t_,rt,int(108*lv),bt*3.6)
            if br:
                for i in(0,th,7): TBN.n(t_,rt+12+i,int(104*lv),bt*3.5); CHO.n(t_,rt+24+i,int(94*lv),bt*3.7)
        t_+=f16; k+=1
def tune(t0,seq,oct_=0):
    for b,n_,d in seq: HRN.n(t0+b*bt,n_+oct_,118,d*bt*.95); TPT.n(t0+b*bt,n_+12+oct_,92,d*bt*.9)
war(F_('S1',0),at('S2',66.4)-.02); tune(F_('S1',0),[(0,62,1),(1,65,.5),(1.5,69,1),(2.5,67,.5),(3,65,.5),(3.5,64,.5),(4,65,1),(5,69,.5),(5.5,70,1)])
h=at('S2',66.4); HITP.n(h,38,118,.6); CYM.n(h,49,104,2.); e=F_('S4',0); TRE.n(h+.25,74,64,e-h).n(h+.25,75,54,e-h); CHO.n(h+.5,62,72,e-h-.5).n(h+.5,69,64,e-h-.5); BAS.n(h+.2,26,90,e-h); 
for i in range(4): TRE.n(F_('S3',0)+i*.18,77+i*2,70+8*i,.4)
u=at('S4',86); HITP.n(u,38,120,.6); TAI.n(u,38,126,1.); CYM.n(u,49,112,2.); war(u+.42,F_('C1',0),.8,False)
c1=F_('C1',0); g=at('C1',111.5); c2=F_('C2',0)
for i,n_ in enumerate((50,53,57,62)): TBN.n(g,n_,120,c2-g+.15); HRN.n(g,n_+12,120,c2-g+.15); CHO.n(g,n_+12,116,c2-g+.2)
TAI.n(g,38,127,1.); CYM.n(g,49,122,2.); STR.n(g,86,90,c2-g+.2); 
for i in range(14): TIM.n(c2-.60+i*.045,38,48+5*i,.08); TAI.n(c2-.60+i*.045,45,50+5*i,.1)
war(c2+.0,at('S5',131.6),1.05); tune(c2,[(0,74,.75),(.75,72,.25),(1,70,.5),(1.5,69,.5),(2,70,.5),(2.5,72,.5),(3,74,1)])
b=at('S5',131.6); s=at('S5',138); CYM.n(b,49,118,2.); 
for n_ in(58,62,65,69): HRN.n(b,n_,118,s-b-.10); CHO.n(b,n_+12,112,s-b-.10); STR.n(b,n_+12,100,s-b-.10)
TBN.n(b,46,118,s-b-.1).n(b,53,112,s-b-.1)
for n_ in(38,50,57,62,65): TBN.n(s,n_,120,2.); 
for n_ in(50,57,62,65,69,74): HRN.n(s,n_,118,2.2); CHO.n(s,n_+12,116,2.4)
STR.n(s,74,100,2.4).n(s,62,100,2.4).n(s,50,104,2.4); BAS.n(s,26,122,2.6).n(s,38,112,2.6); SB.n(s,26,120,1.6); CYM.n(s,49,126,2.5).n(s,57,122,2.5); HITP.n(s,38,124,.8); TAI.n(s,38,127,1.2).n(s,43,127,1.2); TIM.n(s,38,126,1.4)
e=F_('S6',22); war(at('S6',147)+.2,e,.7,False); 
for n_ in(38,50,57,62): TBN.n(e,n_,116,.72); HRN.n(e,n_+12,116,.72); CHO.n(e,n_+24,108,.74)
TAI.n(e,38,127,1.); CYM.n(e,49,120,2.); HITP.n(e,38,116,.6)
MU=np.zeros((N+SR*4,2),np.float32)
for P_,g_,pn in((STR,.75,-.35),(CEL,1.,.30),(BAS,1.1,.1),(TRE,.7,-.2),(HRN,1.1,-.25),(TBN,.85,.35),(TPT,.5,.15),(TUB,.9,.1),(CHO,.85,0),(TIM,1.1,.05),(TAI,1.35,0),(HITP,.55,0),(CYM,.42,.1),(SB,.75,0),(GT,.36,-.15)): x=P_.ren(); MU+=x*g_*np.array([1-max(0,pn),1+min(0,pn)])
MU/=np.abs(MU).max()+1e-9
ax=np.arange(N+SR*4)/SR; duck=np.ones(len(ax)); H_=[at('I1',9),at('S1',36),at('S1',41.2),at('S1',51),at('S2',66.4),at('S4',86),at('C2',123.6),at('S5',138)]
for h in H_: duck*=1-.42*np.where(ax>=h,np.exp(-(ax-h)/.16),0)
for a_,z in((at('I1',9)+.1,at('I1',9)+.8),(F_('S2',10),F_('S2',10)+1.1)): duck*=np.interp(ax,[a_-.08,a_,z,z+.2],[1,.6,.6,1])
MX=np.tanh((MU+wet(MU,5,2.6)*.5)*3.0)*.60*duck[:,None]; X=bus['sfx']; ft=bus['ft']; vb=bus['vo']; mix=X*.55+wet(X,1)*.20+ft*.42+wet(ft,9,1.2)*.08+vb*1.05+wet(vb,3,2.2)*.34+MX+bus['amb']*.8; mix=mix[:N]
s=at('S5',138); k_=np.interp(t,[s+.12,s+.34,at('S5',139.6),at('S5',140.6)],[0,.80,.80,0]); k2=np.interp(t,[at('S2',69),at('S2',70),F_('S3',10),F_('S4',0)],[0,.35,.35,0]); k_=np.maximum(k_,k2); m=np.stack([flt(mix[:,c],hi=520,o=3) for c in(0,1)],1); mix=mix*(1-k_[:,None])+m*.95*k_[:,None]
lv=np.interp(t,[0,s-.05,s-.045,s-.004,s],[1,1,.10,.10,1.05]); mix*=lv[:,None]; mix=np.stack([flt(mix[:,c],30) for c in(0,1)],1); mix=np.tanh(mix*.85); E=TOT/24.; mix*=np.interp(t,[0,.02,E-.35,E],[0,1,1,0])[:,None]; mix/=np.abs(mix).max()*1.05; wf.write('duel9.wav',SR,(mix*32767).astype(np.int16)); rms=lambda x:round(20*math.log10(np.sqrt((x**2).mean())+1e-9),1)
for k in ORD: i,j=int(S0[k]/24*SR),int((S0[k]+len(D9[k]['T']))/24*SR); print(k,round(S0[k]/24,2),'mix',rms(mix[i:j]),'mus',rms(MX[i:j]),'sfx',rms(X[i:j]*.55),'ft',rms(ft[i:j]*.42),'vo',rms(vb[i:j]))
json.dump([S0,TOT],open('s9.json','w'))
