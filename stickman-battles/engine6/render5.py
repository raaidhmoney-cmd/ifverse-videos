from fxlib import *
T=slow(); N=len(T); VT=lambda t:next((i for i,v in enumerate(T) if v>=t-1e-9),N); EV={k:VT(v) for k,v in TH.items()}
LAS=(255,22,96); CYA=(70,205,255); GLS=(196,226,244)
def hl(t): return jp(A,t,'haL')
c0=lambda F_,t:(lambda q:(float(q[0,0]),float(q[0,1])))(F_.at(t))
def shp(t): p=jp(B,t,'haL'); return (p[0]-34,p[1]+6)     # shield in B's hand
SHA=lambda t: math.pi+(.0 if t<.9 else .55*math.exp(-abs(t-1.10)/.09)-.6*math.exp(-abs(t-1.35)/.09)+.28*math.exp(-abs(t-1.60)/.09))
HR_=(jp(A,.5,'chest')[0]+26,jp(A,.5,'chest')[1]-10)
KA=jp(B,3.45,KF1); SM=jp(B,6.35,HB); K2=jp(A,12.05,KF2); CUT=(CUTX-40,-300.)
BK=lambda t,dx=34,dy=0: (jp(B,t,'chest')[0]+dx,jp(B,t,'chest')[1]+dy)
FAL=(jp(A,6.95,'head')[0],-8.); FAL2=(jp(B,17.75,'head')[0],-8.); BB=(jp(B,16.84,'chest')[0]-20,jp(B,16.84,'chest')[1])
PH=[(p[2]-30,p[3]-(300 if p[3]>-300 else 230)) for p in PANES]
HITS=[('ref',HR_,1.1,'L'),('kick',(KA[0]-16,KA[1]),1.4,'C'),('smash',(SM[0]-18,SM[1]),2.2,'C'),('z1',BK(8.4),1.2,'L'),('z2',BK(9.4),1.3,'L'),('z3',BK(10.4),1.6,'L'),('j1',(jp(A,10.95,'haR')[0]+26,jp(A,10.95,'haR')[1]),1.05,'L'),('j2',(jp(A,11.5,'haR')[0]+26,jp(A,11.5,'haR')[1]),1.15,'L'),('k2',(K2[0]+22,K2[1]),1.6,'L'),('ball',BB,3.2,'L')]
SHK=dict(ref=20,d1=8,d2=8,d3=10,cut=24,kick=32,c1=20,c2=20,c3=24,smash=58,fall=38,z1=22,z2=24,z3=32,j1=18,j2=20,k2=36,dome=18,fire=34,ball=92,fall2=42)
CRS=[('fall',FAL,1.,35),('fall2',FAL2,1.,45)]
# ---------------- loose mirrors that guard him, then the ring of mirrors
XG=hx(B,8.3); GP=[(-185,-560),(205,-560),(250,-170),(-215,-120),(5,-720)]; GPW=[(XG+a,b) for a,b in GP]
P1=[0,1]; P2=[3,4,2]; P3=[3,0,4,1,2]
def path(k,t):
    if k==1: return [(hl(t)[0]+14,hl(t)[1])]+[GPW[i] for i in P1]+[BK(8.4)]
    if k==2: return [(hl(t)[0]+14,hl(t)[1])]+[GPW[i] for i in P2]+[BK(9.4)]
    return [(hl(t)[0]+14,hl(t)[1])]+[GPW[i] for i in P3]+[BK(10.4)]
def bis(p,q,r): a=np.array(p)-q; b=np.array(r)-q; v=a/np.linalg.norm(a)+b/np.linalg.norm(b); return math.atan2(v[1],v[0])
GA=[]
for i in range(5):
    k=[(7.2,.5+i)]
    for n,(P_,th) in enumerate(((P1,8.4),(P2,9.4),(P3,10.4))):
        if i in P_: pt=path(n+1,th-.05); j=P_.index(i)+1; k+=[(th-.42,None),(th-.30,bis(pt[j-1],np.array(pt[j]),pt[j+1])),(th+.16,bis(pt[j-1],np.array(pt[j]),pt[j+1]))]
    GA.append(k)
def gang(i,t):
    k=GA[i]; a=k[0][1]; last=(k[0][0],a)
    for (t0,_),(t1,v),(t2,_2) in zip(k[1::3],k[2::3],k[3::3]):
        idle=last[1]+(min(t,t0)-last[0])*.9
        if t<=t0: return idle
        v=v+2*math.pi*round((idle-v)/(2*math.pi))
        if t<=t2: return lerp(idle,v,smooth(t0,t1,t))
        last=(t2,v)
    return last[1]+(t-last[0])*.9
def gpos(i,t):
    u=ease(clamp((t-7.15-.06*i)/.32),'back'); x,y=GPW[i]; bx,by=c0(B,7.2); return (lerp(bx,x,u),lerp(by,y,u)+7*math.sin(t*3+i)*(1 if t<8.0 else 0)),u
ND=13; DC=(AXD+0.,-330.); DR=455.
DA=[math.radians(-28+236*i/(ND-1)) for i in range(ND)]; DPW=[(DC[0]+math.cos(a)*DR,min(-70.,DC[1]-math.sin(a)*DR)) for a in DA]
def dpos(i,t):
    q=[6,5,7,4,8,3,9,2,10,1,11,0,12].index(i); u=ease(clamp((t-12.60-.034*q)/.26),'back'); x,y=DPW[i]; ox,oy=DC[0]+(x-DC[0])*2.4,DC[1]+(y-DC[1])*2.4; return (lerp(ox,x,u),lerp(oy,y,u)),clamp(u*3)
def dph(i,t): return math.atan2(DC[1]-DPW[i][1],DC[0]-DPW[i][0])+.10*math.sin(t*2+i)*(1-smooth(15.2,15.35,t))
SEQ=[6]
for i in range(60): SEQ.append((SEQ[-1]+[5,4,6][i%3])%ND)
def bounces(t): u=clamp((t-15.30)/1.42); return 1+34*u**2.2
# ---------------- camera
_g=np.arange(0,19.4,1/60.); _c=[]
for t in _g:
    pa,pb=A.at(t)[:,:2],B.at(t)[:,:2]; P_=[pa]
    vis=not(2.12<t<2.70 or 4.05<t<5.86)
    if vis: P_.append(pb)
    if 1.8<t<2.8: P_.append(np.array([[CUTX+110,-480],[CUTX-110,0]]))
    for a0,b0,x0,y0,s0 in PANES:
        if a0-.1<t<b0+.12: P_.append(np.array([[x0-125*s0,y0-520*s0],[x0+125*s0,y0]]))
    if 7.3<t<10.5: P_.append(np.array([[x_+(80 if x_>XG else -80),y_-40] for x_,y_ in GPW]))
    if 12.55<t<16.95: P_.append(np.array([[x_+np.sign(x_-DC[0])*80,y_-60] for x_,y_ in DPW]))
    q=np.vstack(P_); x0,x1,y0=q[:,0].min()-70,q[:,0].max()+70,q[:,1].min()-50; x1=max(x1,x0+560); _c.append(((x0+x1)/2,min(1.62,1080/(x1-x0),1080/max(300,-y0))))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_c=np.stack([_gf(_c[:,0],7,mode='nearest'),_gf(_c[:,1],8,mode='nearest')],1); CX=lambda t:np.interp(t,_g,_c[:,0]); CZ=lambda t:np.interp(t,_g,_c[:,1])
PUSH=[(-2.,.30,.48,.60,.95,1.12,(HR_[0]+150,0)),(3.,.98,1.08,1.62,1.75,1.22,(shp(1.35)[0]-60,0)),(-4.,2.50,2.68,2.78,3.05,1.18,(CUTX-60,0)),(4.,3.32,3.44,3.52,3.8,1.20,KA),(-4.,6.18,6.34,6.44,6.75,1.22,SM),(3.,7.75,8.0,8.12,8.25,1.35,(hx(A,8.0)+190,0)),(-3.,11.35,11.48,11.95,12.02,1.10,(hx(A,11.5)+110,0)),(4.,12.0,12.05,12.14,12.4,1.18,(hx(A,12.05)+130,0)),(3.,14.2,15.1,15.29,15.36,1.75,(AXD,0)),(-6.,16.60,16.76,16.90,17.2,1.42,(BB[0]-70,0))]
camy=lambda t: 130*smooth(6.1,6.3,t)*(1-smooth(6.6,6.9,t))+60*smooth(14.2,15.1,t)*(1-smooth(15.29,15.36,t))
def cam(t,f):
    x,z=float(CX(t)),float(CZ(t)); sx=sy=ro=0.; ro+=1.3*math.sin(t*1.2); bt=(f/60./PB)%1; z*=1+(.014+.07*smooth(14.1,14.4,t)*(1-smooth(15.25,15.3,t)))*math.exp(-bt*PB/.08)
    for k,a in SHK.items():
        d=(f-EV[k])/60.
        if 0<=d<.7: e=a*math.exp(-d/.13); sx+=e*math.sin(d*95+len(k)); sy+=e*math.cos(d*83); ro+=e*.035*math.sin(d*70)
        if 0<=d<.5 and k in('ref','kick','smash','z1','z2','z3','j1','j2','k2'): z*=1+.055*math.exp(-d/.10)*(a/30)
    if 14.2<t<15.3: g=((t-14.2)/1.1)**2*6; sx+=g*math.sin(f*2.3); sy+=g*math.cos(f*2.9)
    if 15.3<t<16.85: g=((t-15.3)/1.55)**2*10; sx+=g*math.sin(f*2.1); sy+=g*math.cos(f*2.7)
    for c_,a0,a1,b0,b1,g,(px,py) in PUSH:
        q=smooth(a0,a1,t)*(1-smooth(b0,b1,t))
        if q>0: x=lerp(x,px,q*.75); z*=1+(g-1)*q; ro+=q*c_
    return x,-262.,z,sx,sy,ro
# ---------------- light
def beam(w,pts,W_,k=1.,col=LAS,seed=0,end=True):
    if len(pts)<2 or k<=0: return
    pa=path_of(pts); W_=W_*(1+.10*math.sin(seed*1.7)); 
    q=stroke(col,W_*4.2,70*k); q.setStrokeJoin(skia.Paint.kRound_Join); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,W_*1.1)); w.drawPath(pa,q)
    for m_,a_,cc in((2.1,150,col),(1.45,255,col),(1.0,255,mix(col,(255,255,255),.62)),(.62,255,(255,255,255))): q=stroke(cc,W_*m_,a_*k); q.setStrokeJoin(skia.Paint.kRound_Join); w.drawPath(pa,q)
    for p_ in(pts[1:] if end else pts[1:-1]): flare(w,p_,W_*5.5,k,col,seed)
def flare(w,p,R,k=1.,col=LAS,seed=0):
    radial(w,*p,R,[C((255,255,255),255*k),C(mix(col,(255,255,255),.5),220*k),C(col,110*k),C(col,0)],[0,.16,.42,1]); r=rnd(int(seed)*13+int(p[0]))
    for i in range(7): an=r.uniform(0,6.283); L=R*r.uniform(.7,1.7); w.save(); w.translate(*p); w.rotate(math.degrees(an)); w.drawPath(path_of([(0,-R*.05),(L,0),(0,R*.05)],True),fill(mix(col,(255,255,255),r.uniform(.2,.9)),230*k)); w.restore()
def cutpath(pts,u):        # first part of a polyline
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; S=sum(L)*u; o=[pts[0]]
    for a,b,l in zip(pts,pts[1:],L):
        if S<=l: o.append((a[0]+(b[0]-a[0])*S/l,a[1]+(b[1]-a[1])*S/l)); return o,False
        o.append(b); S-=l
    return o,True
def gleam(w,rect,t,seed,al=1.):
    x0,y0,x1,y1=rect; w.save(); w.clipRect(skia.Rect.MakeLTRB(*rect),True); u=((t*.55+seed*.37)%1.3); X=lerp(x0-260,x1+200,u)
    for dx,wd,a_ in((0,46,120),(70,16,90)): w.drawPath(path_of([(X+dx,y1),(X+dx+wd,y1),(X+dx+wd+170,y0),(X+dx+170,y0)],True),fill((255,255,255),a_*al))
    w.restore()
# ---------------- a pane that holds his picture
PW_,PH_=236.,520.; IZ=1.5; _pi={}
def paneimg(key,pose,s=1.):
    if key in _pi: return _pi[key]
    W2,H2=int(PW_*IZ),int(PH_*IZ); sf=skia.Surface(W2,H2); c=sf.getCanvas(); c.clear(0); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(W2,H2)],[C((214,236,250),235),C((244,251,255),225),C((186,218,240),235)],[0,.5,1])); c.drawRect(skia.Rect.MakeWH(W2,H2),p)
    q=pose.copy(); q[:,0]-=q[0,0]; q[:,1]-=float(q[:,1].max())+15.; r_=render(body(q,'S',-1),(W2/2,H2-6*IZ,0.,IZ*.99,0.))
    if r_: c.drawImage(img(r_[0]),r_[1],r_[2])
    _pi[key]=sf.makeImageSnapshot(); return _pi[key]
def draw_pane(w,x,y,s,t,key,pose,u=1.,frame_=1.):
    rc=skia.Rect.MakeLTRB(x-PW_/2*s*u,y-PH_*s,x+PW_/2*s*u,y); im=paneimg(key,pose); w.drawImageRect(im,rc,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint()); gleam(w,(rc.left(),rc.top(),rc.right(),rc.bottom()),t,x*.01)
    if frame_>0: w.drawRect(rc,stroke(INK,13*s,255*frame_)); w.drawRect(rc,stroke((150,182,206),8*s,255*frame_)); w.drawRect(rc,stroke((240,250,255),3*s,255*frame_))
def tri(seed,nx=4,ny=8):
    r=rnd(seed); G_=[[((i+(0 if i in(0,nx) else r.uniform(-.34,.34)))/nx,(j+(0 if j in(0,ny) else r.uniform(-.34,.34)))/ny) for i in range(nx+1)] for j in range(ny+1)]; o=[]
    for j in range(ny):
        for i in range(nx):
            a,b,c,d=G_[j][i],G_[j][i+1],G_[j+1][i+1],G_[j+1][i]; o+=[(a,b,c),(a,c,d)] if r.random()<.5 else [(a,b,d),(b,c,d)]
    return o
TRI={}
def shatter(w,key,pose,x,y,s,d,hp,seed,sp=1.):
    if d<0 or d>1.9: return
    if seed not in TRI: TRI[seed]=tri(seed)
    im=paneimg(key,pose); r=rnd(seed+5); al=255*(1-smooth(1.35,1.9,d))
    for a,b,c in TRI[seed]:
        P_=[(x+(u-.5)*PW_*s,y-PH_*s*(1-v)) for u,v in(a,b,c)]; cx,cy=sum(p[0] for p in P_)/3,sum(p[1] for p in P_)/3; dx,dy=cx-hp[0],cy-hp[1]; ds=math.hypot(dx,dy)+40; v0=sp*r.uniform(420,1150)*min(1.6,170/ds+.45); vx,vy=dx/ds*v0+r.uniform(-90,260)*sp,dy/ds*v0-r.uniform(60,420)*sp; w1,w2=r.uniform(-9,9),r.uniform(4,13); q=d*1.; X=cx+vx*(1-math.exp(-1.3*q))/1.3; Y=cy+vy*q+1500*q*q; fl=min(-7.,Y); land=Y>-7.
        w.save(); w.translate(X,fl); w.rotate(math.degrees(w1*min(q,.8))); w.scale(1 if land else math.cos(w2*q) or .05,.22 if land else 1); w.translate(-cx,-cy); pa=path_of(P_,True)
        m_=skia.Matrix(); m_.setScale(PW_*s/im.width(),PH_*s/im.height()); m_.postTranslate(x-PW_*s/2,y-PH_*s); pq=skia.Paint(AntiAlias=True); pq.setAlphaf(al/255); pq.setShader(im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear),m_)); w.drawPath(pa,pq); g=abs(math.sin(w2*q+cx)); w.drawPath(pa,fill((255,255,255),110*g**4*al/255)); w.drawPath(pa,stroke((70,96,120),2.2,al)); w.restore()
def chips(w,p,d,seed,n,sp=900,sz=26,life=1.5,up=250):
    if d<0 or d>life: return
    r=rnd(seed)
    for i in range(n):
        an=r.uniform(0,6.283); v0=sp*r.uniform(.2,1); s0=sz*r.uniform(.35,1.2); vx,vy=math.cos(an)*v0,math.sin(an)*v0-r.uniform(0,up); w1,w2=r.uniform(-600,600),r.uniform(4,15); X=p[0]+vx*(1-math.exp(-1.6*d))/1.6; Y=p[1]+vy*d+1500*d*d; land=Y>-5; Y=min(-5,Y); al=255*(1-smooth(life*.65,life,d)); g=abs(math.sin(w2*d+i))
        w.save(); w.translate(X,Y); w.rotate(w1*min(d,.8)); w.scale(1 if land else math.cos(w2*d) or .05,.25 if land else 1); pa=path_of([(-s0*.6,-s0*.4),(s0*.5,-s0*.6),(s0*r.uniform(.2,.7),s0*.6)],True); w.drawPath(pa,fill(mix((168,206,230),(255,255,255),g),al)); w.drawPath(pa,stroke((60,86,110),2,al)); w.restore()
        if g>.97 and not land: L=s0*1.1; w.drawPath(path_of([(X-L,Y),(X,Y-2.5),(X+L,Y),(X,Y+2.5)],True),fill((255,255,255),al)); w.drawPath(path_of([(X,Y-L),(X-2.5,Y),(X,Y+L),(X+2.5,Y)],True),fill((255,255,255),al))
def cracks(w,p,ph,k,seed,s=1.):
    if k<=0: return
    r=rnd(seed); tx,ty=-math.sin(ph),math.cos(ph); 
    for i in range(int(2+7*k)):
        a=r.uniform(-70,70)*s; x,y=p[0]+tx*a,p[1]+ty*a; pts=[(x,y)]
        for _ in range(3): x+=r.uniform(-24,24)*k; y+=r.uniform(-24,24)*k; pts.append((x,y))
        w.drawPath(path_of(pts),stroke((30,40,60),2.6,230*k)); w.drawPath(path_of(pts),stroke(LAS,1.6,200*k))
def hud(cv,t,f):
    def lev(ks):
        v=g=1.
        for tm,dv in ks:
            if t>=tm: v-=dv; g-=dv*smooth(tm+.25,tm+.6,t)
        return v,g
    a,ag=lev([(.50,.10),(3.45,.18),(6.35,.28),(6.95,.10)]); b,bg=lev([(8.40,.13),(9.40,.13),(10.40,.16),(10.95,.07),(11.50,.07),(12.05,.12),(16.85,.32)])
    bar(cv,40,470,150,a,ag,(244,20,92),False,0); bar(cv,610,1040,150,max(b,0),max(bg,0),(60,190,240),True,0)
    text(cv,'LASER',112,212,40,(236,16,86),(255,255,255)); text(cv,'MIRROR',955,212,40,(24,140,196),(255,255,255))
def focus(cv,cx,cy,k,seed,col=(20,18,30),n=54):
    if k<=.02: return
    r=rnd(seed)
    for i in range(n):
        an=r.uniform(0,6.283); r0=r.uniform(640,900)*(1.25-.35*k); wd=r.uniform(.006,.022)*k; p0=(cx+math.cos(an)*r0,cy+math.sin(an)*r0); cv.drawPath(path_of([p0,(cx+math.cos(an-wd)*1900,cy+math.sin(an-wd)*1900),(cx+math.cos(an+wd)*1900,cy+math.sin(an+wd)*1900)],True),fill(col,210*k))
HYP=[(k,p) for k,p,s_,_ in HITS if k in('ref','kick','smash','z3','k2','ball')]
NGR=('smash','ball')
def frame(surf,f):
    t=T[f]; cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,f); a,b=A.at(t),B.at(t); neg=any(EV[k]<=f<EV[k]+(3 if k=='smash' else 5) for k in NGR); FY=1325+camy(t); tr=(540+sx,FY+sy,math.radians(ro),z,x); ch=smooth(14.0,15.2,t)*(1-smooth(16.86,16.95,t)); webk=smooth(15.3,16.8,t)*(t<16.85)
    cv.clear(skia.ColorWHITE if not neg else C((14,10,24)))
    if not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,860),1250,[C((255,255,255)),C((253,253,255)),C((238,240,245))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,H)],[C((226,229,236)),C((252,252,254))])); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.translate(-540-sx,-FY-sy); cv.drawRect(skia.Rect.MakeLTRB(-300,FY+sy,W+300,H+400),p); cv.restore()
    def world(c): c.translate(540+sx,FY+sy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    vx=(cam(min(18.9,t+.02),f)[0]-x)/.02; k=clamp((abs(vx)-900)/1600)*.7
    if k>.03 and not neg:
        r=rnd(int(f//2))
        for _ in range(26): yy=r.uniform(330,1330); L=r.uniform(200,800); xx=r.uniform(-300,1100); cv.drawLine(xx,yy,xx+L,yy,stroke((120,124,140),r.uniform(2,7),60*k*r.uniform(.4,1)))
    ghost=B.at(2.11); showB=not(2.12<=t<2.70 or 4.08<=t<5.86); sB=1-smooth(3.92,4.08,t) if t<4.5 else 1; hand=(hl(t)[0]+14,hl(t)[1]); upH=jp(A,t,'haR') if jp(A,t,'haR')[1]<jp(A,t,'haL')[1] else jp(A,t,'haL')
    # ---- behind
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,1500))
    for F_,c in((A,(255,80,140)),(B,(120,200,240))):
        if F_ is B and (not showB or t<3.0): continue
        for n in('haL','haR'): trail(w,F_,t,n,c,38)
        for n in('ftL','ftR'): trail(w,F_,t,n,c,42)
    if 5.9<t<6.34:
        for q_ in('head','hip'): trail(w,B,t,q_,(120,200,240),80,190,.10)
    if 6.4<t<6.9:
        for q_ in('head','hip','ftL'): trail(w,A,t,q_,(255,80,140),64,170,.11)
    if 16.9<t<17.7:
        for q_ in('head','hip','ftL'): trail(w,B,t,q_,(120,200,240),64,170,.11)
    if ch>0:
        radial(w,*upH,460,[C((255,255,255),200*ch),C(LAS,130*ch),C(LAS,45*ch),C(LAS,0)],[0,.16,.5,1])
        if t<15.3:
            r=rnd(5)
            for i in range(46): u=(t*r.uniform(1.6,2.8)+r.random())%1; an=r.uniform(0,6.283); R_=lerp(430,30,u**.8); an+=u*1.1; w.drawCircle(upH[0]+math.cos(an)*R_,upH[1]+math.sin(an)*R_,r.uniform(3,9)*(1-u*.5),fill(mix(LAS,(255,190,215),r.random()),240*ch*min(1,u*5)))
            for i in range(3): u=(t*2.1+i/3)%1; w.drawCircle(*upH,lerp(330,24,u),stroke(LAS,3+7*u,220*ch*math.sin(u*math.pi)))
    if 12.9<t<13.6: ring(w,DC,t-12.95,700,CYA,16,.5)
    if 3.86<t<4.25: u=ease(clamp((t-3.86)/.1)); u*=1-smooth(4.12,4.24,t); hx_=hx(B,3.95); rc=skia.Rect.MakeLTRB(hx_-120*u,-520,hx_+120*u,0); w.drawRect(rc,fill((206,232,248),235)); gleam(w,(rc.left(),rc.top(),rc.right(),rc.bottom()),t*3,1); w.drawRect(rc,stroke(INK,12)); w.drawRect(rc,stroke((170,202,224),7))
    back=R1_.finishRecordingAsPicture()
    # ---- lights for the chrome
    La=[]
    def lit(p,k,R_=190): La.append((p[0],p[1],140,1.25*k,.10*k,.42*k,R_))
    if t<.75: lit(hand,.9*(1-smooth(.6,.75,t))); lit(shp(t),1.1*(1-smooth(.6,.75,t)))
    if 2.3<t<3.3: g=smooth(2.36,2.44,t)*(1-smooth(3.2,3.35,t)); lit((hand[0]+60,hand[1]),1.*g)
    if ch>0: lit(upH,1.1*ch,260)
    if webk>0: lit((DC[0]+520,DC[1]),1.*webk,320)
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]
        if 0<=n_<12: e=1.4*s_*math.exp(-n_/4.); lit(p_,e,130*s_**.5) if kd=='L' else La.append((p_[0],p_[1],100,.6*e,.95*e,1.2*e,120*s_**.5))
    Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0)
    def lay(P_,piv=None,sc=(1,1)):
        if not P_: return
        r_=render(P_,tr,La)
        if r_ is None: return
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.90).astype(np.uint8),a_); M_[...,2]=np.minimum((hi*.95).astype(np.uint8),a_)
        c_.save()
        if piv: X=(piv[0]-x)*z; Y=piv[1]*z; ca,sa=math.cos(tr[2]),math.sin(tr[2]); px,py=tr[0]+X*ca-Y*sa,tr[1]+X*sa+Y*ca; c_.translate(px,py); c_.scale(*sc); c_.translate(-px,-py)
        c_.drawImage(img(M_),r_[1],r_[2],skia.SamplingOptions(skia.FilterMode.kLinear)); c_.restore()
    O=[]
    if t<1.95: g=1-smooth(1.80,1.95,t); O+=panel(shp(t),SHA(t),.80*g+.01,26,.62) if g>.05 else []
    if 7.15<t<10.42:
        for i in range(5):
            p_,u=gpos(i,t)
            if u>.02: O+=panel(p_,gang(i,t),min(1,max(.05,u)),-60 if i in(1,4) else 40,.85)
    if 12.60<t<16.85:
        for i in range(ND):
            p_,u=dpos(i,t)
            if u>.02: O+=panel(p_,dph(i,t),1.0*max(.05,u),20,.80)
    # panes with his picture stand behind the fighter
    c_.save(); world(c_)
    if 2.12<=t<2.70: draw_pane(c_,CUTX,0,1.,t,'g',ghost,1.,.0) if t>2.67 else None
    for i,(a0,b0,px,py,s0) in enumerate(PANES):
        if a0<=t<b0 and not neg: u=ease(clamp((t-a0)/.16),'back'); draw_pane(c_,px,py,s0,t,i,B.at((4.4,5.2,6.0)[i]),max(.02,u))
    c_.restore()
    if 2.12<=t<=2.67: lay(body(ghost,'S',-1))
    if t<6.36: 
        if showB: lay(body(b,'S',-1),(float(b[0,0]),float(b[0,1])),(max(.02,sB),1))
        lay(body(a,'M',1,smooth(.0,.01,1) if t<1.7 or 4.4<t<6.34 else 0))
    else: lay(body(a,'M',1,1 if 7.7<t<9.6 or 10.1<t<10.6 or 15.28<t<17. else 0)); lay(body(b,'S',-1))
    lay(O); met_=Lm.makeImageSnapshot()
    # ---- in front
    bp_=(f/60./PB)%1
    R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,1500)); r=rnd(f//2)
    def shine(p,ph,s,a_=1.):
        n=(math.cos(ph),math.sin(ph)); tt=(-n[1],n[0]); q=lambda u,v:(p[0]+n[0]*u*s+tt[0]*v*s,p[1]+n[1]*u*s+tt[1]*v*s)
        for o,wd in((-34,9),(-16,4),(38,6)): w.drawLine(*q(-27,o-16),*q(29,o+16),stroke((255,255,255),wd*s,225*a_))
    if not neg:
        if t<1.8: shine(shp(t),SHA(t),.8)
        if 7.4<t<10.42: [shine(gpos(i,t)[0],gang(i,t),min(1,max(.05,gpos(i,t)[1]))) for i in range(5)]
        if 12.75<t<16.85: [shine(dpos(i,t)[0],dph(i,t),1.) for i in range(ND) if dpos(i,t)[1]>.9]
    if t<.66:                       # the first shot comes straight back
        k=1-smooth(.55,.66,t); s_=shp(t); beam(w,[hand,s_],15,k,LAS,f); u=clamp((t-.24)/.24)
        for i in range(5): an=math.pi+(-.95+.42*i)+.1*math.sin(t*20+i); L=lerp(90,340,abs(math.sin(i*2.3+t*3))); w.drawLine(*s_,s_[0]+math.cos(an)*L,s_[1]+math.sin(an)*L,stroke(mix(LAS,(255,200,220),.4),5,170*k*(1-u)))
        if u>0: beam(w,[s_,(lerp(s_[0],HR_[0],u),lerp(s_[1],HR_[1],u))],17,k,LAS,f+1)
    for dt_,(ox,oy) in((1.10,(-560,-900)),(1.35,(-420,250)),(1.60,(-900,-250))):       # short shots, each one turned away
        s_=shp(dt_); h0=(hl(dt_-.2)[0]+14,hl(dt_-.2)[1])
        if dt_-.24<t<dt_: u=(t-dt_+.24)/.24; p0=(lerp(h0[0],s_[0],u),lerp(h0[1],s_[1],u)); p1=(lerp(h0[0],s_[0],max(0,u-.32)),lerp(h0[1],s_[1],max(0,u-.32))); beam(w,[p1,p0],13,1,LAS,f,False); flare(w,h0,80,1-u,LAS,f)
        elif dt_<=t<dt_+.40:
            u=(t-dt_)/.34; e=(s_[0]+ox,s_[1]+oy); q=lambda v:(lerp(s_[0],e[0],v),lerp(s_[1],e[1],v)) if oy<0 else ((lerp(s_[0],e[0],v),lerp(s_[1],-6,v/.7)) if v<.7 else (lerp(s_[0],e[0],v),lerp(-6,-700,(v-.7)/.9))); beam(w,[q(max(0,u-.3)),q(u)],13,1-smooth(.8,1.15,u),LAS,f,False); flare(w,s_,150*(1-u)+1,1-clamp(u),LAS,f)
    if 2.34<t<3.38:                 # sword of light
        g=ease(clamp((t-2.36)/.08))*(1-smooth(3.2,3.36,t)); e_,h_=a[J['elL']],a[J['haL']]; an=math.atan2(h_[1]-e_[1],h_[0]-e_[0])-.35; h0=(float(h_[0])+math.cos(an)*16,float(h_[1])+math.sin(an)*16); beam(w,[h0,(h0[0]+math.cos(an)*225*g,h0[1]+math.sin(an)*225*g)],11,g,LAS,f,False)
        if 2.58<t<2.82:
            Q1,Q2=[],[]
            for i in range(26): tq=max(2.54,t-.006*i); q=A.at(tq); e_,h_=q[J['elL']],q[J['haL']]; an=math.atan2(h_[1]-e_[1],h_[0]-e_[0])-.35; Q1.append((float(h_[0])+math.cos(an)*40,float(h_[1])+math.sin(an)*40)); Q2.append((float(h_[0])+math.cos(an)*240,float(h_[1])+math.sin(an)*240))
            w.drawPath(path_of(Q2+Q1[::-1],True),fill(LAS,110)); w.drawPath(path_of(Q2),stroke((255,200,220),8,230))
    shatter(w,'g',ghost,CUTX,0,1.,t-2.70,CUT,21); chips(w,CUT,t-2.70,61,26)
    for i,(a0,b0,px,py,s0) in enumerate(PANES):
        if b0-.20<t<b0+.10: h0=hand; u=clamp((t-b0+.20)/.16); e=PH[i]; beam(w,[h0,(lerp(h0[0],e[0],u),lerp(h0[1],e[1],u))],16,1-smooth(b0+.03,b0+.10,t),LAS,f)
        shatter(w,i,B.at((4.4,5.2,6.0)[i]),px,py,s0,t-b0,PH[i],31+i); chips(w,PH[i],t-b0,71+i,26)
        if 0<=t-b0<.5: ring(w,PH[i],t-b0,230,LAS,14,.32)
    for k_,th in((1,8.4),(2,9.4),(3,10.4)):
        if th-.27<t<th+.16: pt=path(k_,min(t,th)); q,done=cutpath(pt,clamp((t-th+.27)/.255)); beam(w,q,15 if k_<3 else 19,1-smooth(th+.05,th+.16,t),LAS,f)
    if 10.40<t: 
        for i in range(5): chips(w,GPW[i],t-10.42,90+i,14,520,30,1.4,120)
    if ch>0:
        flare(w,upH,(60+150*ch)*(1+.12*math.sin(f*1.3)),ch,LAS,f)
        if t<15.3:
            r9=rnd(91)
            for i in range(30):            # everything loose lifts off the floor
                X=AXD+r9.uniform(-400,400); t0=14.02+r9.uniform(0,.7); d=t-t0; s0=r9.uniform(8,30); w1=r9.uniform(-260,260)
                if d>0: Y=-r9.uniform(130,330)*d**1.25; w.save(); w.translate(X+(upH[0]-X)*.25*d,Y); w.rotate(w1*d); w.scale(math.cos(d*r9.uniform(3,9)) or .05,1); pa=path_of([(-s0*.6,-s0*.4),(s0*.5,-s0*.6),(s0*.4,s0*.6)],True); w.drawPath(pa,fill((214,236,250),255*min(1,d*6))); w.drawPath(pa,stroke((60,86,110),2.4,255*min(1,d*6))); w.restore()
            for i in range(40):            # aura
                q_=r9.random(); u=(t*r9.uniform(1.3,2.4)+q_)%1; X=float(a[0,0])+r9.gauss(0,52)*(1-.4*u); w.drawLine(X,-20-430*u,X,-20-430*u-r9.uniform(40,120),stroke(mix(LAS,(255,205,222),r9.random()),r9.uniform(4,10)*(1-u),230*ch*math.sin(u*math.pi)))
            r8=rnd(17)
            for i in range(12):
                s1=r8.choice((-1,1)); X=float(a[0,0])+s1*r8.uniform(0,20); pth=[(X,0)]
                for q in range(5): X+=s1*r8.uniform(25,85)*ch; pth.append((X,r8.uniform(3,24)*(1 if q%2 else .3)))
                w.drawPath(path_of(pth),stroke(INK,4.5,235*ch)); w.drawPath(path_of(pth),stroke(LAS,2,220*ch))
            ring(w,upH,bp_*PB,520,LAS,26,.30)
            for i in range(5): bolt(w,(upH[0]+r.gauss(0,16),upH[1]+r.gauss(0,16)),(a[J[r.choice(['elL','elR','chest','head','knL'])],0]+r.gauss(0,16),a[J['chest'],1]+r.gauss(0,90)),f//2*7+i,4,1,(255,226,238),(240,10,90))
    if 15.30<=t<16.85:
        nb=bounces(t); W_=13+9*webk; pts=[upH]+[DPW[SEQ[i]] for i in range(int(nb)+1)]; fr=nb-int(nb); e=pts[-1]; q=pts[-2]; pts[-1]=(lerp(q[0],e[0],fr),lerp(q[1],e[1],fr)); old=pts[1:-5]; cc=mix(LAS,(255,150,190),webk*.4)
        if len(old)>1: q=stroke(LAS,W_*1.0,120); w.drawPath(path_of(old),q); w.drawPath(path_of(old),stroke((255,190,214),W_*.45,190))
        beam(w,pts[-6:] if len(pts)>6 else pts,W_,1,cc,f)
        for i in range(ND): cracks(w,DPW[i],dph(i,t),webk,40+i); radial(w,*DPW[i],70+60*webk,[C(LAS,130*webk),C(LAS,0)],[0,1])
        if t>16.70: u=clamp((t-16.70)/.13); s_=DPW[2]; beam(w,[DPW[9],s_,(lerp(s_[0],BB[0],u),lerp(s_[1],BB[1],u))],34,1,cc,f)
    if 16.85<=t<17.12:
        g=1-smooth(16.95,17.12,t)
        for i in(9,2,1): beam(w,[DPW[i],BB],46*g+2 if i==2 else 20*g+1,g,LAS,f+i)
    d=t-16.85
    if d>=0:
        for i in range(ND): chips(w,DPW[i],d,140+i,15,900,32,1.85,300)
        ring(w,BB,d,900,LAS,34,.45); ring(w,DC,d-.03,1000,CYA,18,.5)
        for i in range(8):
            t0=16.9+i*.1
            if t0<t<17.8: chips(w,jp(B,t0,'chest'),t-t0,170+i,5,300,20,1.2,60)
    if 14.0<t<15.3 or 12.6<t<14:      # gleams run over the ring
        i=int((t-12.6)*14)%ND
        if t>13.0:
            for j in range(3): flare(w,DPW[(i+4*j)%ND],85,.8*(1-.5*smooth(14.4,15.,t)),CYA,f)
        if 13.0<t<14.0: q=c0(B,t); [radial(w,*jp(B,t,n),130,[C((255,255,255),220),C(CYA,130),C(CYA,0)],[0,.35,1]) for n in('haL','haR')]
    if 3.5<t<4.2:
        for q in range(6):
            t0=3.5+q*.06
            if t>t0: p_=jp(A,t0,'toR'); puffs(w,(p_[0],-6),t-t0,200+q,3,46,-90)
    if 12.06<t<12.9:
        for q in range(7):
            t0=12.08+q*.06
            if t>t0: p_=jp(B,t0,'toR'); puffs(w,(p_[0],-6),t-t0,260+q,3,46,90)
    for k_,p_,s_,kd in HITS:
        n_=f-EV[k_]; d=t-TH[k_]
        if n_<0 or n_>50: continue
        pal=dict(L=[LAS,(255,120,170),(255,210,90),(255,245,250)],C=[CYA,(200,238,255),(255,255,255),(120,170,210)])[kd]; dd=max(d,n_/60*.45); sd=sum(map(ord,k_)); c1,c2=dict(L=(LAS,(255,170,60)),C=((60,150,210),CYA))[kd]
        sparks(w,p_,dd,sd,int(38*s_),pal,1500*s_**.6,.42*(1+.4*(s_>2)),1900,None,180,6.5*s_**.5); sparks(w,p_,dd,sd+9,int(24*s_),[(255,255,240)],1900*s_**.6,.24,900,None,180,4); ring(w,p_,n_/60,170*s_,c1,14*s_**.6); ring(w,p_,n_/60-.05,260*s_,c2,8,.42)
        if n_<12: g=math.exp(-n_/3.5); radial(w,*p_,190*s_**.7,[C((255,255,250),255*g),C(mix(c2,(255,255,255),.4),200*g),C(c1,70*g),C(c1,0)],[0,.22,.5,1])
        if n_<6 and not neg: r=rnd(sd+n_//2); sc_=s_*(.75+.25*min(1,n_/2))*(1-smooth(3,6,n_)*.5); burst(w,r,p_,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p_,110,13,r.uniform(0,28),sc_)
    for cn,CR_,cs,sd0 in CRS:
        d=t-TH[cn]
        if d<0 or d>2.2: continue
        r=rnd(sd0); fd_=1-smooth(1.5,2.2,d)
        for i in range(11):
            s0=r.choice((-1,1)); X=CR_[0]+s0*r.uniform(0,30); pth=[(X,0)]
            for q in range(4): X+=s0*r.uniform(40,125)*cs*min(1,d/.07); pth.append((X,r.uniform(3,26)*(1 if q%2 else .3)))
            w.drawPath(path_of(pth),stroke(INK,5-i*.25,235*fd_))
        puffs(w,(CR_[0],-4),d,71+sd0,int(24*cs),105*cs**.5,0,1.05,(178,174,176),420*cs**.6,150); ring(w,(CR_[0],-20),d,360*cs,(120,120,130),12,.4)
    # glints of chrome
    if showB and not neg and int(f/60./PB)%4==1: u=(f/60./PB)%1; g=math.sin(clamp(u/.45)*math.pi); h_=headc_(B,t); L=80*g; X,Y=h_[0]+16,h_[1]-22; [w.drawPath(path_of(q,True),fill((255,255,255),255*g)) for q in([(X-L,Y),(X,Y-4),(X+L,Y),(X,Y+4)],[(X,Y-L),(X-4,Y),(X,Y+L),(X+4,Y)])] if g>.02 else None
    front=R2_.finishRecordingAsPicture()
    if not neg:
        ly=skia.Paint(); ly.setAlphaf(.30); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-540-sx,-FY-sy); cv.drawImage(met_,0,0); cv.restore(); cv.save(); world(cv); cv.scale(1,-1); cv.drawPicture(front); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,FY+sy+430)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        r=rnd(4); HC=SM if t<10 else BB; cc0=(540+(HC[0]-x)*z,FY+HC[1]*z)
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc0[0]+math.cos(an)*r0,cc0[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc0[0]+math.cos(an-wd)*1700,cc0[1]+math.sin(an-wd)*1700),(cc0[0]+math.cos(an+wd)*1700,cc0[1]+math.sin(an+wd)*1700)],True),fill((255,255,255)))
    cv.save(); world(cv)
    for hx_,low_,k_ in((float(a[0,0]),float(a[:,1].max()),1),(float(b[0,0]),float(b[:,1].max()),sB if showB else 0),(CUTX,-20.,1 if 2.12<=t<2.7 else 0)):
        up=clamp(1-(-low_-20)/520)*k_; cv.save(); cv.translate(hx_,5); cv.scale(1,.11); radial(cv,0,0,165,[C((0,0,0),(110 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawLine(-5000,1,6000,1,stroke((150,154,166) if not neg else (255,255,255),2.5)); cv.drawPicture(back); cv.restore()
    cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    if webk>0 and not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,900),1250,[C(LAS,0),C(LAS,0),C(LAS,70*webk)],[0,.45,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p)
    q_=f-EV['ball']-5
    if 0<=q_<12: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),230*(1-q_/12)**1.5))
    fl_=f-EV['smash']-3
    if 0<=fl_<6: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),120*(1-fl_/6)))
    if not neg:
        S=lambda p:(540+sx+(p[0]-x)*z,FY+sy+p[1]*z)
        for k_,p_ in HYP:
            n_=f-EV[k_]
            if 0<=n_<11: focus(cv,*S(p_),1-n_/11,f//2+7)
        if 14.0<t<15.3: focus(cv,*S(upH),.25+.75*smooth(14.0,15.2,t),f//3,mix(LAS,(60,0,20),.35),44)
        if 16.62<t<16.85: focus(cv,*S(BB),smooth(16.62,16.74,t),f//2,mix(LAS,(60,0,20),.35),60)
        if 5.9<t<6.35: focus(cv,*S(SM),smooth(5.9,6.2,t)*.8,f//2,(20,30,60),40)
    hud(cv,t,f)
def headc_(F_,t): p=F_.at(t); n,h=p[J['neck']],p[J['head']]; d=math.hypot(h[0]-n[0],h[1]-n[1]) or 1; return (float(n[0]+(h[0]-n[0])/d*65),float(n[1]+(h[1]-n[1])/d*65))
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
        p.stdin.close(); p.wait(); json.dump(dict(N=N,EV=EV,T=T),open('r5.json','w')); print('done',N)
