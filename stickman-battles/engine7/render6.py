from draw6 import *
from draw6 import _D
T=slow(); N=len(T); VT=lambda t:next((i for i,v in enumerate(T) if v>=t-1e-9),N); EV={k:VT(v) for k,v in TH.items()}
PNK=(255,96,140); YEL=(255,188,20); BLU2=(60,120,240)
def bj(t):          # his joints at his present size
    q=B.at(t).copy(); k=szB(t); q[:,0]=q[0,0]+(q[:,0]-q[0,0])*k; q[:,1]*=k; return q
def bp(t,n): p=bj(t)[J[n]]; return (float(p[0]),float(p[1]))
def un(t,X,Y): k=szB(t); x0=hx(B,t); return x0+(X-x0)/k,Y/k
import types; BJ=types.SimpleNamespace(at=bj)
W_ARM='R' if jp(A,2.55,'haR')[0]>jp(A,2.55,'haL')[0] else 'L'; print('arm',W_ARM); D_ARM='L' if W_ARM=='R' else 'R'      # the arm that is lost, the arm that draws
sh_=lambda t:jp(A,t,'sh'+W_ARM); ha_=lambda t:jp(A,t,'ha'+W_ARM); el_=lambda t:jp(A,t,'el'+W_ARM)
# hammer
HAN=lambda t: lerp(-118,-20,clamp((t+.05)/.55)**1.7)+46*smooth(.52,.72,t)
def hamp(t): a,b=jp(A,t,'haL'),jp(A,t,'haR'); return midp(a,b)
def hhead(t,r=270): h=hamp(t); a=math.radians(HAN(t)); return (h[0]+math.cos(a)*r,h[1]+math.sin(a)*r)
W1=hhead(.5)
GLV=(jp(A,2.55,'ha'+W_ARM)[0]+70,jp(A,2.55,'ha'+W_ARM)[1]); 
XC=hx(A,3.4)+190; MZ=(XC+138,-92.)
BL=[(3.62,3.95),(3.89,4.22),(4.17,4.50)]
BX=[bp(b,'haL')[0]-46 for _,b in BL]; BY=[bp(b,'haL')[1]+(0,60,-20)[i] for i,(_,b) in enumerate(BL)]
SM=(bp(7.2,'chest')[0]-20,bp(7.2,'chest')[1]-30); FAL=(bp(7.85,'head')[0],-8.)
CLX=[hx(A,10.6)+400,hx(A,10.6)+265,hx(A,10.6)+130]; CLT=[11.15,11.65,12.15]
AX_=hx(A,13.75)+14; XB_=hx(B,17.4)
HITS=[('w1',W1,1.0,'E'),('punch',GLV,1.9,'P'),('smash',SM,2.3,'P'),('crush',(XB_,-40.),3.,'P')]
SHK=dict(w1=18,arm=20,redraw=14,punch=44,can=14,f1=14,f2=14,f3=16,wcan=20,floor=26,rock=14,smash=62,fall=38,rub1=22,rub2=26,clones=16,c1=16,c2=18,c3=20,pass_=60,big=36,touch=46,crush=88,jar=16)
CRS=[('fall',FAL,.9,35),('pass_',(AX_+250,-8.),.9,45),('pass2',(AX_-250,-8.),.9,46),('crush',(XB_,-8.),1.8,55)]
HOLE=236.
def tipy(t):         # tip of the giant pencil
    if t<16.1: return -760+10*math.sin(t*5)
    if t<16.65: u=clamp((t-16.16)/.49)**2.2; return lerp(-760,-475*.42-26,u)
    return -475*.42-26+ (t-16.65)*330
def ycut(t): return -(475*szB(t)+30)
# ---------------- camera
_g=np.arange(0,21.6,1/60.); _c=[]
for t in _g:
    pa,pb=A.at(t)[:,:2],bj(t)[:,:2]; P_=[]
    if not(5.85<t<6.95): P_.append(pa)
    if not(8.72<t<9.95): P_.append(pb)
    if t<.6: h=hhead(t); P_.append(np.array([[h[0]-150,h[1]-60],[h[0]+130,h[1]+60]]))
    if 5.5<t<7.: P_.append(np.array([[FX0-190,-300],[FX0+190,0]]))
    if 6.5<t<7.2: P_.append(np.array([[B_-460,-560]]))
    if 8.7<t<10.: P_.append(np.array([[hx(A,9.)+330,-460]]))
    if 12.6<t<14.3: P_.append(np.array([[AX_-330,-800],[AX_+330,0]]))
    if 14.7<t<18.9: P_.append(np.array([[XE-200,-1080],[XE+190,0]]))
    q=np.vstack(P_); x0,x1,y0=q[:,0].min()-70,q[:,0].max()+70,q[:,1].min()-50; x1=max(x1,x0+560); _c.append(((x0+x1)/2,min(1.62,1080/(x1-x0),1100/max(300,-y0))))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
_c=np.stack([_gf(_c[:,0],8,mode='nearest'),_gf(_c[:,1],9,mode='nearest')],1); CX=lambda t:np.interp(t,_g,_c[:,0]); CZ=lambda t:np.interp(t,_g,_c[:,1])
PUSH=[(-4.,.30,.48,.62,.85,1.14,(W1[0]-40,0)),(4.,.90,1.04,1.18,1.35,1.22,(ha_(1.05)[0],0)),(2.,1.45,1.95,2.06,2.25,1.16,(hx(A,1.9)+90,0)),(-5.,2.38,2.54,2.66,2.95,1.24,GLV),(3.,3.36,3.44,3.7,3.9,1.08,(XC+80,0)),(4.,5.0,5.05,5.2,5.4,1.12,(XC,0)),(-4.,7.05,7.19,7.30,7.6,1.20,SM),(-2.5,13.5,13.74,13.9,14.2,1.06,(AX_,0)),(3.,16.7,18.3,18.75,19.0,1.18,(XB_-60,0)),(-2.,20.1,20.75,30,31,1.30,(XB_-120,0))]
camy=lambda t: 0
def cam(t,f):
    x,z=float(CX(t)),float(CZ(t)); sx=sy=ro=0.; ro+=1.2*math.sin(t*1.15); bt=(f/60./PB)%1; z*=1+(.013+.03*smooth(16.65,16.8,t)*(1-smooth(18.6,18.7,t)))*math.exp(-bt*PB/.08)
    for k,a in SHK.items():
        d=(f-EV[k])/60.
        if 0<=d<.7: e=a*math.exp(-d/.13); sx+=e*math.sin(d*95+len(k)); sy+=e*math.cos(d*83); ro+=e*.035*math.sin(d*70)
        if 0<=d<.5 and k in('arm','punch','smash','wcan','redraw'): z*=1+.055*math.exp(-d/.10)*(a/30)
    if 16.65<t<18.7: g=4+7*((t-16.65)/2.05)**2; sx+=g*math.sin(f*2.1); sy+=g*math.cos(f*2.7)
    for c_,a0,a1,b0,b1,g,(px,py) in PUSH:
        q=smooth(a0,a1,t)*(1-smooth(b0,b1,t))
        if q>0: x=lerp(x,px,q*.75); z*=1+(g-1)*q; ro+=q*c_
    return x,-262.,z,sx,sy,ro
def focus(cv,cx,cy,k,seed,col=(20,18,30),n=54):
    if k<=.02: return
    r=rnd(seed)
    for i in range(n):
        an=r.uniform(0,6.283); r0=r.uniform(640,900)*(1.25-.35*k); wd=r.uniform(.006,.022)*k; cv.drawPath(path_of([(cx+math.cos(an)*r0,cy+math.sin(an)*r0),(cx+math.cos(an-wd)*1900,cy+math.sin(an-wd)*1900),(cx+math.cos(an+wd)*1900,cy+math.sin(an+wd)*1900)],True),fill(col,210*k))
# ---------------- bars on the screen can be rubbed out too
def barA(t): return 470-150*smooth(9.0,9.14,t)-150*smooth(9.5,9.64,t)
def hud(cv,t,f):
    def lev(ks):
        v=g=1.
        for tm,dv in ks:
            if t>=tm: v-=dv; g-=dv*smooth(tm+.25,tm+.6,t)
        return v,g
    a,ag=lev([(1.05,.10),(5.60,.12)]); b,bg=lev([(2.55,.16),(7.20,.26),(18.70,.5)])
    x1=barA(t); bar(cv,40,x1,150,a,ag,YEL,False,0)
    if t>9.0: r=rnd(4); [cv.drawLine(x1+r.uniform(-4,6),124+i*7,x1+r.uniform(-6,8),131+i*7,stroke((255,255,255),7)) for i in range(8)]
    L=430*max(.17,szB(t)); bar(cv,1040-L,1040,150,max(b,0),max(bg,0),PNK,True,0)
    text(cv,'PENCIL',128,212,40,(236,150,0),(255,255,255)); text(cv,'ERASER',955,212,40,(236,60,110),(255,255,255))
NGR=('smash','crush')
def frame(surf,f):
    t=T[f]; cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,f); a,b=A.at(t),B.at(t); neg=any(EV[k]<=f<EV[k]+(3 if k=='smash' else 5) for k in NGR); FY=1325+camy(t); tr=(540+sx,FY+sy,math.radians(ro),z,x); bs=f//5; k_=szB(t)
    cv.clear(skia.ColorWHITE if not neg else C((14,10,24)))
    if not neg: p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,860),1250,[C((255,255,255)),C((253,253,255)),C((238,240,245))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,H)],[C((226,229,236)),C((252,252,254))])); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.translate(-540-sx,-FY-sy); cv.drawRect(skia.Rect.MakeLTRB(-300,FY+sy,W+300,H+400),p); cv.restore()
    def world(c): c.translate(540+sx,FY+sy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    gap=clamp((t-5.40)/.20) if t<6.9 else 1-smooth(6.9,7.15,t)
    # he jumps up to the bar on the screen
    hw=smooth(8.72,9.0,t)*(1-smooth(9.68,9.98,t)); bdx=bdy=0.
    if hw>0:
        tx=(barA(t)+34-540-sx)/z+x+26*math.sin(t*34); ty=(168-FY-sy)/z+8*math.cos(t*27); h0=midp(bp(t,'haL'),bp(t,'haR')); bdx=(tx-h0[0])*hw; bdy=(ty-h0[1])*hw
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,2500))
    for F_,c in((A,(255,196,60)),(BJ,(255,130,165))):
        if F_ is A and 5.8<t<6.5 or F_ is BJ and 8.6<t<10.2: continue
        for n in('haL','haR'): trail(w,F_,t,n,c,38)
        for n in('ftL','ftR'): trail(w,F_,t,n,c,42)
    if 7.26<t<7.8:
        for q_ in('head','hip'): trail(w,BJ,t,q_,(255,130,165),64,170,.11)
    if 5.82<t<5.98: trail(w,A,t,'hip',(255,196,60),80,170,.10)
    back=R1_.finishRecordingAsPicture()
    La=[]
    for k2,p_,s_,kd in HITS:
        n_=f-EV[k2]
        if 0<=n_<12: e=1.4*s_*math.exp(-n_/4.); La.append((p_[0],p_[1],100,1.1*e,.85*e,.6*e,120*s_**.5))
    if 6.4<t<7.2: La.append((jp(A,t,'hip')[0]-120,jp(A,t,'hip')[1]+60,80,1.2,.6,.1,190))
    Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0); r=rnd(f//2)
    def lay(P_,cut=None,cw=60):
        if not P_: return
        r_=render(P_,tr,La)
        if r_ is None: return
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.95).astype(np.uint8),a_); M_[...,2]=np.minimum((hi*.85).astype(np.uint8),a_)
        if cut: wipe_scr(lambda: c_.drawImage(img(M_),r_[1],r_[2]),cut,cw)
        else: c_.drawImage(img(M_),r_[1],r_[2])
    def wipe_scr(fn,paths,cw):
        c_.saveLayer(None,None); fn(); c_.save(); world(c_); q=stroke((0,0,0),cw); q.setBlendMode(skia.BlendMode.kDstOut); q.setPathEffect(skia.DiscretePathEffect.Make(12,7,3)); [c_.drawPath(path_of(p),q) for p in paths if len(p)>1]; c_.restore(); c_.restore()
    def W2(fn): c_.save(); world(c_); fn(c_); c_.restore()
    # ---------- things behind the fighters
    # the rocket
    if 6.40<=t<7.2:
        h=jp(A,t,'hip'); h2=jp(A,min(7.19,t+.02),'hip'); h1=jp(A,t-.02,'hip') if t>6.43 else h; an=math.degrees(math.atan2(h2[1]-h1[1],h2[0]-h1[0])); rk=(h[0]+30,h[1]+70)
        def fn(c):
            c.save(); c.translate(*rk); c.rotate(an); r8=rnd(f)
            for i,(c1,l_) in enumerate((((255,120,20),190),((255,200,50),130),((255,255,235),70))): L=l_*r8.uniform(.8,1.25); wd=(40,27,14)[i]; c.drawPath(path_of([(-180,-wd),(-180-L*.5,-wd*.8),(-180-L,0),(-180-L*.5,wd*.8),(-180,wd)],True),fill(c1))
            obj(c,'rocket',ROCKET,1,1,bs); c.restore()
        W2(fn)
    # ---------- the fighters
    am=None; gone=''; tool=None; cut=None
    drawT=None          # where his pencil is drawing now
    if t<.72: pass
    if .98<=t<2.0: gone=W_ARM if t>1.12 else ''
    if .98<=t<=1.12: u=clamp((t-.98)/.13); pth=[ha_(t),el_(t),midp(sh_(t),el_(t),.25)]; pth[0]=(pth[0][0]+30,pth[0][1]-6); q_=dens(pth,10); cut=[q_[:max(2,int(len(q_)*u))]]; cut=[[(q[0]+(12 if i%2 else -12),q[1]+(14 if i%2 else -14)) for i,q in enumerate(cut[0])]]
    pen=lambda P,u=1.: ('ha'+D_ARM,P[0],P[1],u,1.)
    if 1.28<t<2.0:       # draws himself a new arm
        u=clamp((t-1.30)/.62); s0,e0,h0=sh_(t),el_(t),ha_(t); an=math.atan2(h0[1]-e0[1],h0[0]-e0[0]); gx,gy=h0[0]+math.cos(an)*30,h0[1]+math.sin(an)*30; nrm=lambda p,q,d:((lambda L:((-(q[1]-p[1])/L*d),((q[0]-p[0])/L*d)))(math.dist(p,q) or 1)); n1=nrm(s0,e0,17); n2=nrm(e0,h0,16)
        ARM_=[([(s0[0]+n1[0],s0[1]+n1[1]),(e0[0]+n1[0],e0[1]+n1[1]),(h0[0]+n2[0],h0[1]+n2[1])],None,6),([(s0[0]-n1[0],s0[1]-n1[1]),(e0[0]-n1[0],e0[1]-n1[1]),(h0[0]-n2[0],h0[1]-n2[1])],None,6),(circ(gx,gy,56),None,6),(circ(gx-10,gy-40,22),None,6)]; _D.pop('arm',None); rec_=skia.PictureRecorder(); e_=obj(rec_.beginRecording(skia.Rect.MakeWH(10,10)),'arm',ARM_,u,0,bs); rec_.finishRecordingAsPicture(); drawT=(e_,('arm',ARM_,u)); am=pen(e_ or s0,smooth(1.28,1.38,t)*(1-smooth(1.93,2.0,t)))
    elif 2.0<=t<3.04: g=ease(clamp((t-2.0)/.14),'back')*(1-smooth(2.9,3.04,t)); am=('ha'+W_ARM,*ha_(t),0,1+1.9*g*(1.22 if 2.5<t<2.7 else 1),'glo')
    sk=None; org=(0,0)
    if 2.98<t<3.40: sk=('cannon',CANNON,clamp((t-3.0)/.36),0.); org=(XC,0)
    elif 9.95<t<10.6: sk='clones'
    elif 13.02<t<13.62: sk='door'
    elif 14.45<t<16.1: sk=('bigp',BIGP,clamp((t-14.55)/1.45),0.); org=(XE,tipy(t))
    elif 19.2<t<20.0: sk=('jar',JAR,clamp((t-19.25)/.68),0.); org=(XB_,0)
    _nul=skia.PictureRecorder(); nc=_nul.beginRecording(skia.Rect.MakeWH(10,10)); tgt=None
    if isinstance(sk,tuple): e_=obj(nc,sk[0],sk[1],sk[2],0,bs); tgt=(e_[0]+org[0],e_[1]+org[1]) if e_ else None
    elif sk=='clones': u=clamp((t-9.98)/.58)*3; i=min(2,int(u)); tgt=(CLX[i]+40*math.sin(t*60),-430+400*(u-i))
    elif sk=='door': D_d=[(p[0]+AX_,p[1]) for p in dens(door_(HOLE,520),20)]; u=clamp((t-13.05)/.52); tgt=D_d[min(len(D_d)-1,int(len(D_d)*u))]; hg_=lerp(-1060,-322,clamp((t-13.2)/.55)**2.1)+322 if t>=13.2 else -738; tgt=(tgt[0],min(-40,tgt[1]+hg_))
    _nul.finishRecordingAsPicture()
    if tgt:
        s0=jp(A,t,'sh'+D_ARM); d=math.dist(s0,tgt) or 1; rr=min(d,165); P=(s0[0]+(tgt[0]-s0[0])/d*rr,s0[1]+(tgt[1]-s0[1])/d*rr); am=pen(P)
    if am is None and not(t<.72 or 5.62<t<8.0): am=('ha'+D_ARM,*jp(A,t,'ha'+D_ARM),0,1.)
    if .72<=t<1.34: q_=jp(A,t,'ha'+D_ARM); g_=smooth(.72,.84,t)*(1-smooth(1.26,1.34,t)); am=('ha'+D_ARM,hx(A,t)-20,-196,g_,1.) if t<1.28 else am
    if 3.46<=t<4.90: kk=max([math.exp(-(t-t0)/.06)*(t>=t0) for t0,_ in BL]); am=('ha'+D_ARM,hx(A,t)+178-26*kk,-318-46*kk,smooth(3.46,3.6,t)*(1-smooth(4.76,4.9,t)),1.)
    if 16.12<=t<18.95: u=smooth(16.15,16.6,t)*(1-smooth(18.72,18.9,t)); pr=(t>16.6)*(t<18.7); am=('ha'+D_ARM,hx(A,t)+lerp(110,176,u)+pr*4*math.sin(t*70),lerp(-470,-268,u)+pr*5*math.cos(t*61),1-smooth(18.8,18.95,t),1.)
    if 8.84<t<9.86: u=smooth(8.84,8.98,t)*(1-smooth(9.72,9.86,t)); jb=max(0,math.sin((t-8.98)*2*math.pi/.24)); am=('ha'+D_ARM,hx(A,t)+74+30*jb,-392-74*jb,u,1.)
    if t>20.62: tp=max([math.exp(-(f/60.-j*PB)/.07) for j in(42,42.5) if f/60.>=j*PB]+[0]); am=('ha'+D_ARM,XB_-92-34*tp,-214-40*tp,smooth(20.62,20.8,t),1.)
    hold='pencil' if am and am[0]=='ha'+D_ARM else None
    PA=body(a,'M',1,0,am,gone,hold)
    # the eraser's hand
    bm=('haL',*[float(v) for v in b[J['haL'],:2]],0,1.); rub=None
    R_=lambda p,A_,s_=40.:(p[0]+A_*math.sin(t*s_),p[1]+A_*.6*math.cos(t*s_*.77))
    if .36<t<.72: rub=R_(hhead(min(t,.52)),46); wgt=smooth(.36,.46,t)*(1-smooth(.60,.72,t))
    elif .86<t<1.18: u=clamp((t-.98)/.13); q_=dens([ha_(t),el_(t),midp(sh_(t),el_(t),.25)],10); rub=R_(q_[min(len(q_)-1,int(len(q_)*u))],12); wgt=smooth(.86,.97,t)*(1-smooth(1.12,1.18,t))
    elif 4.96<t<5.24: rub=R_((XC+60,-80),70); wgt=smooth(4.96,5.02,t)*(1-smooth(5.16,5.24,t))
    elif 5.36<t<5.95: rub=(FX0+130-260*clamp((t-5.40)/.2),-8+6*math.sin(t*50)); wgt=smooth(5.34,5.40,t)*(1-smooth(5.7,5.95,t))
    else:
        for i,(t0,t1) in enumerate(BL):
            if t1-.10<t<t1+.14: rub=R_((BX[i],BY[i]),16,60); wgt=smooth(t1-.10,t1-.02,t)*(1-smooth(t1+.06,t1+.14,t))
        for i,tc in enumerate(CLT):
            if tc-.12<t<tc+.20: rub=R_((hx(B,t)-190*k_-40,-230),70,46); wgt=smooth(tc-.12,tc-.03,t)*(1-smooth(tc+.12,tc+.20,t))
        if 16.60<t<18.72: rub=(hx(B,t)+90*k_*math.sin(t*38),ycut(t)+8); wgt=smooth(16.60,16.68,t)
    if rub: X_,Y_=un(t,*rub); s0=jp(B,t,'shL'); d=math.dist(s0,(X_,Y_)) or 1; m_=min(d,196); bm=('haL',s0[0]+(X_-s0[0])/d*m_,s0[1]+(Y_-s0[1])/d*m_,wgt,1.)
    showT=t<7.2 or t>8.6
    PB_=scaleprims(body(b,'S',-1,0,bm if showT else None,'','eraser' if showT else None),float(b[0,0]),k_)
    if hw>0:
        for p in PB_:
            p[3]+=bdx; p[4]+=bdy
            if p[0]==0: p[6]+=bdx; p[7]+=bdy
    if 8.7<t<10.: hud(c_,t,f) if not neg else None
    if t<16.6 or True:
        if 5.80<t<6.18:
            c_.save(); world(c_); el=[(FX0+150*math.cos(a_),24+30*math.sin(a_)) for a_ in np.linspace(0,math.pi,24)]; c_.clipPath(path_of([(FX0+2500,24),(FX0+2500,-3000),(FX0-2500,-3000),(FX0-2500,24)]+el[::-1],True),True); m0=c_.getTotalMatrix(); c_.setMatrix(skia.Matrix()); lay(PA); c_.restore()
        elif not(6.18<=t<6.40): lay(PA,cut,64)
        if t<18.70 or t>18.86: lay(PB_)
    # ---------- things in front
    # the hammer
    if t<.80:
        def fn(c):
            def dr(): c.save(); c.translate(*hamp(t)); c.rotate(HAN(t)); obj(c,'ham',HAMMER,1,1 if t<.9 else 0,bs); c.restore()
            if t<.42: dr()
            else:
                u=clamp((t-.42)/.13); h=hamp(t); an=math.radians(HAN(t)); q=lambda a_,b_:(h[0]+math.cos(an)*a_-math.sin(an)*b_,h[1]+math.sin(an)*a_+math.cos(an)*b_); zig=[q(352-i*17,(-118 if i%2 else 118)) for i in range(11)]; q2=[q(170-i*22,(-20 if i%2 else 20)) for i in range(10)]; v=clamp((t-.62)/.14); wipe(c,dr,[zig[:max(1,int(11*u)+1)] if u<1 else zig]+([q2[:max(1,int(10*v)+1)]] if v>0 else []),62,bs)
        W2(fn)
    # the cannon and its balls
    if 3.40<=t<5.20:
        def fn(c):
            pp=1+.35*(1-ease(clamp((t-3.40)/.14),'back')); rc=max([math.exp(-(t-t0)/.05)*(t>=t0) for t0,_ in BL])
            def dr(): c.save(); c.translate(XC-26*rc,0); c.scale(pp,pp); obj(c,'cannon',CANNON,1,1,bs); c.restore()
            if t<5.0: dr()
            else: u=clamp((t-5.0)/.16); zig=[(XC+150-i*22,(-150 if i%2 else 8)) for i in range(12)]; wipe(c,dr,[zig[:max(1,int(12*u)+1)]],70,bs)
        W2(fn)
    for i,(t0,t1) in enumerate(BL):
        if t0<=t<t1+.08:
            u=clamp((t-t0)/(t1-t0)); p=(lerp(MZ[0],BX[i],u),lerp(MZ[1],BY[i],u)-60*u*(1-u))
            def fn(c):
                def dr(): c.save(); c.translate(*p); c.rotate(t*500); obj(c,'ball',BALL,1,1,bs); c.restore()
                if t<t1-.02: 
                    for j in range(6): uu=max(0,u-.03*j); q=(lerp(MZ[0],BX[i],uu),lerp(MZ[1],BY[i],uu)-60*uu*(1-uu)); c.drawCircle(*q,34*(1-j/8),fill((130,132,150),60))
                    dr()
                else: v=clamp((t-t1+.02)/.09); zig=[(p[0]-44+i_*13,p[1]+(-44 if i_%2 else 44)) for i_ in range(8)]; wipe(c,dr,[zig[:max(1,int(8*v)+1)]],30,bs)
            W2(fn)
    # his three doodles
    if 10.60<=t<12.36:
        for i,tc in enumerate(CLT):
            if t>tc+.16: continue
            u=clamp((t-10.64-.42*i)/(tc-10.64-.42*i)); tx=hx(B,tc)-190*szB(tc)-30; X=lerp(CLX[i],tx,u**1.4); q=samp(getc('09_01',-81)[0],.15+((t*1.05+i*.23)%.70)); p=np.zeros((18,3)); p[:,0]=X+q[:,0]-q[0,0]; p[:,1]=-q[:,1]-18; p[:,2]=q[:,2]; p[:,1]*=1; g=ease(clamp((t-10.60)/.12),'back')
            def fn(c):
                def dr(): c.save(); c.translate(X,0); c.scale(g,g); c.translate(-X,0); clone(c,p,1,1,bs); c.restore()
                if t<tc-.02: dr()
                else: v=clamp((t-tc+.02)/.15); zig=[(X+110-i_*7-(110 if i_%2 else -20),-575+i_*53) for i_ in range(12)]; wipe(c,dr,[zig[:max(1,int(12*v)+1)]],96,bs)
            W2(fn)
    # the giant eraser that falls from the sky - and the door he draws in it
    if 12.75<=t<14.95:
        cyb=-1500 if t<12.75 else lerp(-1500,-1060,ease(clamp((t-12.75)/.18))) if t<13.2 else lerp(-1060,-322,clamp((t-13.2)/.55)**2.1); cyb=min(cyb,-322); fall_=clamp((t-13.2)/.55)
        def fn0():
            c_.save(); world(c_); c_.translate(AX_,cyb)
            def bx(x0,y0,x1,y1,rd,ca,cb): p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0,0),skia.Point(x1,0)],[C(mix(ca,(255,255,255),.30)),C(ca),C(ca),C(cb)],[0,.14,.68,1])); rr=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0,y0,x1,y1),rd,rd); c_.drawRRect(rr,p); c_.drawRRect(rr,stroke(INK,11))
            bx(-318,-60,318,318,44,(255,120,152),(214,60,104)); r8=rnd(8); [c_.drawLine(X,Y,X+r8.uniform(-14,14),Y+r8.uniform(4,14),stroke((225,84,122),4,120)) for X,Y in [(r8.uniform(-290,290),r8.uniform(20,300)) for _ in range(44)]]
            bx(-332,-318,332,20,30,(48,112,236),(20,60,170)); bx(-332,-92,332,-40,8,(236,240,248),(170,178,196)); bx(-332,-268,332,-236,8,(236,240,248),(170,178,196))
            c_.drawLine(-286,-196,-286,-120,stroke((255,255,255),16,170)); c_.drawLine(-276,60,-276,230,stroke((255,255,255),16,150)); c_.restore()
        du=clamp((t-13.05)/.52); op=smooth(13.60,13.68,t)
        c_.saveLayer(None,None); fn0(); c_.save(); world(c_); hgt=cyb+322; dr_=[(p[0]+AX_,p[1]+hgt) for p in dens(door_(HOLE,520),20)]
        if op>0: q=skia.Paint(AntiAlias=True); q.setBlendMode(skia.BlendMode.kDstOut); q.setAlphaf(op); c_.drawPath(path_of(dr_,True),q)
        if t>14.25:                     # it crumbles away
            v=clamp((t-14.25)/.6); q=stroke((0,0,0),120); q.setBlendMode(skia.BlendMode.kDstOut); q.setPathEffect(skia.DiscretePathEffect.Make(16,14,2)); zig=[(AX_+(-420 if i%2 else 420),-690+i*42) for i in range(18)]; c_.drawPath(path_of(zig[:max(1,int(18*v))+1]),q)
        c_.restore(); c_.restore()
        def fn(c):
            if du>0: qq=dr_[:max(2,int(len(dr_)*du))]; al=1-smooth(14.25,14.5,t); [c.drawPath(path_of([(a_+rnd(bs*31+j*7+i).uniform(-3,3),b_+rnd(bs*17+j*5+i).uniform(-3,3)) for i,(a_,b_) in enumerate(qq)]),stroke((40,40,48),9-3*j,240*al)) for j in range(2)]
        if t<14.5: W2(fn)
    # the giant pencil
    if 16.1<=t<19.15:
        ty=tipy(t); k=1. if t<18.72 else 1-smooth(18.72,18.95,t); al=1-smooth(18.95,19.15,t)
        def fn(c):
            pp=1+.12*(1-ease(clamp((t-16.1)/.16),'back'))
            def dr(): c.save(); c.translate(XE,ty); c.scale(pp,pp); obj(c,'bigp',BIGP,1,k,bs); c.restore()
            if al<1: c.saveLayerAlpha(None,int(255*al))
            if t<16.65: dr()
            else:
                yc=ycut(t) if t<18.7 else -40; c.save(); r9=rnd(bs+3); top=yc; ed=[(XE-190+i*20,yc+r9.uniform(-13,13)) for i in range(20)]; c.clipPath(path_of([(XE-190,-2500)]+ed+[(XE+190,-2500)],True),True); dr(); c.restore(); c.drawPath(path_of(ed[2:18]),stroke((90,86,96),5,200))
            if al<1: c.restore()
        W2(fn)
    # the jar
    if t>=20.0:
        gj=ease(clamp((t-20.0)/.13),'back')*.12+.88
        def fn(c): c.save(); c.translate(XB_,0); c.scale(gj,2-gj); c.drawPath(path_of(JAR[0][0],True),fill((150,220,250),60)); obj(c,'jar',JAR,1,1,bs); c.drawLine(44,-90,44,-50,stroke((255,255,255),7,200)); c.restore()
        W2(fn)
    # sketches in progress (he is still drawing them)
    def fn(c):
        if isinstance(sk,tuple): c.save(); c.translate(*org); obj(c,sk[0],sk[1],sk[2],0,bs,2.0 if sk[0]=='bigp' else 1.5); c.restore()
        elif sk=='clones':
            u=clamp((t-9.98)/.58)*3
            for i in range(3):
                q=samp(getc('09_01',-81)[0],.15+i*.23); p=np.zeros((18,3)); p[:,0]=CLX[i]+q[:,0]-q[0,0]; p[:,1]=-q[:,1]-18
                if u>i: clone(c,p,clamp(u-i),0,bs)
        if drawT: nm,it,u=drawT[1]; _D.pop('arm',None); obj(c,'arm',it,u,0,bs,1.9)
        tg=tgt if tgt else (drawT[0] if drawT else None)
        if tg and am:            # the line of graphite between pencil and paper
            s0=jp(A,t,'sh'+D_ARM); h=(am[1],am[2]); d=math.dist(s0,h) or 1; tip=(h[0]+(h[0]-s0[0])/d*76,h[1]+(h[1]-s0[1])/d*76)
            if math.dist(tip,tg)>30:
                m_=midp(tip,tg); r8=rnd(f//2)
                for j in range(3): pa=skia.Path(); pa.moveTo(*tip); pa.quadTo(m_[0]+r8.uniform(-60,60),m_[1]+r8.uniform(-70,40),*tg); c.drawPath(pa,stroke((70,70,80) if j else (255,196,50),(5,3.4,2)[j],190))
            radial(c,*tg,46,[C((255,226,110),230),C((255,190,30),90),C((255,190,30),0)],[0,.4,1])
    W2(fn); met_=Lm.makeImageSnapshot()
    # ---------------- effects
    R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-4000,-4000,5000,2500))
    def smear(p,d,seed,s_=150):       # what a rubber leaves on paper
        if 0<=d<1.0: r8=rnd(seed); [w.drawLine(p[0]+r8.uniform(-s_,s_)*.6,p[1]+r8.uniform(-s_,s_)*.5,p[0]+r8.uniform(-s_,s_),p[1]+r8.uniform(-s_,s_)*.5,stroke((196,190,200),r8.uniform(10,34),46*(1-d))) for _ in range(9)]
    for tq,p_,n_,s_ in((.50,W1,46,150),(1.06,midp(sh_(1.05),ha_(1.05)),40,90),(5.06,(XC+20,-70),50,150),(5.45,(FX0+40,-12),34,120),(5.55,(FX0-60,-12),34,120))+tuple((t1,(BX[i],BY[i]),26,60) for i,(_,t1) in enumerate(BL))+tuple((tc,(hx(B,tc)-190*szB(tc)-30,-230),50,140) for tc in CLT): smear(p_,t-tq,int(tq*100),s_); crumbs(w,p_,t-tq,int(tq*100)+3,n_,520,.5 if 5.3<tq<5.7 else 1.3)
    if 9.02<t<10.6:
        for tq in(9.05,9.2,9.35,9.55,9.7): crumbs(w,((barA(tq)+20-540)/z+x,(170-FY)/z),t-tq,int(tq*100),18,300)
    if 16.65<t<20:
        for i in range(int((min(t,18.7)-16.65)/.05)): t0=16.65+i*.05; crumbs(w,(hx(B,t0)+rnd(i).uniform(-120,120),ycut(t0)),t-t0,900+i,7,460,1.1,240)
        if t<18.7: q=(hx(B,t),ycut(t)); r8=rnd(f//2); [w.drawLine(q[0]+math.cos(a_)*60,q[1]+math.sin(a_)*20,q[0]+math.cos(a_)*r8.uniform(150,320),q[1]+math.sin(a_)*r8.uniform(50,130),stroke((255,170,40),r8.uniform(3,8),200)) for a_ in [r8.uniform(0,6.28) for _ in range(12)]]
    if 13.75<t<15.2: crumbs(w,(AX_-320,-20),t-13.75,71,40,900,1.2,200); crumbs(w,(AX_+320,-20),t-13.75,72,40,900,1.2,200)
    if 14.25<t<16: [crumbs(w,(AX_+rnd(i+50).uniform(-320,320),-620+i*55),t-14.27-i*.045,800+i,20,300) for i in range(11)]
    for tq,p_,R_2 in((2.0,(ha_(2.0)[0]+20,ha_(2.0)[1]),120),(3.40,(XC,-70),170),(6.44,(FX0-380,-1000),200),(16.1,(XE,-900),330),(20.02,(XB_,-70),130),(3.0,(ha_(3.0)[0],ha_(3.0)[1]),80))+tuple((10.6,(CLX[i],-230),130) for i in range(3)): poof(w,p_,t-tq,int(tq*10)+int(p_[0]),R_2)
    d=t-7.20
    if 0<=d<.75:
        r8=rnd(66)
        for i in range(26): a_=r8.uniform(0,6.283); R9=r8.uniform(40,260)*(1-math.exp(-7*d)); s9=r8.uniform(34,86)*(1-d/.75); q=(SM[0]+math.cos(a_)*R9,SM[1]+math.sin(a_)*R9*.85-60*d); radial(w,*q,s9*1.5+1,[C((255,250,200),255*(1-d/.75)),C((255,170,40),220*(1-d/.75)),C((240,80,20),120*(1-d/.75)),C((120,110,120),0)],[0,.3,.65,1])
        for i in range(12): a_=r8.uniform(0,6.283); v=r8.uniform(500,1300); X=SM[0]+math.cos(a_)*v*d; Y=min(-8,SM[1]+math.sin(a_)*v*d+1500*d*d); w.save(); w.translate(X,Y); w.rotate(r8.uniform(-900,900)*d); s9=r8.uniform(10,26); pa=path_of([(-s9,-s9*.6),(s9*.8,-s9),(s9,s9*.7),(-s9*.5,s9)],True); w.drawPath(pa,fill((232,58,48) if i%2 else (236,240,248))); w.drawPath(pa,stroke(INK,4)); w.restore()
    for t0,_ in BL:
        d=t-t0
        if 0<=d<.3: radial(w,*MZ,150*(1+d*2),[C((255,255,235),255*(1-d/.3)),C((255,190,60),200*(1-d/.3)),C((255,130,30),0)],[0,.35,1]); puffs(w,(MZ[0]+20,MZ[1]+20),d,int(t0*100),9,60,260,.5,(190,188,194),120,170)
    if 6.42<t<8.0:
        for i in range(40):
            t0=6.42+i*.02
            if t0<t and t0<7.2: h=jp(A,t0,'hip'); d=t-t0; u=d/.7; (w.drawCircle(h[0]-140-20*u,h[1]+40,(26+50*u),fill((214,214,222),150*(1-u))),w.drawCircle(h[0]-140-20*u,h[1]+40,(26+50*u),stroke(GRA,3,120*(1-u)))) if u<1 else None
    for t0s,F_,n_,dx_ in((2.57,BJ,7,90),(.99,BJ,3,60),(2.12,A,4,-70),(4.58,BJ,6,70)):
        for q in range(n_):
            t0=t0s+q*.05
            if t0<t<t0+.7: p_=(F_.at(t0)[J['toR']],F_.at(t0)[J['toL']]); X=max(p_,key=lambda v:v[1])[0]; puffs(w,(float(X),-5),t-t0,int(t0*100)+q,3,40,dx_)
    if 13.1<t<13.76:         # shadow of what is coming
        u=clamp((t-12.8)/.95); w.save(); w.translate(AX_,2); w.scale(1,.09); radial(w,0,0,420,[C((0,0,0),200*u),C((0,0,0),130*u),C((0,0,0),0)],[0,.7,1]); w.restore()
    if t>18.86 and t<20.05 or t>20.1:        # tiny and furious
        q=(hx(B,t),-70); r8=rnd(f//6); [w.drawLine(q[0]+math.cos(a_)*62*1.0,q[1]-20+math.sin(a_)*62,q[0]+math.cos(a_)*82,q[1]-20+math.sin(a_)*82,stroke((236,60,110),5)) for a_ in(-2.2,-1.57,-.95)] if (f//8)%3 else None
    for k2,p_,s_,kd in HITS:
        n_=f-EV[k2]; d=t-TH[k2]
        if n_<0 or n_>50: continue
        pal=dict(E=[PNK,(255,190,206),(150,150,162),(255,255,255)],P=[YEL,(255,120,40),(255,236,150),(60,60,70)])[kd]; dd=max(d,n_/60*.45); sd=sum(map(ord,k2)); c1,c2=dict(E=(PNK,BLU2),P=((255,150,20),(60,60,72)))[kd]
        sparks(w,p_,dd,sd,int(36*s_),pal,1500*s_**.6,.42*(1+.4*(s_>2)),1900,None,180,6.5*s_**.5); ring(w,p_,n_/60,170*s_,c1,14*s_**.6); ring(w,p_,n_/60-.05,260*s_,c2,8,.42)
        if n_<12: g=math.exp(-n_/3.5); radial(w,*p_,190*s_**.7,[C((255,255,250),255*g),C(mix(c1,(255,255,255),.4),200*g),C(c1,70*g),C(c1,0)],[0,.22,.5,1])
        if n_<6 and not neg: r=rnd(sd+n_//2); sc_=s_*(.75+.25*min(1,n_/2))*(1-smooth(3,6,n_)*.5); burst(w,r,p_,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p_,110,13,r.uniform(0,28),sc_)
    TC=dict(TH,pass2=13.75)
    for cn,CR_,cs,sd0 in CRS:
        d=t-TC[cn]
        if d<0 or d>2.2: continue
        r=rnd(sd0); fd_=1-smooth(1.0,1.6,d)
        for i in range(11):
            s0=r.choice((-1,1)); X=CR_[0]+s0*r.uniform(0,30); pth=[(X,0)]
            for q in range(4): X+=s0*r.uniform(40,125)*cs*min(1,d/.07); pth.append((X,r.uniform(3,26)*(1 if q%2 else .3)))
            w.drawPath(path_of(pth),stroke(INK,5-i*.25,235*fd_))
        puffs(w,(CR_[0],-4),d,71+sd0,int(26*cs),105*cs**.5,0,1.05,(188,184,190),420*cs**.6,170 if cn!='crush' else 230); ring(w,(CR_[0],-20),d,360*cs,(120,120,130),12,.4)
    front=R2_.finishRecordingAsPicture()
    if not neg:
        ly=skia.Paint(); ly.setAlphaf(.30*(1-.75*gap)); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(540+sx,FY+sy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-540-sx,-FY-sy); cv.drawImage(met_,0,0); cv.restore(); cv.save(); world(cv); cv.scale(1,-1); cv.drawPicture(front); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY+sy),skia.Point(0,FY+sy+430)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        r=rnd(4); HC=SM if t<10 else (XB_,-60.); cc0=(540+(HC[0]-x)*z,FY+HC[1]*z)
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc0[0]+math.cos(an)*r0,cc0[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc0[0]+math.cos(an-wd)*1700,cc0[1]+math.sin(an-wd)*1700),(cc0[0]+math.cos(an+wd)*1700,cc0[1]+math.sin(an+wd)*1700)],True),fill((255,255,255)))
    cv.save(); world(cv); lineC=stroke((150,154,166) if not neg else (255,255,255),2.5); L0,L1=FX0+150-300*gap,FX0+150
    if gap>0 and 5.35<t<7.2:
        el=[(FX0+(150+rnd(i).uniform(-7,7))*math.cos(a_),24+(30+rnd(i+90).uniform(-4,4))*math.sin(a_)) for i,a_ in enumerate(np.linspace(0,6.2832,40)[:-1])]; cv.save(); cv.clipRect(skia.Rect.MakeLTRB(L0-6,-60,FX0+400,400)); p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-6),skia.Point(0,54)],[C((150,146,160)),C((222,220,228)),C((255,255,255))],[0,.45,1])); cv.drawPath(path_of(el,True),p); cv.drawPath(path_of(el,True),stroke((92,88,102),6)); cv.restore()
        cv.drawLine(-5000,1,L0,1,lineC); cv.drawLine(L1,1,6000,1,lineC)
        if t>6.9: cv.drawPath(path_of([(L1-150+300*0+i*10-150,rnd(bs+i).uniform(-3,3)) for i in range(int(30*(1-gap))+1)]) if gap<.97 else path_of([(L1,0),(L1+1,0)]),stroke(GRA,5))
    else: cv.drawLine(-5000,1,6000,1,lineC)
    for hx_,low_,k3 in((float(a[0,0]),float(a[:,1].max()),0 if gap>.5 else 1),(float(b[0,0])+bdx,float(bj(t)[:,1].max())+bdy,k_)):
        up=clamp(1-(-low_-20)/520)*min(1,k3*1.2); cv.save(); cv.translate(hx_,5); cv.scale(1,.11); radial(cv,0,0,165*max(.2,k3)+1,[C((0,0,0),(110 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawPicture(back); cv.restore()
    cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    q_=f-EV['crush']-5
    if 0<=q_<14: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),240*(1-q_/14)**1.4))
    fl_=f-EV['smash']-3
    if 0<=fl_<6: cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),120*(1-fl_/6)))
    if not neg:
        S=lambda p:(540+sx+(p[0]-x)*z,FY+sy+p[1]*z)
        for k2,p_ in(('w1',W1),('punch',GLV),('smash',SM),('crush',(XB_,-60.))):
            n_=f-EV[k2]
            if 0<=n_<11: focus(cv,*S(p_),1-n_/11,f//2+7)
        if t<.42: focus(cv,*S(hhead(t)),.75,f//3+3,(30,26,40),44)
        if 2.25<t<2.55: focus(cv,*S(GLV),smooth(2.25,2.45,t)*.8,f//2,(120,20,20),44)
        if 6.7<t<7.2: focus(cv,*S(SM),smooth(6.7,7.1,t)*.8,f//2,(90,50,10),44)
        if 14.6<t<16.1: focus(cv,540,420,.2+.7*smooth(14.6,16.0,t),f//4,(70,70,82),44)
        if 16.65<t<18.7: focus(cv,*S((XB_,-120.)),.55+.45*smooth(16.65,18.6,t),f//2,(110,60,10),50)
    if not 8.7<t<10.: hud(cv,t,f)
if __name__=='__main__':
    surf=skia.Surface(W,H)
    if sys.argv[1]=='s':
        fs=[int(v) if float(v)>=60 or v=='0' else VT(float(v)) for v in sys.argv[2].split(',')]; ims=[]
        for f in fs: frame(surf,min(N-1,f)); ims.append(surf.toarray()[...,:3][::2,::2].copy())
        import cv2
        ims=[cv2.resize(i,(360,640),interpolation=3) for i in ims]
        while len(ims)%7: ims.append(ims[0]*0)
        o=np.vstack([np.hstack(ims[i:i+7]) for i in range(0,len(ims),7)]); q=o if surf.toarray().shape[-1] and surf.imageInfo().colorType()==skia.kBGRA_8888_ColorType else o[...,::-1]; cv2.imwrite('/tmp/ref/d.jpg',o,[1,90]); print(N)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=(int(sys.argv[3]),min(N,int(sys.argv[4]))) if len(sys.argv)>3 else (0,N)
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); json.dump(dict(N=N,EV=EV,T=T),open('r6.json','w')); print('done',N)
