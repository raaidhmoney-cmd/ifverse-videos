exec(open('/home/claude/studio/usb10/fxlib.py').read().replace('from met6 import *','from met10 import *')); exec(open('/home/claude/studio/usb10/draw6.py').read().replace('from fxlib import *','').split('def crumbs')[0])
exec(open('/home/claude/studio/usb10/power10.py').read()); exec(open('/home/claude/studio/usb10/common10.py').read())
N=int(round(TOT*FPS)); NS=int(os.environ.get('NS','4'))
def wp(M_,s,u): g,a=M_.wpn(s); a=math.radians(a); return (g[0]+math.cos(a)*u,g[1]+math.sin(a)*u)
def jt(M_,s,n): p=M_.at(s)[J[n]]; return (float(p[0]),float(p[1]))
def hip(M_,s): return jt(M_,s,'hip')
mid=lambda a,b,u=.5:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def hc(M_,s): p=M_.at(s); n,h=p[J['neck']],p[J['head']]; L=math.hypot(h[0]-n[0],h[1]-n[1]) or 1; k=64*M_.sc; return (float(n[0]+(h[0]-n[0])/L*k),float(n[1]+(h[1]-n[1])/L*k))
def striker(M_,s,kinds):
    p=M_.at(s); f=M_.st(s)['f']; b=max(kinds,key=lambda k:f*p[J[k],0]); return b,(float(p[J[b],0]),float(p[J[b],1]))
gnd=lambda x:(x,-14.)
con=lambda s:mid(wp(PR,s,230),wp(PH,s,230))
# ---------- what happens when  ('L' = the sea, 'F' = the desert, 'B' = both)
HITS=[(.62,hip(PR,.62),2.0,'L',-90),(.95,hc(PH,.95),2.4,'L',0)]+[(q,con(q),1.3,'B',-90) for q in(2.10,2.34,3.10)]+[(2.66,con(2.66),1.0,'B',0),(3.36,hc(PH,3.36),1.6,'L',0),(3.66,striker(PH,3.66,FT)[1],1.7,'F',180),(4.50,hc(PR,4.5),1.2,'F',180),(6.06,hc(PR,6.06),2.2,'F',90),(6.28,gnd(hc(PR,6.28)[0]),2.0,'F',-90),(7.02,gnd(hip(PR,7.02)[0]),1.9,'L',-90),
 (8.26,hc(PH,8.26),2.2,'L',0),(8.62,jt(PH,8.62,'chest'),1.0,'L',180),(8.98,hc(PH,8.98),1.7,'L',0),(9.22,hc(PH,9.22),1.3,'L',0),(9.40,jt(PH,9.40,'chest'),1.3,'L',0),(9.58,hc(PH,9.58),1.4,'L',-20),(9.80,hc(PH,9.80),2.3,'L',-75),(10.26,gnd(hip(PH,10.34)[0]),2.0,'L',-90),
 (12.34,jt(PH,12.34,'chest'),2.2,'L',0),(12.76,jt(PH,12.76,'chest'),2.0,'L',0),(13.92,(1420,-330),1.7,'F',-90),(14.46,(1550,-330),1.0,'F',180),(14.62,(1550,-270),1.0,'F',180),(14.78,(1550,-380),1.3,'F',180),(15.02,(1500,-330),1.7,'F',180),(15.44,(1440,-330),2.3,'L',0),(15.92,con(15.92),2.0,'B',0),(16.16,gnd(2110),1.5,'F',-90)]
HITS+=[(t_,hc(PR if w_=='H' else PH,t_),1.2 if i<5 else 1.6,'F' if w_=='H' else 'L',180 if w_=='H' else 0) for i,(t_,w_,a_,re) in enumerate(AIR)]
HITS+=[(18.20,gnd(1962),2.5,'L',-90),(20.52,con(20.52),2.4,'B',-90),(21.0,hip(PR,21.0),1.7,'F',-90),(21.10,gnd(2050),1.7,'L',-90),(21.46,gnd(1800),1.8,'L',-90),(22.72,(2300,-500),1.6,'L',90)]
HITS+=[(q[0],con(q[0]),1.0,'B',-90) for q in FAST]+[(24.02,con(24.02),2.2,'B',-90),(24.98,jt(PH,24.98,'chest'),2.5,'L',0),(26.64,mid(jt(PR,26.64,'chest'),jt(PH,26.64,'chest')),2.6,'L',180)]
BALLA=[11.60,11.82,12.06,12.34]          # when each cannon ball arrives
SHX=-450
def muzzle(i): return (SHX-560+i*205+150,-262+i*4)
def target(i): return (wp(PH,11.60,250),(1150,-90),wp(PH,12.06,250),jt(PH,12.34,'chest'))[i]
BT=[target(i) for i in range(4)]
HITS+=[(11.60,BT[0],1.4,'B',-90),(12.06,BT[2],1.4,'B',-90)]
HITS.sort(key=lambda h:h[0]); NEG=(18.20,24.98,26.64)

# ---------- camera (fight time): a shot list. near, far, near, far
_g=np.arange(0,TEND+.1,1/60.)
def box(s,w='PH',pad=120):
    P_=[]
    for ch in w: p=(PR if ch=='P' else PH).at(s); P_+=[(p[:,0].min()-pad,p[:,1].min()-pad-40),(p[:,0].max()+pad,p[:,1].max()+pad*.5)]
    a=np.array(P_); return a[:,0].min(),a[:,0].max(),a[:,1].min(),a[:,1].max()
def frm(b,mn=560,up=0): w=max(mn,b[1]-b[0]); h=max(mn*1.2,b[3]-b[2]); z=min(1080/w,1380/h); return (b[0]+b[1])/2,(b[2]+b[3])/2-up/z,z
B2=lambda pad,mn=600,up=0:(lambda s:frm(box(s,'PH',pad),mn,up)); BP=lambda pad,mn=560,up=0:(lambda s:frm(box(s,'P',pad),mn,up)); BH=lambda pad,mn=560,up=0:(lambda s:frm(box(s,'H',pad),mn,up))
FX=lambda x,y,z,dz=0,s0=0:(lambda s:(x,y,z*(1+dz*(s-s0))))
FP=lambda z,dx=0:(lambda s:(hc(PR,s)[0]+dx,hc(PR,s)[1]+50/z,z)); FH=lambda z,dx=0:(lambda s:(hc(PH,s)[0]+dx,hc(PH,s)[1]+50/z,z))
def MV(a,b,s0,s1): return lambda s:tuple(lerp(u,v,smooth(s0,s1,s)) if i<2 else math.exp(lerp(math.log(u),math.log(v),smooth(s0,s1,s))) for i,(u,v) in enumerate(zip(a(s),b(s))))
# (end, framing, hard cut at its start)
SHOTS=[(.30,MV(FP(1.7,60),FP(2.0,30),0,.3),0),(.62,MV(FP(2.0,30),FX(-130,-520,1.05),.3,.6),0),(1.06,B2(110,700),0),(1.50,BH(150,700),1),(1.95,B2(150,900),1),(2.20,B2(30,430),1),(2.62,B2(160,900),1),(3.04,B2(40,470),1),(3.50,B2(20,380),1),(4.10,B2(150,850),1),(4.46,FP(2.0,40),1),(4.82,BP(70,480),0),
 (5.30,FX(-200,-640,.66),1),(5.75,BP(90,600),1),(6.00,B2(150,900),1),(6.20,B2(40,480),1),(6.60,FX(-250,-300,1.0),0),(6.90,B2(140,760),1),(7.40,BP(120,700),1),(8.14,MV(FX(-200,-420,.82),FX(150,-420,.9),7.4,8.1),1),(8.45,B2(30,450),1),(8.90,B2(170,900),1),(9.16,FH(2.2,-40),1),(9.50,B2(30,430),1),(9.74,FH(2.0,-30),1),(10.06,B2(120,700),1),(10.80,B2(80,620),1),
 (11.40,MV(BP(180,900),FX(-330,-560,.70),10.9,11.35),1),(11.56,FX(-420,-360,1.15),1),(11.74,BH(110,620),1),(11.96,FX(330,-560,.64),1),(12.16,BH(90,560),1),(12.34,B2(200,1100),1),(12.74,MV(BH(120,600),FX(1650,-640,.64),12.36,12.7),0),(13.02,FX(1900,-560,.62),0),(13.40,BP(120,620),1),(13.92,B2(100,800),1),
 (14.40,FX(1700,-360,.92,.1,13.92),1),(14.56,FX(1540,-330,1.6),1),(14.72,FX(1650,-360,.95),1),(14.92,FX(1520,-350,1.75),1),(15.40,FX(1640,-360,1.0,.25,14.92),1),(15.62,FX(1520,-340,1.3),1),(15.90,B2(150,900),1),(16.14,B2(30,440),1),
 (16.78,MV(FX(1950,-500,.8),FX(1990,-880,.62),16.16,16.7),1),(16.98,B2(30,430),1),(17.12,B2(170,900),1),(17.26,B2(20,400),1),(17.40,FH(2.0,-70),1),(17.54,B2(20,400),1),(17.72,B2(160,900),1),(17.92,B2(30,430),1),(18.40,FX(1960,-700,.70),1),(18.90,B2(90,620),1),
 (19.14,BH(120,600),1),(19.68,MV(FX(2050,-560,.80),FX(2000,-740,.58),19.14,19.5),1),(19.96,MV(FX(900,-520,.74),FX(850,-640,.62),19.68,19.9),1),(20.36,B2(150,900),1),(20.74,B2(40,480),1),(21.10,FX(1800,-700,.62),1),(21.46,FX(1900,-520,.70),1),(21.80,MV(FX(1850,-800,.56),FX(1650,-600,.6),21.46,21.8),1),(22.14,MV(FX(900,-520,.64),FX(820,-480,.70),21.8,22.14),1),(22.90,MV(FX(2200,-700,.55),FX(2300,-500,.66),22.2,22.85),1),
 (23.16,B2(150,900),1),(23.39,B2(20,380),1),(23.53,B2(140,800),1),(23.67,B2(20,380),1),(23.82,B2(140,800),1),(23.98,B2(20,400),1),(24.20,B2(24,380),0),(24.38,FP(2.2,60),1),(24.56,FH(2.2,-60),1),(24.86,MV(B2(30,430),FX(2010,-560,.62),24.6,24.86),1),
 (25.06,BP(60,480),1),(25.30,B2(120,800),0),(25.62,BH(140,700),1),(26.18,MV(BH(200,900),FX(2300,-760,.56),25.66,26.1),1),(26.40,FP(2.1,60),1),(26.72,B2(170,900),1),(27.34,B2(100,800),1),(28.10,BH(110,640),1),(28.62,BP(100,600),1),(29.00,B2(120,760),1),(29.55,MV(FH(1.7,-20),FH(2.3,-20),29.0,29.5),1),(30.0,BH(130,600),0),(TEND+1,B2(120,900),1)]
CUTS=[SHOTS[i-1][0] for i in range(1,len(SHOTS)) if SHOTS[i][2]]
_c=[]
for s in _g: x,y,z=next(f for e,f,_ in SHOTS if s<e)(s); z=min(2.3,z); y=min(y,-(1400-960)/z); _c.append((x,y,math.log(z)))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_e=np.searchsorted(_g,[0]+CUTS+[_g[-1]+1])
for a_,b_ in zip(_e,_e[1:]):
    for j,sg in((0,3.6),(1,3.6),(2,5.)):
        if b_>a_: _c[a_:b_,j]=_gf(_c[a_:b_,j],sg,mode='nearest')
def _ci(s):
    i=min(len(_g)-2,max(0,int(s*60))); u=s*60-i; c=next((c for c in CUTS if _g[i]<c<=_g[i+1]+1e-9),None)
    if c is not None: u=0. if s<c else 1.
    q=_c[i]*(1-u)+_c[i+1]*u; return q[0],q[1],math.exp(q[2])
CLOSE=[(.88,.95,1.00,1.05,1.9,lambda s:hc(PH,.95),-6),(3.28,3.36,3.42,3.50,1.9,lambda s:hc(PH,s),5),(8.20,8.26,8.32,8.40,1.9,lambda s:hc(PH,s),6),(9.72,9.80,9.90,10.0,1.6,lambda s:hc(PH,s),-7),(12.30,12.34,12.40,12.5,1.3,lambda s:jt(PH,s,'chest'),5),(15.38,15.44,15.52,15.62,1.5,lambda s:(1440,-330),-6),(20.46,20.52,20.62,20.72,1.6,lambda s:con(20.52),6),(24.92,24.98,25.02,25.06,1.6,lambda s:jt(PH,s,'chest'),-6)]
VTH={h[0]:vt(h[0])+.0005 for h in HITS}; VF=lambda th:int(math.ceil(vt(th)*60-1e-6))
def cam(t,s):
    x,y,z=_ci(s); ro=1.5*math.sin(t*1.1)+.6*math.sin(t*2.7); sx=sy=0.
    for a0,a1,b0,b1,zz,fn,rr in CLOSE:
        q=smooth(a0,a1,s)*(1-smooth(b0,b1,s))
        if q>0: p=fn(s); x=lerp(x,p[0],q); y=lerp(y,p[1],q); z=math.exp(lerp(math.log(z),math.log(zz),q)); ro+=rr*q
    for th,_,st_,_,an in HITS:
        d=t-VTH[th]
        if 0<=d<.6: e=21*st_*math.exp(-d/.10); a=math.radians(an); k=math.cos(d*78); sx+=e*(math.cos(a)*k+.4*math.sin(d*97+th)); sy+=e*(math.sin(a)*k+.4*math.cos(d*85+th)); ro+=e*.035*math.sin(d*72); z*=1+.0016*e
    for a_,b_,g_ in((4.9,6.0,5),(7.02,7.4,9),(10.86,11.4,7),(12.76,13.3,9),(16.16,16.6,8),(19.14,19.9,9),(21.66,21.9,6),(22.2,22.8,8),(24.02,24.86,6),(25.7,26.6,5),(29.55,30.3,4)):
        if a_<s<b_: sx+=g_*math.sin(t*131); sy+=g_*math.cos(t*113)
    y=min(y,-(1400-960)/z) if z<1.5 else y
    return x,y,z,sx,sy,ro
def hud(cv,s):
    def lev(ks_):
        v=g=1.
        for tm,dv in ks_:
            if s>=tm: v-=dv; g-=dv*smooth(tm+.2,tm+.5,s)
        return max(0,v),max(0,g)
    a,ag=lev([(3.66,.07),(4.50,.05),(6.06,.10),(6.28,.07),(13.92,.06),(15.02,.09),(16.16,.03)]+[(q[0],.03) for q in AIR if q[1]=='H']+[(21.0,.08),(23.60,.04),(24.02,.05)]); b,bg=lev([(.95,.09),(3.36,.05),(8.26,.08),(8.98,.04),(9.22,.03),(9.40,.03),(9.58,.03),(9.80,.07),(10.26,.06),(12.34,.07),(12.76,.04)]+[(q[0],.02) for q in AIR if q[1]=='P']+[(18.20,.08),(21.10,.03),(21.46,.03),(23.88,.02),(24.98,.07),(CRM,1.)])
    bar(cv,40,490,170,a,ag,(8,150,178),False,0); bar(cv,590,1040,170,b,bg,(226,150,16),True,0); text(cv,'PIRATE',112,232,40,(4,110,140),(255,255,255)); text(cv,'PHARAOH',950,232,40,(176,110,4),(255,255,255))
AN=[(0,.3),(.6,1.4),(1.1,.4),(3.0,.3),(3.4,.8),(4.6,0),(6.5,0),(7.0,1.5),(8.4,1.1),(9.8,1.4),(10.3,.8),(11.0,1.2),(12.4,.8),(13.9,0),(15.3,.2),(15.45,1.6),(16.2,.6),(18.2,1.2),(18.8,.4),(19.5,1.5),(20.5,1.),(21.0,.4),(22.2,1.4),(23.2,.8),(24.0,1.5),(24.98,1.6),(25.4,.4),(26.6,1.7),(27.4,.4),(29,.2),(31,.3)]
AG=[(0,.8),(.6,.3),(1.8,.5),(3.6,.9),(4.4,1.4),(6.1,1.3),(6.9,.4),(8.3,.2),(10.4,.1),(11.5,.6),(12.4,.2),(13.7,1.2),(15.0,1.3),(15.5,.3),(16.1,1.4),(17.6,.8),(18.3,.1),(19.0,.7),(19.14,1.7),(20.6,1.2),(21.1,.3),(23.2,.9),(24.0,1.5),(24.9,.8),(25.7,1.7),(26.6,.9),(26.8,0),(31,0)]
TALK=json.load(open('talk10.json')) if os.path.exists('talk10.json') else {}
def speak(w,t):
    for k_,v_ in TALK.items():
        if k_[0]==w and v_[1]<=t<v_[1]+v_[5]: return min(1.,.35+.65*abs(math.sin(t*19))*nz1(t*11,3)+.15)
    return 0.
NHID=lambda s:6.28>s>99 or 13.95<=s<15.44
# ---------- Anubis has a body of his own
AB=Man('ANUBIS',0,None,(0,-120),1.0); _A=AB.k; AX=2200
_A(18.9,'kneel',AX,f=-1,rot=0); _A(19.3,'low',AX); _A(19.5,'roar',AX,e='hit'); _A(19.9,'roar',AX); _A(20.3,'guard',AX); _A(20.6,'hbw',AX); _A(21.0,'cross',AX,e='hit'); _A(21.3,'castup',AX); _A(21.55,'castup',AX); _A(21.68,'dnh',AX,e='hit'); _A(22.1,'guard',AX); _A(22.3,'ahurt',AX,e='hit'); _A(22.6,'castup',AX); _A(23.0,'hurt',AX)
ASC=2.7
def anub(s):          # -> (pose of the giant, shift x, shift y) so that his hand really holds the pirate
    st_=min(max(s,18.9),23.0); p=AB.at(st_); hand=p[J['haR']]; q=smooth(20.82,21.0,s)*(1-smooth(21.66,21.80,s)); H_=hip(PR,s)
    dx=(H_[0]-(AX+(float(hand[0])-AX)*ASC))*q; dy=(H_[1]-float(hand[1])*ASC)*q
    rise=(1-smooth(19.12,19.40,s))*1300+smooth(22.25,22.85,s)*1700
    return p,dx,dy+rise
SAND=29.55
def bodies(s,t):          # everything solid, back to front -> list of (prims, cut line)
    a,b=PR.at(s),PH.at(s); fP,fH=PR.st(s)['f'],PH.st(s)['f']; hurtH=any(0<=s-h[0]<.18 and h[3]!='F' for h in HITS)
    hat=s<26.70; shock=1. if (29.0<=s) else 0.
    H_=body10(b,'H',fH,None,max(speak('h',t),.9 if s>29.0 else 0,.7 if hurtH else 0),hat,0.,shock,1. if (19.14<s<20.1 or 4.3<s<5.6 or 25.7<s<26.6) else 0.)
    g,an=PH.wpn(s)
    if b[:,1].max()>-60: floor_clip(H_)
    if s<29.25: H_=H_+staff(g,an,40.,PH.sc)
    else: d=s-29.25; L_st=[]; H_=H_+staff((g[0]+60*d,min(-20,g[1]+1500*d*d)),lerp(an,180,smooth(0,.45,d)),40.,PH.sc)
    R_=[]
    if not NHID(s):
        R_=body10(a,'P',fP,None,max(speak('p',t),.7 if any(0<=s-h[0]<.18 and h[3]=='F' for h in HITS) else 0),True,1. if 24.86<=s<25.30 else 0.,0.,0.)
        if a[:,1].max()>-60: floor_clip(R_)
        g_,an_=PR.wpn(s); R_=R_+cutlass(g_,an_,44.,PR.sc)
    cut=None
    if s>=SAND:          # the king goes to sand from the head down
        top=float(b[:,1].min())-90; cut=lerp(top,10,smooth(SAND,SAND+.85,s))
    front_P=(s<1.2 or 3.2<s<3.55 or 8.1<s<10.8 or 15.4<s<15.95 or 24.9<s<27.4)
    LH=(H_,cut); LR=(R_,None)
    L_=[LH,LR] if front_P else [LR,LH]
    for i in range(4):          # cannon balls
        t0=SHOT[i]; t1=BALLA[i]
        if t0<=s<t1: u=(s-t0)/(t1-t0); p=mid(muzzle(i),BT[i],u); L_.append((ball((p[0],p[1]-90*u*(1-u)),34.),None))
        elif i in(0,2) and t1<=s<t1+.45:
            d=s-t1
            for sg in(-1,1): L_.append((ball((BT[i][0]+420*d,min(-22,BT[i][1]+sg*(30+260*d)+900*d*d)),22.),None))
        elif i==1 and t1<=s<t1+.5: d=s-t1; L_.append((ball((BT[i][0]+2600*d,BT[i][1]),34.),None))
    return [q for q in L_ if q[0]]
def crown(w,p,an=0.,k=1.):          # the king's crown, to fly and to hold
    w.save(); w.translate(*p); w.rotate(an); w.scale(k,k); q=[(-62,26),(-74,-46),(-38,-16),(0,-70),(38,-16),(74,-46),(62,26)]; pa=path_of(q,True); w.drawPath(pa,okst((70,38,6),15)); w.drawPath(pa,fill((255,200,40))); w.drawRect(skia.Rect.MakeLTRB(-62,6,62,30),fill((20,66,190)))
    for x_,y_ in((-74,-46),(0,-70),(74,-46)): w.drawCircle(x_,y_,13,fill((70,38,6))); w.drawCircle(x_,y_,9,fill((255,236,140)))
    for x_,c in((-34,(230,40,60)),(0,(20,200,180)),(34,(230,40,60))): w.drawCircle(x_,18,8,fill(c))
    w.drawLine(-50,-14,-40,2,stroke((255,246,200),8)); w.restore()
def crown_at(s,t):
    if s<26.70: return None
    a0=(hc(PH,26.70)[0],hc(PH,26.70)[1]-90)
    if s<28.26:
        u=smooth(26.70,27.5,s); h=jt(PR,max(s,27.5),'haL'); p=mid(a0,h,u); return (p[0],min(-40,p[1]-500*math.sin(math.pi*u))),720*u,1.1
    h=jt(PR,s,'haL'); return (h[0],h[1]-46),8*math.sin(t*5),1.15
def tent_to(w,base,tip,bend,W0,t,sd):
    m=mid(base,tip); d=(tip[0]-base[0],tip[1]-base[1]); L=math.hypot(*d) or 1; n=(-d[1]/L,d[0]/L); o=bend+60*math.sin(t*9+sd)
    tentacle(w,[base,(m[0]+n[0]*o,m[1]+n[1]*o),mid(m,tip,.6),tip],W0,t,sd)
def back9(w,s,t,f):
    if s<.95: sandhand(w,(SH[0],-SH[1]+60),1,s,False) if s<.62 else None
    if 4.6<s<6.3: tornado(w,-376,1150,smooth(4.6,5.1,s)*(1-smooth(6.0,6.3,s)),t,False)
    if 7.2<s<8.8: hk=smooth(7.22,7.55,s)*(1-smooth(8.35,8.75,s)); seawave(w,hip(PR,s)[0]-60,300*hk,t,hk)
    if 10.8<s<13.2: ship(w,SHX,smooth(10.86,11.3,s)*(1-smooth(12.75,13.15,s)),s,t,SHOT)
    if 12.3<s<13.4:
        pyramid(w,PX,1050*smooth(12.3,12.68,s)*(1-.8*smooth(12.76,13.3,s)),3)
        if s>12.76: colburst(w,2100,700,500,s-12.76,300,7); colburst(w,2350,500,400,s-12.84,500,8)
    for i,(x,h_,t0) in enumerate(STN):
        if t0-.1<s<19.1:
            if x==1960 and s>=18.05: colburst(w,x,h_,190,s-18.05,-100,71); continue
            sblock(w,x,h_*smooth(t0-.1,t0+.06,s)*(1-smooth(18.3+.1*i,18.9+.08*i,s)),190,i+1)
    for x_,t_,h_ in((480,19.55,720),(240,19.60,520),(740,19.64,480)): eruption(w,x_,s,t_,h_,int(abs(x_))+5,t,FC=LC); splash(w,(x_,-20),s-t_,.7,int(x_),18)
    if KRA-.1<s<23.2: krhead(w,480,smooth(19.60,19.95,s)*(1-smooth(22.9,23.2,s)),t)
    if 25.66<s<27.4:
        k=smooth(25.66,26.2,s); R=60+230*k; c=(2560,-1000)
        if s<FIN: sun9(w,c,R,t,k)
        else:
            d=s-FIN
            for sg in(-1,1):
                w.save(); w.translate(sg*520*d,sg*240*d); w.clipPath(path_of([(c[0]-900,c[1]+sg*4),(c[0]+900,c[1]+sg*4-300*.0),(c[0]+900,c[1]+sg*900),(c[0]-900,c[1]+sg*900)],True),True); sun9(w,c,R,t,1-smooth(.2,.6,d)); w.restore()
    for x_,h_ in((2420,800),(2000,620),(1760,520)): eruption(w,x_,s,19.12,h_,x_+3,t,180,.4)
    w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,4)); aura(w,PR,s,0 if NHID(s) else ks(s,AN),LC,47,1.15); aura(w,PH,s,ks(s,AG),FC,11,1.2); w.restore()
def fistfire(w,s,t,k):
    for M_,C_,on in((PH,FC,3.55<s<3.8 or 6.0<s<6.2 or 14.4<s<15.1 or 16.8<s<17.7),(PR,LC,.55<s<1.05 or 8.9<s<9.9 or 16.9<s<18.2 or 23.1<s<25.0)):
        if not on: continue
        for h_ in HA: p=jt(M_,s,h_); q=jt(M_,s-.03,h_); v=(q[0]-p[0],q[1]-p[1]); m=math.hypot(*v); an=math.atan2(v[1]-50,v[0]); grp(); [tongue(w,p,an+(i-2)*.36,(95+min(190,m*1.6)*(1-.2*abs(i-2))+40*nz1(i+t*8,2))*k,52*(k if k==1. else .62),i,t,C_,.95) for i in range(5)]; flush(w)
def front9(w,s,t,f):
    if s<.62: sandhand(w,(SH[0],-SH[1]+60),1,s,True)
    if .62<=s<1.6: grains(w,(SH[0],-SH[1]+60),s-.62,150,5,170,v=1500); grains(w,(SH[0],-220),s-.66,70,8,120,v=600)
    if 4.36<s<4.9: k=(s-4.36)/.14; h=jt(PH,4.4,'haR'); p=mid(h,hc(PR,4.5),min(1,k)); [w.drawCircle(lerp(h[0],p[0],u)+18*nz1(u*30+t*9,2),lerp(h[1],p[1],u)+40*nz1(u*19+t*7,5),22*u+6,fill(SD[1+int(u*20)%2],230*(1-smooth(4.6,4.9,s)))) for u in np.linspace(0,1,30)]; grains(w,hc(PR,4.5),s-4.5,70,12,60,v=700)
    if 4.6<s<6.3: tornado(w,-376,1150,smooth(4.6,5.1,s)*(1-smooth(6.0,6.3,s)),t,True)
    if 7.2<s<8.8: hk=smooth(7.22,7.55,s)*(1-smooth(8.35,8.75,s)); seawave(w,hip(PR,s)[0]+20,200*hk,t,hk,True)
    if s>=7.02: eruption(w,-370,s,7.0,620,9,t,230,FC=LC); splash(w,(-370,-20),s-7.02,1.3,21,40)
    if 8.26<=s: splash(w,hc(PH,8.26),s-8.26,.9,31)
    if 8.75<=s: splash(w,(hip(PR,8.7)[0],-20),s-8.72,1.0,41)
    if 8.62<=s<8.82: g,an=PR.wpn(s); h=jt(PR,s,'haL'); n=jt(PH,s,'neck'); zipl(w,h,n,s-8.62,LC,30,.2)
    for i,t0 in enumerate(SHOT):
        d=s-t0
        if 0<=d<.5:
            p=muzzle(i)
            if d<.09: glow(w,p,190,FC[2],255); hitf(w,p,d,1.3,FC,600+i)
            puffs(w,p,d,620+i,12,95,1,.5,(196,198,210),420,120)
    if 13.86<=s<15.44:          # the tomb slams shut around him
        dy=-900*(1-smooth(13.86,13.93,s)); jx=sum(14*math.sin((s-q)*90)*math.exp(-(s-q)/.06) for q in(14.46,14.62,14.78,15.02) if s>=q)
        coffin(w,1420+jx,dy,1,crk=.0+.25*(s>=14.46)+.25*(s>=14.62)+.25*(s>=14.78)+.25*(s>=15.02),sc=1.04)
        if s<14.05: puffs(w,(1420,-10),s-13.92,77,16,110,0,.6,(226,196,140),600,90)
    if 15.44<=s<16.4:
        d=s-15.44; r=rnd(66)
        for i in range(26):
            an=r.uniform(-math.pi,0); v=r.uniform(600,1800); X=1420+math.cos(an)*v*d; Y=r.uniform(-560,-80)+math.sin(an)*v*d*.7+1700*d*d
            if Y<-10: slab(w,X,Y,d*r.uniform(-900,900),r.uniform(20,54),i)
        grains(w,(1420,-300),d,110,67,160,v=1300)
    if PD0<=s<PD1: p=hip(PR,s); [zipl(w,(p[0]+dx,p[1]-700),(p[0]+dx,p[1]+120),.02,LC,26,.3) for dx in(-130,0,140)]
    if 20.74<s<21.95:          # the tentacle has him by the feet
        k=smooth(20.74,20.86,s); ft=mid(jt(PH,s,'ftL'),jt(PH,s,'ftR')); base=(1560,60); tip=mid(base,ft,k if s<21.80 else 1-smooth(21.8,21.95,s))
        w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,8)); tent_to(w,base,tip,190,105,t,1); w.restore()
    if 22.05<s<23.05:          # and the beast takes the god
        k=smooth(22.05,22.3,s); pull=smooth(22.3,22.85,s)
        w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,8))
        for i,(bx,tx,ty,bd) in enumerate(((1780,2230,-760,240),(2680,2120,-560,-240),(2450,2300,-1050,-160))):
            base=(bx,70); tip=mid(base,(tx,ty+pull*(-ty)),k); tent_to(w,base,tip,bd*(1-.5*pull),110,t,i+3)
        w.restore(); splash(w,(2200,-20),s-22.72,1.4,81,36)
    if 24.02<=s<24.98:          # blades locked: the air itself breaks
        c=con(s); k=smooth(24.02,24.2,s)
        for i in range(12): r=rnd(int(s*30)*13+i); an=r.uniform(0,6.283); L=r.uniform(120,330)*k; bolt7(w,c,(c[0]+math.cos(an)*L,min(-8,c[1]+math.sin(an)*L)),s,9,.2,1.,1,LC if math.cos(an)<0 else FC,8)
        glow(w,c,230+40*math.sin(t*40),(255,255,255),210); [wave(w,c,(t*1.0+i*.11)%.33,330,LC if i%2 else FC,.33,1.,22) for i in range(3)]
        for i,q in enumerate(np.arange(24.02,24.86,.07)): sparks(w,c,s-q,900+i,9,[(255,236,190),(255,255,255),(140,240,240),(255,170,40)],1300,.3,1900,-90,160,6)
    if PST<=s<PST+.45:
        h=jt(PR,PST,'haL'); q=jt(PH,PST,'chest'); d=s-PST
        if d<.2: zipl(w,h,(q[0]+1100,q[1]),d,LC,120*(1-d*3),.2); glow(w,h,280,LC[2],255)
        blast(w,(h[0]+60,h[1]),d,90,930,LC,.4)
    if FIN<=s<FIN+.55: zipl(w,(1650,-200),(3100,-1100),s-FIN,LC,100,.55)
    c=crown_at(s,t)
    if c:
        crown(w,*c)
        if 28.26<=s<29.0:
            for i in range(6): a=i*1.047+t*3; R=110+14*math.sin(t*9+i); p=(c[0][0]+math.cos(a)*R,c[0][1]+math.sin(a)*R*.6); w.drawLine(p[0]-14,p[1],p[0]+14,p[1],okst((255,190,30),8)); w.drawLine(p[0],p[1]-14,p[0],p[1]+14,okst((255,190,30),8))
    if s>=SAND:
        d=s-SAND; X=float(PH.at(s)[0,0]); g=smooth(SAND,SAND+1.0,s); pa=path_of(curve([(X-280*g,4),(X-150*g,-55*g),(X-20,-130*g),(X+130*g,-60*g),(X+290*g,4)],40),True); w.drawPath(pa,okst(SD[0],12)); w.drawPath(pa,fill(SD[1]))
        cut=lerp(float(PH.at(s)[:,1].min())-40,10,smooth(SAND,SAND+.85,s))
        for i in range(120):
            r=rnd(3000+i); td=r.uniform(0,.9); dd=d-td
            if 0<=dd<.7: y0=lerp(float(PH.at(SAND+td)[:,1].min())-40,10,smooth(0,.85,td))+30; Y=min(-6,y0+1100*dd*dd); w.drawCircle(X+r.uniform(-110,110)+r.uniform(-260,260)*dd,Y,r.uniform(5,13),fill(SD[1+i%2]))
    fistfire(w,s,t,.42 if s>.5 else 1)
    fistfire(w,s,t,1.) if 8.9<s<9.9 else None
    if .62<s<1.0 or 8.0<s<8.3 or 15.6<s<15.95 or 20.2<s<20.55 or 26.4<s<26.9: ghosts8(w,PR,s,LC,5,.020,.55)
    if 3.5<s<3.75 or 5.6<s<6.1 or 14.15<s<14.45: ghosts8(w,PH,s,FC,4,.022,.45)
    for x_,t_,R_,sd in((hip(PR,6.28)[0],6.28,200,41),(hip(PH,10.34)[0],10.26,230,47),(hip(PH,13.1)[0],13.1,190,43),(2110,16.16,160,44),(1962,18.20,330,48),(2050,21.10,190,45),(1800,21.46,200,46),(1040,22.06,120,49),(float(PH.at(13.1)[0,0]),13.1,150,50)): crater(w,x_,s-t_,R_,sd,.9 if R_<300 else 1.2)
    cracks(w,1960,900,s,18.20,1-smooth(18.9,19.2,s)); cracks(w,1960,2900,s,18.20,1-smooth(18.9,19.2,s)); cracks(w,2000,600,s,24.05,1-smooth(25.0,25.3,s),LC); cracks(w,2000,3400,s,24.05,1-smooth(25.0,25.3,s))
    for x_,t_,h_ in((1960,16.14,500),(1700,16.20,420),(2250,16.24,520),(1450,16.28,300),(1760,18.20,560),(2160,18.23,600)): eruption(w,x_,s,t_,h_,int(abs(x_))+3,t)
    if 23.0<s<25.3: ground(w,1780,s,smooth(23.0,23.3,s),LC,5); ground(w,2240,s,smooth(23.0,23.3,s),FC,6)
    for M_,C_ in((PR,LC),(PH,FC)):
        if (M_ is PR and NHID(s)) or (M_ is PH and s>=SAND): continue
        for n_,wd in(('haL',74),('haR',74),('ftL',84),('ftR',84)):
            for c_,k_ in((C_[1],1.),(C_[2],.62),(C_[3],.28)): trail(w,M_,s,n_,c_,wd*k_,230,.075)
    for i,(th,p,S_,pw,an) in enumerate(HITS):
        d=s-th; dv=t-VTH[th]
        if not -1e-6<=dv<.8: continue
        C_=LC if pw=='L' else FC
        if an==-90 and p[1]>-30: wave(w,(p[0],0),dv,520*S_,C_,.40,.13,40); wave(w,(p[0],0),dv-.07,380*S_,C_,.36,.13,26)
        a=math.radians(an); w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-6000,12000,6))
        if pw=='B': hitb(w,p,dv,S_*1.05,a,FC,300+i,.40); hitb(w,p,dv,S_*.9,a+math.pi,LC,340+i,.40)
        else: hitb(w,p,dv,S_,a,C_,300+i,.30+.04*S_)
        w.restore()
    for M_,t_,n_,dx in((PR,1.40,8,150),(PH,1.45,9,-160),(PR,1.95,5,-90),(PH,1.95,5,90),(PH,2.76,5,80),(PR,4.10,7,120),(PH,6.55,5,90),(PH,10.34,6,0),(PH,11.25,7,-150),(PR,13.2,7,-90),(PR,13.6,7,-90),(PH,14.2,6,110),(PH,15.82,8,-150),(PR,18.74,8,160),(PR,20.15,6,-90),(PH,20.15,6,90),(PR,22.06,8,170),(PH,22.22,8,-150),(PR,23.0,7,-90),(PH,23.0,7,90),(PH,25.36,8,-160),(PH,26.35,6,100),(PR,26.86,12,-200),(PR,28.1,3,0),(PH,29.86,4,0)):
        for q in range(n_):
            t0=t_+q*.045
            if t0<s<t0+.75 and not(M_ is PR and NHID(t0)): p_=M_.at(t0); y_=max(p_[J['ftL'],1],p_[J['ftR'],1]); X=float(p_[J['ftL' if q%2 else 'ftR'],0]); puffs(w,(X,-5),s-t0,int(t0*100)+q,3,52,dx,.7,(196,186,170)) if y_>-60 else None
    if NDRAW(s): sweep(w,PR.wpn,s,60,225,LC,14,.0042,.85)
    if 1.7<s<29.2: sweep(w,PH.wpn,s,150,300,FC,14,.0042,.65) if not 4.2<s<5.6 and not 12.4<s<13.0 and not 20.7<s<22.0 else None
    for i,(th,p,S_,pw,an) in enumerate(HITS):
        dv=t-VTH[th]; d=s-th
        if not 0<=dv<.8: continue
        C_=LC if pw=='L' else FC; hitf(w,p,dv,S_,C_,300+i); pal=[(255,236,190),(255,255,255),(255,160,30)] if pw=='F' else [(230,255,252),(255,255,255),(20,200,214)] if pw=='L' else [(255,236,190),(40,214,220),(255,160,30),(255,255,255)]
        sparks(w,p,dv,int(th*100),int(15*S_),pal,1500*S_**.6,.38,1900,an,46,6.*S_**.5)
        if an==-90 and p[1]>-30: puffs(w,p,d,i*9,int(8*S_),84,0,.8,(214,200,176),900,70)
        if S_>=1.6 and dv<.34:      # a ring of broken air round every heavy blow
            u=dv/.34; R=40+330*S_**.6*(1-(1-u)**3); w.save(); w.translate(p[0],p[1]); w.rotate(an); w.scale(.55 if an!=-90 else 1.,1. if an!=-90 else .55)
            w.drawCircle(0,0,R,stroke(C_[1],max(1.,26*(1-u)**1.5),235*(1-u))); w.drawCircle(0,0,R*.82,stroke((255,255,255),max(1.,12*(1-u)),220*(1-u))); w.restore()
        if S_>=1.3 and dv<.55 and p[1]<-200:   # sweat knocked off the face
            r=rnd(7000+i); a0=math.radians(an)
            for j in range(9):
                aa=a0+r.uniform(-.8,.8); v_=r.uniform(420,900); X=p[0]+math.cos(aa)*v_*dv; Y=p[1]+math.sin(aa)*v_*dv-260*dv+1600*dv*dv; vx_=math.cos(aa)*v_; vy_=math.sin(aa)*v_-260+3200*dv; m_=math.hypot(vx_,vy_) or 1; rd=r.uniform(3.5,7)*(1-dv/.55)
                if Y<-6: w.drawLine(X,Y,X-vx_/m_*rd*3.2,Y-vy_/m_*rd*3.2,stroke((60,150,215),rd*1.25,230)); w.drawCircle(X,Y,rd,fill((170,226,255))); w.drawCircle(X,Y,rd,stroke((30,90,160),2.5))
        if S_>=2.0 and p[1]>-460 and 0<=d<.9:    # the floor comes up in pieces
            r=rnd(8000+i)
            for j in range(14):
                vx_=r.uniform(-750,750); vy_=r.uniform(500,1350); X=p[0]+r.uniform(-70,70)+vx_*d; Y=-6-vy_*d+2100*d*d
                if Y<=-6: slab(w,X,Y,d*r.uniform(-900,900),r.uniform(10,26),j+i)
NDRAW=lambda s:not (10.8<s<11.5 or 12.2<s<12.9 or 13.9<s<15.44 or 20.9<s<22.0 or 28.0<s)
CUTT=[]
def sunburst(cv,c,k,C_,sd):          # for a few frames the whole picture belongs to the blow
    cv.drawRect(skia.Rect.MakeWH(W,H),fill(C_[2],150*k)); r=rnd(int(sd)); a=r.uniform(0,.3)
    while a<6.4:
        wd=r.uniform(.05,.15); cv.drawPath(path_of([(c[0]+math.cos(a+wd/2)*90,c[1]+math.sin(a+wd/2)*90),(c[0]+math.cos(a)*2400,c[1]+math.sin(a)*2400),(c[0]+math.cos(a+wd)*2400,c[1]+math.sin(a+wd)*2400)],True),fill(C_[1],215*k)); a+=wd+r.uniform(.05,.16)
def post(cv,surf,t,s,S):          # the lens itself feels the blow: a ripple, split colours, whip pans
    import cv2
    if not CUTT: CUTT.extend((vt(c),i) for i,c in enumerate((1.06,2.62,4.10,5.30,6.90,8.90,10.80,13.40,15.90,18.90,19.52,22.14,25.62,27.34)))
    rip=[(t-VTH[th],S(p),S_,an) for th,p,S_,pw,an in HITS if S_>=1.6 and 0<t-VTH[th]<.30]; wh=[(t-c,i) for c,i in CUTT if abs(t-c)<.058]
    if not rip and not wh: return
    a=surf.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]
    for dv,c,S_,an in rip:
        u=dv/.30; R=60+1350*u; A_=(17*S_)*(1-u)**1.2; y0=max(0,int(c[1]-R-170)); y1=min(H,int(c[1]+R+170))
        if y1-y0<8 or A_<1: continue
        yy,xx=np.mgrid[y0//4:(y1+3)//4+1,0:W//4+1].astype(np.float32); X,Y=xx*4,yy*4; dx,dy=X-c[0],Y-c[1]; d=np.sqrt(dx*dx+dy*dy)+1e-3; q=(d-R)/95.; g=A_*np.exp(-q*q)*np.sin(q*1.8+.6); mxh=X.shape[0]*4
        gx=cv2.resize(dx/d*g,((W//4+1)*4,mxh),interpolation=1); gy=cv2.resize(dy/d*g,((W//4+1)*4,mxh),interpolation=1); h=min(H-(y0//4)*4,mxh); Y0=(y0//4)*4; GX,GY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(Y0,Y0+h,dtype=np.float32)); a=a.copy(); a[Y0:Y0+h]=cv2.remap(a[:],(GX-gx[:h,:W]).astype(np.float32),(GY-gy[:h,:W]).astype(np.float32),1,borderMode=cv2.BORDER_REFLECT)
        if dv<.13:
            e=(1-dv/.13)*7*S_; ca,sa=math.cos(math.radians(an)),math.sin(math.radians(an)); ch=list(cv2.split(a)); f_=lambda im,q: cv2.warpAffine(im,np.float32([[1,0,q*ca],[0,1,q*sa]]),(W,H),borderMode=cv2.BORDER_REPLICATE); a=cv2.merge([f_(ch[0],e),ch[1],f_(ch[2],-e)])
    for dt,i in wh:
        k=(1-abs(dt)/.058); L=int(260*k)|1
        if L>4: sh_=(150*k*(1 if dt<0 else -1))*(1 if i%2 else -1); a=cv2.warpAffine(a,np.float32([[1,0,sh_],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REFLECT); a=cv2.blur(cv2.blur(a,(L,1)),(max(1,L//2),1))
    o=np.empty((H,W,4),np.uint8); o[...,:3]=a; o[...,3]=255; cv.drawImage(img(o),0,0)
def panel9(cv,poly,off,M_,who,s,t,C_,zc,cen,rr):
    sp={'H':14.0,'P':7.15}[who]          # a face cuts into the picture
    cv.save(); cv.translate(off,0); pa=path_of(poly,True); cv.drawPath(pa,stroke((20,12,30),40)); cv.drawPath(pa,stroke((255,255,255),24)); cv.save(); cv.clipPath(pa,True)
    ys=[p[1] for p in poly]; p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,min(ys)),skia.Point(0,max(ys))],[C(C_[0]),C(C_[1]),C(C_[2])],[0,.55,1])); cv.drawRect(skia.Rect.MakeLTRB(-50,min(ys)-50,1130,max(ys)+50),p); r=rnd(5 if who=='P' else 9); f=M_.st(sp)['f']
    for i in range(34): y=r.uniform(min(ys),max(ys)); l=r.uniform(260,900); x=((r.random()*2200-f*t*r.uniform(3800,6500))%2200)-600; cv.drawLine(x,y,x+l,y-l*.10,stroke(C_[3] if i%3 else C_[2],r.uniform(3,15),r.uniform(90,220)))
    q=M_.at(sp).copy(); h=hc(M_,sp); P_=body10(q,who,f,None,.95 if who=='H' else .7,True,0.,0.,1. if who=='H' else 0.); r_=render(P_,(cen[0],cen[1]-h[1]*zc,rr,zc,h[0]),[],2)
    if r_: cv.drawImage(img(r_[0]),r_[1],r_[2])
    cv.restore(); cv.restore()
def frame(surf,f):
    t=f/60.; s=min(TEND-.001,tau(t)); cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,s); neg=any(VF(k)<=f<VF(k)+4 for k in NEG); rr=math.radians(ro); Yz=y*z; ox,oy=540+sx+Yz*math.sin(rr),960+sy-Yz*math.cos(rr); FY=oy
    cv.clear(skia.ColorWHITE if not neg else C((14,8,24)))
    if not neg:
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,800),1250,[C((255,255,255)),C((253,253,255)),C((238,237,246))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p)
        if FY<2300: cv.save(); cv.translate(ox,oy); cv.rotate(ro); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,600)],[C((226,222,232)),C((252,252,254))])); cv.drawRect(skia.Rect.MakeLTRB(-2600,0,2600,2600),p); cv.restore()
        for th,p_,S_,pw,an in HITS:
            dv=t-VTH[th]
            if S_>=1.6 and 0<=dv<.13: X=(p_[0]-x)*z; Y=p_[1]*z; sunburst(cv,(ox+X*math.cos(rr)-Y*math.sin(rr),oy+X*math.sin(rr)+Y*math.cos(rr)),(1-dv/.13)**.8,LC if pw=='L' else FC,int(th*10)+f//2)
    def world(c): c.translate(ox,oy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    x2,y2,_=_ci(max(0,s-.02)); vx,vy=(x-x2)/.02,(y-y2)/.02
    if any(s-.02<c<=s for c in CUTS): vx=vy=0
    La=[]
    for th,p_,S_,pw,_ in HITS:
        d=s-th
        if 0<=d<.25: e=1.2*S_*math.exp(-d/.07); c_=(1.2,.78,.15) if pw=='F' else (.1,1.0,1.1) if pw=='L' else (1.,.95,.85); La.append((p_[0],p_[1],110,c_[0]*e,c_[1]*e,c_[2]*e,130*S_**.5))
    a,b=PR.at(s),PH.at(s); ka,kk=0 if NHID(s) else ks(s,AN),ks(s,AG); La.append((float(a[1,0])-130,float(a[1,1])-60,170,.08*ka,.78*ka,.9*ka,150)); La.append((float(b[1,0])+130,float(b[1,1])-60,170,1.1*kk,.62*kk,.08*kk,150))
    def layer(ss,tt,jx,jy,k):
        Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0); hx,hy=-math.sin(rr),math.cos(rr); fx0,fy0=ox+hx*13*z,oy+hy*13*z; ux,uy=math.cos(rr),math.sin(rr); c_.clipPath(path_of([(fx0-4000*ux,fy0-4000*uy),(fx0+4000*ux,fy0+4000*uy),(fx0+4000*ux-6000*hx,fy0+4000*uy-6000*hy),(fx0-4000*ux-6000*hx,fy0-4000*uy-6000*hy)],True),True)
        for P_,cut in bodies(ss,tt):
            r_=render(P_,(ox+jx,oy+jy,rr,z,x),La[:12],k)
            if r_ is None: continue
            M_=r_[0]
            if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.95).astype(np.uint8),a_); M_[...,2]=np.minimum(hi,a_)
            c_.save()
            if cut is not None:
                Y0=oy+cut*z*math.cos(rr); tn=math.tan(rr); jag=[(X,Y0+(X-ox)*tn+22*nz1(X*.02+tt*14,3)) for X in range(-60,1160,40)]
                c_.clipPath(path_of(jag+[(1200,2500),(-100,2500)],True),True)
            c_.drawImage(img(M_),r_[1],r_[2]); c_.restore()
        return Lm
    s1=min(TEND-.001,tau(t+.0052)); mv=max(float(np.abs(PR.at(s1)[:,:2]-a[:,:2]).max()) if not NHID(s) and not NHID(s1) else 0,float(np.abs(PH.at(s1)[:,:2]-b[:,:2]).max()),float(np.abs(np.array(wp(PH,s1,300))-np.array(wp(PH,s,300))).max()))*z
    flip=any(M_.st(max(0,tau(max(0,t-.0027))))['f']!=M_.st(min(TEND-.001,tau(t+.0027)))['f'] for M_ in(PR,PH))
    if neg or NS<2 or mv<5 or flip: met_=layer(s,t,0,0,1 if NS<2 else 2).makeImageSnapshot()
    else:          # true motion blur: several moments inside one frame, averaged
        n=4 if mv<22 else 7; A=np.zeros((H,W*4),np.float32); JT=((.125,.375),(.375,-.125),(-.125,-.375),(-.375,.125),(.25,.1),(-.25,-.1),(0,.3))
        import cv2
        for i in range(n): S_=layer(min(TEND-.001,max(0,tau(max(0,t+.0052*(i/(n-1)-.5))))),t,*JT[i],1); cv2.accumulate(S_.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType).reshape(H,W*4),A)
        px=cv2.convertScaleAbs(A,alpha=1./n); Sf=skia.Surface(W,H); Sf.getCanvas().clear(0); Sf.getCanvas().drawImage(img(px.reshape(H,W,4)),0,0); met_=Sf.makeImageSnapshot()
    def rec(fn):
        R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-9000,-6000,12000,3500))
        if not neg: fn(w,s,t,f)
        return R1_.finishRecordingAsPicture()
    back,front=rec(back9),rec(front9)
    if not neg and FY<2100:
        ly=skia.Paint(); ly.setAlphaf(.26); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(ox,oy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-ox,-oy); cv.drawImage(met_,0,0); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY),skia.Point(0,FY+330)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        HC=next(p for th,p,*_ in HITS if th in NEG and VF(th)<=f<VF(th)+4); r=rnd(4+f); X=(HC[0]-x)*z; Y=HC[1]*z; cc=(ox+X*math.cos(rr)-Y*math.sin(rr),oy+X*math.sin(rr)+Y*math.cos(rr))
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc[0]+math.cos(an)*r0,cc[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc[0]+math.cos(an-wd)*2100,cc[1]+math.sin(an-wd)*2100),(cc[0]+math.cos(an+wd)*2100,cc[1]+math.sin(an+wd)*2100)],True),fill((255,255,255)))
    cv.save(); world(cv)
    if not neg: wind(cv,s,x,y,z,vx,vy,f)
    cv.drawLine(-9000,1,12000,1,stroke((156,150,166) if not neg else (255,255,255),2.5))
    for M_,q in((PR,a),(PH,b)):
        if (M_ is PR and NHID(s)) or (M_ is PH and s>29.9): continue
        up=clamp(1+(float(q[:,1].max()))/700); cv.save(); cv.translate(float(q[0,0]),5); cv.scale(1,.11); radial(cv,0,0,190,[C((0,0,0),(115 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawPicture(back)
    if not neg and ANU<=s<22.9:
        cv.restore(); p_,dx,dy=anub(s); k_=smooth(19.14,19.4,s)*(1-smooth(22.6,22.88,s)); Zs=z*ASC; ddx=(AX-x)*z+dx*z; ddy=dy*z
        P_=anubis(p_,-1,.9 if 19.45<s<19.95 else .2); r_=render(P_,(ox+ddx*math.cos(rr)-ddy*math.sin(rr),oy+ddx*math.sin(rr)+ddy*math.cos(rr),rr,Zs,AX),[],1)
        if r_ is not None:
            m=r_[0].astype(np.float32); al=.93*k_; gold=np.array((250,186,40),np.float32); m[...,:3]=m[...,:3]*.72+gold*(.28*m[...,3:4]/255); cv.save()
            if dy>0 or s>22.2: cv.clipRect(skia.Rect.MakeLTRB(-50,-50,1130,max(0,oy+6)))
            cv.drawImage(img(np.ascontiguousarray((m*al).clip(0,255).astype(np.uint8))),r_[1],r_[2]); cv.restore()
        cv.save(); world(cv)
    cv.restore(); cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    S=lambda p:(ox+(p[0]-x)*z*math.cos(rr)-p[1]*z*math.sin(rr),oy+(p[0]-x)*z*math.sin(rr)+p[1]*z*math.cos(rr))
    if not neg:
        for th in NEG:
            n_=f-VF(th)-4
            if 0<=n_<12: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),220*(1-n_/12)))
        for th,p_,S_,pw,_ in HITS:
            n_=(t-VTH[th])*60
            if S_>=1.6 and 0<=n_<9: focus(cv,*S(p_),.9*(1-n_/9),f//2+7,(24,16,36))
        if s<.30: focus(cv,*S(hc(PR,s)),.7,f//3+3,(120,70,10),50)
        for a_,b_,fn in((.62,.95,lambda:hip(PR,s)),(3.12,3.34,lambda:hc(PH,s)),(5.7,6.04,lambda:hc(PR,s)),(8.08,8.24,lambda:hc(PH,s)),(13.2,13.5,lambda:hip(PR,s)),(15.2,15.42,lambda:(1440,-330)),(17.76,18.18,lambda:hip(PH,s)),(20.3,20.5,lambda:mid(hc(PR,s),hc(PH,s))),(24.38,24.86,lambda:con(s)),(26.4,26.62,lambda:mid(hip(PR,s),hip(PH,s)))):
            if a_<s<b_: focus(cv,*S(fn()),.7,f//2,(44,34,64),46)
        post(cv,surf,t,s,S)
        if 19.97<s<20.36:
            tp=t-vt(19.98); te=vt(20.34)-t; e1=1-(1-clamp(tp/.13))**3; e2=1-(1-clamp((tp-.10)/.13))**3; o=1-clamp(te/.10)
            if tp>0: panel9(cv,[(-60,330),(1140,230),(1140,800),(-60,930)],-1300*(1-e1)-1300*o**2+26*tp*3,PH,'H',s,t,FC,3.0+.5*tp,(560+20*tp,640),-.05)
            if tp>.1: panel9(cv,[(-60,990),(1140,860),(1140,1440),(-60,1540)],1300*(1-e2)+1300*o**2-26*tp*3,PR,'P',s,t,LC,3.1+.5*tp,(540-20*tp,1235),-.05)
        hud(cv,s)
if __name__=='__main__':
    surf=skia.Surface(W,H); print('N',N,TOT)
    if sys.argv[1] in('s','S'):         # S: list given in fight time
        import cv2,time; v=[float(q) for q in sys.argv[2].split(',')]; fs=[min(N-1,int(round((vt(q) if sys.argv[1]=='S' else q)*60))) for q in v]; ims=[]; q0=time.time(); w_=int(sys.argv[3]) if len(sys.argv)>3 else 360; cols=int(sys.argv[4]) if len(sys.argv)>4 else 7
        for f in fs: frame(surf,f); im=cv2.resize(surf.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(w_,w_*16//9),interpolation=3); cv2.putText(im,f'{tau(f/60):.2f}/{f/60:.2f}',(6,w_//22+8),0,w_/800+.1,(0,0,255),1); ims.append(im[:int(w_*1.6)])
        print('s/frame',round((time.time()-q0)/len(fs),2))
        while len(ims)%cols: ims.append(ims[0]*0)
        cv2.imwrite(os.environ.get('OUT','/tmp/ref/d.jpg'),np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,90])
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=int(sys.argv[3]),min(N,int(sys.argv[4]))
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); print('done')
