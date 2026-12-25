s=open('snd9.py').read()
def R(a,b):
    global s
    assert a in s,a[:80]; s=s.replace(a,b)
R("D9=pickle.load(open('duel9.pkl','rb')); ORD=['I1','I2','S1','S2','S3','S4','B1','C1','C2','S5','S6']","""D9={}; LND={}
for p_ in('duel9i.pkl','duel9.pkl','duel9m.pkl','duel9k.pkl'):
    q_=pickle.load(open(p_,'rb'))
    for k in q_:
        if k not in('hits','lands') and k not in D9: D9[k]=q_[k]; LND[k]=q_['lands']
ORD=['I0','I1','I2','S1','S2','S3','S4','B1','M1','M2','M3','M4','M5','C1','C2','S5','S6','K1','K2','K3','K4','K5','K6']""")
R("in D9['lands'][q]","in LND[k][q]"); R("not(k in('I1','I2'))","not(k in('I0','I1','I2'))")
R("# ---- voices\n","""# ---- before it starts: wind, a slow heart, two powers humming
for i in range(2): p=F_('I0',2)+i*.75; put('sfx',p,boom(.5,62,38,2.),.8); put('sfx',p+.15,boom(.4,54,36,1.6),.5)
put('sfx',F_('I0',0),fire(1.2,.5,.3)[:int(1.25*SR)],.22,-.4); put('sfx',F_('I0',0),flt(nz(1.58),2600,9000)*fd(1.58,.6,.2),.07,.4); put('sfx',F_('I0',22),riser(.65,80,700),.35)
# ---- three lances
for tr,pn in((306.2,.3),(311.2,.25),(316.6,.2)): p=at('M1',tr); put('sfx',max(0,p-.22),frz(.22),.55,pn); put('sfx',p-.02,whoosh(.34,700,7500,.25),1.0,pn); put('sfx',p,ice(.3,30),.5,pn)
put('sfx',at('M1',308.6)-.08,whoo(.20,1.5),.9,-.3); put('sfx',at('M1',311.8),whoosh(.55,300,2600,.5),.9,-.1); h=at('M1',317.6); put('sfx',h-.10,whoo(.14),.7,-.2); put('sfx',h,shat(.7),.95); put('sfx',h,ign(.8),.9,-.1); put('sfx',h,punch(.6),.8)
# ---- the leap, and the floor
p=at('M2',321.4); put('sfx',p,whoo(.42,1.2),.8,-.1); put('sfx',p+.05,fire(.6,.1,.3),.5,-.1); h=at('M2',331); put('sfx',h-.30,riser(.29,140,1500),.5); put('sfx',h-.22,whoo(.22,1.5),1.0); put('sfx',h,punch(1.6),1.55); put('sfx',h,boom(2.4,160,24,3.2),1.35); put('sfx',h,ign(1.6),1.25); put('sfx',h+.03,swp(1.6,72,24,1)*np.exp(-tt(1.6)/.8),.8); put('sfx',h+.04,debris(1.6,80),.55); put('sfx',h+.08,(fire(1.1,.1,.6)*1.1+flt(nz(1.1),90,520)[:len(fire(1.1,.1,.6))]*0)[:int(1.1*SR)],.8,.1); put('sfx',at('M2',331.4),whoo(.5,1.0),.55,.35)
# ---- the blade
p=at('M3',340); put('sfx',p,frz(.42),1.0,.2); put('sfx',at('M3',344.2),metal(1.5,2600,14),.34,.2); put('sfx',at('M3',344.2),plate(.8),.30,.2); h=at('M3',350.2); put('sfx',h-.16,whoosh(.36,900,8200,.45),1.25,.1); put('sfx',h-.12,whoo(.24,1.4),.8,.1)
h=at('M4',356); put('sfx',h-.18,whoosh(.22,900,8000,.7),1.1,.1); put('sfx',h,punch(1.),1.15); put('sfx',h,metal(2.2,1850,18),.42); put('sfx',h,plate(1.1),.75); put('sfx',h,shat(.6),.75); put('sfx',h+.10,frz(.5),.35)
for i in range(5): put('sfx',h+.12+i*.11,flt(nz(.10),1800,8000)*np.exp(-tt(.10)/.02),.35,r.uniform(-.2,.2))
h=at('M4',363.6); put('sfx',h-.18,whoo(.19,1.3),1.0,-.1); put('sfx',h,punch(1.5),1.5); put('sfx',h,ign(1.2),1.1); put('sfx',h,shat(1.1),1.0,.1); put('sfx',h+.02,swp(1.2,74,26,1)*np.exp(-tt(1.2)/.6),.6); x=flt(nz(.45),380,4200)*np.interp(tt(.45),[0,.05,.45],[0,1,0]); put('sfx',h+.42,x,.35,.3)
# ---- the road of spikes
h=at('M5',377.4); put('sfx',h-.12,whoo(.16),.6,.3); put('sfx',h,boom(1.4,140,30,3.),1.15,.2); put('sfx',h,shat(1.),1.1,.1); put('sfx',h+.02,frz(.5),1.0,-.1); put('sfx',at('M5',378.4),whoo(.55,1.1),.6,-.2); x=flt(nz(.5),300,3000)*np.interp(tt(.5),[0,.05,.5],[0,1,0]); put('sfx',at('M5',388),x,.45,-.3); put('sfx',at('M5',385),ice(.6,70,False),.45)
# ---- the last power
for i,p in enumerate((F_('K1',4),F_('K1',11))): put('sfx',p,boom(.5,62,38,2.),.7); put('sfx',p+.15,boom(.4,54,36,1.6),.45)
put('sfx',F_('K1',9),plate(.5),.25,-.3); p=F_('K2',0); d=32/24.; put('sfx',p,frz(d-.1),.95,.0); put('sfx',p,riser(d,60,620),.55); put('sfx',p+.30,metal(2.4,1500,16),.24); put('sfx',p+.2,flt(nz(d-.1),90,460)*np.interp(tt(d-.1),[0,d*.8,d-.1],[0,1,.2]),.55); put('sfx',F_('K2',26),plate(1.2),.45); put('sfx',F_('K2',26),boom(1.2,110,30,3.),.7)
h=at('K3',198); put('sfx',h-.10,whoo(.24,1.5),1.0,.3); put('sfx',h,shat(.8),.95,.2); put('sfx',h,boom(1.2,130,32,3.),.9,.2); put('sfx',h+.03,frz(.85),1.25,-.1); put('sfx',F_('K4',0),frz(.9),.95,-.1)
for i in range(2): p=F_('K4',3)+i*.46; put('sfx',p,boom(.5,60,38,2.),.9); put('sfx',p+.15,boom(.4,52,36,1.6),.6)
h=at('K5',214.5); p=F_('K5',1); put('sfx',p,whoosh(h-p+.03,160,5200,.95),1.2); put('sfx',p,riser(h-p,90,2000),.6); put('sfx',h,punch(1.8),1.7); put('sfx',h,boom(3.4,175,21,3.4),1.7); put('sfx',h,shat(1.5),1.45); put('sfx',h+.02,swp(2.6,70,20,1)*np.exp(-tt(2.6)/1.2),1.1); put('sfx',h,ign(1.),.7,-.1); put('sfx',h+.10,shat(1.2),.7,.3); put('sfx',h+.9,debris(1.4,60),.4); put('sfx',h+.5,ice(1.5,120,False),.5); put('sfx',F_('K6',0),flt(nz(1.5),2600,9000)*fd(1.5,.2,.8),.07)
# ---- voices
""")
R("sv('grunt1_0',at('S5',134)","sv('grunt1_2',at('M2',322.5),.7,-.15,1.0,.6); sv('grunt1_1',at('M3',349.2)-.05,.7,.2,.88,.5); sv('grunt1_0',at('M4',362.6),.85,-.15,.98,.6); sv('grunt1_1',at('M5',376.6),.6,.2,.86,.5); sv('grunt1_0',at('S5',134)")
R('x=np.zeros(int(1.6*SR)); x[:len(b)]+=b; c=flt(nz(.16),260','x=np.zeros(int(2.2*SR)); x[:len(b)]+=b; c=flt(nz(.16),260')
R("freeze='freeze_0'","freeze='freeze_1'")
R("b0=0.; TRE","b0=0.; TRE.n(0,38,60,1.65).n(0,45,50,1.65); BAS.n(0,26,96,1.65); CHO.n(.1,50,60,1.5).n(.1,57,56,1.5); TAI.n(F_('I0',2),38,96,.8).n(F_('I0',20),38,110,.8); CYM.n(F_('I0',30),49,64,.6)\nb0=F_('I1',0); TRE")
R("war(u+.42,F_('C1',0),.8,False)","war(u+.42,F_('M1',0),.8,False); q1=at('M2',331); war(F_('M1',0),q1-.42,1.0); tune(F_('M1',0),[(0,69,.5),(.5,70,.5),(1,74,1),(2,72,.5),(2.5,70,.5),(3,69,1),(4,67,.5),(4.5,65,.5),(5,64,.5)])\nfor i in range(9): TIM.n(q1-.40+i*.044,38,60+6*i,.08); TAI.n(q1-.40+i*.044,45,56+6*i,.1)\nfor i,n_ in enumerate((38,50,57,62)): TBN.n(q1,n_,120,.9); HRN.n(q1,n_+12,116,.9); CHO.n(q1,n_+24,108,1.)\nHITP.n(q1,38,124,.6); TAI.n(q1,38,127,1.).n(q1,43,120,1.); CYM.n(q1,49,122,2.2)\nm3=F_('M3',0); m4=at('M4',356); g3=at('M4',363.6); e5=at('M5',377.4)\nfor i in range(8): TRE.n(m3+i*f16*1.0,74+(0,1,5,7,8,12,13,17)[i],66+6*i,.3)\nBAS.n(m3,26,104,.9); CHO.n(m3,62,84,.8).n(m3,63,74,.8); war(at('M3',345.5),m4-.03,.95,False)\nHITP.n(m4,38,118,.5); TAI.n(m4,38,124,1.); CYM.n(m4,49,108,1.6); TRE.n(m4+.1,74,70,g3-m4-.15).n(m4+.1,75,62,g3-m4-.15); BAS.n(m4+.05,27,100,g3-m4-.1); CHO.n(m4+.05,63,84,g3-m4-.1).n(m4+.05,69,80,g3-m4-.1)\nHITP.n(g3,38,124,.6); TAI.n(g3,38,127,1.); CYM.n(g3,49,120,2.); war(g3+.02,e5-.03,1.05); HITP.n(e5,34,120,.5); CYM.n(e5,49,116,2.); war(e5+.02,F_('C1',0)-.02,1.0,False)\nfor n_ in(46,53,58): TBN.n(e5,n_,112,1.2)")
a=s.index("e=F_('S6',22); war("); b=s.index("MU=np.zeros"); s=s[:a]+"""e=F_('S6',22); war(at('S6',147)+.2,e,.7,False)
for n_ in(38,50,57,62): TBN.n(e,n_,112,1.1); HRN.n(e,n_+12,108,1.1); CHO.n(e,n_+24,100,1.3)
TAI.n(e,38,124,1.); CYM.n(e,49,112,2.)
k1,k2_,k3,k4,k5,k6=[F_(k,0) for k in('K1','K2','K3','K4','K5','K6')]; fin=at('K5',214.5)
BAS.n(k1,26,92,k2_-k1).n(k1,38,70,k2_-k1); TRE.n(k1,62,54,k2_-k1).n(k1,65,48,k2_-k1); TAI.n(F_('K1',4),38,84,.8).n(F_('K1',11),38,92,.8)
for i,(n_,v) in enumerate(((50,70),(57,76),(62,82),(65,90),(69,98),(74,106))): p=k2_+i*(k3-k2_)/6.4; CHO.n(p,n_,v,k3-p+.05); STR.n(p,n_+12,int(v*.85),k3-p+.05); HRN.n(p,n_,int(v*.9),k3-p+.05)
BAS.n(k2_,34,110,k3-k2_); TUB.n(k2_+.5,34,96,k3-k2_-.5)
for i in range(16): TIM.n(k3-.72+i*.045,38,40+5*i,.08); TAI.n(k3-.72+i*.045,45,38+5*i,.1)
h=at('K3',198); HITP.n(h,38,112,.5); CYM.n(h,49,108,2.); t_=k3; k=0
while t_<k4-.05: a=(0,1,0,3,0,1,0,5)[k%8]; CEL.n(t_,50+a,90+2*min(k,12),f16*.8); STR.n(t_,62+a,84+2*min(k,12),f16*.8); t_+=f16; k+=1
CHO.n(k3,50,92,k4-k3).n(k3,51,80,k4-k3).n(k3,57,88,k4-k3); BAS.n(k3,26,110,k4-k3)
TRE.n(k4,86,58,k5-k4).n(k4,87,52,k5-k4); BAS.n(k4,26,84,k5-k4)
for i in range(6): STR.n(k5+i*(fin-k5)/6.5,74+i*2,80+8*i,.2); HRN.n(k5+i*(fin-k5)/6.5,62+i*2,76+8*i,.2)
for n_ in(26,38): TBN.n(fin,n_+12,122,2.4); BAS.n(fin,n_,124,2.6)
for n_ in(50,57,62,65,69,74): HRN.n(fin,n_,120,2.3); CHO.n(fin,n_+12,118,2.4); STR.n(fin,n_+12,104,2.4)
SB.n(fin,26,122,2.); TUB.n(fin,26,120,2.4); CYM.n(fin,49,126,2.8).n(fin,57,124,2.8); HITP.n(fin,38,126,.9); TAI.n(fin,38,127,1.4).n(fin,43,127,1.4); TIM.n(fin,38,126,1.5)
for i,(rt,ch_) in enumerate(((34,(46,53,58,62,65,70)),(38,(50,57,62,66,69,74)))):
    p=k6+i*.70; L_=.70 if i==0 else F_('K6',36)-p
    BAS.n(p,rt,118,L_); TUB.n(p,rt,112,L_); TAI.n(p,38,122,1.); TIM.n(p,rt+12 if rt<36 else rt,116,1.); CYM.n(p,49,104,2.)
    for n_ in ch_: HRN.n(p,n_,116,L_); CHO.n(p,n_+12,114,L_); STR.n(p,n_+12,98,L_)
    for n_ in ch_[:4]: TBN.n(p,n_,110,L_)
"""+s[b:]
R("H_=[at('I1',9),","H_=[at('M1',317.6),at('M2',331),at('M4',356),at('M4',363.6),at('M5',377.4),at('K5',214.5),at('I1',9),")
R("k_=np.maximum(k_,k2);","k3_=np.interp(t,[at('M4',356)+.10,at('M4',356)+.25,at('M4',358.4),at('M4',360)],[0,.45,.45,0]); f_=at('K5',214.5); k4_=np.interp(t,[f_+.16,f_+.40,f_+.85,f_+1.3],[0,.80,.80,0]); k5_=np.interp(t,[F_('K4',4),F_('K4',10),F_('K4',22),F_('K5',2)],[0,.5,.5,0]); k_=np.max([k_,k2,k3_,k4_,k5_],0);")
R("mix*=lv[:,None];","f_=at('K5',214.5); lv=lv*np.interp(t,[0,f_-.06,f_-.055,f_-.004,f_],[1,1,.08,.08,1.12]); mix*=lv[:,None];")
R('mix=np.tanh(mix*.85)','mix=np.tanh(mix*.42)')
R("E-.35,E],[0,1,1,0]","E-.5,E],[0,1,1,0]"); R("'duel9.wav'","'duel11.wav'"); R("s9.json","s11.json"); R("len(D9[k]['T']))/24*SR)","len(D9[k]['T']))/24*SR)")
open('snd11.py','w').write(s)
