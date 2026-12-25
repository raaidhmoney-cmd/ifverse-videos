from met import *
T=slow(); N=len(T); rnd=random.Random
VT=lambda t:next((i for i,v in enumerate(T) if v>=t-1e-9),N)       # fight time -> first video frame
EV={k:VT(v) for k,v in TH.items()}
VIO=(240,44,70); BLU=(60,120,255)
def jp(F_,t,n): p=F_.at(t)[J[n]]; return (float(p[0]),float(p[1]))
def headc(F_,t): p=F_.at(t); n,h=p[J['neck']],p[J['head']]; d=math.hypot(h[0]-n[0],h[1]-n[1]) or 1; return (float(n[0]+(h[0]-n[0])/d*HR*1.02),float(n[1]+(h[1]-n[1])/d*HR*1.02))
def midp(a,b,u=.5): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
H1=midp(jp(A,.12,'haR'),jp(B,.12,'haL')); H2=midp(jp(A,.52,'haR'),jp(B,.52,'haL')); HK=jp(B,1.10,'ftR'); PALM=jp(A,2.52,'haL'); HS=jp(A,4.36,'ftL'); CR=(float(B.at(5.16)[J['head'],0]),-8.)
HITS=[('j1',H1,.75,'S'),('j2',H2,.8,'S'),('kick',(HK[0]-16,HK[1]),1.25,'R'),('ret',midp(jp(B,3.36,'chest'),jp(B,3.36,'haL')),1.15,'S'),('smash',(HS[0]+22,HS[1]),2.1,'V')]
# ---------------------------------------------------------------- steel blades
BP=[(-70,-560,-14),(6,-625,0),(84,-556,14)]; ST=[(150,-92,-4),(196,-12,0),(150,70,5)]
def blade(i,t):
    if t<1.60+i*.05 or t>TH['ret']+.0: return None
    g=ease(clamp((t-1.60-i*.05)/.20),'back'); c=headc(B,min(t,2.30)); ox,oy,_=BP[i]; p0=(c[0]+ox*1.0,-560+(oy+560)+10*math.sin(t*9+i)); a0=lerp(-90,180,smooth(1.86,2.12,t)); tg=(PALM[0]+ST[i][0],PALM[1]+ST[i][1]); t1=2.27+i*.03
    if t<t1: return p0,a0,g,0
    d=t-t1; k=1-math.exp(-d/.065); p=(lerp(p0[0],tg[0],k),lerp(p0[1],tg[1],k)); an=math.degrees(math.atan2(tg[1]-p0[1],tg[0]-p0[0])); an=lerp(an,180,smooth(.1,.3,d)); sp=math.exp(-d/.065)
    if t>2.50: q=smooth(2.5,2.7,t); p=(p[0]+math.sin(t*190+i*2)*3.2*q,p[1]+math.cos(t*170+i)*3.2*q)
    tu=smooth(TH['turn'],3.18,t); an=an+180*ease(tu) if tu>0 else an
    if t>TH['back']: b=B.at(3.36); e=(float(b[J['chest'],0])-20,float(b[J['chest'],1])+(i-1)*70); u=clamp((t-TH['back'])/(TH['ret']-TH['back'])); p=(lerp(p[0],e[0],u**1.4),lerp(p[1],e[1],u**1.4)); sp=.8
    return p,an,1,sp
def draw_blade(cv,p,an,g,sp=0,al=255):
    cv.save(); cv.translate(*p); cv.rotate(an); cv.scale(g,g)
    if sp>.06: 
        q=skia.Paint(AntiAlias=True); q.setShader(skia.GradientShader.MakeLinear([skia.Point(-60,0),skia.Point(-60-420*sp,0)],[C((120,150,190),150),C((120,150,190),0)])); cv.drawRect(skia.Rect.MakeLTRB(-60-420*sp,-13,-60,13),q)
    out=[(96,0),(48,-19),(-64,-15),(-64,15),(48,19)]; path=path_of(out,True); q=skia.Paint(AntiAlias=True); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-19),skia.Point(0,19)],[C((236,244,252),al),C((168,186,206),al),C((74,92,118),al),C((44,58,80),al)],[0,.48,.52,1])); cv.drawPath(path,q); cv.drawLine(-60,0,92,0,stroke((255,255,255),3,200*al/255)); cv.drawPath(path,stroke(INK,5,al)); cv.drawRect(skia.Rect.MakeLTRB(-76,-22,-60,22),fill((58,72,96),al)); cv.drawRect(skia.Rect.MakeLTRB(-76,-22,-60,22),stroke(INK,4,al)); cv.restore()
# ---------------------------------------------------------------- moving things as functions of time
def sparks(cv,p,d,seed,n,pal,sp=1500,life=.42,g=2300,ang=None,spread=180,w=7):
    r=rnd(seed)
    for _ in range(n):
        a=math.radians(r.uniform(0,360) if ang is None else ang+r.gauss(0,spread)); v=sp*r.uniform(.25,1); L=life*r.uniform(.5,1.1); k=5.; c=r.choice(pal); ww=w*r.uniform(.5,1.1)
        if d>=L or d<0: continue
        f=lambda q:(p[0]+math.cos(a)*v*(1-math.exp(-k*q))/k,min(-4,p[1]+math.sin(a)*v*(1-math.exp(-k*q))/k+g*q*q*.5)); x0,x1=f(max(0,d-.022)),f(d); u=d/L; cv.drawLine(*x0,*x1,stroke(c,ww*(1-u*.8),255*(1-u**3)))
def puffs(cv,p,d,seed,n,sz=60,dirx=0,life=.6,col=(176,170,166),spr=160,a=150):
    r=rnd(seed)
    for _ in range(n):
        L=life*r.uniform(.6,1.15); u=d/L
        if not 0<=u<1: 
            r.random(); r.random(); r.random(); continue
        vx=r.gauss(0,1)*spr+dirx*r.uniform(.3,1.1); vy=-r.uniform(10,150); q=sz*r.uniform(.5,1.2); k=(1-math.exp(-4*d))/4; x,y=p[0]+vx*k*3,p[1]-q*.35+vy*k; R=q*(.6+1.1*u); al=a*(1-u)**1.4; radial(cv,x,y,R,[C(col,al),C(col,al*.55),C(col,0)],[0,.55,1])
def field(cv,p,t,k,dirx=1):       # the pull of a magnet, seen
    for i in range(6):
        u=((t*2.6+i/6)%1); R=60+250*u; al=230*k*(1-u)*min(1,u*6); c=mix(VIO,BLU,u)
        for w_,a_ in((15,.22),(6,1.)): q=stroke(c,w_*(1-.4*u),al*a_); cv.drawArc(skia.Rect.MakeLTRB(p[0]-R*.62,p[1]-R,p[0]+R*.62,p[1]+R),-58 if dirx>0 else 122,116,False,q)
    radial(cv,p[0],p[1],130,[C((255,255,255),220*k),C(VIO,120*k),C(VIO,0)],[0,.3,1])
def lines(cv,a,b,t,k,seed=3):      # field lines from hand to body
    for i in range(7):
        s=(i-3)/3.; h=s*260; ph=(t*3.2+i*.37)%1; path=skia.Path(); path.moveTo(*b); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; path.cubicTo(b[0]-(b[0]-a[0])*.2,b[1]+h,a[0]+(b[0]-a[0])*.2,a[1]+h,*a); c=mix(VIO,BLU,abs(s)); q=stroke(c,5.5,190*k); q.setPathEffect(skia.DashPathEffect.Make([70,46],116*ph*-1 if 0 else 116*(1-ph))); cv.drawPath(path,stroke(c,14,34*k)); cv.drawPath(path,q)
def trail(cv,F_,t,n,col,w0,a0=150,back=.085):
    ps=[jp(F_,max(0,t-back*i/8),n) for i in range(9)]; L=sum(math.hypot(ps[i][0]-ps[i+1][0],ps[i][1]-ps[i+1][1]) for i in range(8)); k=clamp((L-70)/170)
    if k<=0: return
    pts=[ps[0]]
    for i in range(1,9):
        if math.hypot(ps[i][0]-pts[-1][0],ps[i][1]-pts[-1][1])>3: pts.append(ps[i])
    if len(pts)<3: return
    n_=len(pts); L_,R_=[],[]
    for i,q in enumerate(pts):
        u=pts[max(0,i-1)]; v=pts[min(n_-1,i+1)]; dx,dy=u[0]-v[0],u[1]-v[1]; m=math.hypot(dx,dy) or 1; wd=w0*.5*(1-i/(n_-1))**.7; L_.append((q[0]-dy/m*wd,q[1]+dx/m*wd)); R_.append((q[0]+dy/m*wd,q[1]-dx/m*wd))
    path=skia.Path(); path.moveTo(*L_[0]); 
    for i in range(1,n_-1): path.quadTo(*L_[i],(L_[i][0]+L_[i+1][0])/2,(L_[i][1]+L_[i+1][1])/2)
    path.lineTo(*pts[-1])
    for i in range(n_-2,0,-1): path.quadTo(*R_[i],(R_[i][0]+R_[i-1][0])/2,(R_[i][1]+R_[i-1][1])/2)
    path.lineTo(*R_[0]); path.close(); p=skia.Paint(AntiAlias=True); c0,c1=pts[0],pts[-1]; p.setShader(skia.GradientShader.MakeRadial(skia.Point(*c0),max(40,max(math.hypot(q[0]-c0[0],q[1]-c0[1]) for q in pts)),[C(col,min(255,a0*k*1.25)),C(col,a0*k*.5),C(col,0)],[0,.5,1])); cv.drawPath(path,p); cv.drawCircle(*c0,w0*.5,fill(col,a0*k*.8))
def ring(cv,p,d,R,c,w,life=.35):
    u=d/life
    if 0<=u<1: r=R*(1-(1-u)**3); cv.drawCircle(*p,r,stroke(c,w*(1-u)+1,220*(1-u)))
_g=np.arange(0,6.4,1/60.); _c=[]
for t in _g:
    pa,pb=A.at(t)[:,:2],B.at(t)[:,:2]; P_=[pa,pb]
    pass
    if t>4.72: P_=[pa,pb]
    q=np.vstack(P_); x0,x1,y0=q[:,0].min()-78,q[:,0].max()+78,q[:,1].min()-60; x1=max(x1,x0+560); _c.append(((x0+x1)/2,min(1.62,1080/(x1-x0),1010/max(300,-y0))))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_c=np.stack([_gf(_c[:,0],6,mode='nearest'),_gf(_c[:,1],7,mode='nearest')],1)
CX=lambda t:np.interp(t,_g,_c[:,0]); CZ=lambda t:np.interp(t,_g,_c[:,1]); CY=lambda t:-262.
PUSH=[(-3.,.98,1.09,1.14,1.42,1.16,HK),(3.5,2.40,2.54,2.78,3.10,1.22,(PALM[0]+130,0)),(-5.,4.16,4.35,4.46,4.72,1.30,HS)]
def cam(t,f):
    x,y,z=float(CX(t)),float(CY(t)),float(CZ(t)); sx=sy=ro=0.
    for k,a in(('j1',12),('j2',14),('kick',30),('ret',24),('smash',58),('crash',46)):
        d=(f-EV[k])/60.
        if 0<=d<.7: e=a*math.exp(-d/.13); sx+=e*math.sin(d*95+len(k)); sy+=e*math.cos(d*83); ro+=e*.035*math.sin(d*70)
        if 0<=d<.5 and k!='crash': z*=1+.055*math.exp(-d/.10)*(a/30)
    for c0,a0,a1,b0,b1,g,(px,py) in PUSH:      # quick push in, then out
        q=smooth(a0,a1,t)*(1-smooth(b0,b1,t))
        if q>0: x=lerp(x,px,q*.75); z*=1+(g-1)*q; ro+=q*c0
    return x,y,z,sx,sy,ro

# ---------------------------------------------------------------- loose metal: simulated once, then read back
KIND=['nut','bolt','gear','nut','bolt','nut','gear','bolt','nut','gear','bolt','nut','nut','gear','bolt','nut']; KM=['iron','cop','gold','sil','sil','iron','iron','gold','cop','cop','iron','sil','gold','gun','cop','iron']
NS=len(KIND); HZ=240; NT=int(6.4*HZ); _r=np.random.RandomState(12); SZ=_r.uniform(.72,1.2,NS); SP=np.zeros((NS+3,NT,2)); SA=np.zeros((NS+3,NT,3)); 
def _sim():
    b0=float(B.at(1.6)[0,0]); p=np.stack([b0+_r.uniform(-330,170,NS+3),np.full(NS+3,-9.)],1); v=np.zeros((NS+3,2)); an=_r.uniform(0,6.28,(NS+3,3)); fl=_r.uniform(-.25,.25,NS+3); w=_r.uniform(-1,1,(NS+3,3)); ph=_r.uniform(0,6.28,NS+3)
    ang=np.linspace(-2.75,-.30,NS); up=np.stack([b0+np.cos(ang)*_r.uniform(210,330,NS),-330+np.sin(ang)*_r.uniform(170,330,NS)],1); hold=np.stack([PALM[0]+_r.uniform(70,300,NS),PALM[1]+_r.uniform(-250,190,NS)],1)
    for n in range(NT):
        t=n/HZ; dt=1/HZ; tgt=None
        for i in range(NS+3):
            sw=i>=NS; q=None; k=0
            if sw and t<TH['ret']: bl=blade(i-NS,t); SP[i,n]=bl[0] if bl else (0,900); SA[i,n]=(0,0,math.radians(bl[1]) if bl else 0); p[i]=SP[i,n]; an[i]=SA[i,n]; continue
            if not sw:
                if 1.55+i*.012<t<2.27: q=up[i]+[0,12*math.sin(t*8+ph[i])]; k=26
                elif 2.27<=t<TH['back']: q=hold[i]+[math.sin(t*150+i)*2.5*(t>2.5),math.cos(t*170+i)*2.5*(t>2.5)]; k=34
                elif TH['back']<=t<TH['ret']: c=B.at(t)[J['chest']]; q=np.array([c[0]-10,c[1]+(i%5-2)*45]); k=38
            if 3.72+(i%7)*.03<t<4.36: c=A.at(t)[J['chest']]; th=ph[i]+t*7; q=np.array([c[0]+math.cos(th)*(150+i*7),c[1]-10+math.sin(th)*(120+i*6)]); k=15
            if abs(t-TH['ret'])<dt*.6: v[i]=[_r.uniform(-900,900),-_r.uniform(300,1400)]
            if abs(t-TH['smash'])<dt*.6: d=p[i]-np.array(HS); d/=np.linalg.norm(d)+1; v[i]=d*_r.uniform(900,2300)+[0,-350]
            if q is not None: v[i]+=((q-p[i])*k*k-2*k*.8*v[i])*dt
            else: v[i,1]+=2700*dt
            p[i]+=v[i]*dt; gnd=-9.
            if q is None and p[i,1]>gnd:
                p[i,1]=gnd; v[i,1]=-v[i,1]*.34 if v[i,1]>160 else 0; v[i,0]*=.72 if v[i,1] else math.exp(-9*dt)
            sp=np.linalg.norm(v[i]); rest=q is None and p[i,1]>gnd-1 and abs(v[i,1])<1
            if rest: tg=np.array([1.30,fl[i],0]) if not sw else np.array([0,0,round(an[i,2]/math.pi)*math.pi]); an[i]+=(tg-(an[i] if sw else np.array([an[i,0],an[i,1],0])))*min(1,14*dt)*np.array([1,1,1 if sw else 0]); an[i,2]+=v[i,0]/60*dt*(0 if sw else 1)
            else: an[i]+=w[i]*(1.2+sp*.011)*dt*(np.array([0,0,1.6]) if sw else 1)
            SP[i,n]=p[i]; SA[i,n]=an[i]
_sim()
def objs(t):
    n=min(NT-1,int(round(t*HZ))); o=[]
    for i in range(NS): o+=scrap(KIND[i],SP[i,n],SZ[i],SA[i,n],KM[i],-70 if i%3==0 else 62)
    for i in range(3):
        if t<TH['ret']: 
            bl=blade(i,t)
            if bl: o+=sword(bl[0],bl[1],max(.05,bl[2]),math.sin(t*9+i)*.5*(t<2.2),58+i*6)
        else: o+=sword(SP[NS+i,n],math.degrees(SA[NS+i,n,2]),1.,0,58)
    return o
def bar(cv,x0,x1,y,v,g,c,rev,bend):
    L=x1-x0; n=40; pts=[]; x,yy=(x1,y) if rev else (x0,y); s=-1 if rev else 1
    for i in range(n+1): pts.append((x,yy)); a=bend*(i/n)**1.3; x+=s*math.cos(a)*L/n; yy+=math.sin(a)*L/n
    def seg(u0,u1,w,col,dy=0,sh=None):
        i0,i1=u0*n,u1*n; q=[]; 
        for i in np.linspace(i0,i1,30): k=min(n-1,int(i)); f=i-k; q.append((pts[k][0]+(pts[k+1][0]-pts[k][0])*f,pts[k][1]+(pts[k+1][1]-pts[k][1])*f+dy))
        p=skia.Paint(AntiAlias=True,Color=C(col) if sh is None else C(col,sh)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); cv.drawPath(path_of(q),p)
    seg(0,1,54,(16,18,28)); seg(.008,.992,47,(74,82,108)); seg(.012,.988,42,(38,43,60),2); seg(.022,.978,31,(9,10,15)); o=lambda q:.026+q*.948
    # empties toward the middle of the screen
    if g>v: seg(o(0),o(g),25,(255,255,255))
    seg(o(0),o(v),25,mix(c,(0,0,0),.25)); seg(o(0),o(v),21,c); seg(o(0)+.008,o(v)-.008 if v>.05 else o(v),6,(255,255,255),-6,120)
def hud(cv,t,f):
    def lev(ks):
        v=g=1.
        for tm,dv in ks:
            if t>=tm: v-=dv; g-=dv*smooth(tm+.25,tm+.6,t)
        return max(.02,v),max(.02,g)
    a,ag=lev([(1.10,.17)]); b,bg=lev([(.12,.03),(.52,.03),(3.36,.16),(4.36,.42)]); k=smooth(2.5,2.62,t)*(1-smooth(3.2,3.3,t))*.55+smooth(3.74,3.95,t)*(1-ease(clamp((t-4.36)/.3),'back') if t>4.36 else 1)*1.0
    bar(cv,40,470,150,a,ag,(228,24,38),False,0); bar(cv,610,1040,150,b,bg,(66,150,232),True,-k*1.15*-1 if 0 else k*1.0+(.02*math.sin(t*90)*k))
    text(cv,'MAGNET',130,212,40,(228,24,38),(255,255,255)); text(cv,'STEEL',972,212,40,(84,112,150),(255,255,255))
def frame(surf,f):
    t=T[f]; cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,f); a,b=A.at(t),B.at(t); neg=EV['smash']<=f<EV['smash']+3; FY=1325; tr=(540+sx,FY+sy,math.radians(ro),z,x)
    cv.clear(skia.ColorWHITE if not neg else C((14,10,24)))
    if not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,860),1250,[C((255,255,255)),C((253,253,255)),C((238,240,245))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,H)],[C((226,229,236)),C((252,252,254))])); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.translate(-540-sx,-FY-sy); cv.drawRect(skia.Rect.MakeLTRB(-300,FY+sy,W+300,H+200),p); cv.restore()
    def world(c): c.translate(540+sx,FY+sy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    vx=(cam(min(6.0,t+.02),f)[0]-x)/.02; pull=smooth(3.72,3.9,t)*(1-smooth(4.33,4.40,t)); k=max(clamp((abs(vx)-700)/1600)*.8,pull*.8)
    if k>.03 and not neg:
        r=rnd(int(f//2))
        for _ in range(26): yy=r.uniform(330,1330); L=r.uniform(200,800); xx=r.uniform(-300,1100); cv.drawLine(xx,yy,xx+L,yy,stroke((120,124,140),r.uniform(2,7),60*k*r.uniform(.4,1)))
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-3000,-3000,4000,1500)); stop=smooth(2.40,2.52,t)*(1-smooth(3.22,3.34,t))
    if stop>0:
        hp=jp(A,t,'haL'); radial(w,hp[0]+40,hp[1],330,[C(VIO,90*stop),C(VIO,40*stop),C(VIO,0)],[0,.45,1]); field(w,hp,t,stop*.8); lines(w,hp,(hp[0]+520,hp[1]+30),t,stop*.7)
    if pull>0: radial(w,*jp(A,t,'chest'),330,[C(VIO,110*pull),C(VIO,0)],[0,1]); lines(w,jp(A,t,'chest'),(float(b[J['chest'],0]),float(b[J['chest'],1])),t,pull)
    for F_,c in((A,(255,90,70)),(B,(110,160,225))):
        for n in('haL','haR'): trail(w,F_,t,n,c,38)
        for n in('ftL','ftR'): trail(w,F_,t,n,c,42)
    if 4.05<t<4.52: trail(w,A,t,'ftL',VIO,78,235,.13); trail(w,A,t,'ftL',(255,255,255),30,235,.11)
    if 4.38<t<5.12:
        for q_ in('head','hip','ftL'): trail(w,B,t,q_,(130,170,220),70,170,.12)
    back=R1_.finishRecordingAsPicture()
    La=[]
    if stop>0: La.append((jp(A,t,'haL')[0]+40,jp(A,t,'haL')[1],150,1.0*stop,.12*stop,.2*stop,170))
    if pull>0: La.append((*jp(A,t,'chest'),170,1.*pull,.1*pull,.2*pull,200))
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]
        if 0<=n_<12: e=1.5*s_*math.exp(-n_/4.); La.append((p_[0],p_[1],90,1.0*e,.72*e,.35*e,120*s_**.5))
    r_=render(body(a,'M',1,stop)+body(b,'S',-1)+objs(t),tr,La); Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0)
    if r_ is not None:
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); al=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,al); M_[...,1]=np.minimum((hi*.86).astype(np.uint8),al); M_[...,2]=np.minimum((hi*.90).astype(np.uint8),al)
        c_.drawImage(img(M_),r_[1],r_[2])
    met_=Lm.makeImageSnapshot()
    R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-3000,-3000,4000,1500))
    if (stop>.3 or pull>.2) and not neg:
        r=rnd(f//2)
        for i in range(4): n1,n2=r.sample(['haL','haR','elL','chest','knL','head','shR'],2) if pull>.2 else('haL',r.choice(['elL','haL','elL'])); g=14 if pull>.2 else 46; bolt(w,(a[J[n1],0]+r.gauss(0,g),a[J[n1],1]+r.gauss(0,g)),(a[J[n2],0]+r.gauss(0,g),a[J[n2],1]+r.gauss(0,g)),f//2*7+i,4,1,(255,232,236),(236,30,64))
        n=min(NT-1,int(t*HZ))
        for i in range(NS+3):
            if (f//2+i)%5==0 and stop>.5: bolt(w,tuple(SP[i,n]),(jp(A,t,'haL')[0]+15,jp(A,t,'haL')[1]),f//2*5+i,3.4,0,(255,232,236),(236,30,64))
    if 1.55<t<2.0:
        g_=1-clamp((t-1.6)/.36); c=jp(B,t,'chest'); radial(w,*c,300,[C((120,200,255),150*g_),C((150,220,255),0)],[0,1]); ring(w,c,(t-1.58),420,(90,170,240),12,.36)
    if 3.76<t<4.34:
        for q in range(9):
            t0=3.76+q*.065
            if t>t0: p_=jp(B,t0,'toL'); puffs(w,(p_[0],-6),t-t0,300+q,3,44,120); sparks(w,(p_[0],-10),t-t0,340+q,9,[(255,196,60),(255,140,30),(255,236,170)],1100,.30,1400,-20,28,5)
    if 1.10<t<2.1:
        for q in range(7):
            t0=1.12+q*.05
            if t>t0: p_=jp(A,t0,'toR'); puffs(w,(p_[0],-6),t-t0,200+q,3,46,-90)
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]; d=t-TH[k_]
        if n_<0 or n_>50: continue
        pal=[(255,190,60),(255,140,30),(255,232,160)] if kd in'SR' else [VIO,(255,150,60),BLU,(255,220,140)]; dd=max(d,n_/60*.45); sd=sum(map(ord,k_))
        sparks(w,p_,dd,sd,int(40*s_),pal,1500*s_**.6,.42*(1+.4*(s_>2)),1900,None,180,6.5*s_**.5); sparks(w,p_,dd,sd+9,int(26*s_),[(255,255,240)],1900*s_**.6,.24,900,None,180,4)
        ring(w,p_,n_/60,170*s_,(60,60,70) if kd!='V' else VIO,14*s_**.6); ring(w,p_,n_/60-.05,260*s_,(150,150,165) if kd!='V' else BLU,8,.42)
        if n_<12: g=math.exp(-n_/3.5); radial(w,*p_,190*s_**.7,[C((255,255,250),255*g),C((255,206,96),200*g),C((255,130,40),70*g),C((255,130,40),0)],[0,.22,.5,1])
        if n_<6 and not neg:
            r=rnd(sd+n_//2); sc_=s_*(.75+.25*min(1,n_/2))*(1-smooth(3,6,n_)*.5); burst(w,r,p_,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p_,110,13,r.uniform(0,28),sc_)
    d=t-TH['crash']
    if d>=0:
        r=rnd(5)
        for i in range(11):
            s0=r.choice((-1,1)); X=CR[0]+s0*r.uniform(0,30); path=[(X,0)]
            for q in range(4): X+=s0*r.uniform(40,125)*min(1,d/.07); path.append((X,r.uniform(3,26)*(1 if q%2 else .3)))
            w.drawPath(path_of(path),stroke(INK,5-i*.25,235))
        puffs(w,(CR[0],-4),d,71,34,120,0,1.05,(172,166,164),420,185); sparks(w,(CR[0],-12),d,77,46,[(255,190,60),(255,140,30),(255,240,180)],1500,.5,2200,-90,60,6); r=rnd(9)
        for i in range(34):
            vx_,vy_=r.gauss(0,560),-r.uniform(400,1500); s0=r.uniform(7,24); px,py=CR[0]+vx_*d,vy_*d+2300*d*d; ro_=r.uniform(-700,700)*d; g0=r.randint(120,170)
            if py<-2 and d<1: w.save(); w.translate(px,py-s0/2); w.rotate(ro_); w.drawRect(skia.Rect.MakeWH(s0,s0*.8),fill((g0,g0,g0+8))); w.drawRect(skia.Rect.MakeWH(s0,s0*.35),fill((g0+45,)*3)); w.drawRect(skia.Rect.MakeWH(s0,s0*.8),stroke(INK,2.5)); w.restore()
        ring(w,(CR[0],-20),d,360,(120,120,130),12,.4)
    front=R2_.finishRecordingAsPicture()
    if not neg:      # glossy floor
        lay=skia.Paint(); lay.setAlphaf(.30); lay.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,lay); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-540-sx,-FY-sy); cv.drawImage(met_,0,0); cv.restore(); cv.save(); world(cv); cv.scale(1,-1); cv.drawPicture(front); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,FY+sy+430)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        r=rnd(4); c0=(540+(HS[0]-x)*z,FY+HS[1]*z)
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(c0[0]+math.cos(an)*r0,c0[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(c0[0]+math.cos(an-wd)*1700,c0[1]+math.sin(an-wd)*1700),(c0[0]+math.cos(an+wd)*1700,c0[1]+math.sin(an+wd)*1700)],True),fill((255,255,255)))
    cv.save(); world(cv)
    for F_,p_ in((A,a),(B,b)):
        hx=float(p_[0,0]); up=clamp(1-(-float(max(p_[J['toL'],1],p_[J['toR'],1],p_[J['head'],1]))-20)/420); cv.save(); cv.translate(hx,5); cv.scale(1,.11); radial(cv,0,0,165,[C((0,0,0),(110 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawLine(-4000,1,5000,1,stroke((150,154,166) if not neg else (255,255,255),2.5)); cv.drawPicture(back); cv.restore()
    cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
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
        p.stdin.close(); p.wait(); json.dump(dict(N=N,EV=EV,T=T),open('r1.json','w')); print('done',N)
