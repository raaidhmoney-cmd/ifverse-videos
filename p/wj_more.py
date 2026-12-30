"""Wojtek extra shots: SHOT=wrestle|ship|zoo  F=frame(12 fps)  wj_more.py OUT.jpg SAMPLES SCALE"""
exec(open('wj_kit.py').read())
SHOT=os.environ.get('SHOT','wrestle'); F=int(os.environ.get('F','0')); tt=F/12.
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def w_of(pos,s,yaw,p): return Vector(pos)+s*(Matrix.Rotation(math.radians(yaw),3,'Z')@Vector(p))
def local(pos,yaw,hip,p): return tuple(Matrix.Rotation(math.radians(-yaw),3,'Z')@(Vector(p)-Vector(pos)-Vector((0,0,hip))))
def bear(pos,s,yaw,paws,feet=((-.34,-.10),(.34,-.10)),smile=True,brow=0.,look=0.,cap=False,grey=False,sit=False,htilt=0.):
    """paws: two hand targets in the bear's own space"""
    q=objs(); ball((0,0,-.5),.01,dk); dz=-.40 if sit else 0
    B((0,0,.98+dz),.54,fur,sc=(1,.82,1.05),sub=6); B((0,0,1.34+dz),.42,fur,sc=(1.08,.85,.9),sub=5)
    for i,sx in enumerate((-1,1)):
        fx,fy=feet[i]
        if sit: limb((sx*.30,0,.34),(sx*.46,-.52,.18),.24,.17); B((sx*.48,-.62,.19),.18,fur,sc=(1,.9,1.1),sub=4)
        else: limb((sx*.27,0,.66),(fx,fy+.08,.18),.24,.18); B((fx,fy,.13),.19,fur,sc=(1,1.35,.68),sub=4)
    for i,sx in enumerate((-1,1)):
        a=Vector((sx*.38,-.02,1.42+dz)); b=Vector(paws[i]); e=(a+b)/2+Vector((sx*.26,.04,-.10))
        limb(tuple(a),tuple(e),.22,.15); limb(tuple(e),tuple(b),.15,.12)
    merge()
    for i,sx in enumerate((-1,1)):
        a_=Vector((sx*.38,-.02,1.42+dz)); b=Vector(paws[i]); e=(a_+b)/2+Vector((sx*.26,.04,-.10)); u_=(b-e).normalized()
        paw_(b-u_*.05,b+u_,.15,palm=(0,-1,0) if b.z>1.8 else (-sx,0,-.25),sx=-sx)
    if sit:
        for sx in(-1,1): ball((sx*.48,-.79,.19),.09,tan,None,(1,.3,1),sub=4)
    ball((0,-.405,.92+dz),.28,tan,None,(1,.34,1.1),sub=5)
    before=objs(); head(0,2.04+dz,smile=smile,brow=brow,look=look)
    if cap:
        kh=mat((128,134,70),.08,8,rough=.9); gd=mat((252,202,72),0,rough=.3,metal=.35)
        ball((.02,-.06,2.53+dz),.31,kh,None,(1.18,1.02,.40),sub=5); ball((.02,-.14,2.45+dz),.31,kh,None,(1.16,1.05,.17),sub=5); ball((.02,-.43,2.51+dz),.052,gd,None,(1,.4,1),sub=3)
    if grey:
        gm=mat((214,206,196),.06,9,rough=.9)
        for sx in(-1,1): ball((sx*.20,-.47,2.04+dz-.17),.085,gm,None,(1.1,.5,.7),sub=4)
    return rigged(q,pos,s,yaw)
def person(pos,yaw,hands,hip=.66,old=False,cap=(132,136,72),shirt=(126,138,74),pants=(96,102,60),hair=(92,56,34),skin=(236,180,136),mood='happy',mo='wow',look=(0,0),lean=0,tilt=0,feet=((-.15,0,0),(.15,0,0)),mous=False):
    p=Person(style='boy',shirt=shirt,pants=pants,hair=hair,skin=skin,capc=cap,capb=tuple(int(v*.85) for v in cap),band=(),R=.33)
    if old: p.fk.update(mous=(236,236,240),brow=(214,214,222),glasses=(90,70,60))
    stand(p,pos,1.0,yaw,arms=((local(pos,yaw,hip,hands[0]),),(local(pos,yaw,hip,hands[1]),)),feet=feet,lean=lean,hip=hip)
    p.head((-3,0,tilt),(0,0,.01)); p.face(mood,mo,look=look,t=1.0)
    for h in p.shoes:
        for o in h.o.children: o.data.materials.clear(); o.data.materials.append(mat((84,54,36),0,rough=.5))
    return p
def mesh(V,Fc,m,loc=(0,0,0)):
    me=bpy.data.meshes.new('m'); me.from_pydata(V,[],Fc); me.update(); return add(me,m,None,loc)
def tent(x,y,s,col):
    V=[(-1.5,0,0),(1.5,0,0),(0,0,1.7),(-1.5,2.4,0),(1.5,2.4,0),(0,2.4,1.7)]
    mesh([(a*s,b*s,c*s) for a,b,c in V],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],mat(col,.08,2),(x,y,0)); box((x,y-.02*s,.5*s),(.55*s,.04,1.0*s),mat((70,62,50),0),bev=.02)
def day_light(warm=False):
    sun((50,0,-30),2.5,(255,222,180) if warm else (255,236,210),.04); world((160,180,240),.55)
def fill_lights(): area((-2.2,-4,3.4),(0,0,1.2),105,2.0); area((2.8,.8,2.8),(0,0,1.4),80,1.0,(255,200,140))
if SHOT=='wrestle':
    day_light(); BG=sky(((34,86,184),(86,150,232),(170,210,246),(240,212,170)),hor=.55,cl=((230,300,100),(870,230,115)),lo=(164,160,214),hi=(246,240,236))
    box((0,60,-.1),(400,200,.2),mat((196,152,100),.14,.9,rough=.95))
    for x,y,h,w,c in((-30,110,13,22,(132,158,206)),(-6,130,17,26,(150,174,218)),(20,115,12,20,(136,162,208))): cyl((x,y,-1),(x,y,h),w,mat(c,0,rough=1),r2=1.2,seg=9)
    tent(-2.6,6,1.3,(104,146,84)); tent(2.8,8,1.35,(196,164,112))
    for i in range(10): tree(-18+i*4+r.uniform(-1,1),24+r.uniform(0,6),0,r.uniform(3,5),((64,140,74),(92,160,70))[i%2])
    sw=math.sin(tt*5.2)*.07; bp=(-.50+sw,0,0); bs=.80; byaw=48
    bear(bp,bs,byaw,((-.34,-.90,1.20),(.34,-.90,1.20)),feet=((-.36,-.20),(.36,.18)),look=.0)
    sh=[w_of(bp,bs,byaw,(sx*.34,-.90,1.20)) for sx in(-1,1)]
    fa=[]
    for sx in(-1,1):
        sh_=Vector((sx*.38,-.02,1.42)); pw=Vector((sx*.34,-.90,1.20)); el=(sh_+pw)/2+Vector((sx*.26,.04,-.10)); q_=el.lerp(pw,.55)+Vector((0,0,-.14)); fa.append(w_of(bp,bs,byaw,q_))
    person((.60+sw,-.20,0),-58,(fa[1],fa[0]),hip=.60,mood='happy',mo='a',lean=12,tilt=8,feet=((-.20,-.30,0),(.20,.30,0)))
    person((1.15,2.2,0),-12,((.66,2.0,1.95),(1.68,2.1,1.95)),hair=(150,90,40),skin=(214,156,112),mood='happy',mo='wow')
    fill_lights(); aim(cam,(.05,-6.7,1.45),(.03,0,1.08),53); finish('and wrestled the men.')
elif SHOT=='ship':
    day_light(True); BG=sky(((46,92,184),(112,160,226),(255,196,140),(255,214,150)),hor=.55,cl=((230,260,90),(880,330,100)),lo=(176,150,206),hi=(250,238,228))
    box((0,62,-1.4),(400,200,.2),mat((60,120,176),.2,.5,rough=.35))
    pl=mat((168,120,78),.2,3,rough=.9)
    for i in range(22): box((-5+i*.48,.6,-.06),(.45,6.6,.12),pl,bev=.015)
    hull=mat((112,124,140),.08,1,rough=.8); dk2=mat((52,58,76),0); rd=mat((168,56,52),0,rough=.8); wh2=mat((236,234,228),0,rough=.7)
    mesh([(-9,0,-1.4),(8,0,-1.4),(9.5,0,3.2),(-9,0,3.2),(-9,4,-1.4),(8,4,-1.4),(9.5,4,3.2),(-9,4,3.2)],[(0,1,2,3),(5,4,7,6),(3,2,6,7),(1,5,6,2),(4,0,3,7)],hull,(-.6,13,0))
    box((-.4,12.95,-.5),(17,.12,.8),rd)
    for i in range(12): cyl((-8+i*1.35,12.9,1.6),(-8+i*1.35,13.05,1.6),.22,dk2,seg=20)
    box((-2,15,4.4),(6,2,2.4),wh2,bev=.1); cyl((-2,15,5.4),(-2,15,7.8),.7,hull,seg=32); cyl((-2,15,7.3),(-2,15,7.8),.72,rd,seg=32)
    for i in range(7): box((-4.4+i*.8,13.98,4.6),(.45,.05,.6),dk2)
    for x in(-2.4,2.5): cyl((x,3.4,0),(x,3.4,.7),.16,dk2); ball((x,3.4,.72),.2,dk2,None,(1,1,.6),sub=4)
    # no-pets sign: a paw inside a red ring with a bar, no words
    cx,cy,cz=1.02,1.5,2.68; cyl((cx,cy+.08,0),(cx,cy+.08,cz),.05,mat((96,64,40),0))
    cyl((cx,cy+.02,cz),(cx,cy+.08,cz),.40,wh2,seg=48)
    ring=[(cx+.37*math.cos(a),cy,cz+.37*math.sin(a)) for a in np.linspace(0,math.tau,49)]
    for a,b in zip(ring,ring[1:]): cyl(a,b,.05,rd,seg=12); ball(b,.05,rd,sub=2)
    ball((cx,cy+.01,cz-.07),.13,dk2,None,(1.1,.2,.9),sub=4)
    for dx,dz in((-.16,.08),(-.06,.17),(.06,.17),(.16,.08)): ball((cx+dx,cy+.01,cz+dz),.052,dk2,None,(1,.25,1.15),sub=3)
    cyl((cx-.26,cy-.04,cz+.26),(cx+.26,cy-.04,cz-.26),.048,rd,seg=12)
    sn=math.sin(tt*3)*.02
    bear((-.56,0,0),.70,16,((-.16,-.66,.34),(.16,-.66,.34)),smile='frown',brow=-.085,sit=True,look=.02)
    stop=Vector((.34,-.62,1.36+sn))
    person((.70,-.05,0),-44,(stop,(.98,-.02,.68)),cap=(70,84,120),shirt=(70,84,120),pants=(48,56,88),mood='angry',mo='e',tilt=-4,mous=True)
    person((-1.30,.95,0),24,((-1.08,.58,1.22),(-.90,.60,1.22)),hair=(150,90,40),mood='sad',mo='u',tilt=-8)
    fill_lights(); aim(cam,(.02,-6.9,1.55),(-.02,0,1.25),48); finish('No pets allowed\non the ship to war.')
elif SHOT=='zoo':
    day_light(True); BG=sky(((70,128,200),(128,180,232),(188,216,240),(232,226,206)),hor=.55,cl=((200,250,120),(820,330,140),(560,130,80)),lo=(170,170,200),hi=(250,246,238))
    box((0,60,-.1),(400,200,.2),mat((96,154,76),.2,1.2,rough=.95))
    for x,y,h,w,c in((-24,90,10,20,(96,140,112)),(14,100,14,26,(110,148,128)),(44,95,9,20,(92,134,110))): cyl((x,y,-1),(x,y,h),w,mat(c,0,rough=1),r2=4,seg=12)
    for i in range(12): tree(-16+i*3+r.uniform(-1,1),14+r.uniform(0,6),0,r.uniform(2.6,4),((52,128,74),(84,150,70))[i%2])
    rock=mat((142,134,128),.2,2.5,rough=.95)
    ball((-.62,.75,.10),.95,rock,None,(1.15,.9,.42),bump=.16,sub=5); ball((-1.75,1.3,.2),.6,rock,None,(1,1,.7),bump=.2,sub=4)
    wv_=math.sin(tt*6)*.16
    bear((-.66,.45,.42),.76,14,((-.36,-.60,.62),(.82+wv_,-.34,2.08)),sit=True,grey=True,look=.02)
    wd=mat((150,102,62),.2,5,rough=.9)
    for i in range(9):
        x=-1.9+i*.48; box((x,-.55,.30),(.09,.09,.60),wd,bev=.015)
    for z in(.30,.54): box((0,-.55,z),(4.4,.06,.07),wd,bev=.01)
    w2=math.sin(tt*6+1.4)*.12
    person((.66,-.95,0),-34,((.08+w2,-1.05,1.62),(.94,-.92,.70)),hip=.695,old=True,hair=(226,226,232),cap=(96,74,56),shirt=(84,100,130),pants=(70,62,58),mood='happy',mo='wow',tilt=8)
    person((1.56,.05,0),-28,((1.28,-.25,1.00),(1.72,-.15,.70)),hip=.695,old=True,hair=(204,204,212),skin=(226,170,128),cap=(70,80,96),shirt=(140,104,70),pants=(60,60,70),mood='happy',mo='a')
    fill_lights(); aim(cam,(.22,-7.5,1.8),(.23,0,1.14),41); finish('where old friends\ncame to say hello.')
