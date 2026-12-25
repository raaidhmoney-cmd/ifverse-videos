from draw7 import *
N=int(TOT*FPS); T=[i/60. for i in range(N)]; VT=lambda t:min(N,int(round(t*60)))
GOL=(255,190,40); STL=(150,170,205); RD=(224,40,40); BLU2=(40,80,230)
XS=hx(B,36.5)+300
def horx(t): return lerp(XB+2100,XB+30,ease(clamp((t-37.95)/1.40)) if 0 else 1-(1-clamp((t-37.95)/1.40))**1.7)
bl=lambda t,u:(lambda k:(k[0][0]+math.cos(math.radians(k[1]))*u,k[0][1]+math.sin(math.radians(k[1]))*u))(kat(t))
HITS=[(.33,lambda:bl(.33,225),1.3,'S'),(1.27,lambda:spt(1.27,590),.7,'W'),(2.34,lambda:bl(2.34,205),1.1,'S'),(3.46,lambda:shpt(3.46,60,0),1.0,'S')]+[(b,(lambda b=b,i=i:shpt(b,30+STK[i][0]*.5,STK[i][1])),.75 if i!=1 else 1.3,'S') for i,(a,b) in enumerate(FL)]+[(13.47,lambda:spt(13.47,585),1.3,'S'),(16.46,lambda:spt(16.46,590),1.2,'S'),(18.22,lambda:spt(18.22,232),2.2,'X'),(19.60,lambda:bl(19.60,215),1.4,'S'),(22.42,lambda:spt(22.42,-415),2.0,'S'),(23.32,lambda:spt(23.31,-170),1.5,'X'),(30.05,lambda:bl(30.05,215),1.3,'S'),(30.88,lambda:bl(30.88,215),1.4,'S'),(31.52,lambda:bl(31.52,215),1.3,'S'),(32.23,lambda:bl(32.23,215),1.5,'S'),(33.24,lambda:bl(33.24,215),1.5,'S'),(33.74,lambda:bl(33.74,215),1.6,'S'),(34.31,lambda:shpt(34.31,50,-10),2.8,'S')]
HITS=[(a,p(),s,k) for a,p,s,k in HITS]
SHK=[(a,24*s) for a,_,s,_ in HITS]+[(34.95,46),(35.62,22),(39.3,22),(40.62,54),(40.84,20)]+[(38.0+.21*i,9+1.2*i) for i in range(7)]
CRS=[(34.95,(hx(B,35.0)+60,0),.8,31),(35.62,(XS,0),.30,32),(40.62,(horx(40.6)-150,0),.9,33)]
# --------------- camera
def bx(t,A_=1,B_=1,pad=90):
    P_=[]
    if A_: p=A.at(t); P_+=[(p[0,0]-120-300*smooth(13.3,13.8,t)*(1-smooth(15.1,15.5,t)),p[2,1]-150),(p[0,0]+170,0)]
    if B_: p=B.at(t); P_+=[(p[0,0]+110,p[2,1]-150),(p[0,0]-150,0)]
    a=np.array(P_); return a[:,0].min()-pad,a[:,0].max()+pad,a[:,1].min()-40
def arrp(i,t):
    t0,t1=FL[i]; h,q,_,_=bowst(t0); s=(h[0]-46,h[1]); e=shpt(t1,30+STK[i][0]*.5,STK[i][1]); u=clamp((t-t0)/(t1-t0)); a=140 if i!=1 else 60; return (lerp(s[0],e[0],u),lerp(s[1],e[1],u)-a*.6*4*u*(1-u)*.25),math.degrees(math.atan2(e[1]-s[1]-a*.6*(1-2*u),e[0]-s[0]))
_g=np.arange(0,TOT+.2,1/60.); _c=[]
for t in _g:
    if t<3.4: q=bx(t)
    elif t<4.66: q=bx(t,pad=110)
    elif t<5.42: q=(lambda a:(a[0]-60,a[0]+760,a[2]))(bx(t,1,0)) 
    elif t<6.60: p,_a=arrp(1,max(t,5.80)); q=(p[0]-190,p[0]+500,p[1]-330) if t>5.8 else (lambda a:(a[0]-140,a[1]+120,a[2]))(bx(t,0,1))
    elif t<6.95: q=(lambda a:(a[0]-60,a[0]+720,a[2]))(bx(t,1,0))
    elif t<8.05: q=bx(t,pad=60)
    elif t<11.95: q=(lambda a:(a[0]-30,a[0]+(720 if t<9.4 else 640),a[2]))(bx(t,1,0))
    elif t<12.75: q=bx(t,pad=60)
    elif t<18.4: q=bx(t)
    elif t<20.2: q=bx(t)
    elif t<21.9: q=bx(t)
    elif t<23.75: q=bx(t)
    elif t<24.4: q=bx(t)
    elif t<24.85: q=(lambda a:(a[0]-200,a[0]+520,a[2]))(bx(t,1,0))
    elif t<28.75: q=(lambda x:(x-640+(t-26.5)*70,x+560+(t-26.5)*70,-760))(hx(A,26.))
    elif t<35.1: q=bx(t)
    elif t<37.9: q=(hx(A,t)-170,XB+330,-640)
    else: u=smooth(37.9,39.,t); q=(lerp(hx(A,37.9)-170,XA-560,u),lerp(XB+330,XB+470,u),-900)
    x0,x1,y0=q; x1=max(x1,x0+610); _c.append(((x0+x1)/2,min(1.42,1080/(x1-x0),1000/max(300,-y0))))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_c=np.stack([_gf(_c[:,0],7,mode='nearest'),_gf(_c[:,1],9,mode='nearest')],1); CX=lambda t:np.interp(t,_g,_c[:,0]); CZ=lambda t:np.interp(t,_g,_c[:,1])
PUSH=[(-3.,2.5,3.1,3.25,3.42,1.22,HITS[2][1][0]),(4.,12.4,13.4,13.6,14.,1.05,None),(3.,17.95,18.18,18.5,18.9,1.08,HITS[12][1][0]),(-4.,21.25,21.6,21.95,22.2,1.14,None),(3.5,22.2,22.42,22.6,22.9,1.14,HITS[14][1][0]),(-3.,33.9,34.28,34.55,34.9,1.25,HITS[22][1][0]),(2.5,35.9,36.6,37.6,38.1,1.10,None),(-2.5,41.0,41.8,60,61,1.14,HXF-330)]
def cam(t,f):
    x,z=float(CX(t)),float(CZ(t)); sx=sy=0.; ro=1.3*math.sin(t*.9)+.5*math.sin(t*2.3)
    for th,a in SHK:
        d=t-th
        if th==2.34 and .1<d<1.06: g=2.5+5*d; sx+=g*math.sin(f*2.1); sy+=g*math.cos(f*2.7)
        if 0<=d<.7: e=a*math.exp(-d/.12); sx+=e*math.sin(d*95+th); sy+=e*math.cos(d*83+th); ro+=e*.035*math.sin(d*70); z*=1+.0014*e
    for c_,a0,a1,b0,b1,g,px in PUSH:
        q=smooth(a0,a1,t)*(1-smooth(b0,b1,t))
        if q>0: x=lerp(x,px,q*.7) if px is not None else x; z*=1+(g-1)*q; ro+=q*c_
    return x,z,sx,sy,ro
def focus(cv,cx,cy,k,seed,col=(20,18,30),n=54):
    if k<=.02: return
    r=rnd(seed)
    for i in range(n): an=r.uniform(0,6.283); r0=r.uniform(640,900)*(1.25-.35*k); wd=r.uniform(.006,.022)*k; cv.drawPath(path_of([(cx+math.cos(an)*r0,cy+math.sin(an)*r0),(cx+math.cos(an-wd)*1900,cy+math.sin(an-wd)*1900),(cx+math.cos(an+wd)*1900,cy+math.sin(an+wd)*1900)],True),fill(col,200*k))
# --------------- words he speaks
WD=json.load(open('words.json')); WD=WD if isinstance(WD,list) else WD['words']
CH=[]; cur=[]
for i,w in enumerate(WD):
    cur.append(w); nx=WD[i+1] if i+1<len(WD) else None
    if nx is None or nx['sent']!=w['sent'] or w['w'][-1] in ',?.' or len(' '.join(q['w'] for q in cur))+len(nx['w'])>13 or len(cur)>=3: CH.append(cur); cur=[]
KEY={'spartan','samurai','bow','sword','shield','three','feet','eight','spear','katana','breaks','spike','thermopylae','swords','two','thousand','years','horseback','horse','back','wins'}
import skia as _sk
CF=_sk.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf') or None
def caption(cv,t):
    for i,c in enumerate(CH):
        a=c[0]['s']-.03; b=min(c[-1]['e']+.45,(CH[i+1][0]['s']-.03) if i+1<len(CH) else 99)
        if a<=t<b:
            k=ease(clamp((t-a)/.10),'back'); fn=_sk.Font(CF,92); fn.setSubpixel(True); ws=[w['w'].strip('.,').upper() if w['w'][-1]!='?' else w['w'].upper() for w in c]; sp=22; L=[fn.measureText(w) for w in ws]; tot=sum(L)+sp*(len(ws)-1); cv.save(); cv.translate(540,1478); cv.scale(.82+.18*k,.82+.18*k); x=-tot/2
            for w,l,q in zip(ws,L,c):
                on=q['s']-.03<=t; key=q['w'].lower().strip('.,?').replace("'s",'') in KEY; col=(224,36,36) if key and on else (22,22,34)
                p=stroke((255,255,255),20); cv.drawString(w,x,0,fn,p); p=fill(col,255 if on else 90); cv.drawString(w,x,0,fn,p); x+=l+sp
            cv.restore(); return
def ruler(c,a,b,lab,u,al,z,side):          # a measured length, drawn in ink
    q=stroke((224,36,36),7/z,255*al); m=((a[0]+b[0])/2,(a[1]+b[1])/2); e0=(lerp(m[0],a[0],u),lerp(m[1],a[1],u)); e1=(lerp(m[0],b[0],u),lerp(m[1],b[1],u)); c.drawLine(*e0,*e1,q); L=math.dist(a,b); n=(-(b[1]-a[1])/L,(b[0]-a[0])/L)
    for e in(e0,e1): c.drawLine(e[0]-n[0]*20/z,e[1]-n[1]*20/z,e[0]+n[0]*20/z,e[1]+n[1]*20/z,q)
    fn=_sk.Font(CF,74/z); w=fn.measureText(lab); X=m[0]+side[0]/z-w/2; Y=m[1]+side[1]/z; k=ease(clamp(u*1.2),'back'); c.save(); c.translate(X+w/2,Y); c.scale(k,k); c.drawString(lab,-w/2,0,fn,stroke((255,255,255),16/z,255*al)); c.drawString(lab,-w/2,0,fn,fill((224,36,36),255*al)); c.restore()
# --------------- the 300 (ink drawings behind him)
GH=[(-560,.86,6.5),(-395,.92,7.3),(-215,.96,6.9),(205,.94,7.6),(372,.90,6.7),(530,.85,7.1)]
def ghosts(c,t):
    al=smooth(24.75,25.2,t)*(1-smooth(28.55,28.95,t))
    if al<=0: return
    x0=hx(A,26.)
    for i,(dx,s_,ct) in enumerate(GH):
        k=smooth(24.8+.09*i,25.15+.09*i,t); p=samp(getc(G,-45)[0],ct+((t*.95+i*.31)%1.2)*.6); br=t-(26.98+.055*i); X=x0+dx-70*(1-k); cl_=(148,62,44); c.save(); c.translate(X,-14); c.scale(s_,s_); c.saveLayerAlpha(None,int(150*al*k)); q=lambda n:(float(p[J[n],0]-p[0,0]),-float(p[J[n],1])); hp,nk,hd=q('hip'),q('neck'),q('head'); L=math.dist(nk,hd) or 1; hc=(nk[0]+(hd[0]-nk[0])/L*58,nk[1]+(hd[1]-nk[1])/L*58)
        sd=smooth(28.36+.03*i,28.50+.03*i,t); hnd=(lerp(nk[0]-40,nk[0]+70,sd),lerp(nk[1]+96,nk[1]-90,sd)); 
        for l,w_ in(([hp,nk],52),([hp,q('knL'),q('ftL'),q('toL')],34),([hp,q('knR'),q('ftR'),q('toR')],34),([nk,((nk[0]+hnd[0])/2-26,(nk[1]+hnd[1])/2+24),hnd],28)): c.drawPath(path_of(l),stroke(cl_,w_))
        c.drawCircle(*hc,54,fill(cl_)); [c.drawLine(hc[0]+math.cos(a_)*50,hc[1]+math.sin(a_)*50,hc[0]+math.cos(a_)*100,hc[1]+math.sin(a_)*100,stroke((190,36,30),20)) for a_ in np.linspace(-3.4,-.7,10)]; c.drawPath(path_of([(nk[0]-16,nk[1]),(nk[0]-60,nk[1]+150),(nk[0]-96,nk[1]+330),(nk[0]-20,nk[1]+310),(nk[0]-6,nk[1]+60)],True),fill((190,36,30)))
        ang=math.radians(-62); f=lambda u:(hnd[0]+math.cos(ang)*u,hnd[1]+math.sin(ang)*u)
        if sd<=0:
            top=430 if br<0 else 120; c.drawLine(*f(-330),*f(top),stroke((96,60,40),13))
            if br<0: c.drawPath(path_of([f(430),(f(450)[0]-18,f(450)[1]-10),f(530),(f(450)[0]+18,f(450)[1]+10)],True),fill((96,60,40)))
        else: a2=math.radians(lerp(-20,-70,sd)); c.drawLine(*hnd,hnd[0]+math.cos(a2)*190,hnd[1]+math.sin(a2)*190,stroke((120,126,140),18))
        if 0<=br<1.1: m=f(330); c.save(); c.translate(m[0]+150*br,m[1]-260*br+1500*br*br*.5); c.rotate(-62+420*br); c.drawLine(-200,0,170,0,stroke((96,60,40),13,255*(1-smooth(.7,1.1,br)))); c.restore()
        sc_=(nk[0]+96,nk[1]+88); c.drawOval(skia.Rect.MakeLTRB(sc_[0]-108,sc_[1]-150,sc_[0]+108,sc_[1]+150),fill((186,120,52))); c.drawOval(skia.Rect.MakeLTRB(sc_[0]-100,sc_[1]-142,sc_[0]+100,sc_[1]+142),stroke((120,70,30),9)); c.drawPath(path_of([(sc_[0]-46,sc_[1]+78),(sc_[0],sc_[1]-80),(sc_[0]+46,sc_[1]+78)]),stroke((190,36,30),17)); c.restore(); c.restore()
def hud(cv,t):
    def lev(ks):
        v=g=1.
        for tm,dv in ks:
            if t>=tm: v-=dv; g-=dv*smooth(tm+.25,tm+.6,t)
        return v,g
    a,ag=lev([(.33,.06),(2.34,.05),(6.64,.05),(23.32,.06),(30.88,.10),(31.52,.10),(32.23,.12),(33.74,.10)]); b,bg=lev([(1.27,.05),(13.47,.06),(16.46,.13),(22.42,.24),(34.31,.40)])
    bar(cv,40,490,170,a,ag,(236,150,30),False,0); bar(cv,590,1040,170,b,bg,(50,92,240),True,0); text(cv,'SPARTAN',140,232,40,(206,120,10),(255,255,255)); text(cv,'SAMURAI',942,232,40,(34,66,210),(255,255,255))
NEG=(18.22,34.31)
exec(open('/home/claude/studio/usb7/power7.py').read())
SS=int(os.environ.get('SS','2'))
def shtrail(w,pts,col,wd):         # path of a weapon point
    L=sum(math.dist(a,b) for a,b in zip(pts,pts[1:])); k=clamp((L-90)/260)
    if k<=0: return
    n=len(pts)
    for i in range(n-1): u=i/(n-1); w.drawLine(*pts[i],*pts[i+1],stroke(col,wd*(1-u)**.8+1,190*k*(1-u)**1.3,False))
def swipe(w,fa,t,u0,u1,col):       # the sheet of air a blade cuts
    q=[fa(max(0,t-i*.010)) for i in range(9)]; tip=[p(u1) for p in q]; L=sum(math.dist(a,b) for a,b in zip(tip,tip[1:])); k=clamp((L-120)/320)
    if k<=0: return
    for i in range(8): u=i/8; w.drawPath(path_of([q[i](lerp(u1-60,u0,0)),tip[i],tip[i+1],q[i+1](u1-60-u*0)],True),fill(col,150*k*(1-u)**1.5))
    w.drawPath(path_of(tip),stroke((255,255,255),7,210*k)); w.drawPath(path_of(tip[:5]),stroke(col,4,220*k))
FA=lambda t:(lambda k:(lambda u:(k[0][0]+math.cos(math.radians(k[1]))*u,k[0][1]+math.sin(math.radians(k[1]))*u)))(kat(t) if t<FLY else katfree(t))
def frame(surf,f):
    t=T[f]; cv=surf.getCanvas(); x,z,sx,sy,ro=cam(t,f); a,b=A.at(t),B.at(t); neg=any(VT(k)<=f<VT(k)+3 for k in NEG); FY=1330.; tr=(540+sx,FY+sy,math.radians(ro),z,x)
    cv.clear(skia.ColorWHITE if not neg else C((14,10,24)))
    if not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,800),1250,[C((255,255,255)),C((253,253,255)),C((238,240,245))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,H)],[C((226,229,236)),C((252,252,254))])); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.translate(-540-sx,-FY-sy); cv.drawRect(skia.Rect.MakeLTRB(-300,FY+sy,W+300,H+400),p); cv.restore()
    def world(c): c.translate(540+sx,FY+sy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    La=[]
    for th,p_,s_,kd in HITS:
        n_=f-VT(th)
        if 0<=n_<12: e=1.3*s_*math.exp(-n_/4.); La.append((p_[0],p_[1],110,1.1*e,.85*e,.6*e,120*s_**.5))
    La+=pw_lights(t)
    Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0)
    def lay(P_,flo=False):
        if not P_: return
        r_=render(P_,tr,La,SS)
        if r_ is None: return
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.95).astype(np.uint8),a_); M_[...,2]=np.minimum((hi*.85).astype(np.uint8),a_)
        if flo: c_.save(); world(c_); c_.clipRect(skia.Rect.MakeLTRB(-9000,-4000,9000,3)); c_.setMatrix(skia.Matrix())
        c_.drawImage(img(M_),r_[1],r_[2])
        if flo: c_.restore()
    def W2(fn): c_.save(); world(c_); fn(c_); c_.restore()
    if not neg: W2(lambda c:ghosts(c,t))
    if t>=37.9:
        hxx=horx(t); mv=(horx(t+.02)-hxx)/-.02; g_=clamp(mv/700); rr=smooth(39.38,39.85,t)*(1-smooth(40.32,40.62,t)**2); lay(horse(hxx,-6,.94,-1,(t*2.35)%1,rr,g_,.35*(1-g_)+.12*math.sin(t*2.2)*(1-g_)))
    # ---- samurai
    drawn=BOW0<=t<BOW1 or t>=40.98; low=smooth(34.4,34.8,t)*(1-smooth(39.2,40.1,t)); arm={}; ht=[]
    if t<FLY:
        g,an=kat(t); an_=math.radians(an); f_=lambda u:(g[0]+math.cos(an_)*u,g[1]+math.sin(an_)*u); KP,_=katana(g,an,-1,40.); s=smooth(3.44,3.70,t)*(1-smooth(12.42,12.72,t)); two=1-smooth(3.62,3.80,t)*(1-smooth(12.10,12.40,t))
        if s>.97: KP=KP[:6]
        h1,h2=f_(8),f_(-34); m1,m2=P2(B,t,'haL'),P2(B,t,'haR'); arm={'L':(lerp(m1[0],h1[0],two),lerp(m1[1],h1[1],two),lerp(30,48,two)),'R':(lerp(m2[0],h2[0],two),lerp(m2[1],h2[1],two),lerp(24,44,two))}
    else: KP,_=katana(*katfree(t),-1,40.)
    if drawn:
        h,q,dr,ar=bowst(t); h=(h[0],min(h[1],-306))
        if t>40.9: k=smooth(40.98,41.2,t); cq=P2(B,t,'chest'); dr=smooth(41.22,41.66,t); h=(lerp(h[0],cq[0]-196,k),lerp(h[1],cq[1]+4,k)); q=(lerp(cq[0]-150,cq[0]+58,dr),lerp(cq[1]+16,cq[1]-24,dr)); ar=t>41.18
        arm['L']=(*h,34.)
        if dr>0 or ar: sx_=(lerp(h[0]+30,q[0],1)); arm['R']=(max(q[0],h[0]+20),lerp(q[1],h[1],.75),30.)
    if 36.9<t<38.0: k=smooth(36.95,37.15,t)*(1-smooth(37.75,38.0,t)); hd=P2(B,t,'head'); m=P2(B,t,'haR'); arm['R']=(lerp(m[0],hd[0]-26,k),lerp(m[1],hd[1]-52,k),60.)
    hp=P2(B,t,'hip'); cb=P2(B,t,'chest'); an2=math.degrees(math.atan2(cb[1]-hp[1],cb[0]-hp[0]))+90; an3=an2+65*low*(1 if an2>0 else -1); sg=(hp[0]-40,hp[1]-26); SC=[cap((sg[0]-math.cos(math.radians(205))*0,sg[1],-34),(sg[0]+math.cos(math.radians(25+an3))*275,sg[1]+math.sin(math.radians(25+an3))*275,-34),12,10,'lacq'),cap((sg[0]+math.cos(math.radians(25+an3))*60,sg[1]+math.sin(math.radians(25+an3))*60,-34),(sg[0]+math.cos(math.radians(25+an3))*74,sg[1]+math.sin(math.radians(25+an3))*74,-34),13.5,13.5,'gold')]
    BP=body7(b,'B',-1,arm)+SC; onback=not drawn; strg=None
    if onback:
        u=1.; a_=an2-34*(1-low); c0=(cb[0]+34,cb[1]+26); Yb,t1,t2=yumi(c0,a_+180,0,-58.); BP+=Yb; strg=(t1,t2,None,False) if low<.02 else None
    else:
        aim=math.degrees(math.atan2(h[1]-arm['R'][1],h[0]-arm['R'][0])) if dr>.05 else 180.; aim=(aim+360)%360; aim=lerp(180.,aim,dr); dd=max(0,math.dist(h,arm['R'][:2])-20) if dr>0 else 0; Yb,t1,t2=yumi(h,aim,min(210,dd*dr),52.); BP+=Yb; strg=(t1,t2,arm['R'][:2] if dr>.05 else None,True)
        if ar: r_=math.radians(aim); L_=max(120,math.dist(h,arm['R'][:2])+44); BP+=arrow((h[0]+math.cos(r_)*44,h[1]+math.sin(r_)*44),aim,64.,L_)
    if t<FLY: BP+=KP
    if 34.4<t<40.3:
        for p in BP:
            r_=p[9] if p[0]==0 else (p[15]-2 if p[0]==8 else 16); p[4]=min(p[4],-r_)
            if p[0]==0: p[7]=min(p[7],-p[10])
    def string(front):
        if strg is None or neg: return
        t1,t2,m,fr=strg
        def fn(c):
            v=0
            for s_ in SHOT:
                d=t-s_-.02
                if 0<=d<.35: v+=16*math.exp(-d/.08)*math.sin(d*190)
            q=[t1[:2],m if m else ((t1[0]+t2[0])/2+v,(t1[1]+t2[1])/2),t2[:2]]; c.drawPath(path_of(q),stroke((40,36,44),4.5,235 if fr else 120))
        W2(fn)
    # ---- Spartan
    c=P2(A,t,'chest'); nk=P2(A,t,'neck'); cape=[]; pr=(nk[0]-14,nk[1]+16)
    for i in range(9):
        tb=max(0,t-.045*(i+1)); q=P2(A,tb,'neck'); w_=math.sin(t*4.2-i*.8)*(3+i*1.6); nx_=(q[0]-20-i*8+w_,min(-34,q[1]+22+(i+1)*41-abs(q[0]-nk[0])*.22)); cape.append(((*pr,-26.),(*nx_,-26.-i*2),24+i*3.2,27+i*3.2)); pr=nx_
    sc,tw_,ti=shc(t); SP,sf,dm=shield(sc,1,tw_,ti,20.); lk=0
    aA={'L':(sc[0]-22,sc[1]+4,8.)}; hA=handA(t); free=24.46<=t<28.05
    if free: k=smooth(24.46,24.7,t)*(1-smooth(27.9,28.05,t)); g0=gripA(24.46); m=(c[0]-20,c[1]+88); hA=(lerp(handA(t)[0],m[0],k),lerp(handA(t)[1],m[1],k))
    aA['R']=(*hA,118.); AP=body7(a,'A',1,aA,cape,look=(-.18*smooth(18.8,19.1,t)*(1-smooth(20.,20.3,t))-.20*smooth(23.5,23.7,t)*(1-smooth(24.1,24.4,t))))
    hpA=P2(A,t,'hip')
    if t<28.24: Xi,_=xiphos((hpA[0]-34,hpA[1]-52),118,44.); AP+=[*Xi[:3],cap((hpA[0]-50,hpA[1]-22,40),(hpA[0]-124,hpA[1]+116,34),15,11,'cape')]
    else: AP+=[cap((hpA[0]-50,hpA[1]-22,40),(hpA[0]-124,hpA[1]+116,34),15,11,'cape')]
    WP=[]
    if t<24.46: an,fr,re,tp_,sk=spearst(t); WP,_=pole(gripA(t),an,fr,re,tp_,sk,170. if not(17.3<t<18.3) else 60.)
    if t>=28.24: g_,an=swordA(t); XP,_=xiphos(g_,an,150.); WP+=XP
    ST=[]
    for i,(t0,t1_) in enumerate(FL):          # arrows standing in the shield
        if t1_<=t<10.55: u_,v_,an=STK[i]; e=sf(u_,v_,dm(u_,v_)); wb=6*math.exp(-(t-t1_)/.12)*math.sin((t-t1_)*70); ST+=arrow((e[0]-12,e[1]),180+an+wb,150.,240.)
    bf=17.35<t<18.6 or 23.0<t<23.6
    if t>=FLY: lay(KP,True)
    if t>34.6 : lay(BP); lay(AP); lay(SP+ST); lay(WP)
    elif bf: lay(AP+SP); lay(WP); lay(BP); string(1)
    else: 
        if not drawn: string(0)
        lay(BP); string(1) if drawn else None; lay(AP); lay(SP+ST); lay(WP)
    # ---- things in the air
    for i,(t0,t1_) in enumerate(FL):
        if t0<=t<t1_: p_,an=arrp(i,t); lay(arrow(p_,an,60.))
        if 10.55<=t<12.7: d=t-10.55; r=rnd(i+5); e=(shc(10.55)[0][0]+90+r.uniform(-20,40)+d*r.uniform(60,420),min(-10,-330+STK[i][1]-r.uniform(100,400)*d+1500*d*d)); lay(arrow(e,180+STK[i][2]*(1-smooth(0,.5,d))+r.choice((-1,1))*180*smooth(0,.55,d),60.,240.))
    if 18.22<=t<20.0:      # the front of the spear goes flying
        d=t-18.22; p0=spt(18.21,420); T_=.86; u=min(d,T_); X=p0[0]+330*u; Y=p0[1]-560*u+.5*(2*(-p0[1]-14+560*T_)/T_**2)*u*u; an=-10+ (370/T_)*u; al=t<19.7; lay(pole((X,min(-14,Y)),an,140,125,1,0,20.)[0]) if al else None
    if 23.32<=t<25.0: d=t-23.32; p0=spt(23.31,-280); p0=(spt(23.31,-260)); T_=.8; u=min(d,T_); X=p0[0]+(120)*u; Y=p0[1]-620*u+.5*(2*(-p0[1]-14+620*T_)/T_**2)*u*u; lay(pole((X,min(-14,Y)),180+360*u/T_,0,95,0,1,20.)[0])
    if 24.46<=t<25.4: d=t-24.46; p0=gripA(24.46); an=spearst(24.46)[0]; lay(pole((p0[0]-560*d,min(-14,p0[1]-420*d+1500*d*d)),an-520*min(d,.8),215,150,0,0,20.)[0])
    met_=Lm.makeImageSnapshot()
    # ---- effects
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-6000,-4000,9000,2500))
    for F_,c in((A,(255,170,60)),(B,(90,130,255))):
        for n in('ftL','ftR'): trail(w,F_,t,n,c,42)
    if not neg: pw_back(w,t,f)
    back=R1_.finishRecordingAsPicture(); R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-6000,-4000,9000,2500))
    if t<3.5 or 12.6<t<LAND: swipe(w,FA,t,60,290,(120,170,255))
    if 2.42<t<3.42:        # blade grinding along the shaft
        kp=spt(t,235)
        for i in range(int((min(t,3.36)-2.42)/.03)+1): t0=2.42+i*.03; sparks(w,kp,t-t0,700+i,5,[(255,236,150),(255,170,40),(255,255,255)],900,.26,1700,-60 if i%2 else 200,26,5.5)
        gk=.7+.3*math.sin(t*90); radial(w,*kp,70*gk,[C((255,250,220),230),C((255,180,60),120),C((255,170,40),0)],[0,.35,1])
    if 20.3<t<21.6: swipe(w,lambda q:(lambda u:spt(q,-u)),t,100,420,(255,180,70)); swipe(w,lambda q:(lambda u:spt(q,u)),t,60,215,(255,180,70))
    for th,h in THR:
        if th-.12<t<th+.10: shtrail(w,[spt(max(0,t-i*.012),595 if t<18.2 else -415) for i in range(9)],(255,170,60),30)
    if t>29.5 and t<33: shtrail(w,[(lambda k:(k[0][0]+math.cos(math.radians(k[1]))*190,k[0][1]+math.sin(math.radians(k[1]))*190))(swordA(t-i*.012)) for i in range(8)],(255,180,80),24)
    for i,(t0,t1_) in enumerate(FL):
        if t0<t<t1_+.12:
            for j in range(10): tt_=t-j*.010*(1 if i!=1 else 2); (lambda p0,p1:w.drawLine(p0[0]+150,p0[1],p1[0]+150,p1[1],stroke((90,130,255),10*(1-j/10)+1,150*(1-j/10))))(arrp(i,min(tt_,t1_))[0],arrp(i,min(tt_-.012,t1_))[0]) if tt_-.012>t0 else None
    if 10.55<t<11.4: puffs(w,(sc[0]+150,sc[1]),t-10.55,5,8,50,120)
    if t>=37.95:
        for i in range(16):
            t0=38.0+i*.10; X=horx(t0)+110
            if t0<t<t0+.9 and t0<39.4: puffs(w,(X,-6),t-t0,300+i,6,86,150,.85,(186,180,174),140,150)
    for t0s,F_,n_,dx_ in((1.05,B,5,70),(3.40,B,6,80),(3.98,B,7,40),(4.58,A,3,-40),(6.64,A,5,-60),(12.1,A,9,-90),(13.46,B,5,70),(16.46,B,6,70),(17.62,B,4,-60),(22.42,B,7,90),(30.1,A,4,-60),(31.0,A,4,-60),(31.7,A,4,-60),(40.38,B,5,40),(33.24,A,5,-70),(33.74,A,5,-70),(38.56,A,6,-80)):
        for q in range(n_):
            t0=t0s+q*.05
            if t0<t<t0+.7: p_=(F_.at(t0)[J['toR']],F_.at(t0)[J['toL']]); X=max(p_,key=lambda v:v[1])[0]; puffs(w,(float(X),-5),t-t0,int(t0*100)+q,3,40,dx_)
    for tg,fn in((21.57,lambda:spt(t,-420)),(29.62,lambda:FA(t)(230)),(12.62,lambda:FA(t)(60)),(28.46,lambda:(lambda k:(k[0][0]+math.cos(math.radians(k[1]))*180,k[0][1]+math.sin(math.radians(k[1]))*180))(swordA(t))),(10.12,lambda:(sc[0]-40,sc[1]-90))):       # a glint
        d=t-tg
        if 0<=d<.42: p_=fn(); k=math.sin(math.pi*d/.42); [w.drawLine(p_[0]-math.cos(a_)*l*k,p_[1]-math.sin(a_)*l*k,p_[0]+math.cos(a_)*l*k,p_[1]+math.sin(a_)*l*k,stroke((255,255,255) if q_ else (255,200,70),wd*k+1)) for q_ in(0,1) for a_,l,wd in((d*2,150,14-8*q_),(d*2+1.57,150,14-8*q_),(d*2+.785,70,9-5*q_),(d*2+2.36,70,9-5*q_))]; radial(w,*p_,120*k+1,[C((255,255,240),230*k),C((255,210,90),90*k),C((255,210,90),0)],[0,.35,1])
    for th,p_,s_,kd in HITS:
        n_=f-VT(th); d=t-th
        if n_<0 or n_>50: continue
        pal=dict(S=[(255,236,150),(255,190,50),(255,255,255),(255,140,30)],W=[(200,204,216)],X=[(190,130,70),(150,96,48),(230,180,110),(255,236,170)])[kd]; dd=max(d,n_/60); sd=int(th*100); c1,c2=dict(S=((255,170,40),(90,110,150)),W=((190,196,214),(220,222,232)),X=((224,120,40),(70,70,90)))[kd]
        if kd=='W': continue
        sparks(w,p_,dd,sd,int(34*s_),pal,1500*s_**.6,.42*(1+.4*(s_>1.9)),1900,None,180,6.5*s_**.5); ring(w,p_,n_/60,170*s_,c1,13*s_**.6); ring(w,p_,n_/60-.05,250*s_,c2,7,.40) if s_>1.2 else None
        if n_<12: g=math.exp(-n_/3.5); radial(w,*p_,180*s_**.7,[C((255,255,250),255*g),C(mix(c1,(255,255,255),.4),200*g),C(c1,70*g),C(c1,0)],[0,.22,.5,1])
        if n_<6 and not neg: r=rnd(sd+n_//2); sc_=s_*(.60+.2*min(1,n_/2))*(1-smooth(3,6,n_)*.5); burst(w,r,p_,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p_,110,13,r.uniform(0,28),sc_)
        if kd=='X':
            r8=rnd(sd)
            for i in range(20): a_=r8.uniform(0,6.283); v=r8.uniform(300,1100); X=p_[0]+math.cos(a_)*v*d; Y=min(-6,p_[1]+math.sin(a_)*v*d+1500*d*d); L=r8.uniform(12,38); w.save(); w.translate(X,Y); w.rotate(r8.uniform(-900,900)*min(d,.6)); al=1-smooth(.5,.83,d); w.drawLine(-L/2,0,L/2,0,stroke((96,60,30),9,255*al)); w.drawLine(-L/2,0,L/2,0,stroke((214,160,96),5,255*al)); w.restore()
    for th,CR_,cs,sd0 in CRS:
        d=t-th
        if d<0 or d>2.2: continue
        r=rnd(sd0); fd_=1-smooth(1.0,1.6,d)
        for i in range(9):
            s0=r.choice((-1,1)); X=CR_[0]+s0*r.uniform(0,30); pth=[(X,0)]
            for q in range(4): X+=s0*r.uniform(40,125)*cs*min(1,d/.07); pth.append((X,r.uniform(3,26)*(1 if q%2 else .3)))
            w.drawPath(path_of(pth),stroke(INK,5-i*.25,235*fd_))
        puffs(w,(CR_[0],-4),d,71+sd0,int(26*cs)+4,105*cs**.5,0,1.05,(188,184,190),420*cs**.6,170); ring(w,(CR_[0],-20),d,360*cs,(120,120,130),12,.4)
    if 37.15<t<37.75:
        hd=P2(B,t,'head'); 
        for i in range(3): u=((t-37.15)*3+i/3)%1; w.drawArc(skia.Rect.MakeLTRB(hd[0]-60-130*u,hd[1]-90-130*u,hd[0]+10+130*u,hd[1]-20+130*u),190,100,False,stroke((50,92,240),8*(1-u)+2,230*(1-u)))
    if not neg: pw_front(w,t,f)
    front=R2_.finishRecordingAsPicture()
    if not neg:
        ly=skia.Paint(); ly.setAlphaf(.28); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-540-sx,-FY-sy); cv.drawImage(met_,0,0); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,FY+sy+330)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    else:
        r=rnd(4); HC=next(p for th,p,_,_ in HITS if VT(th)<=f<VT(th)+3 and th in NEG); cc0=(540+(HC[0]-x)*z,FY+HC[1]*z)
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc0[0]+math.cos(an)*r0,cc0[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc0[0]+math.cos(an-wd)*1700,cc0[1]+math.sin(an-wd)*1700),(cc0[0]+math.cos(an+wd)*1700,cc0[1]+math.sin(an+wd)*1700)],True),fill((255,255,255)))
    cv.save(); world(cv); cv.drawLine(-9000,1,9000,1,stroke((150,154,166) if not neg else (255,255,255),2.5))
    for hx_,low_,k3 in((float(a[0,0]),float(a[:,1].max()),1),(float(b[0,0]),float(b[:,1].max()),1),(horx(t),0,1.9 if t>37.9 else 0)):
        if k3: up=clamp(1-(-low_-20)/520); cv.save(); cv.translate(hx_,5); cv.scale(1,.11); radial(cv,0,0,170*k3,[C((0,0,0),(110 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawPicture(back); cv.restore(); cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    S=lambda p:(540+sx+(p[0]-x)*z,FY+sy+p[1]*z)
    if not neg:
        fl_=f-VT(34.31)-3
        if 0<=fl_<8: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),150*(1-fl_/8)))
        for th,p_,s_,kd in HITS:
            n_=f-VT(th)
            if s_>=1.3 and 0<=n_<10: focus(cv,*S(p_),1-n_/10,f//2+7)
        if t<.33: focus(cv,*S(HITS[0][1]),.8,f//3+3,(30,26,40),44)
        if 2.45<t<3.42: focus(cv,*S(HITS[2][1]),.25+.6*smooth(2.45,3.3,t),f//3,(120,60,10),46)
        if 5.84<t<6.62: focus(cv,600,700,.75,f//2,(40,60,140),46)
        if 12.15<t<13.4: focus(cv,*S(bch(t)),.6*smooth(12.15,12.5,t),f//2,(120,60,10),44)
        if 38.0<t<39.3: focus(cv,*S((horx(t),-300)),.6,f//2,(80,60,40),44)
        hud(cv,t)
if __name__=='__main__':
    surf=skia.Surface(W,H)
    if sys.argv[1]=='s':
        fs=[VT(float(v)) for v in sys.argv[2].split(',')]; ims=[]; import cv2,time; q0=time.time(); w_=int(sys.argv[3]) if len(sys.argv)>3 else 360; cols=int(sys.argv[4]) if len(sys.argv)>4 else 7
        for f in fs: frame(surf,min(N-1,f)); im=cv2.resize(surf.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(w_,w_*16//9),interpolation=3); cv2.putText(im,f'{f/60:.2f}',(6,w_//22+8),0,w_/800+.1,(0,0,255),1); ims.append(im[:int(w_*1.42)])
        print('s/frame',round((time.time()-q0)/len(fs),2))
        while len(ims)%cols: ims.append(ims[0]*0)
        cv2.imwrite('/tmp/ref/d.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,90]); print(N)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=(int(sys.argv[3]),min(N,int(sys.argv[4]))) if len(sys.argv)>3 else (0,N)
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); print('done',N)
