exec(open('wj_kit.py').read())
sun((50,0,35),2.5,(255,214,160),.04); world((170,170,230),.55)
BG=sky(((46,92,184),(112,160,226),(255,196,140),(255,214,150)),hor=.55,cl=((250,330,85),(860,240,110)),lo=(176,150,206),hi=(250,238,228))
box((0,60,-.1),(400,200,.2),mat((204,150,92),.14,.9,rough=.95))
for x,y,h,w,c in((-34,110,16,24,(178,128,132)),(-4,130,11,28,(196,148,140)),(24,115,18,22,(172,124,134)),(48,125,13,22,(190,140,138))):
    cyl((x,y,-1),(x,y,h),w,mat(c,0,rough=1),r2=1.4,seg=9)
def tent(x,y,s,col):
    V=[(-1.5,0,0),(1.5,0,0),(0,0,1.7),(-1.5,2.4,0),(1.5,2.4,0),(0,2.4,1.7)]; F=[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)]
    me=bpy.data.meshes.new('t'); me.from_pydata([(a*s,b*s,c*s) for a,b,c in V],[],F); me.update(); add(me,mat(col,.08,2),None,(x,y,0)); box((x,y-.02*s,.5*s),(.55*s,.04,1.0*s),mat((64,50,40),0),bev=.02)
tent(-2.3,5.5,1.25,(112,140,86)); tent(2.9,8,1.3,(196,164,112))
def palm(x,y,h):
    g=grp(); P_=[(x+.35*(i/6)**2,y,h*i/6) for i in range(7)]
    for a,b in zip(P_,P_[1:]): cyl(a,b,.13,mat((132,92,56),.2,5),r2=.11)
    top=Vector(P_[-1])
    for k in range(7):
        a=k*math.tau/7; d=Vector((math.cos(a),math.sin(a)*.5,0))
        V=[];F=[]
        for i in range(15):
            u=i/14; c=top+d*(1.7*u)+Vector((0,0,.75*u-1.25*u*u)); w=.26*math.sin(math.pi*min(.96,u*.9+.05))*(1-.22*(i%2))
            side=Vector((-d.y,d.x,0)).normalized()*w*.5+Vector((0,0,w*.75)); V+=[c-side,c+Vector((0,0,.04)),c+side]
        for i in range(14):
            q_=i*3; F+=[(q_,q_+3,q_+4,q_+1),(q_+1,q_+4,q_+5,q_+2)]
        me=bpy.data.meshes.new('lf'); me.from_pydata(V,[],F); me.update(); add(me,mat((58,138,66),.18,3),g)
palm(2.0,6.0,3.6); palm(-3.6,9,3.3)
F=int(os.environ.get('F','0')); tt=F/12.; su=math.sin(tt*6.5)
# ---- the cub, sitting, bottle held in both paws
q=objs(); ball((0,0,-.5),.01,dk)
B((0,0,.50),.37,fur,sc=(1,.88,1.1),sub=6)
for s in(-1,1):
    limb((s*.22,-.05,.24),(s*.40,-.52,.17),.20,.15); B((s*.43,-.60,.19),.16,fur,sc=(1,.9,1.1),sub=4)
    limb((s*.30,-.05,.74),(s*.36,-.46,.56),.15,.12); limb((s*.36,-.46,.56),(s*.14,-.80,.74),.12,.10)
merge(.013,5)
for s in(-1,1): ball((s*.44,-.748,.21),.085,tan,None,(1,.3,1),sub=4); [ball((s*.44+d,-.75,.335-abs(d)*.3),.032,tan,None,(1,.5,1),sub=3) for d in(-.075,0,.075)]
ball((0,-.30,.48),.24,tan,None,(1,.45,1.1),sub=5)
head(0,1.20,brow=-.03)
a_=Vector((0,-.70,.99)); b_=Vector((.13,-1.00,.66)); d_=(b_-a_).normalized()
milk=mat((250,250,244),0,rough=.2,emit=.15); glass=mat((190,228,250),0,rough=.1)
cyl(a_+d_*.10,b_,.085,milk,seg=32); cyl(a_+d_*.07,a_+d_*.13,.095,mat((220,60,56),0),seg=32); cyl(a_-d_*.02,a_+d_*.08,.045,mat((226,150,90),0),r2=.035); cyl(b_,b_+d_*.03,.09,glass,seg=32)
for s in(-1,1):
    for i in range(3):
        c=a_+d_*(.24+i*.07); ball((c.x+s*.10,c.y-.035,c.z-.005+s*.012),.040,fur,None,(1.5,.9,.9),sub=3)
rigged(q,(-.40,0,.014*abs(su)),1.0,8+3.0*math.sin(tt*2.6))
# ---- the soldier kneels beside him, delighted
soldier((.64,-.46,0),-30,(-.85,.05),(-.42,-.56,.36),(.30,-.16,.06),mood='happy',mo='wow',tilt=-6+5*math.sin(tt*3.2),hip=.34+.012*su,feet=((-.20,-.34,0),(.22,.30,0)),lean=8)
area((-2.2,-4,3.2),(0,0,1.0),100,2.0); area((2.6,1.0,2.6),(0,0,1.2),80,1.0,(255,196,130))
aim(cam,(.18,-6.0,1.45),(.08,0,1.06),55)
finish('Polish troops found him\nas an orphan cub')
