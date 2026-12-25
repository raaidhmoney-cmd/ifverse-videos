from fxlib import *
T=slow(); N=len(T); VT=lambda t:next((i for i,v in enumerate(T) if v>=t-1e-9),N); EV={k:VT(v) for k,v in TH.items()}
NGR=('smash','ball')
def low(F_,t): p=F_.at(t); return (float(p[:,0].mean()),-10.)
c0B=lambda t:(lambda q:(float(q[0,0]),float(q[0,1])))(B.at(t))
AH=lambda t:jp(A,t,'head')
KB=jp(B,3.06,KF); SM=(jp(A,5.34,'head')[0]+10,jp(A,5.34,'head')[1]-40); BIG=(ARM[3][5]-60,ARM[3][6]); LANDB=(hx(B,5.98),-8.); FAL=(jp(A,5.98,'head')[0],-8.)
HITS=[('p1',(ARM[0][5]-8,ARM[0][6]),.9,'G'),('p2',(ARM[1][5]-8,ARM[1][6]),1.,'G'),('drop',(ARM[2][5]-20,-14.),1.1,'V'),('sl1',low(B,2.46),1.5,'V'),('kb',(KB[0]-14,KB[1]),1.5,'G'),('sl2',(hx(B,4.02),-20.),1.7,'V'),('smash',SM,2.2,'G'),('r1',(jp(A,8.30,'chest')[0]+30,jp(A,8.30,'chest')[1]-10),1.1,'S'),('r2',(jp(A,8.55,'chest')[0]+30,jp(A,8.55,'chest')[1]-30),1.2,'S'),
 ('b1',(BP[3][1]-50,BP[3][2]),1.1,'G'),('b2',(BP[6][1]+40,BP[6][2]),1.15,'G'),('b3',(BP[9][1]-30,BP[9][2]+50),1.2,'G'),('j1',(jp(A,11.62,'haR')[0]+26,jp(A,11.62,'haR')[1]),1.,'V'),('j2',(jp(A,11.94,'haR')[0]+26,jp(A,11.94,'haR')[1]),1.1,'V'),('kick',(max(jp(A,12.30,'ftL')[0],jp(A,12.30,'ftR')[0])+22,min(jp(A,12.30,'ftL')[1],jp(A,12.30,'ftR')[1])),1.5,'V'),('ball',BIG,3.,'G')]
CRS=[('drop',(ARM[2][5]-20,-8.),.55,5),('sl1',low(B,2.46),1.,15),('sl2',(hx(B,4.02),-8.),1.4,25),('fall',FAL,1.,35),('landb',LANDB,.5,45)]
SHK=dict(p1=14,p2=16,drop=20,sl1=42,kb=34,sl2=50,smash=60,fall=40,r1=20,r2=22,b1=22,b2=24,b3=28,zero=26,j1=18,j2=20,kick=34,rel=40,ball=90)
sB=lambda t:float(np.interp(t,[a for a,_ in B.lift],[b for _,b in B.lift]))
aS=lambda t: lerp(1,.05,smooth(14.92,15.85,t)**.8)
# ---------------- camera
_g=np.arange(0,17.2,1/60.); _c=[]
for t in _g:
    pa,pb=A.at(t)[:,:2],B.at(t)[:,:2]; P_=[]
    if t<14.98: P_.append(pa)
    if ballk(t)>.5 and t<12: c=ballp(t); P_.append(np.array([[c[0]-90,max(-760,c[1]-90)],[c[0]+90,min(0,c[1]+90)]]))
    elif not 4.34<t<5.22: P_.append(pb)
    else: P_.append(np.array([[pb[0,0],-300]]))
    q=arm(t)
    if q and q[4]>1: P_.append(np.array([[lerp(pb[0,0],q[1],q[3])-90*q[4]/5,q[2]-130]]))
    if t>14.98: P_=[pb,np.array([[pb[0,0]-740,-300]])]
    q=np.vstack(P_); x0,x1,y0=q[:,0].min()-84,q[:,0].max()+84,q[:,1].min()-60; x1=max(x1,x0+560); _c.append(((x0+x1)/2,min(1.62,1080/(x1-x0),1060/max(300,-y0))))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_c=np.stack([_gf(_c[:,0],7,mode='nearest'),_gf(_c[:,1],8,mode='nearest')],1); CX=lambda t:np.interp(t,_g,_c[:,0]); CZ=lambda t:np.interp(t,_g,_c[:,1])
PUSH=[(-3.,.86,1.0,1.10,1.28,1.24,(hx(A,1.)+170,0)),(3.5,2.36,2.46,2.56,2.72,1.16,low(B,2.46)),(-3.,2.94,3.05,3.10,3.4,1.18,KB),(4.,3.92,4.02,4.24,4.32,1.28,(hx(B,4.02)-60,0)),(-4.,5.22,5.33,5.42,5.7,1.20,SM),(3.,8.0,8.05,8.10,8.3,1.05,(hx(B,8.05),0)),(-3.,11.5,11.62,11.95,12.1,1.14,(hx(A,11.7)+110,0)),(4.,12.2,12.30,12.38,12.6,1.18,(hx(A,12.3)+120,0)),(-3.5,13.6,14.45,14.56,14.68,1.42,(hx(B,14.3)-90,0)),(3.5,14.7,14.79,14.90,15.1,1.10,(BIG[0]+140,0))]
camy=lambda t: 210*smooth(5.0,5.3,t)*(1-smooth(5.5,5.8,t))+190*smooth(13.6,14.45,t)*(1-smooth(14.56,14.7,t))
def cam(t,f):
    x,z=float(CX(t)),float(CZ(t)); sx=sy=ro=0.; ro+=1.1*math.sin(t*1.1)
    for k,a in SHK.items():
        d=(f-EV[k])/60.
        if 0<=d<.7: e=a*math.exp(-d/.13); sx+=e*math.sin(d*95+len(k)); sy+=e*math.cos(d*83); ro+=e*.035*math.sin(d*70)
        if 0<=d<.5 and k in('p1','p2','kb','smash','j1','j2','kick'): z*=1+.055*math.exp(-d/.10)*(a/30)
    if 13.1<t<14.55: g=((t-13.1)/1.45)**2*7; sx+=g*math.sin(f*2.1); sy+=g*math.cos(f*2.7)
    for c0,a0,a1,b0,b1,g,(px,py) in PUSH:
        q=smooth(a0,a1,t)*(1-smooth(b0,b1,t))
        if q>0: x=lerp(x,px,q*.75); z*=1+(g-1)*q; ro+=q*c0
    return x,-262.,z,sx,sy,ro
# ---------------- stones
RK=[(7.72,8.05,8.30,1.35,(hx(A,7.4)+250,-470)),(7.97,8.29,8.55,1.55,(hx(A,7.4)+420,-330))]
def rockp(i,t):
    a,b,c,s,h=RK[i]; r0=(h[0]+60,-10.)
    if t<7.10 or t>c: return None
    if t<a: u=ease(clamp((t-7.12-.05*i)/.30),'back') if t>7.12+.05*i else 0; return (lerp(r0[0],h[0],u),lerp(r0[1]+40,h[1],u)+8*math.sin(t*9+i)),s
    be=(hx(B,b)-74,-235.); u=(t-a)/(b-a)
    if t<b: return (lerp(h[0],be[0],u**1.6),lerp(h[1],be[1],u**1.6)),s
    e=HITS[[k for k,*_ in HITS].index('r%d'%(i+1))][1]; u=(t-b)/(c-b); return (lerp(be[0],e[0]+20,u),lerp(be[1],e[1],u)-60*u*(1-u)*4*.4),s
_r=np.random.RandomState(4); NF=22; FX=_r.uniform(-560,760,NF)+hx(A,10.3)+120; FH=_r.uniform(120,900,NF); FS=_r.uniform(.28,.72,NF); FP_=_r.uniform(0,6.28,NF); FW=_r.uniform(-1.6,1.6,(NF,3)); CC=c0B(14.0); FV=np.stack([np.cos(FP_)*_r.uniform(500,1500,NF),-np.abs(np.sin(FP_))*_r.uniform(300,1300,NF)],1)
def stonep(i,t):
    if t<10.25: return None
    u=smooth(10.25+.02*(i%7),11.3+.02*(i%7),t); y=-(FH[i]*u)+18*math.sin(t*1.7+FP_[i])*u; x=FX[i]+30*math.sin(t*.8+FP_[i])*u; k=smooth(13.05+.02*(i%5),13.9,t)
    c=c0B(min(t,14.5)); th=FP_[i]+(t-13.)*(3+1.6*(t-13.)); R_=lerp(330,185,smooth(13.4,14.5,t))*(.8+.4*(i%3)/2); ox,oy=c[0]+math.cos(th)*R_,c[1]+math.sin(th)*R_*.62
    x,y=lerp(x,ox,k),lerp(y,oy,k)
    if t>14.55:
        d=t-14.55; p0=stonep(i,14.549)[0]; x=p0[0]+FV[i,0]*(1-math.exp(-2*d))/2*1.6; y=p0[1]+FV[i,1]*d+1500*d*d; y=min(y,-10*FS[i]-4)
    return (x,y),math.sin(th) if k>.5 and t<14.55 else (.5 if i%2 else -.5)
def objs(t):
    o=[]
    for i in range(2):
        q=rockp(i,t)
        if q: o+=rock(q[0],q[1],(t*3+i,t*2.2,t*4*(1 if t<RK[i][1] else -1)),40)
    for i in range(NF):
        q=stonep(i,t)
        if q: a=min(t,15.6)+FP_[i]; o+=rock(q[0],FS[i]*min(1,(t-10.2)*6),(a*FW[i,0],a*FW[i,1],a*FW[i,2]),70*q[1])
    return o
# ---------------- gravity, seen
def chev(cv,x,y,s,a,c,al,w=9): cv.save(); cv.translate(x,y); cv.rotate(a); cv.drawPath(path_of([(-s,-s*.55),(0,s*.45),(s,-s*.55)]),stroke(c,w,al)); cv.restore()
def column(cv,x,t,k,hw=150,up=False):
    if k<=0: return
    q=skia.Paint(AntiAlias=True); q.setShader(skia.GradientShader.MakeLinear([skia.Point(x-hw,0),skia.Point(x+hw,0)],[C(VIO,0),C(VIO,120*k),C(VIO,120*k),C(VIO,0)],[0,.25,.75,1])); cv.drawRect(skia.Rect.MakeLTRB(x-hw,-1700,x+hw,0),q); r=rnd(8)
    for i in range(20): xx=x+r.uniform(-hw,hw)*.95; sp=r.uniform(3800,6200); L=r.uniform(120,360); y=((t*sp+r.uniform(0,2000))%2000)-1800; y=-1700-y if up else y; y=min(0,y); cv.drawLine(xx,y,xx,min(0,y+L),stroke(mix(VIO,(230,210,255),r.random()),r.uniform(3,8),220*k))
    for i in range(4): y=((t*3000+i*450)%1800)-1700; chev(cv,x,y if not up else -1700-y,46,0 if not up else 180,(255,255,255),235*k,13)
    for i in range(3): u=(t*3+i/3)%1; cv.drawOval(skia.Rect.MakeLTRB(x-hw*(.5+1.6*u),-22*(.5+1.6*u),x+hw*(.5+1.6*u),22*(.5+1.6*u)),stroke(VIO,8*(1-u)+1,220*k*(1-u)))
def hud(cv,t,f):
    def lev(ks):
        v=g=1.
        for tm,dv in ks:
            if t>=tm: v-=dv; g-=dv*smooth(tm+.25,tm+.6,t)
        return v,g
    a,ag=lev([(.12,.05),(.52,.05),(3.06,.15),(5.34,.22),(8.30,.06),(8.55,.07),(9.10,.06),(9.50,.06),(9.90,.07),(14.80,.30)]); b,bg=lev([(1.34,.05),(2.46,.09),(4.02,.11),(11.62,.10),(11.94,.10),(12.30,.17)]); dr=.31*clamp((t-13.15)/1.35); b-=dr; bg-=dr
    wob=0
    for k,q in(('sl1',1),('sl2',1.3),('j1',.6),('j2',.6),('kick',.9),('rel',1.2)):
        d=(f-EV[k])/60
        if 0<=d<.9: wob+=q*.5*math.exp(-d/.22)*math.sin(d*38)
    hv=(smooth(2.3,2.46,t)*(1-smooth(2.5,2.6,t))+smooth(3.95,4.02,t)*(1-smooth(4.26,4.34,t)))
    bar(cv,40,470,150,max(a,.0),max(ag,.0),(126,52,240),False,0); bar(cv,610,1040,150,max(.03,b),max(.03,bg),(48,196,60),True,wob+.35*hv)
    text(cv,'GRAVITY',138,212,40,(116,44,230),(255,255,255)); text(cv,'RUBBER',955,212,40,(36,168,50),(255,255,255))
def frame(surf,f):
    t=T[f]; cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,f); a,b=A.at(t),B.at(t); neg=any(EV[k]<=f<EV[k]+(3 if k=='smash' else 4) for k in NGR); FY=1325+camy(t); tr=(540+sx,FY+sy,math.radians(ro),z,x); bk=ballk(t)
    cv.clear(skia.ColorWHITE if not neg else C((14,10,24)))
    if not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,860),1250,[C((255,255,255)),C((253,253,255)),C((238,240,245))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,H)],[C((226,229,236)),C((252,252,254))])); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.translate(-540-sx,-FY-sy); cv.drawRect(skia.Rect.MakeLTRB(-300,FY+sy,W+300,H+400),p); cv.restore()
    def world(c): c.translate(540+sx,FY+sy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    vx=(cam(min(16.7,t+.02),f)[0]-x)/.02; k=clamp((abs(vx)-900)/1600)*.7
    if k>.03 and not neg:
        r=rnd(int(f//2))
        for _ in range(26): yy=r.uniform(330,1330); L=r.uniform(200,800); xx=r.uniform(-300,1100); cv.drawLine(xx,yy,xx+L,yy,stroke((120,124,140),r.uniform(2,7),60*k*r.uniform(.4,1)))
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,1500))
    lift=smooth(1.76,1.9,t)*(1-smooth(2.28,2.36,t)); catch=smooth(.96,1.02,t)*(1-smooth(1.55,1.75,t)); zero=smooth(10.2,10.4,t)*(1-smooth(12.7,13.0,t)); cr=smooth(12.95,13.2,t)*(1-smooth(14.53,14.56,t)); rk=smooth(7.08,7.2,t)*(1-smooth(8.0,8.1,t)); opn=max(lift,catch,rk)
    bc=c0B(t) if not(bk>.5 and t<12) else ballp(t)
    column(w,bc[0],t,smooth(2.34,2.40,t)*(1-smooth(2.50,2.58,t))); column(w,bc[0],t,smooth(3.96,4.01,t)*(1-smooth(4.20,4.30,t)),190); column(w,ARM[2][5],t,smooth(1.12,1.2,t)*(1-smooth(1.40,1.5,t)),90)
    if opn>0: hp=jp(A,t,'haL'); radial(w,hp[0]+20,hp[1],300,[C(VIO,130*opn),C(VIO,50*opn),C(VIO,0)],[0,.45,1]); field(w,hp,t,opn*.8)
    if lift>0: lines(w,jp(A,t,'haL'),bc,t,lift); radial(w,*bc,260,[C(VIO,120*lift),C(VIO,0)],[0,1])
    if zero>0:
        r=rnd(3)
        for i in range(16): xx=x+r.uniform(-620,620)/z*1.0; sp=r.uniform(260,520); yy=-((t*sp+r.uniform(0,1300))%1300); chev(w,xx,yy,r.uniform(16,30),180,mix(VIO,BLU,r.random()),120*zero*math.sin(-yy/1300*math.pi),6)
        for n in('haL','haR'):
            if t<11.1: radial(w,*jp(A,t,n),130,[C(VIO,190*zero),C(VIO,0)],[0,1])
    d=t-10.25
    if 0<=d<.9: 
        for q_ in(0,.08): ring(w,(hx(A,10.25),-300),d-q_,1500,VIO,34,.8)
    if cr>0:
        g=smooth(13.1,14.5,t); radial(w,*bc,520,[C((255,255,255),230*cr*g),C(VIO,(110+90*g)*cr),C(VIO,40*cr),C(VIO,0)],[0,.22,.55,1])
        for i in range(7): u=(t*(1.3+1.2*g)+i/7)%1; w.drawCircle(*bc,lerp(620,60+40*(1-g),u),stroke(mix(BLU,VIO,u),3+9*u,230*cr*math.sin(u*math.pi)))
        for i in range(12): an=i*math.pi/6+t*.5; u=(t*2.2+(i%3)/3)%1; R_=lerp(420,130,u); chev(w,bc[0]+math.cos(an)*R_,bc[1]+math.sin(an)*R_,26,math.degrees(an)+90,VIO,230*cr*math.sin(u*math.pi),9)
        for n in('haL','haR'): radial(w,*jp(A,t,n),150,[C(VIO,200*cr),C(VIO,0)],[0,1])
    for F_,c in((A,(150,90,255)),(B,(80,220,90))):
        if F_ is B and bk>.3: continue
        if F_ is A and t>14.9: continue
        for n in('haL','haR'): trail(w,F_,t,n,c,38)
        for n in('ftL','ftR'): trail(w,F_,t,n,c,42)
    if 2.36<t<2.5 or 2.6<t<3.04 or 4.32<t<4.8 or 5.0<t<5.34 or 5.5<t<5.95:
        for q_ in('head','hip'): trail(w,B,t,q_,(80,220,90),84,190,.10)
    if 5.4<t<5.95:
        for q_ in('head','hip','ftL'): trail(w,A,t,q_,(150,90,255),64,170,.11)
    if bk>.5 and t<10.3:
        for i in range(14,0,-1):
            tq=t-i*.011
            if tq>8.62: q_=ballp(tq); w.drawCircle(*q_,74*(1-i/17),fill(GRN,95*(1-i/15)))
    if 14.84<t<15.9:
        q0=c0A=jp(A,t,'hip')
        for i in range(12): tq=max(14.82,t-.018*i); q_=jp(A,tq,'hip'); w.drawCircle(*q_,46*aS(tq)*(1-i/13),fill((150,90,255),110*(1-i/12)))
    back=R1_.finishRecordingAsPicture()
    La=[]
    if opn>0: La.append((jp(A,t,'haL')[0]+40,jp(A,t,'haL')[1],150,.45*opn,.2*opn,1.*opn,170))
    if cr>0: g=.6+.7*smooth(13.1,14.5,t); La.append((bc[0],bc[1],150,.55*g*cr,.3*g*cr,1.2*g*cr,260))
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]
        if 0<=n_<12: e=1.4*s_*math.exp(-n_/4.); La.append((p_[0],p_[1],90,1.0*e,.85*e,.6*e,120*s_**.5))
    Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0)
    def lay(P_,piv=None,sc=(1,1),al=1.):
        if not P_ or al<=0: return
        r_=render(P_,tr,La)
        if r_ is None: return
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum((hi*.92).astype(np.uint8),a_); M_[...,1]=np.minimum((hi*.96).astype(np.uint8),a_); M_[...,2]=np.minimum(hi,a_)
        c_.save()
        if piv: X=(piv[0]-x)*z; Y=piv[1]*z; ca,sa=math.cos(tr[2]),math.sin(tr[2]); px,py=tr[0]+X*ca-Y*sa,tr[1]+X*sa+Y*ca; c_.translate(px,py); c_.scale(*sc); c_.translate(-px,-py)
        pq=skia.Paint(FilterQuality=skia.kMedium_FilterQuality) if 0 else skia.Paint(); c_.drawImage(img(M_),r_[1],r_[2],skia.SamplingOptions(skia.FilterMode.kLinear),pq); c_.restore()
    O=objs(t); lay(body(a,'M',1,opn),jp(A,t,'hip'),(aS(t),)*2) if t<15.86 else None
    if bk<1: s_=sq(t); g=smooth(40,200,sB(t)); q=1-bk; pv=(float(b[0,0]),float(b[0,1])*max(g,1 if bk>0 else 0)); lay(body(b,'S',-1,0,arm(t)),pv,(s_[0]*max(.05,q),s_[1]*max(.05,q)))
    if bk>0:
        if t<12:
            v=(ballp(t+.004)[0]-ballp(t-.004)[0],ballp(t+.004)[1]-ballp(t-.004)[1]); lay(ballform(ballp(t),78*bk,-t*16 if t<10.25 else -10.25*16-(t-10.25)*3),None)
        else:
            sh_=smooth(13.4,14.5,t); lay(ballform((bc[0]+5*sh_*math.sin(f*2.9),bc[1]+5*sh_*math.cos(f*2.3)),ballR(t)*(1+.05*sh_*math.sin(f*1.7))*bk,.2*math.sin(f*.9)*sh_,sh_),None)
    lay(O); met_=Lm.makeImageSnapshot()
    R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,1500)); r=rnd(f//2)
    if not neg:
        BW,BV=(240,230,255),(110,40,240)
        if opn>.3:
            hp=jp(A,t,'haL')
            for i in range(3): bolt(w,(hp[0]+r.gauss(0,40),hp[1]+r.gauss(0,40)),(hp[0]+r.gauss(20,60),hp[1]+r.gauss(0,60)),f//2*7+i,4,1,BW,BV)
            if catch>.5 and t<1.2: q=arm(t); g_=(lerp(jp(B,t,'haR')[0],q[1],q[3]),lerp(jp(B,t,'haR')[1],q[2],q[3])) if q else None; radial(w,*g_,120,[C((255,255,255),120),C(VIO,120),C(VIO,0)],[0,.4,1]) if g_ else None
        for i in range(2):
            q=rockp(i,t)
            if q and t<RK[i][0]: radial(w,*q[0],110,[C(VIO,0),C(VIO,120),C(VIO,0)],[0,.6,1])
        if cr>.3:
            for n in('haL','haR'): bolt(w,jp(A,t,n),(bc[0]+r.gauss(0,30),bc[1]+r.gauss(0,30)),f//2*3+ord(n[-1]),5,1,BW,BV)
            for i in range(3): a1=r.uniform(0,6.28); bolt(w,(bc[0]+math.cos(a1)*230,bc[1]+math.sin(a1)*230),(bc[0]+math.cos(a1)*50,bc[1]+math.sin(a1)*50),f//2*11+i,4,1,BW,BV)
    d=t-14.55
    if d>=0: ring(w,c0B(14.5),d,900,GRN,30,.4); ring(w,c0B(14.5),d-.04,1200,VIO,16,.5)
    if 0<=d<.25: radial(w,*c0B(14.5),500,[C((255,255,255),255*(1-d/.25)),C((190,255,190),160*(1-d/.25)),C(GRN,0)],[0,.4,1])
    for t0,x_ in((4.32,hx(B,4.32)),(5.98,LANDB[0]),(6.74,hx(B,6.74)),(7.34,hx(B,7.34)),(8.70,BP[1][1]),(9.28,BP[4][1]),(15.16,hx(B,15.2)),(16.34,hx(B,16.34))):
        d=t-t0
        if 0<=d<.6: puffs(w,(x_,-5),d,int(t0*100),8,46,0,.6,(178,174,176),240,140)
    if 3.08<t<4.0:
        for q in range(7):
            t0=3.09+q*.06
            if t>t0: p_=jp(A,t0,'toR'); puffs(w,(p_[0],-6),t-t0,200+q,3,46,-90)
    for (tb,i) in((8.05,0),(8.29,1)):          # belly trampolines the stone back
        d=t-tb
        if 0<=d<.35: ring(w,(hx(B,tb)-50,-235),d,210,GRN,16,.3); ring(w,(hx(B,tb)-50,-235),d-.05,300,(255,206,40),9,.3)
    for tb,(bx,by) in((8.90,BP[2][1:]),(9.38,BP[5][1:]),(9.62,BP[7][1:]),(9.76,BP[8][1:]),(8.70,BP[1][1:]),(9.28,BP[4][1:])):
        d=t-tb
        if 0<=d<.3: ring(w,(bx,by),d,190,GRN,14,.28)
    for tq,hk in((8.30,'r1'),(8.55,'r2')):       # the stone breaks on him
        d=t-tq
        if 0<=d<.9:
            q=rnd(int(tq*100)); p0=[h for h in HITS if h[0]==hk][0][1]
            for i in range(16):
                vx_,vy_=q.gauss(-60,420),-q.uniform(100,900); s0=q.uniform(9,30); px,py=p0[0]+vx_*d,p0[1]+vy_*d+2200*d*d; rr=q.uniform(-600,600)*d; g0=q.randint(130,170)
                if py<-4: w.save(); w.translate(px,py); w.rotate(rr); w.drawPath(path_of([(-s0/2,-s0*.3),(s0*.1,-s0*.5),(s0/2,-s0*.1),(s0*.3,s0*.45),(-s0*.35,s0*.4)],True),fill((g0,g0,g0+10))); w.drawPath(path_of([(-s0/2,-s0*.3),(s0*.1,-s0*.5),(s0/2,-s0*.1),(s0*.3,s0*.45),(-s0*.35,s0*.4)],True),stroke(INK,2.5)); w.restore()
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]; d=t-TH[k_]
        if n_<0 or n_>50: continue
        pal=dict(G=[(70,225,80),(255,214,40),(190,255,150),(255,255,235)],V=[VIO,(200,150,255),BLU,(255,240,255)],S=[(170,168,176),(220,218,226),(255,200,90)])[kd]; dd=max(d,n_/60*.45); sd=sum(map(ord,k_)); c1,c2=dict(G=(GRN,(255,206,40)),V=(VIO,BLU),S=((80,80,92),(160,160,172)))[kd]
        sparks(w,p_,dd,sd,int(38*s_),pal,1500*s_**.6,.42*(1+.4*(s_>2)),1900,None,180,6.5*s_**.5); sparks(w,p_,dd,sd+9,int(24*s_),[(255,255,240)],1900*s_**.6,.24,900,None,180,4); ring(w,p_,n_/60,170*s_,c1,14*s_**.6); ring(w,p_,n_/60-.05,260*s_,c2,8,.42)
        if n_<12: g=math.exp(-n_/3.5); radial(w,*p_,190*s_**.7,[C((255,255,250),255*g),C(mix(c2,(255,255,255),.4),200*g),C(c1,70*g),C(c1,0)],[0,.22,.5,1])
        if n_<6 and not neg: r=rnd(sd+n_//2); sc_=s_*(.75+.25*min(1,n_/2))*(1-smooth(3,6,n_)*.5); burst(w,r,p_,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p_,110,13,r.uniform(0,28),sc_)
    TC=dict(TH,landb=5.98)
    for cn,CR_,cs,sd0 in CRS:
        d=t-TC[cn]
        if d<0 or d>2.2: continue
        r=rnd(sd0); fd_=1-smooth(1.5,2.2,d)
        for i in range(11):
            s0=r.choice((-1,1)); X=CR_[0]+s0*r.uniform(0,30); path=[(X,0)]
            for q in range(4): X+=s0*r.uniform(40,125)*cs*min(1,d/.07); path.append((X,r.uniform(3,26)*(1 if q%2 else .3)))
            w.drawPath(path_of(path),stroke(INK,5-i*.25,235*fd_))
        puffs(w,(CR_[0],-4),d,71+sd0,int((26 if cn[:2]!='sl' else 14)*cs),105*cs**.5,0,1.05,(176,172,172),(420 if cn[:2]!='sl' else 900)*cs**.6,155 if cn[:2]!='sl' else 105); r=rnd(sd0+4)
        for i in range(int(30*cs)):
            vx_,vy_=r.gauss(0,560)*cs**.5,-r.uniform(400,1500)*cs**.4; s0=r.uniform(7,24); px,py=CR_[0]+vx_*d,vy_*d+2300*d*d; ro_=r.uniform(-700,700)*d; g0=r.randint(120,170)
            if py<-2 and d<1: w.save(); w.translate(px,py-s0/2); w.rotate(ro_); w.drawRect(skia.Rect.MakeWH(s0,s0*.8),fill((g0,g0,g0+8))); w.drawRect(skia.Rect.MakeWH(s0,s0*.35),fill((g0+45,)*3)); w.drawRect(skia.Rect.MakeWH(s0,s0*.8),stroke(INK,2.5)); w.restore()
        ring(w,(CR_[0],-20),d,360*cs,(120,120,130),12,.4)
    d=t-15.84                                    # a twinkle where he disappears
    if 0<=d<.5:
        p0=jp(A,15.84,'hip'); g=math.sin(clamp(d/.5)*math.pi); radial(w,*p0,110*g+1,[C((255,255,255),255),C((190,150,255),160*g),C(VIO,0)],[0,.35,1])
        for an in(0,90,45,135): L=(150 if an%90==0 else 70)*g; w.save(); w.translate(*p0); w.rotate(an+d*60); w.drawPath(path_of([(-L,0),(0,-7*g),(L,0),(0,7*g)],True),fill(mix(VIO,(255,255,255),.35 if an%90 else .1),255*g)); w.restore()
    front=R2_.finishRecordingAsPicture()
    if not neg:
        ly=skia.Paint(); ly.setAlphaf(.30); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-540-sx,-FY-sy); cv.drawImage(met_,0,0); cv.restore(); cv.save(); world(cv); cv.scale(1,-1); cv.drawPicture(front); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,FY+sy+430)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        r=rnd(4); HC=SM if t<10 else BIG; c0=(540+(HC[0]-x)*z,FY+HC[1]*z)
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(c0[0]+math.cos(an)*r0,c0[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(c0[0]+math.cos(an-wd)*1700,c0[1]+math.sin(an-wd)*1700),(c0[0]+math.cos(an+wd)*1700,c0[1]+math.sin(an+wd)*1700)],True),fill((255,255,255)))
    cv.save(); world(cv)
    for hx_,low_,k_ in((float(a[0,0]),float(a[:,1].max()),1 if t<14.9 else 0),(bc[0],float(b[:,1].max()) if bk<.5 else bc[1]+70,1)):
        up=clamp(1-(-low_-20)/520)*k_; cv.save(); cv.translate(hx_,5); cv.scale(1,.11); radial(cv,0,0,165,[C((0,0,0),(110 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawLine(-5000,1,6000,1,stroke((150,154,166) if not neg else (255,255,255),2.5)); cv.drawPicture(back); cv.restore()
    cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    q_=f-EV['ball']-4
    if 0<=q_<12: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),230*(1-q_/12)**1.5))
    fl_=f-EV['smash']-3
    if 0<=fl_<6: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),120*(1-fl_/6)))
    hud(cv,t,f)
if __name__=='__main__':
    surf=skia.Surface(W,H)
    if sys.argv[1]=='s':
        fs=[int(v) if float(v)>=20 or v=='0' else VT(float(v)) for v in sys.argv[2].split(',')]; ims=[]
        for f in fs: frame(surf,min(N-1,f)); ims.append(surf.toarray()[...,:3][::2,::2].copy())
        import cv2
        ims=[cv2.resize(i,(360,640),interpolation=3) for i in ims]
        while len(ims)%7: ims.append(ims[0]*0)
        o=np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]); q=o if surf.toarray().shape[-1] and surf.imageInfo().colorType()==skia.kBGRA_8888_ColorType else o[...,::-1]; cv2.imwrite('/tmp/ref/d.jpg',o,[1,90]); print(N)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=(int(sys.argv[3]),min(N,int(sys.argv[4]))) if len(sys.argv)>3 else (0,N)
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); json.dump(dict(N=N,EV=EV,T=T),open('r4.json','w')); print('done',N)
