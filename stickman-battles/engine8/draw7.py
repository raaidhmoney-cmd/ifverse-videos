import re
src=open('/home/claude/studio/usb7/fxlib.py').read().replace('from met6 import *','from met7 import *'); exec(src)
exec(open('/home/claude/studio/usb7/draw6.py').read().replace('from fxlib import *','').split('def crumbs')[0])
def kf(t,K_):
    if t<=K_[0][0]: return K_[0][1]
    for (a,u),(b,v) in zip(K_,K_[1:]):
        if t<b: w=(t-a)/(b-a); w=w*w*(3-2*w); return tuple(x+(y-x)*w for x,y in zip(u,v)) if isinstance(u,tuple) else u+(v-u)*w
    return K_[-1][1]
P2=lambda F_,t,n: jp(F_,t,n)
# ---------------- SHIELD: centre relative to the chest, turn to the viewer, tilt
SHK_=[(0,(96,-62,.55,-.2)),(.36,(78,-52,.55,-.16)),(.95,(112,10,.62,0)),(1.95,(112,16,.62,0)),(3.3,(118,10,.62,0)),(3.46,(176,-20,.35,0)),(3.8,(112,12,.62,0)),(4.34,(112,10,.62,0)),(4.54,(112,-52,.50,-.06)),(9.2,(110,-46,.50,-.04)),(9.7,(128,0,.86,0)),(10.42,(128,0,.86,0)),(10.55,(186,-6,.62,0)),(10.75,(128,0,.86,0)),(11.7,(128,0,.86,0)),(11.95,(112,12,.62,0)),(15.0,(108,16,.62,0)),(19.3,(108,14,.62,0)),(19.58,(118,-58,.5,-.12)),(19.80,(118,-50,.5,-.1)),(19.90,(186,-24,.36,0)),(20.15,(104,26,.62,0)),(24.6,(108,20,.70,0)),(29.6,(112,10,.62,0)),(30.72,(116,4,.60,0)),(30.88,(120,-58,.5,-.12)),(31.2,(112,8,.6,0)),(32.05,(114,4,.6,0)),(32.22,(122,-54,.5,-.12)),(32.6,(112,6,.6,0)),(33.05,(114,-6,.6,0)),(33.24,(118,-62,.5,-.14)),(33.5,(112,-20,.6,0)),(33.74,(110,-66,.5,-.16)),(34.05,(70,-20,.4,0)),(34.30,(196,-66,.30,.05)),(34.55,(200,-60,.32,0)),(35.0,(112,14,.62,0)),(38.3,(112,14,.62,0)),(38.55,(118,-50,.5,-.1)),(43,(114,-36,.52,-.06))]
def shc(t):
    c=P2(A,t,'chest'); k=kf(t,SHK_); jx=0
    for th in HSH: d=t-th; jx-=20*math.exp(-d/.07) if 0<=d<.5 else 0
    return (c[0]+k[0]+jx,c[1]+k[1]),k[2],k[3]
HSH=[19.60,.33,4.58,6.64,7.16,7.94,8.50,9.08,30.88,32.23,33.24,33.74]
# ---------------- SPEAR / SWORD hand of the Spartan
THR=[(1.27,.16),(13.47,1.50),(16.46,.10),(17.62,.62),(22.42,.14),(23.20,.14)]
AMP={}
def ext(t):
    e=0.
    for th,h in THR:
        if th-.42<t<th+h+.40: e+= -smooth(th-.42,th-.16,t)*(1-smooth(th-.15,th-.05,t))*.75+AMP.get(th,1.)*smooth(th-.15,th,t)*(1-smooth(th+h,th+h+.38,t))
    return e
def bch(t,dy=0): c=P2(B,t,'chest'); return (c[0],c[1]+dy)
def gripA(t):
    c=P2(A,t,'chest'); e=ext(t); g=(c[0]-34+(205*e if e>0 else 92*e),c[1]+58-(62*e if e>0 else 0)); r=smooth(1.98,2.25,t)*(1-smooth(3.28,3.5,t)); g=(g[0]+34*r,g[1]-46*r); v=max(1-smooth(.80,1.12,t),smooth(3.45,3.8,t)*(1-smooth(12.5,13.,t))); g=(g[0]-16*v,g[1]-34*v)
    if 2.4<t<3.4: q=smooth(2.4,2.6,t)*(1-smooth(3.3,3.4,t)); g=(g[0]+q*(5*math.sin(t*47)+16*math.sin((t-2.4)*6.6)),g[1]+q*(3*math.cos(t*53)-14*math.sin((t-2.4)*6.6)))
    if 20.0<t<21.95: u=smooth(20.0,20.3,t)*(1-smooth(21.5,21.95,t)); g=(lerp(g[0],c[0]+70,u),lerp(g[1],c[1]-34,u))
    if 23.7<t<24.6: u=smooth(23.72,23.95,t)*(1-smooth(24.45,24.6,t)); w=smooth(24.12,24.42,t); q=(lerp(c[0]+66,c[0]-80,w),lerp(c[1]-30,c[1]-170,w)); g=(lerp(g[0],q[0],u),lerp(g[1],q[1],u))
    return g
def spearang(t):
    g=gripA(t); b=bch(t,-10 if t<17.2 else 0)
    if 1: d=math.hypot(b[0]-g[0],b[1]-g[1]); base=math.degrees(math.atan2(b[1]-g[1],max(b[0]-g[0],260)))
    base=lerp(base,-64,1-smooth(.80,1.12,t))
    if 3.4<t<13.0: base=lerp(base,-40,smooth(3.4,3.8,t)*(1-smooth(12.5,13.0,t)))
    u=smooth(1.62,1.98,t)*(1-smooth(3.28,3.5,t)); base=lerp(base,-36,u)
    if 14.0<t<15.0: base+=2*math.sin(t*9)
    return base
def spearst(t):       # angle, wood ahead, wood behind, tip, spike, alive
    a=spearang(t)
    if t<18.22: return a,480,340,1,1
    if t<20.3: return a+10*smooth(18.4,18.9,t)*(1-smooth(20.,20.3,t))-24*smooth(18.6,19.1,t)*(1-smooth(20.,20.3,t)),215,340,0,1
    if t<23.32: u=clamp((t-20.3)/1.22); u=u*u*(3-2*u); return a-540*u,215,340,0,1
    return a-540-(70*smooth(23.6,23.9,t)),215,150,0,0
SWA=[(28.30,(-150.,)),(28.46,(-78.,)),(28.8,(-70.,)),(29.7,(-28.,)),(29.92,(-60.,)),(30.05,(-74.,)),(30.3,(-40.,)),(31.35,(-40.,)),(31.52,(-80.,)),(31.8,(-35.,)),(34.4,(-30.,)),(35.8,(-10.,)),(36.05,(24.,)),(36.30,(20.,)),(36.55,(-88.,)),(37.75,(-84.,)),(38.1,(20.,)),(38.3,(20.,)),(38.6,(-40.,)),(43,(-30.,))]
SWG=[(28.05,(-34,58)),(28.24,(-70,88)),(28.46,(48,-150)),(28.85,(40,-120)),(29.7,(-10,20)),(30.05,(118,-40)),(30.35,(0,24)),(31.3,(0,20)),(31.52,(112,-66)),(31.85,(-10,24)),(34.0,(-40,30)),(35.7,(-10,30)),(36.05,(150,-14)),(36.30,(148,-10)),(36.55,(44,-196)),(37.75,(42,-190)),(38.1,(120,0)),(38.2,(120,0)),(38.55,(-10,20)),(43,(0,10))]
def swordA(t):
    c=P2(A,t,'chest'); k=kf(t,SWG); return (c[0]+k[0],c[1]+k[1]),kf(t,SWA)[0]
def handA(t): return gripA(t) if t<28.05 else swordA(t)[0]
TL_=lambda t:602 if t<18.3 else 424
def spt(t,u):       # a point on the spear
    a=math.radians(spearst(t)[0]); g=gripA(t); return (g[0]+math.cos(a)*u,g[1]+math.sin(a)*u)
# ---------------- KATANA: from the two measured hands
def raw(t):
    p=B.at(t); a,b=p[J['haL'],:2],p[J['haR'],:2]; g=(float(a[0]+b[0])/2,float(a[1]+b[1])/2); c=P2(B,t,'chest'); h=c[1]-g[1]; fi=float(np.interp(h,[-150,-70,0,70,130,190],[-34,-14,24,66,104,132])); return (g[0]-10,g[1]),fi
def shpt(t,a,b): (c,tw,ti)=shc(t); return (c[0]+a,c[1]+b)
CT=[(19.60,lambda t:shpt(t,30,-122),215,.07,.06),(.33,lambda t:shpt(t,20,-128),225,.05,.07),(2.34,lambda t:spt(t,235),205,.10,.95),(13.47,lambda t:spt(t,590),150,.08,.10),(18.22,lambda t:spt(t,232),200,.07,.05),(23.32,lambda t:spt(t,-170),200,.07,.05),
    (30.05,lambda t:(swordA(t)[0][0]+math.cos(math.radians(swordA(t)[1]))*120,swordA(t)[0][1]+math.sin(math.radians(swordA(t)[1]))*120),215,.07,.06),(30.88,lambda t:shpt(t,30,-120),215,.07,.06),(31.52,lambda t:(swordA(t)[0][0]+math.cos(math.radians(swordA(t)[1]))*120,swordA(t)[0][1]+math.sin(math.radians(swordA(t)[1]))*120),215,.07,.06),(32.23,lambda t:shpt(t,30,-120),215,.07,.06),(33.24,lambda t:shpt(t,30,-125),215,.07,.06),(33.74,lambda t:shpt(t,30,-125),215,.07,.06)]
CA={19.60:24,.33:14,2.34:38,13.47:52,18.22:-12,23.32:-10,30.05:22,30.88:26,31.52:24,32.23:24,33.24:22,33.74:22}
def kat(t):
    lag=[raw(max(0,t-d)) for d in(0,.02,.04)]; g=lag[0][0]; fi=sum(v[1] for v in lag)/3
    for th,fn,d,w0,w1 in CT:
        if th-w0*2.2<t<th+w1+.16:
            k=smooth(th-w0*2.2,th-.005,t)*(1-smooth(th+w1,th+w1+.16,t)); tt_=min(max(t,th),th+w1) if w1>.5 else th; fi=lerp(fi,CA[th],k); a=math.radians(180+fi); q=fn(t if w1>.5 else tt_); gx,gy=q[0]-math.cos(a)*d,q[1]-math.sin(a)*d; g=(lerp(g[0],gx,k),lerp(g[1],gy,k))
    if 14.0<t<15.0: pass
    # into and out of the scabbard
    s=smooth(3.44,3.70,t)*(1-smooth(12.42,12.72,t))
    if s>0: h=P2(B,t,'hip'); hg=(h[0]-58,h[1]-34); g=(lerp(g[0],hg[0],s),lerp(g[1],hg[1],s)); fi=lerp(fi,205,s) if t<8 else lerp(fi,205,s)
    return g,180+fi        # screen angle of the blade (0 = right)
FLY=34.33; LAND=35.62
def katfree(t):
    g0,a0=kat(FLY); d=t-FLY; T_=LAND-FLY; X=g0[0]+(hx(B,36.5)+300-g0[0])*min(1,d/T_); vy=-1500.; gr=2*(-(-262)-0+0)/1; g_=2*( (-228-g0[1]) - vy*T_)/T_**2; Y=g0[1]+vy*d+.5*g_*d*d
    end=97.+360*2; ang=lerp(a0,end,min(1,d/T_))
    if d>=T_: Y=-228.; X=hx(B,36.5)+300; ang=end+7*math.exp(-(d-T_)/.16)*math.sin((d-T_)*60)
    return (X,Y),ang
# ---------------- BOW
BOW0,BOW1=3.93,11.72
FL=[(s+.02,(s+.16 if i!=1 else 6.64)) for i,s in enumerate(SHOT)]
STK=[(-20,-30,4),(34,40,-5),(-6,-84,7),(20,2,-3),(-40,58,3),(44,-52,-7)]      # where they bite the shield
def bowst(t):      # bow hand, string hand, how far it is drawn, arrow on the string?
    h=P2(B,t,'haL'); q=P2(B,t,'haR'); dr=0.; ar=False
    for i,s in enumerate(SHOT):
        pre=.46 if i<3 else .38
        if s-pre<t<s+.02: dr=smooth(s-pre+.02,s-.12,t); ar=t>s-pre+.03
    return h,q,dr,ar

for th,gap in((1.27,70),(13.47,46),(16.46,12),(22.42,6),(23.20,40)):      # each thrust stops exactly where its target is
    best=None
    for a_ in np.arange(0,1.31,.02): AMP[th]=a_; e_=abs(spt(th,TL_(th) if th<18.3 else -TL_(th))[0]-(bch(th)[0]-gap)); best=min(best or (9e9,0),(e_,a_))
    AMP[th]=best[1]; print('thrust',th,'amp',round(best[1],2),'miss',round(best[0]))
