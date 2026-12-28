"""Miracle of Lengede Short.  lengede.py SHOT OUT.jpg SAMPLES SCALE   env T (seconds in shot), D (shot length)"""
_src=open('lake.py').read(); exec(_src[:_src.index('# ---------------------------------------------------------------- water')])
exec(_src[_src.index('def day(dark=0.):'):_src.index('def rig(')])
exec(_src[_src.index('def foam('):_src.index('# ================================================================ shots')])
DARK=(64,62,84)
def rock(r0=0): return
def hat_lamp(p,on=True):
    m=mat((255,238,160),0,emit=6 if on else .2); p.neck.add(ball((0,-p.R*.92,p.R*.62),.075,m,None,(1,.7,1),sub=3))
def miner(pos,yaw,k=0,s=1.,lit=True,**kw):
    sh=((230,140,50),(70,150,110),(60,110,190),(214,100,60),(120,100,180))[k%5]
    sk=((232,176,132),(214,152,108),(244,196,160))[k%3]
    p=worker_(pos,yaw,sh,s,capc=(250,190,40),skin=sk,seed=k%7,**kw); hat_lamp(p,lit); return p
def mourner(pos,yaw,k,s=1.,bow=1.,woman=False,mood='sad',mo='m',arms=None,look=(0,0)):
    sh=((64,62,92),(86,56,78),(44,66,96),(78,74,80))[k%4]
    p=Person(style='curly' if woman else 'boy',shirt=sh,pants=(46,42,60),skin=((232,176,132),(244,196,160))[k%2],hair=((70,46,36),(150,146,156),(206,150,90))[k%3],capc=(40,38,56),capb=(40,38,56),R=.35)
    arms=arms or (((-.07,-.34,.22),),((.07,-.34,.22),))
    stand(p,pos,s,yaw,arms=arms); p.head((14*bow,0,3*math.sin(T*1.6+k)),(0,0,br)); p.face(mood,mo,look=look,t=T,blink=bl(.9+k*.37,3.1)); return p
def candle(x,y,z,s=1.,k=0):
    cyl((x,y,z),(x,y,z+.28*s),.05*s,mat((250,244,226),0))
    f=1+.18*math.sin(T*17+k*2.7)+.1*math.sin(T*29+k)
    ball((x,y,z+.28*s+.08*s*f),.045*s,mat((255,190,60),0,emit=7),None,(1,1,1.9*f),sub=3)
def wreath(x,y,z,s=1.):
    g=random.Random(5); gm=mat((56,128,70),.2,4)
    for i in range(44):
        a=i/44*6.283; ball((x+.42*s*math.cos(a),y+g.uniform(-.04,.04),z+.42*s*math.sin(a)),.11*s,gm,None,bump=.35,sub=3)
    for i in range(11):
        a=i/11*6.283+.2; ball((x+.42*s*math.cos(a),y-.11*s,z+.42*s*math.sin(a)),.055*s,mat(((250,248,240),(214,40,60),(255,190,60))[i%3],0),None,sub=2)
    for q in(-1,1): beam((x,y-.1,z-.4*s),(x+q*.2*s,y-.1,z-.85*s),.1*s,mat((214,40,60),0),h=.02)
def ring(x,y,z,t0,n=3,size=1.3,col=(255,230,120)):
    """sound rings from a knock at time t0"""
    for k in range(n):
        u=(T-t0-k*.16)/.7
        if 0<=u<=1:
            o=torus(.14+size*u,.035*(1-u)+.006,mat(col,0,emit=3),7650); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(90))
def facing_ring(o):
    o.rotation_mode='XYZ'
def layers(x0=16,z_top=0.,y=2.4,skip=None):
    r2=random.Random(21)
    for c,z0,z1 in (((150,104,70),-1.3,-.12),((184,128,84),-2.6,-1.3),((120,84,88),-4.0,-2.6),((132,112,170),-7.4,-4.0),((104,88,140),-12,-7.4)):
        box((0,y,(z0+z1)/2),(x0,1.0,z1-z0-.03),mat(c,.22,1.4,rough=.9),bev=.05)
        for i in range(int(26*x0/16*min(2,(z1-z0)))):
            ball((r2.uniform(-4.5,4.5),y-.52,r2.uniform(z0+.15,z1-.15)),r2.uniform(.05,.16),mat(tuple(min(255,int(v*1.2)) for v in c),.1,2),None,(1.3,.4,1),bump=.3,sub=2)
def strata(yf,zt,seed=41):
    """rock layers and stones on the front face of a floor, so the lower picture is never a blank slab"""
    g=random.Random(seed); z=zt-.3
    for c,h in (((150,104,70),.65),((120,84,88),.8),((132,112,170),.9),((104,88,140),1.3)):
        box((0,yf-.04,z-h/2),(16,.06,h-.03),mat(c,.22,1.4,rough=.9),bev=.02)
        for i in range(int(22*h)+6): ball((g.uniform(-4,4),yf-.1,g.uniform(z-h+.1,z-.1)),g.uniform(.04,.13),mat(tuple(min(255,int(v*1.25)) for v in c),.1,2),None,(1.3,.4,1),bump=.3,sub=2)
        z-=h
def chamber(cx,z,w=3.6,h=2.0,y=.9):
    """a dark air pocket cut into the rock; floor at z"""
    back=mat((74,58,96),.24,1.6,rough=.9); edge=mat((150,128,186),.22,1.4,rough=.8)
    box((cx,y+.9,z+h/2),(w,.2,h),back,bev=.1); box((cx,y,z-.18),(w+.5,2.0,.36),edge,bev=.14)
    r3=random.Random(31)
    for i in range(int(w*7)): ball((cx-w/2+i/7+r3.uniform(-.05,.05),y+r3.uniform(.2,.8),z+h+r3.uniform(-.02,.14)),r3.uniform(.14,.3),edge,None,(1,1,.8),bump=.55,sub=3)
    for q in(-1,1):
        for i in range(int(h*5)): ball((cx+q*(w/2+.08),y+r3.uniform(.2,.8),z+i*.2),r3.uniform(.16,.3),edge,None,bump=.55,sub=3)
def surface_ground(y0=.0,holex=None):
    g=mat((96,160,96),.16,.8,rough=.9); dirt=mat((214,176,128),.14,1.2,rough=.9)
    box((0,y0+1.4,-.07),(30,3.4,.14),dirt,bev=.04); box((0,y0+20,-.1),(60,34,.2),g,bev=.05)
    if holex is not None: cyl((holex,y0+.6,-.01),(holex,y0+.6,.012),.34,mat((30,22,34),0),seg=40)
    for i in range(18): tree(-18+i*2.1+r.uniform(-.6,.6),13+r.uniform(0,5),0,r.uniform(2.2,3.8),((64,150,74),(92,150,70),(48,120,86))[i%3])
def headframe(x,y,s=1.,spin=0.):
    st=mat((226,70,52),0,rough=.45); ye=mat((250,196,48),0,rough=.45); dk=mat((60,64,84),0,rough=.4)
    for q in(-1,1):
        beam((x+q*1.05*s,y,0),(x+q*.3*s,y,3.6*s),.13*s,st); beam((x+q*1.7*s,y+1.1*s,0),(x+q*.3*s,y,3.3*s),.09*s,st)
    for z in(1.0,2.2): beam((x-(1.05-.21*z)*s,y,z*s),(x+(1.05-.21*z)*s,y,z*s),.07*s,st)
    W_=Rig(); W_.add(torus(.4*s,.06*s,ye)); [W_.add(cyl((0,0,0),(.37*s*math.cos(k*math.pi/3),0,.37*s*math.sin(k*math.pi/3)),.025*s,dk)) for k in range(6)]
    W_.at((x,y-.05,3.85*s),(0,math.degrees(spin),0)); W_.o.children[0].rotation_euler=(0,0,math.radians(90))
def drill(x,y,ztip,spin):
    steel=mat((206,214,228),0,rough=.22,metal=.7); dk=mat((80,86,108),0,rough=.3,metal=.6)
    cyl((x,y,ztip+.45),(x,y,1.4),.09,steel)
    for k in range(14):
        zz=ztip+.7+k*.6
        if zz<1.3: cyl((x,y,zz),(x,y,zz+.08),.13,dk)
    cyl((x,y,ztip+.45),(x,y,ztip),.22,dk,r2=.03,seg=24)
    for k in range(6):
        u=k/6; a=spin+k*2.1; rr=.2*(1-u)+.04; cyl((x+rr*math.cos(a),y+rr*math.sin(a),ztip+.45-u*.38),(x+rr*1.6*math.cos(a+.3),y+rr*1.6*math.sin(a+.3),ztip+.37-u*.38),.035,steel,r2=.003,seg=8)
def mud_water(level,cx=0,w=16,y=1.4):
    m=mat((34,132,210),.05,1.2,rough=.55); fm=mat((226,248,255),0,emit=.35); md=mat((140,104,74),.14,1.5,rough=.6)
    box((cx,y,level-1.0),(w,3.6,2.0),m,bev=.06)
    for i in range(34):                       # moving ripple lines on the surface
        x=((i*.83+T*.9)%8)-4; yy=-.3+((i*.618)%1)*2.4; beam((x,yy,level+.012),(x+.3,yy,level+.012),.07,mat((150,218,250),0,emit=.3),h=.012,g=7650)
    for i in range(46):                       # foam along the front edge
        x=-3+i*.135; ball((x,-.42,level+.035*math.sin(T*7+i*1.3)),.05+.025*(i%3),fm,7650,(1.3,1,.7),sub=2)
    for i in range(9): ball((((i*1.37+T*.6)%6)-3,-.1+((i*.41)%1)*1.6,level+.02*math.sin(T*5+i)),.1,md,None,(1.3,1,.6),bump=.5,sub=2)
def torrent(x0,z0,x1,z1,y,wid=.75):
    """water sheet bursting from the upper left"""
    mats=[mat((66,150,214),0,rough=.3),mat((140,206,240),0,rough=.3),mat((244,252,255),0,emit=.25)]
    NU,NX=24,10; V=[];F=[];MI=[]
    for i in range(NU+1):
        u=i/NU
        for k in range(NX+1):
            v=k/NX-.5; wv_=.05*math.sin(u*11-T*18+k)
            V.append((x0+(x1-x0)*u+v*.25*(1-u),y+wv_,z0+(z1-z0)*u*u+v*wid*(1+.7*u)+wv_))
    for i in range(NU):
        for k in range(NX):
            a_=i*(NX+1)+k; F.append((a_,a_+1,a_+NX+2,a_+NX+1)); q=math.sin(k*2.6)+math.sin(i*.9-T*17+k*1.7); MI.append(2 if q>1.25 else 1 if q>.2 else 0)
    polymesh(V,F,MI,mats)
# ================================================================ shots
if NM=='hook':            # a memorial above, knocking below
    BG=day(.35); world((130,130,190),.6)
    surface_ground(); layers()
    chamber(.15,-4.6,3.5,2.3,.55)
    look_=sm(2.6,3.2)
    mourner((-1.55,.7,0),24,0,.95,bow=1-.2*look_,mood='sad' if T<3.0 else 'shock',mo='m' if T<3.0 else 'o',look=(.3,-.6*look_))
    mourner((1.6,.75,0),-26,1,.93,woman=True,bow=1-.3*sm(2.9,3.4),mood='sad' if T<3.2 else 'shock',mo='wavy' if T<3.2 else 'o',look=(-.3,-.6*look_))
    wreath(.05,.9,.95,1.0); beam((.05,1.05,0),(.05,.95,.6),.08,mat((120,80,50),0))
    for i,x in enumerate((-.75,-.45,.55,.85)): candle(x,.25,0,1.0,i)
    # the two men below, striking the pipe
    pipe=mat((190,198,214),0,rough=.3,metal=.6); cyl((.2,1.0,-4.5),(.2,1.0,-1.6),.09,pipe)
    k0=(T*2.1)%1; hit_=max(0,1-abs(k0-.5)*5)
    A=miner((-.8,.55,-4.6),34,0,1.08,arms=(((-.10,-.34,.40),),((.34+.2*hit_,-.34,.52),)),mood='scared',mo='e',look=(.4,.5))
    miner((1.1,.65,-4.6),-34,1,1.05,arms=(((-.26,-.34,.55),),((.34,-.06,-.05),)),mood='scared',mo='o',look=(-.4,.6))
    bpy.context.view_layer.update(); h1=A.hands[1].o.matrix_world.translation
    beam(h1+Vector((-.02,0,-.05)),Vector((.2-.02-.16*(1-hit_),.92,-3.35)),.07,mat((120,126,146),0,metal=.7))
    for t0 in (0.05,.52,1.0,1.48,1.95,2.43,2.9,3.38,3.86,4.33): ring(.2,.4,-3.35,t0,2,1.1)
    lamp((-.6,-.4,-3.0),(255,196,110),.3)[0].energy=45; lamp((1.2,-.3,-3.3),(255,196,110),.3)[0].energy=30
    area((-2,-4,2.0),(0,1,-1.5),170,3.2)
    d=sm(2.3,4.2)
    aim(cam,(0,-7.6+1.2*d,-.75-2.4*d),(0,.8,-1.15-2.25*d),30)
elif NM=='flood':         # Germany 1963: mud and water pour into the mine
    BG=day(); world((100,96,140),.55)
    wd=mat((150,96,54),.14,3); back=mat((148,130,190),.2,1.2,rough=.7)
    box((0,3.4,2.2),(16,.6,6.4),back,bev=.05); box((0,3.0,4.6),(16,1.6,1.2),mat((120,84,88),.25,1.4),bev=.2); box((0,3.0,6.8),(16,1.6,3.0),mat((184,128,84),.25,1.4),bev=.2); box((0,1.4,-2.0),(16,4.4,4.0),mat((176,160,200),.2,1.4),bev=.1); strata(-.8,0)
    for x in(-3.0,-.2,2.6): box((x,3.0,1.7),(.24,.24,3.6),wd,bev=.04)
    box((0,3.0,3.6),(16,.3,.26),wd,bev=.04)
    for x in(-1.6,1.3):
        cyl((x,2.6,3.5),(x,2.6,3.1),.02,mat((60,60,80),0)); ball((x,2.6,3.02),.12,mat((255,226,130),0,emit=6),None); lamp((x,1.8,2.8),(255,206,120),.3)[0].energy=55*(1-.5*(math.sin(T*23)>.6))
    lv=.14+.82*sm(.2,D*.95)
    mud_water(lv)
    torrent(-2.6,3.4,-1.45,lv,2.4,.7); foam(-1.5,2.2,lv,26,.6,.15,9)
    for k,(x0,yy,yaw,sc) in enumerate(((-.55,.5,66,.95),(.6,1.2,62,.92),(-1.6,1.6,70,.9))):
        ph=T*10+k*2.2; sw=math.sin(ph); x=x0+.34*T
        yaw=(30,24,36)[k]; m_=miner((x,yy,.0+.06*abs(math.cos(ph))),yaw,k,sc,arms=(((-.64,-.10,.58+.17*sw),),((.64,-.10,.58-.17*sw),)),legs=walk(ph,.26,.2),lean=-10,mood='terror',mo='scream',look=(.0,.1))
        m_.head((-6,0,-yaw*.72+7*math.sin(T*9+k*2)),(0,0,br)); m_.face('terror','scream',look=(.12*math.sin(T*7+k),.1),t=T,blink=bl(.9+k*.5))
    banner('1963',(1.1,0.0,2.55),.36)
    area((-2,-4,3),(0,1,1),120,2.6)
    shk=.03*math.sin(T*47)*(1-sm(0,1.2))
    aim(cam,(.2+shk+.3*K,-6.3+.7*K,2.5),(.1+.3*K,1.2,1.55),30)
elif NM=='count':         # 129 men underground
    BG=day(); world((110,100,150),.6)
    surface_ground(); layers()
    for j,z in enumerate((-2.1,-3.55,-5.0)):
        box((0,1.9,z+.62),(5.6,.06,1.24),mat((62,48,86),.2,1.6),bev=.02); box((0,1.4,z-.07),(5.8,1.1,.14),mat((160,140,196),.2,1.4),bev=.04)
        for x in(-2.75,-.9,.9,2.75): box((x,1.0,z+.6),(.1,.1,1.25),mat((150,96,54),.14,3),bev=.02)
        for i in range(7):
            k=j*7+i
            if T>.08+k*.055:
                x=-2.3+i*.76+.08*math.sin(k*3.7); pop_=min(1,(T-.08-k*.055)/.18)
                miner((x,1.15,z+.05*abs(math.sin(T*4+k))),12*math.sin(k*2.2),k,.52*(.4+.6*pop_),mood='calm' if k%3 else 'happy',mo='m' if k%2 else 'smile',arms=(((-.34,-.06,-.05),),((.34,-.3,.3+.25*math.sin(T*6+k)),)),look=(.2*math.sin(k),0))
    n=min(129,int(129*sm(.1,1.5)+.5))
    text(str(n),(0,.3,.75),1.25,mat((30,22,40),0,rough=.6),None,(90,0,0)); text(str(n),(-.03,.22,.78),1.23,mat((255,214,52),0,emit=.9),None,(90,0,0))
    area((-2,-5,0),(0,1,-3),240,3.6)
    aim(cam,(0,-9.2+.9*K,-1.4-.2*K),(0,1,-2.05-.2*K),30)
elif NM=='loss':          # most get out; twenty-nine do not
    BG=day(.3+.4*sm(1.9,2.6)); g_=sm(2.0,2.6); world((110,110,160),.6-.25*g_)
    back=mat((92,74,124),.24,1.4,rough=.9); wd=mat((150,96,54),.14,3)
    box((0,3.0,2.4),(16,.6,8),back,bev=.05); box((0,1.4,-2.0),(16,4.4,4.0),mat((156,138,188),.2,1.4),bev=.1); strata(-.8,0)
    if T<2.15:
        # ladder up the shaft, men climbing out into daylight
        box((.7,2.66,3.3),(1.9,.1,6.6),mat((150,200,240),0,emit=.35),bev=.05)
        for x in(.25,1.15): beam((x,2.2,0),(x,2.2,6.2),.09,wd)
        for i in range(17): beam((.25,2.2,.3+i*.36),(1.15,2.2,.3+i*.36),.06,wd)
        for k,(z0,c_) in enumerate(((.25,0),(1.65,1))):
            z=z0+.55*T; st=math.sin(T*9+k*2)
            miner((.7,1.95,z),180,c_+k,.72,arms=(((-.45,.25,.75+.2*st),),((.45,.25,.75-.2*st),)),legs=((-.16,0,.12+.14*st),(.16,0,.12-.14*st)))
        ph=T*7; miner((-1.45+.25*T,1.0,0),58,3,.92,arms=(((-.3,-.3,.4),),((.42,-.24,.55),)),legs=walk(ph,.16,.1),mood='happy',mo='smile',look=(.4,.3))
        miner((-.55+.25*T,1.25,0),44,4,.9,arms=(((-.42,-.2,.5),),((.3,-.3,.62),)),mood='happy',mo='e' if int(T*5)%2 else 'smile',look=(.5,.4))
        area((-2,-4,3),(0,1,1),110,2.6)
        aim(cam,(0,-6.4+.5*sm(0,2),2.5),(0,1.4,1.9),30)
    else:
        # an empty, flooded gallery: one helmet lamp left on the water
        for x in(-2.0,2.0): box((x,2.4,1.5),(.24,.24,3.2),wd,bev=.04)
        box((0,2.4,3.1),(4.6,.28,.26),wd,bev=.04)
        mud_water(.34)
        T2=T-2.15; bob=.025*math.sin(T*3.2)
        ye=mat((250,190,40),0,rough=.35)
        ball((0,.7,.44+bob),.34,ye,None,(1,1,.95),sub=5); cyl((0,.7,.40+bob),(0,.7,.46+bob),.40,ye,seg=40); beam((0,.36,.66+bob),(0,.9,.74+bob),.07,mat((224,150,30),0),h=.05)
        cyl((0,.40,.56+bob),(0,.34,.56+bob),.10,mat((90,96,120),0,metal=.5),seg=24); ball((0,.33,.56+bob),.072,mat((255,240,170),0,emit=7),None,(1,.6,1),sub=3); lamp((0,.0,.8),(255,214,130),.25)[0].energy=30*(.8+.2*math.sin(T*9))
        for k in range(3):
            u=(T2*.5+k/3)%1; o=torus(.45+1.2*u,.014*(1-u)+.003,mat((240,220,180),0,emit=.4),7650); o.location=(0,.7,.36); o.rotation_euler=(0,math.radians(90),0)
        txt_=29 if T2>.15 else None
        if txt_: text('29',(0,1.6,2.25),.95,mat((236,232,244),0,emit=.5),None,(90,0,0)).visible_shadow=False
        area((-2,-3,3),(0,1,0),50,2.4)
        aim(cam,(0,-5.6+.7*sm(2.15,D),2.2-.2*sm(2.15,D)),(0,1.0,1.25),32)
elif NM=='memorial':      # a memorial service is planned
    BG=day(.6); world((110,110,170),.55)
    surface_ground(); layers(); headframe(2.3,8.0,1.2)
    wreath(0,2.3,1.15,1.35); beam((0,2.5,0),(0,2.4,.7),.1,mat((120,80,50),0))
    for i,(x,y,yaw,s_,w) in enumerate(((-1.35,1.5,28,1.0,True),(-.75,3.1,10,.95,False),(1.35,1.6,-28,1.0,False),(.8,3.2,-10,.95,True),(-2.3,3.4,24,.95,False),(2.4,3.3,-22,.93,True))):
        mourner((x,y,0),yaw,i,s_,woman=w,mo='wavy' if w else 'm',arms=(((-.34,-.06,-.05),),((.03,-.34,.50+.05*math.sin(T*2.2)),)) if i==0 else None)
    for i,x in enumerate((-1.2,-.86,-.52,-.18,.18,.52,.86,1.2)): candle(x,.55+.18*(i%2),0,1.15,i)
    lamp((0,.2,.8),(255,170,80),.4)[0].energy=45
    g=random.Random(3)
    for i in range(70):
        x=g.uniform(-3,3); y=g.uniform(-.5,3); z=(g.uniform(0,4)-T*g.uniform(.3,.55))%4
        ball((x+.08*math.sin(T*2+i),y,z),.016,mat((244,248,255),0,emit=.6),7650,sub=1)
    area((-3,-4,3),(0,2,1),100,3)
    aim(cam,(.25-.5*K,-5.9+1.2*K,2.35-.25*K),(0,2.2,1.05),30)
elif NM=='drill':         # one worker insists on one more hole
    BG=day(.25); world((130,130,190),.62)
    surface_ground(holex=.55); layers(); headframe(2.5,6.5,1.1)
    chamber(.55,-4.9,3.2,1.6,.55)
    yes=sm(1.3,1.8); go=sm(1.7,D*.98)
    pnt=sm(.1,.5)
    worker_((-.75,.35,0),38,(60,110,190),1.05,arms=(((-.34,-.06,-.05),),((.30+.28*pnt,-.34,.55-.45*pnt+.06*math.sin(T*9)*(1-yes)),)),mood='angry' if T<1.5 else 'happy',mo='e' if int(T*6)%2 and T<1.5 else 'm' if T<1.5 else 'smile',look=(.4,-.2),capc=(214,40,44),seed=2)
    mourner((-1.85,1.05,0),34,1,1.0,bow=.1+.5*math.sin(min(1,max(0,(T-1.35)/.5))*3.14159),mood='calm',mo='m',arms=(((.12,-.34,.40),),((-.12,-.36,.36),)),look=(.4,0))
    zb=1.0-5.0*go**1.15
    drill(.55,.55,zb,T*14)
    if T>1.7:
        g=random.Random(int(T*30))
        if zb<.05:                      # soil thrown up only once the bit bites the ground
            for i in range(16): a=g.uniform(0,3.14); rr=g.uniform(.3,.6); ball((.55+rr*math.cos(a),.1,.03+.22*math.sin(a)*g.random()),g.uniform(.02,.06),mat((214,170,120),.2,3),None,sub=2)
    rg=mat((250,196,48),0,rough=.45); dk_=mat((60,64,84),0,rough=.4)
    for q in(-1,1): beam((.55+q*.55,.6,0),(.55+q*.36,.6,1.72),.09,rg)
    beam((.11,.6,1.68),(.99,.6,1.68),.11,rg); box((.55,.55,1.5),(.44,.4,.3),dk_,bev=.07)
    lamp((.55,-.4,-3.9),(150,130,220),.4)[0].energy=14
    area((-2,-4,2.5),(0,1,-.5),150,3.2)
    d=sm(1.9,D*.98)
    aim(cam,(-.35+.7*d,-7.0-.4*d,1.45-4.7*d),(-.35+.8*d,.8,.85-4.75*d),30)
elif NM=='knock':         # and then... knocking
    BG=day(); world((90,80,140),.5)
    chamber(0,-.05,4.6,2.9,.55); box((0,2.0,3.9),(16,.6,2.2),mat((120,84,88),.25,1.4),bev=.2); box((0,2.0,1.4),(16,.3,7),mat((104,88,140),.25,1.4),bev=.05)
    pipe=mat((196,204,220),0,rough=.25,metal=.7); cyl((.45,.7,1.25),(.45,.7,3.4),.13,pipe); cyl((.45,.7,1.25),(.45,.7,.95),.2,mat((80,86,108),0,metal=.6),r2=.03)
    hits=(.12,.5,.88); h=max([0]+[1-abs(T-a)/.13 for a in hits])
    A=miner((-.55,.55,-.05),36,0,1.12,arms=(((-.12,-.34,.34),),((.30+.16*h,-.34,.86),)),mood='happy' if T>.6 else 'shock',mo='e' if T>.6 else 'o',look=(.4,.5))
    bpy.context.view_layer.update(); h1=A.hands[1].o.matrix_world.translation
    tip=Vector((.45-.12-.3*(1-h),.6,1.62)); beam(h1+Vector((0,0,-.08)),tip,.085,mat((120,126,146),0,metal=.7))
    for a in hits: ring(.34,.3,1.62,a,3,1.0)
    lamp((-.5,-.6,1.9),(255,196,110),.3)[0].energy=40; lamp((.6,-.2,.9),(255,214,150),.3)[0].energy=25
    area((-2,-4,2.5),(0,.5,1),55,2.4)
    aim(cam,(.02*math.sin(T*50)*h,-4.3+.45*K,1.55),(0,.7,1.4),34)
elif NM=='alive':         # eleven men, alive
    BG=day(); world((100,90,150),.6)
    chamber(0,0,6.0,3.6,.9); box((0,2.6,2.0),(16,.3,9),mat((104,88,140),.25,1.4),bev=.05); box((0,1.0,-2.6),(16,4,4.5),mat((150,128,186),.22,1.4),bev=.15); strata(-1.0,-.35)
    pipe=mat((196,204,220),0,rough=.25,metal=.7); cyl((0,1.2,3.0),(0,1.2,4.5),.11,pipe)
    joy=sm(.5,1.2)
    cheer=lambda k: (((-.55,-.25,.72+.06*math.sin(T*9+k)),),((.55,-.25,.72+.06*math.cos(T*8+k)),))
    calm_=(((-.3,-.3,.2),),((.3,-.3,.2),))
    pos=[(-1.62,1.5,.55,.8),(-.98,1.55,.62,.8),(-.33,1.6,.66,.8),(.33,1.6,.66,.8),(.98,1.55,.62,.8),(1.62,1.5,.55,.8),
         (-1.36,.55,0,.84),(-.68,.45,0,.84),(0,.35,0,.86),(.68,.45,0,.84),(1.36,.55,0,.84)]
    box((0,1.7,.27),(4.4,.8,.54),mat((132,112,170),.2,1.4),bev=.16)
    for k,(x,y,z,s_) in enumerate(pos):
        up=joy>.5 and k in(6,10,0,5)
        miner((x,y,z+(.05*abs(math.sin(T*6+k)) if joy>.5 else 0)),-x*13,k,s_,arms=cheer(k) if up else calm_,mood='happy' if T>.5+.05*k else 'sad',mo=('smile','e','smile','o')[k%4] if T>.5+.05*k else 'm',look=(-x*.2,.5*(1-joy)))
    lamp((0,.2,3.1),(255,236,180),.5)[0].energy=80*joy+20
    area((-2,-4,3),(0,1,.8),110,2.8)
    aim(cam,(0,-7.0+.8*K,2.6-.2*K),(0,1.1,1.35),31)
elif NM=='capsule':       # lifted out one by one in a narrow rescue capsule
    BG=day(); world((140,160,220),.66)
    surface_ground(holex=0); layers(); headframe(0,1.9,1.15,T*7)
    red=mat((226,60,50),0,rough=.35); sil=mat((214,220,232),0,rough=.25,metal=.6); dk=mat((40,32,48),0)
    up=sm(.1,1.7); down=sm(3.9,D)
    zc=-2.15+2.2*up-2.2*down
    if zc>-2.1:
        box((0,.0,-1.3),(1.1,1.1,2.5),mat((214,176,128),.14,1.2),g=7650) if False else None
        openk=sm(1.8,2.1)*(1-sm(3.5,3.8))
        cyl((0,.6,max(zc,0)),(0,.6,zc+1.75),.30,red,seg=32) if zc+1.75>0 else None
        cyl((0,.6,zc+1.75),(0,.6,zc+2.1),.30,sil,r2=.04,seg=32) if zc+1.75>0 else None
        for z_ in(.35,1.35):
            if zc+z_>0: cyl((0,.6,zc+z_),(0,.6,zc+z_+.09),.325,sil,seg=32)
        if zc+1.3>.2: box((0,.31,max(zc+.55,0)+.3),(.3,.04,.62),dk,bev=.02)
        cyl((0,.6,zc+2.1),(0,.6,4.3),.015,dk)
    else: cyl((0,.6,0),(0,.6,4.3),.015,dk)
    # the first man out steps to the front
    if T>1.85:
        w=sm(1.85,3.0); x=-.95*w; y=.34-.69*w; grow=.62+.28*sm(1.85,2.3)
        miner((x,y,.02),22*w,0,grow,arms=(((-.6,-.25,.7),),((.6,-.25,.7),)) if T>2.9 else (((-.34,-.1,.1),),((.34,-.1,.1),)),legs=walk(T*9,.14,.09) if w<1 else None or ((-.13,0,0),(.13,0,0)),mood='happy',mo='e' if int(T*4)%2 else 'smile',look=(.2,0))
    cheer=T>1.9
    for i,(x,y,yaw,s_,wm_) in enumerate(((1.25,.45,-34,.95,True),(2.05,1.5,-30,.92,False),(-2.0,1.6,32,.92,True),(-1.45,2.9,18,.9,False),(1.4,3.0,-18,.9,False))):
        h=.1*abs(math.sin(T*7+i))*cheer
        p=Person(style='curly' if wm_ else 'boy',shirt=((214,90,150),(60,110,190),(255,190,60),(70,150,110),(150,100,190))[i],pants=(52,60,96),skin=((232,176,132),(190,128,90))[i%2],hair=(70,46,36),capc=(214,40,44),capb=(250,248,240),R=.35)
        stand(p,(x,y,h),s_,yaw,arms=(((-.6,-.2,.75),),((.6,-.2,.75),)) if cheer else (((-.07,-.34,.35),),((.07,-.34,.35),)))
        p.head((0,0,5*math.sin(T*5+i)),(0,0,br)); p.face('happy' if cheer else 'shock','smile' if cheer and i%2 else 'e' if cheer else 'o',look=(-.3 if x>0 else .3,0),t=T,blink=bl(1.0+i*.4,3.3))
    if T>1.9:
        u=T-1.9
        for i in range(70):
            x=((i*.619)%1)*6-3; z=4.6-u*(.9+(i%5)*.2)-((i*.373)%1)*2.0
            if z>0: box((x+.12*math.sin(u*5+i),((i*.211)%1)*1.6,z),(.09,.02,.05),mat(((255,80,90),(255,210,50),(60,200,120),(80,150,255))[i%4],0,emit=.2),rot=(u*6+i,i,u*4))
    area((-2.5,-4,3.5),(0,1,1),130,2.8)
    aim(cam,(.3-.6*K,-6.6+.8*K,2.45),(0,1.0,1.55),30)
elif NM=='end':           # would you have kept searching?
    BG=day(.45); world((120,120,185),.55)
    surface_ground(holex=.45); layers(); headframe(2.4,6.0,1.1); drill(.45,.6,-.25,0)
    wreath(-1.7,3.2,.75,.9)
    for i,x in enumerate((-2.0,-1.7,-1.4)): candle(x,2.8,0,1.0,i)
    p=worker_((-.55,.35,0),10,(60,110,190),1.18,capc=(214,40,44),arms=(((-.30,-.36,.32),),((.30,-.34,.50),)),mood='calm',mo='m',look=(0,0),seed=1)
    hat_lamp(p)
    lamp((-.3,-.8,1.2),(255,206,130),.3)[0].energy=25
    area((-2,-4,3),(0,.5,1),100,2.6)
    aim(cam,(.0,-5.0+.8*sm(0,D),1.75),(-.15,.5,1.0),34)
else: raise SystemExit('no shot '+NM)
exec(open('finish_lake.py').read().replace("tmp_r/lake_","tmp_r/leng_").replace("NM in('mine','stuck')","True"))
