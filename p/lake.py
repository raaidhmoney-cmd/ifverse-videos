"""Lake Peigneur Short.  lake.py SHOT OUT.jpg SAMPLES SCALE   env T (seconds in shot), D (shot length)"""
import sys,os,math,random; import numpy as np,cv2
from cast import *
NM,OUT,SP,PC=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4])
T=float(os.environ.get('T','1.0')); D=float(os.environ.get('D','3'))
reset(1080,1920); cam=camera((0,-3,1),(0,0,1),28); r=random.Random(11)
def sm(a_,b_): u=min(1,max(0,(T-a_)/(b_-a_))); return u*u*(3-2*u)
def lerp(x,y,k): return tuple(np.array(x,float)*(1-k)+np.array(y,float)*k)
K=sm(0,D); br=.012*math.sin(T*5.2); SIGNS=[]
def bl(*at_): return max([0]+[1-abs(T-a_)/.085 for a_ in at_])
def man(shirt,pants,skin=(232,176,132),hair=(70,46,36),style='boy',capc=(250,190,40),**k):
    return Person(style=style,shirt=shirt,pants=pants,skin=skin,hair=hair,capc=capc,capb=(250,248,240),R=.35,**k)
def banner(txt,pos,size=.55,col=(214,40,44)):
    x,y,z=pos; wd=mat((150,96,54),0,rough=.6); w_=size*.62*len(txt)+.3
    box((x,y,z),(w_,.08,size*1.35),mat((250,246,232),0,rough=.6),bev=.06); [cyl((x+q*w_*.42,y+.02,z-size*1.5),(x+q*w_*.42,y+.02,z),.04,wd) for q in(-1,1)]
    text(txt,(x,y-.06,z-size*.02),size,mat(col,0,rough=.5),None,(90,0,0)); SIGNS.append([(x+q*w_/2,y-.07,z+u*size*.66) for q in(-1,1) for u in(-1,1)])
def polymesh(V,F,MI,mats,smooth=True):
    me=bpy.data.meshes.new('pm'); me.from_pydata(V,[],F); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',MI); return add(me,None,None,smooth=smooth)
# ---------------------------------------------------------------- water, with or without a whirlpool
def water(cx=0,cy=0,depth=0.,rad=6.,spin=0.,hole=0.,z0=0.):
    """one smooth mesh with blended vertex colours: ripples, and foam arms when there is a whirlpool"""
    NR,NA=170,360; rs=np.array([hole+((i/NR)**1.9)*160 for i in range(NR+1)]); an=np.arange(NA)*2*math.pi/NA
    R_,A_=np.meshgrid(rs,an,indexing='ij'); X=cx+R_*np.cos(A_); Y=cy+R_*np.sin(A_)
    Z=z0-depth*np.exp(-(R_/(rad*.62))**2)+.035*np.sin(R_*2.3-T*3+A_*5)*np.minimum(1,R_/3)*(R_<30)
    def st(v,a_,b_): u=np.clip((v-a_)/(b_-a_),0,1); return (u*u*(3-2*u))[...,None]
    def C(c): return np.array(lin(c))[None,None,:]
    col=np.ones((NR+1,NA,3))*C((50,150,214))
    r1=np.sin(X*.9+1.7*np.sin(Y*1.3)+T*1.6)*np.sin(Y*2.6-T)
    col=col+(C((150,218,248))-col)*st(r1,.78,.95)*(R_[...,None]<60); col=col+(C((38,122,196))-col)*st(-r1,.45,.8)
    if depth>0:
        w=st(rad*1.55-R_,0,rad*.35); q=st(rad*.95-R_,0,rad*.75)
        sp_=np.sin(3*A_+R_*2.1*(6/rad)-spin); s2=np.sin(5*A_+R_*3.7*(6/rad)-spin*1.4+1.7)
        wc=np.ones_like(col)*C((56,160,224)); wc=wc+(C((24,82,156))-wc)*q
        wc=wc+(C((150,220,248))-wc)*st(sp_,.35,.75); wc=wc+(C((244,252,255))-wc)*st(sp_,.86,.95)*st(R_,rad*.1,rad*.3)
        wc=wc+(C((236,250,255))-wc)*st(s2,.93,.98)
        col=col*(1-w)+wc*w
    V=np.stack([X,Y,Z],-1).reshape(-1,3); F=[]
    for i in range(NR):
        for k in range(NA):
            k2=(k+1)%NA; F.append((i*NA+k,(i+1)*NA+k,(i+1)*NA+k2,i*NA+k2))
    me=bpy.data.meshes.new('w'); me.from_pydata(V.tolist(),[],F); me.update()
    at=me.color_attributes.new('c','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([col.reshape(-1,3),np.ones((len(V),1))],1).astype(np.float32).ravel())
    m=mat((60,150,220),0,rough=.55).copy(); n=m.node_tree.nodes; b_=next(x for x in n if x.type=='BSDF_PRINCIPLED'); a_=n.new('ShaderNodeAttribute'); a_.attribute_name='c'
    m.node_tree.links.new(a_.outputs['Color'],b_.inputs['Base Color']); b_.inputs['Specular IOR Level'].default_value=.25
    me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return add(me,None,None,smooth=True)
def surf(x,y,cx,cy,depth,rad): rr=math.hypot(x-cx,y-cy); return -depth*math.exp(-(rr/(rad*.62))**2)
def shore(y=34,side=None):
    g=mat((92,180,92),.12,.6,rough=.9); sd=mat((236,208,150),.08,1,rough=.9)
    box((0,y+250,.0),(900,500,.7),g,bev=.2); box((0,y-.3,-.1),(900,1.4,.6),sd,bev=.2)
    for i in range(34):
        x=-34+i*2.1+r.uniform(-.7,.7); tree(x,y+r.uniform(1,7),.3,r.uniform(2.2,4.2),((64,150,74),(92,170,70),(48,130,86))[i%3])
def day(dark=0.):
    sun((50,0,-30),2.7,(255,228,192),.05); world((150,180,246),.66-.1*dark)
    a=((62,88,196),(126,160,240),(255,200,190),(255,220,170)); b=((44,52,120),(96,100,170),(214,150,160),(240,180,150))
    cs=tuple(tuple(int(u*(1-dark)+v*dark) for u,v in zip(p,q)) for p,q in zip(a,b))
    return sky(cs,hor=.55,cl=((230,330,110),(880,230,130),(610,520,70)),lo=(196,170,226),hi=(255,240,236))
def rig(pos,s=1.,tilt=(0,0,0),yaw=0):
    """drilling derrick on a platform; origin at the waterline"""
    before=set(bpy.context.scene.collection.objects)
    st=mat((226,70,52),0,rough=.45); wh=mat((246,246,250),0,rough=.45); dk=mat((60,64,84),0,rough=.4); ye=mat((250,196,48),0,rough=.45)
    box((0,0,.28),(3.4,2.6,.56),dk,bev=.08); box((0,0,.62),(3.6,2.8,.14),ye,bev=.04)
    H=5.6
    for sx in(-1,1):
        for sy in(-1,1):
            beam((sx*.85,sy*.65,.65),(sx*.22,sy*.17,H),.10,st)
    for i in range(5):
        u=i/5; u2=(i+1)/5; w=lambda u_:(.85-.63*u_,.65-.48*u_,.65+(H-.65)*u_); a=w(u); b=w(u2); m=wh if i%2 else st
        for sy in(-1,1): beam((-a[0],sy*a[1],a[2]),(b[0],sy*b[1],b[2]),.05,m); beam((a[0],sy*a[1],a[2]),(-b[0],sy*b[1],b[2]),.05,m); beam((-a[0],sy*a[1],a[2]),(a[0],sy*a[1],a[2]),.06,m)
        for sx in(-1,1): beam((sx*a[0],-a[1],a[2]),(sx*b[0],b[1],b[2]),.05,m)
    box((0,0,H+.1),(.62,.5,.22),ye,bev=.04); cyl((0,-.05,H-.1),(0,-.05,.3),.055,mat((200,208,220),0,rough=.25,metal=.6))
    box((1.2,.5,1.05),(.9,.8,.75),wh,bev=.08); box((1.2,.09,1.12),(.5,.04,.3),mat((150,210,245),0,rough=.1),bev=.01)
    for x in np.arange(-1.7,1.71,.425): cyl((x,-1.36,.68),(x,-1.36,1.12),.025,ye)
    cyl((-1.7,-1.36,1.12),(1.7,-1.36,1.12),.03,ye)
    root=Rig()
    for o in set(bpy.context.scene.collection.objects)-before-{root.o}:
        if not o.parent: o.parent=root.o
    root.at(pos,(tilt[0],tilt[1],yaw+tilt[2]),s); return root
def barge(pos,s=1.,rot=(0,0,0),col=(120,86,70)):
    B=Rig(); B.add(box((0,0,.2),(3.2,1.4,.55),mat(col,.1,2),bev=.18),box((0,0,.52),(2.9,1.15,.12),mat((60,44,44),0),bev=.03),box((1.1,0,.85),(.6,.7,.55),mat((246,246,250),0),bev=.08),cyl((1.1,0,1.1),(1.1,0,1.55),.09,mat((214,40,44),0)))
    for x in(-.9,-.2): B.add(box((x,0,.75),(.6,.9,.36),mat((214,150,60),.1,2),bev=.05))
    B.at(pos,rot,s); return B
def truck_(pos,s=1.,rot=(0,0,0),col=(60,130,220)):
    B=Rig(); m=mat(col,0,rough=.35); dk=mat((34,30,40),0,rough=.6); gl=mat((160,214,246),0,rough=.1)
    B.add(box((-.35,0,.55),(1.3,.82,.36),m,bev=.08),box((.62,0,.70),(.66,.82,.68),m,bev=.14),box((.97,0,.84),(.05,.62,.28),gl,bev=.01),box((.62,-.42,.84),(.42,.05,.28),gl,bev=.01))
    for x in(-.7,.6):
        for y in(-.42,.42): B.add(cyl((x,y-.08,.3),(x,y+.08,.3),.24,dk),cyl((x,y-.095,.3),(x,y+.095,.3),.10,mat((214,218,228),0,metal=.4)))
    B.at(pos,rot,s); return B
def scared_(q,k,yaw,hp=-10):
    q.head((hp,0,-yaw*.75+8*math.sin(T*9+k*2)),(0,0,br)); q.face('terror','scream',look=(.14*math.sin(T*7+k),.1),t=T+k*.13,blink=bl(.9+k*.6))
def flail(k): sw=math.sin(T*11+k*2.3); return (((-.64,-.10,.60+.18*sw),),((.64,-.10,.60-.18*sw),))
def foam(x,y,z,n=14,sp=.6,s=.14,seed=3):
    g=random.Random(seed); m=mat((244,252,255),0,emit=.25)
    for i in range(n):
        a=g.uniform(0,6.28); rr=g.uniform(.2,1)*sp; u=(T*g.uniform(.9,1.7)+g.random())%1
        ball((x+rr*math.cos(a)*(.5+u),y+rr*math.sin(a)*(.5+u),z+math.sin(math.pi*u)*sp*.9),s*(1-u*.7)*g.uniform(.6,1.2),m,7650,sub=2)
def worker_(pos,yaw,shirt,s=1.,arms=None,mood='shock',mo='o',legs=None,lean=0,capc=(250,190,40),skin=(232,176,132),look=(0,0),seed=0,hp=0):
    p=man(shirt,(52,60,96),skin=skin,capc=capc); kw={}
    stand(p,pos,s,yaw,arms=arms or (((-.34,-.06,-.05),),((.34,-.06,-.05),)),feet=legs or ((-.13,0,0),(.13,0,0)),lean=lean)
    p.head((hp,0,6*math.sin(T*3+seed)),(0,0,br)); p.face(mood,mo,look=look,t=T,blink=bl(.7+seed*.3,2.9)); return p
# ================================================================ shots
if NM=='hook':                    # the whole lake is going down a hole
    BG=day(.7); dp=3.2; rd=6.2; sp=T*7; water(0,9,dp,rd,sp,hole=0); shore(30)
    a=1.4+T*1.25
    for i,(rr,ph,f) in enumerate(((3.0,0,'rig'),(4.4,2.4,'barge'),(4.9,4.3,'truck'),(2.3,4.6,'barge2'))):
        rr_=rr-.45*T; an=ph+a; x=rr_*math.cos(an); y=9+rr_*math.sin(an); z=surf(x,y,0,9,dp,rd)
        if f=='rig': rig((x,y,z-.15-.2*T),.78,(8+6*T,-26-7*T,0),20); foam(x,y,z+.1,26,1.4,.2,7)
        elif f=='truck': truck_((x,y,z),.95,(20,-28,math.degrees(an)+90)); foam(x,y,z,10,.6,.13,9)
        else: barge((x,y,z-.05),.9,(10,-22,math.degrees(an)+90),(120,86,70) if f=='barge' else (70,110,120)); foam(x,y,z,12,.8,.14,11+i)
    bx=-.5+.45*K; by=2.3+.5*K; bz=surf(bx,by,0,9,dp,rd)+.02*math.sin(T*7)
    B=Rig(); wdm=mat((176,104,56),.16,3); B.add(box((0,0,.12),(2.5,1.25,.28),wdm,bev=.14),box((0,-.64,.34),(2.6,.12,.3),mat((214,40,44),0),bev=.05),box((0,.64,.34),(2.6,.12,.3),mat((214,40,44),0),bev=.05),box((-1.28,0,.34),(.14,1.3,.3),wdm,bev=.05),box((1.28,0,.34),(.14,1.3,.3),wdm,bev=.05))
    B.at((bx,by,bz),(0,5*math.sin(T*6),-12)); foam(bx-1.3,by,bz+.1,16,.7,.13,51); foam(bx+1.3,by,bz+.1,16,.7,.13,52)
    w_=.12*math.sin(T*13)
    q_=worker_((bx-.66,by-.05,bz+.2),8,(230,110,60),1.22,arms=flail(1),capc=(214,40,44),skin=(190,128,90),seed=1); scared_(q_,1,8,-24)
    q_=worker_((bx+.66,by+.1,bz+.2),-8,(60,190,110),1.22,arms=flail(2),seed=2); scared_(q_,2,-8,-24)
    area((-2,-3,5),(0,3,0),90,2.6)
    aim(cam,(0,-5.2+1.6*K,7.6-.8*K),(0,8.4,-.6),28)
elif NM=='stuck':                 # the drill gets stuck in the rock
    BG=day(); world((120,120,170),.5)
    layers=(((214,160,96),2.0,4.6),((168,110,76),-.2,2.0),((120,84,88),-2.4,-.2),((226,220,236),-4.6,-2.4),((196,180,214),-9,-4.6))
    for c,z0,z1 in layers:
        box((0,1.2,(z0+z1)/2),(14,1.4,z1-z0-.03),mat(c,.22,1.4,rough=.9),bev=.05)
        for i in range(26): ball((r.uniform(-3,3),.5,r.uniform(z0+.2,z1-.2)),r.uniform(.05,.17),mat(tuple(min(255,int(v*1.18)) for v in c),.1,2),None,(1.3,.6,1),bump=.25,sub=3)
    box((0,1.2,5.6),(14,1.4,2.0),mat((52,150,218),.08,1,rough=.3),bev=.04)
    for i in range(24): u=(T*.5+i*.137)%1; ball((math.sin(i*5.1)*1.6,.3,4.7+u*1.8),.04+.03*(i%3),mat((220,244,255),0,emit=.4),None,sub=2)
    steel=mat((206,214,228),0,rough=.22,metal=.7); dk=mat((80,86,108),0,rough=.3,metal=.6)
    zb=1.6-1.7*sm(0,D*.45); shk=(.035*math.sin(T*63) if T>D*.45 else 0)
    cyl((shk,.2,zb+.8),(shk,.2,7.5),.17,steel); [cyl((shk,.2,zb+1.2+k*.95),(shk,.2,zb+1.34+k*.95),.23,dk) for k in range(7)]
    spin=T*(9 if T<D*.45 else 1.2*math.sin(T*9))
    cyl((shk,.2,zb+.8),(shk,.2,zb),.44,dk,r2=.05,seg=28)
    for k in range(9):
        u=k/9; a=spin+k*2.1; rr=.42*(1-u)+.08; cyl((shk+rr*math.cos(a),.2+rr*math.sin(a),zb+.8-u*.75),(shk+rr*1.5*math.cos(a+.3),.2+rr*1.5*math.sin(a+.3),zb+.66-u*.75),.07,steel,r2=.005,seg=8)
    if T>D*.45:
        for i in range(30):
            u=(T*2.6+i*.217)%1; a=-.3+math.pi*1.2*((i*7)%30)/30
            ball((shk+math.cos(a)*(.3+1.1*u),-.2,zb+.15+math.sin(a)*(.2+.9*u)-u*u*.6),.045*(1-u)+.008,mat((255,205,60),0,emit=6),None,sub=2)
        for k,(a,ln) in enumerate(((2.5,1.3),(.5,1.1),(3.6,.9),(-.7,1.2),(4.6,.8))):
            g_=sm(D*.45+k*.08,D*.85); p0=Vector((0,.45,zb+.15))
            if g_>0: m_=p0+Vector((math.cos(a),0,math.sin(a)))*ln*g_*.55+Vector((.08,0,-.1)); beam(p0,m_,.05,mat((40,28,36),0)); beam(m_,p0+Vector((math.cos(a),0,math.sin(a)))*ln*g_,.035,mat((40,28,36),0))
    lamp((0,-1.4,zb+.6),(255,190,90),.3)[0].energy=25 if T<D*.45 else 90
    area((-2,-4,3),(0,.4,.6),160,2.4)
    shk2=.02*math.sin(T*55)*sm(D*.45,D*.5)
    aim(cam,(shk2,-6.4+1.3*sm(0,D),1.5-.3*K),(0,.3,1.25-.55*K),34)
elif NM=='rig':                   # Louisiana 1980, drilling on a shallow lake
    BG=day(); water(); shore(26)
    rig((1.0,8.5,0),1.0,(0,0,0),-18); barge((-5.2,13,0),1.0,(0,0,8)); barge((6.8,16,0),.9,(0,0,-12),(70,110,120))
    for i in range(3):
        u=(T*.9+i/3)%1; ball((1.0,8.35,.75+u*.4),.09*(1-u)+.02,mat((150,120,100),0),None,sub=2)
    B=Rig(); B.add(box((0,0,.1),(2.6,1.3,.36),mat((236,236,240),0),bev=.16),box((0,0,.29),(2.3,1.05,.06),mat((150,96,54),.1,3),bev=.02)); B.at((-1.25,2.6,.02+.02*math.sin(T*2.4)),(0,0,6))
    worker_((-1.7,2.55,.32),18,(60,110,190),.95,arms=(((-.34,-.06,-.05),),((.30+.05*math.sin(T*2),-.34,.55+.12*sm(.6,1.4)),)),mood='happy',mo='smile',look=(.5,.3),seed=1)
    worker_((-.75,2.7,.32),-14,(230,110,60),.95,arms=(((-.30,-.34,.40+.1*math.sin(T*4)),),((.34,-.06,-.05),)),mood='happy',mo='e' if int(T*5)%2 else 'smile',capc=(214,40,44),skin=(190,128,90),look=(-.5,.1),seed=2)
    banner('1980',(1.35,2.2,1.05),.46)
    for i in range(4):
        x=-6+i*2.6+T*.8; z=5.6+.5*math.sin(i*2.3)+.1*math.sin(T*6+i); w_=.22*abs(math.sin(T*7+i))+.05
        for s_ in(-1,1): beam((x,14,z),(x+s_*.3,14,z+w_),.04,mat((60,60,80),0))
    aim(cam,(-.3+.5*K,-4.6+1.0*K,3.0-.3*K),(0,5.0,1.9+.3*K),28)
elif NM=='mine':                  # a salt mine right under the water
    BG=day(); world((90,90,150),.55)
    box((0,3.6,6.3),(16,1.0,3.2),mat((52,150,218),.08,1,rough=.3),bev=.05)
    for row,zz in enumerate((4.85,5.75,6.65)):
        for i in range(48):
            x0=-5+i*.22; f=lambda x: zz+.10*math.sin(x*3.4+T*3*(1 if row%2 else -1)+row)
            if (i//5)%2==0: cyl((x0,3.0,f(x0)),(x0+.22,3.0,f(x0+.22)),.03,mat((168,226,255),0,emit=.35),g=7650,seg=8)
    for k,(zz,sp_,cl_) in enumerate(((5.35,.7,(255,150,60)),(6.2,-.55,(255,214,60)),(5.7,.45,(240,90,110)))):
        xf=((T*sp_+k*1.9+2.5)%6)-3; d_=1 if sp_>0 else -1; fm=mat(cl_,0,rough=.4)
        ball((xf,2.9,zz),.18,fm,None,(1.6,.6,1)); cyl((xf-d_*.24,2.9,zz),(xf-d_*.48,2.9,zz),.02,fm,r2=.16,seg=10); ball((xf+d_*.17,2.73,zz+.05),.045,mat((255,255,255),0),None,sub=2); ball((xf+d_*.19,2.69,zz+.05),.022,mat((20,20,30),0),None,sub=2)
    rig((.3,3.2,7.75),.2)
    box((0,3.6,4.2),(16,1.0,1.0),mat((168,110,76),.2,1.4),bev=.05)
    salt=mat((214,206,238),.18,1.1,rough=.5); box((0,4.2,1.0),(16,.6,5.6),mat((148,130,190),.2,1.2,rough=.7))
    box((0,3.4,3.55),(16,1.4,.6),salt,bev=.2); box((0,1.6,-.45),(16,4.4,.9),salt,bev=.12)
    for i in range(22): ball((r.uniform(-3.5,3.5),r.uniform(-.55,.6),.0),r.uniform(.03,.09),mat((196,184,232),.15,2,rough=.4),None,(1,.8,.6),bump=.5,sub=2)
    for i in range(14): ball((r.uniform(-3.5,3.5),-.66,r.uniform(-1.3,-.1)),r.uniform(.07,.22),mat((170,152,206),.15,2,rough=.6),None,(1.2,.4,.8),bump=.6,sub=2)
    box((0,1.5,-2.2),(16,4.4,2.6),mat((132,112,170),.25,1.4,rough=.8),bev=.12)
    for i in range(46): ball((r.uniform(-4,4),2.8,r.choice((3.45,3.65,-.3))+r.uniform(-.15,.15)),r.uniform(.1,.3),mat((232,228,250),.1,2,rough=.3),None,(1,.7,.8),bump=.5,sub=2)
    wd=mat((150,96,54),.14,3)
    for x in(-2.55,2.55): box((x,2.4,1.55),(.24,.24,3.2),wd,bev=.04); box((x,3.0,1.55),(.24,.24,3.2),wd,bev=.04)
    box((0,2.4,3.2),(5.6,.26,.24),wd,bev=.04)
    for x in(-1.5,1.5):
        cyl((x,2.5,3.2),(x,2.5,2.8),.02,mat((60,60,80),0)); ball((x,2.5,2.72),.12,mat((255,226,130),0,emit=6),None); lamp((x,2.0,2.6),(255,206,120),.3)[0].energy=60
    for y in(.85,1.35): beam((-6,y,.06),(6,y,.06),.07,mat((110,116,136),0,metal=.6))
    for i in range(22): box((-5.2+i*.5,1.1,.02),(.16,.8,.05),wd)
    cart=Rig(); cart.add(box((0,0,.45),(.9,.6,.45),mat((90,100,130),0,metal=.5),bev=.08),cyl((-.28,-.34,.17),(-.28,-.28,.17),.15,mat((40,36,46),0)),cyl((.28,-.34,.17),(.28,-.28,.17),.15,mat((40,36,46),0)))
    for i in range(11): cart.add(ball((r.uniform(-.3,.3),r.uniform(-.2,.2),.70+r.uniform(0,.1)),r.uniform(.1,.18),mat((244,240,255),.1,3,rough=.25),None,bump=.5,sub=2))
    cart.at((.55+.55*K,1.1,.05))
    sw=math.sin(T*6.2); wd2=mat((150,96,54),0)
    A=worker_((-1.35,.6,0),48,(230,140,50),1.0,arms=(((-.12,-.40,.42+.34*sw),),((.14,-.40,.34+.30*sw),)),mood='happy',mo='smile',lean=-4+7*sw,look=(.3,-.2),seed=1)
    bpy.context.view_layer.update(); h0=A.hands[0].o.matrix_world.translation; h1=A.hands[1].o.matrix_world.translation; mid_=(h0+h1)/2; d_=Vector((.72,-.1,.25+.75*sw)).normalized(); tip=mid_+d_*.75
    cyl(mid_-d_*.22,tip,.035,wd2); n_=Vector((-d_.z,0,d_.x)); cyl(tip-n_*.26,tip+n_*.26,.05,mat((190,198,214),0,metal=.6),r2=.008)
    worker_((1.6-.0,.75,0),-52,(70,150,110),.98,arms=(((-.16,-.42,.20+.03*math.sin(T*9)),),((.16,-.42,.20+.03*math.sin(T*9)),)),legs=walk(T*5,.12,.06),mood='calm',mo='m',capc=(250,190,40),skin=(190,128,90),lean=-9,look=(-.3,0),seed=3)
    area((-1,-3.6,2.8),(0,1,1),70,2.2)
    aim(cam,(.3-.6*K,-6.0+.5*K,2.4+.4*sm(D*.55,D)-.9*sm(0,D*.5)+1.1),(0,2.0,3.1-1.5*sm(0,D*.55)),28)
elif NM=='tilt':                  # the rig tips over, the crew runs
    BG=day(sm(0,D)); ang=2+17*sm(.25,D*.95); water(2.2,9,.6+1.2*K,4.2,T*6); shore(26)
    rig((2.0,9,-.1-.5*K),1.0,(ang*.35,ang,0),-14); foam(1.0,8.2,.05,30,1.8,.17,5); foam(3.6,8.8,.05,20,1.2,.15,8)
    barge((-6,15,0),.9,(0,4*math.sin(T*3),8))
    # floating pontoon the crew runs along, away from the rig
    for i in range(8): box((-3.6+i*.72,3.0,.06+.03*math.sin(T*5+i)),(.66,1.2,.2),mat((170,116,66),.14,3),bev=.04)
    for k,(x0,sh,cc,sk) in enumerate(((1.45,(230,110,60),(214,40,44),(190,128,90)),(.45,(60,110,190),(250,190,40),(232,176,132)),(-.55,(70,150,110),(250,190,40),(232,176,132)))):
        ph=T*11+k*2.1; x=x0-.62*T
        sw=math.sin(ph)
        q_=worker_((x,3.0,.18+.07*abs(math.cos(ph))),-34,sh,.9,arms=flail(k),legs=walk(ph,.28,.2),lean=-10,capc=cc,skin=sk,seed=k); scared_(q_,k,-34)
    area((-3,-2,4),(0,3,1),110,2.5)
    aim(cam,(-.5-.9*K,-4.2,3.2),(.3-.7*K,6,1.75),28,)
elif NM=='whirl':                 # the whirlpool takes everything, part of an island too
    BG=day(.85); dp=3.6; rd=7.0; sp_=T*7.5; water(0,9,dp,rd,sp_); shore(30)
    def on(rr,an,dz=0.): x=rr*math.cos(an); y=9+rr*math.sin(an); return (x,y,surf(x,y,0,9,dp,rd)+dz)
    base=T*1.15
    for i,(rr,ph,f) in enumerate(((4.6,.2,'rig'),(5.4,2.0,'barge'),(5.0,3.4,'truck'),(3.6,4.8,'barge2'),(5.8,5.6,'truck2'),(3.0,1.2,'island'))):
        rr_=max(.5,rr-.52*T); an=ph+base*(1+.5*(rr-rr_)/rr); x,y,z=on(rr_,an); tl=10+22*(1-rr_/rr); sc_=.55+.45*min(1,rr_/2.5)
        if f=='rig': rig((x,y,z-.3-.25*T),.7*sc_,(tl,-tl-20,0),20); foam(x,y,z+.1,22,1.3,.18,7)
        elif f.startswith('truck'): truck_((x,y,z),1.0*sc_,(tl,-tl,math.degrees(an)+90),(60,130,220) if f=='truck' else (236,150,40)); foam(x,y,z,9,.6,.12,9+i)
        elif f=='island':
            I=Rig(); I.add(ball((0,0,0),1.15,mat((196,150,100),.2,1.6),None,(1,1,.4),bump=.2),ball((0,0,.22),1.05,mat((96,182,90),.15,2),None,(1,1,.34),bump=.2))
            before=set(bpy.context.scene.collection.objects); tree(-.35,0,.45,1.6); tree(.4,.2,.42,1.25,(96,168,60))
            for o in set(bpy.context.scene.collection.objects)-before:
                if not o.parent: o.parent=I.o
            I.at((x,y,z+.1),(tl*.6,tl*.8,math.degrees(an)),sc_); foam(x,y,z,20,1.3,.16,21)
            q_=worker_((x+.1,y-1.0*sc_,z+.28*sc_),0,(230,110,60),1.55*sc_,arms=flail(3),seed=3); scared_(q_,3,0,-24)
        else:
            barge((x,y,z-.05),.9*sc_,(tl*.6,-tl,math.degrees(an)+90),(120,86,70) if f=='barge' else (70,110,120)); foam(x,y,z,11,.8,.13,11+i)
            q_=worker_((x,y-.45*sc_,z+.3*sc_),0,(60,110,190) if f=='barge' else (70,150,110),1.55*sc_,arms=flail(i),seed=i,skin=(232,176,132) if f=='barge' else (190,128,90)); scared_(q_,i,0,-24)
    foam(0,9,-dp+.3,34,1.1,.22,31)
    aim(cam,(-1.6+3.2*K,-3.6+.8*K,9.2-.9*K),(0,8.6,-.8),33)
elif NM=='canal':                 # the canal runs backwards and pours into the crater
    BG=day(.35); W_=4.2
    wm=mat((56,160,224),.06,1,rough=.4); fm=mat((242,251,255),0,emit=.2); g=mat((92,180,92),.12,.6,rough=.9); cliff=mat((184,128,84),.24,1.2,rough=.9)
    for s_ in(-1,1):
        box((s_*(W_/2+20),45,-.3),(40,70,1.6),g,bev=.25); box((s_*(W_/2+20),10.6,-3.4),(40,1.0,6.2),cliff,bev=.2)
        for i in range(12): ball((s_*(W_/2+.15+r.uniform(0,7)),10.15,r.uniform(-5.6,-.6)),r.uniform(.2,.55),cliff,None,(1.2,.6,.8),bump=.4,sub=3)
        for i in range(13): tree(s_*(W_/2+1.0+r.uniform(0,4)),11.5+i*2.6+r.uniform(-.6,.6),.45,r.uniform(1.6,3.2),((64,150,74),(92,170,70))[i%2])
    box((0,45,-.55),(W_,70,.9),wm)
    for i in range(70):
        y=10.2+((i*3.7-T*7)%34); x=math.sin(i*7.3)*(W_/2-.3); beam((x,y,-.07),(x,y+.7,-.07),.07,fm)
    # the falling sheet: curved lip then straight drop, streaks running down
    def fall(x,u): return (x,10.2-1.5*math.sin(min(1,u*2.2)*math.pi/2)-.5*u,-.1-6.0*u**1.7)
    NU,NX=26,30; V=[];F=[];MI=[]
    for i in range(NU+1):
        for k in range(NX+1):
            x=-W_/2+W_*k/NX; V.append(fall(x,i/NU))
    for i in range(NU):
        for k in range(NX):
            a_=i*(NX+1)+k; F.append((a_,a_+1,a_+NX+2,a_+NX+1))
            v=math.sin(k*2.4)+math.sin((i/NU*14)-T*16+k*1.3)
            MI.append(2 if v>1.35 else 1 if v>.35 else 0)
    polymesh(V,F,MI,[mat((56,160,224),0,rough=.4),mat((132,208,246),0,rough=.4),fm])
    water(0,5.6,1.1,4.2,T*7.5,z0=-6.25)
    foam(-1.2,8.2,-6.1,30,1.8,.34,41); foam(1.2,8.0,-6.1,30,1.8,.34,42); foam(0,8.4,-6.0,26,1.2,.4,43)
    for k in range(3):
        u=((T*.55+k*.33)%1); y=18-9.2*u
        if y>10.2: box((-.9+k*.9,y,0),(1.0,.22,.2),mat((150,96,54),.2,3),rot=(0,0,k+T*2),bev=.06)
    banner_y=12.2
    q_=worker_((3.0,10.9,.5+.06*abs(math.sin(T*9))),-20,(230,110,60),1.15,arms=flail(1),seed=1,capc=(214,40,44),skin=(190,128,90)); scared_(q_,1,-20)
    q_=worker_((-3.05,10.9,.5+.06*abs(math.cos(T*9))),20,(60,110,190),1.15,arms=flail(2),seed=2); scared_(q_,2,20)
    area((-3,0,3),(0,9,-2),260,4)
    aim(cam,(.8-1.6*K,-3.6+.9*K,2.9-.5*K),(0,10.2,-1.9),28)
elif NM=='escape':                # every miner gets out: the lift brings them up, they cheer
    BG=day(); world((120,130,190),.62)
    st=mat((226,70,52),0,rough=.45); ye=mat((250,196,48),0,rough=.45); dk=mat((60,64,84),0,rough=.4)
    box((0,3.5,-.45),(30,9,.9),mat((236,208,150),.1,1.2,rough=.9),bev=.1); box((0,14,-.2),(60,14,.7),mat((92,180,92),.12,.6,rough=.9),bev=.2)
    for i in range(20): tree(-19+i*2.0+r.uniform(-.6,.6),10+r.uniform(0,4),.1,r.uniform(2.4,4.0),((64,150,74),(92,170,70),(48,130,86))[i%3])
    for x in(-1.25,1.25):
        beam((x,2.6,0),(x*.55,2.6,5.6),.2,st); beam((x*1.9,3.8,0),(x*.55,2.6,5.0),.13,st)
    for z in(1.4,2.9,4.4): beam((-1.2+.11*z,2.6,z),(1.2-.11*z,2.6,z),.1,st)
    spin=-T*7
    R_=Rig(); R_.add(torus(.55,.07,ye)); [R_.add(cyl((0,0,0),(.5*math.cos(k*math.pi/3),0,.5*math.sin(k*math.pi/3)),.035,dk)) for k in range(6)]; R_.at((0,2.55,5.9),(0,math.degrees(spin),0))
    R_.o.children[0].rotation_euler=(math.radians(90),0,0)
    up=sm(0,D*.42); zc=-.95+.97*up
    for x in(-.62,.62): cyl((x*.1,2.45,zc+1.9),(0,2.45,5.9),.018,dk)
    for x in(-.82,.82):
        for y in(1.75,2.95): box((x,y,zc+1.0),(.1,.1,2.0),ye,bev=.02)
    box((0,2.35,zc+2.05),(1.85,1.4,.14),dk,bev=.04); box((0,2.35,zc+.04),(1.8,1.35,.12),dk,bev=.03); box((0,3.0,zc+1.0),(1.7,.08,1.9),mat((120,128,160),0,metal=.3),bev=.02)
    torus_h=box((0,2.35,.012),(2.15,1.7,.02),mat((40,30,44),0),g=7650)
    hop=lambda k: abs(math.sin(T*6+k))*.14*sm(D*.42,D*.55)
    cheer=(((-.66,-.22,.66),),((.66,-.22,.66),))
    for k,(x,sh,sk) in enumerate(((-.34,(230,140,50),(232,176,132)),(.36,(70,150,110),(190,128,90)))):
        worker_((x,2.25,zc+.1+hop(k*1.7)),-x*25,sh,.82,arms=cheer if up>.96 else (((-.3,-.2,.2),),((.3,-.2,.2),)),mood='happy' if up>.7 else 'calm',mo='smile' if up>.7 else 'm',skin=sk,seed=k)
    # those already out, walking and cheering toward the front
    a_=cheer; 
    worker_((-1.55+.0*T,.9,hop(.4)),22,(60,110,190),1.0,arms=a_,mood='happy',mo='e' if int(T*4)%2 else 'smile',look=(.4,0),seed=3)
    worker_((1.6,1.15,hop(2.2)),-24,(214,90,150),.98,arms=(((-.3,-.3,.48),),((.66,-.22,.7),)),mood='happy',mo='smile',skin=(190,128,90),look=(-.4,0),seed=4)
    banner('ALL SAFE',(0,.55,.5),.27,(40,150,70)) if T>D*.45 else None
    for i in range(70):
        if T>D*.45:
            u=T-D*.45; x=((i*.619)%1)*6-3; z=5.4-u*(1.1+(i%5)*.25)-((i*.373)%1)*2.4
            box((x+.12*math.sin(u*5+i),.4+((i*.211)%1)*1.6,z),(.09,.02,.05),mat(((255,80,90),(255,210,50),(60,200,120),(80,150,255))[i%4],0,emit=.2),rot=(u*6+i,i,u*4))
    area((-2.5,-3.5,3.5),(0,2,1),90,2.4)
    aim(cam,(.5-1.0*K,-5.9+.9*K,2.7),(0,2.2,2.3),29)
    for i in range(40): ball((r.uniform(-3,3),r.uniform(-1.6,.2),.02),r.uniform(.03,.08),mat((212,180,128),.15,2),None,(1,.8,.6),bump=.5,sub=2)
elif NM=='barges':                # days later, sunken barges pop back up
    BG=day(); water(); shore(30)
    spots=((-2.4,7.5,0),( 1.9,6.6,.35),( .2,11,.7),(-4.6,13,1.0),(4.4,12,1.25),(-1.6,17,1.5),(3.0,19,1.75),(-6,20,2.0),(7,22,2.2))
    for i,(x,y,t0) in enumerate(spots):
        t0*=D/3.75*.8; u=(T-t0-.15)/.55
        if u<-.3: continue
        if u<0: foam(x,y,0,12,.7,.11,60+i); continue
        u_=min(1.4,u); z=-1.6+1.6*min(1,u_)+1.1*max(0,math.sin(math.pi*min(1,u_)))*(u_<1)+.06*math.sin(T*4+i)*(u_>=1); tl=28*max(0,1-u_)*(1 if i%2 else -1)
        barge((x,y,z),1.0,(tl*.4,tl,(-25,30,-8,14,-20,6,-12,22,-4)[i]),((120,86,70),(70,110,120),(160,90,60))[i%3])
        if u<1.8: foam(x,y,.05,int(30*max(.3,1-u/2)),1.9,.2,70+i)
    for i in range(3):
        x=-5+i*3+T*1.1; z=4.4+.5*math.sin(i*2.3); w_=.2*abs(math.sin(T*7+i))+.05
        for s_ in(-1,1): beam((x,12,z),(x+s_*.28,12,z+w_),.04,mat((60,60,80),0))
    area((-3,-2,4),(0,7,0),140,2.6)
    aim(cam,(.6-1.2*K,-4.4+1.2*K,4.6-.5*K),(0,9.5,.2),28)
elif NM=='swim':                  # would you swim here? calm today, something dark below
    BG=day(.25*K); water(); shore(24)
    for i in range(9): box((-1.85,-.4+i*.52,.34),(1.5,.46,.12),mat((170,116,66),.16,3),bev=.03)
    for y in(.2,1.8,3.4):
        for x in(-2.55,-1.15): cyl((x,y,-.6),(x,y,.55),.09,mat((120,80,50),.1,3))
    p=Person(style='curly',shirt=(255,196,48),pants=(44,110,190),skin=(232,176,132),hair=(70,46,36),R=.38)
    look_=sm(D*.45,D*.65)
    stand(p,(-1.6,3.0,.40),1.0,38-30*look_,arms=(((-.34,-.06,-.05),),((.30-.20*look_,-.22,.62),)),feet=((-.14,0,0),(.14,0,0)),lean=-10*(1-look_))
    p.head((14*(1-look_),0,6*math.sin(T*2)),(0,0,br)); p.face('shock' if T<D*.55 else 'calm','o' if T<D*.55 else 'm',look=(0 if look_>.5 else .5,-.5*(1-look_)),t=T,blink=bl(1.0,2.4))
    # the dark shape and bubbles under the surface
    sh_=mat((20,62,126),0,rough=.6); x=.9+.5*math.sin(T*.8); y=6.4
    ball((x,y,-.02),1.0,sh_,None,(2.1,.8,.06)); ball((x+.8,y,-.015),.5,sh_,None,(1.2,1.1,.07))
    for i in range(14):
        u=(T*.8+i*.173)%1; ball((x+1.3*math.sin(i*5.3),y+.5*math.cos(i*3.1),.02),.03+.13*u*(1-u)*2,mat((214,244,255),0,emit=.2),None,(1,1,.55),sub=2)
    for k in range(2):
        u=(T*.6+k*.5)%1; torus_=torus(.3+1.6*u,.02*(1-u)+.004,mat((190,234,255),0,emit=.2),7650); torus_.location=(x,y,.03); torus_.rotation_euler=(0,math.radians(90),0)
    banner('DEEP!',(.95,3.2,.8),.3)
    area((-3,-2,4),(-1,3,1),90,2.4)
    aim(cam,(-.5-.2*K,-3.6+.8*K,3.7-.2*K),(-.6,5.0,.85),28)
else: raise SystemExit('no shot '+NM)
exec(open('finish_lake.py').read())
