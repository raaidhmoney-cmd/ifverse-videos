exec(open('wj_kit.py').read()); import json
F=int(os.environ.get('F','0')); tt=F/12.; D1=json.load(open('../wojtek/hookv/dur.json'))[0]
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
def pulse(off,per=1.25): return ((tt/per)+off)%1
sun((46,0,-30),3.0,(255,236,212),.06); world((180,200,245),.85)
BG=sky(((40,104,205),(96,164,236),(178,216,246),(255,226,180)),hor=.55,cl=((160,300,110),(920,420,90)),lo=(170,176,214),hi=(250,244,236))
box((0,60,-.1),(400,200,.2),mat((132,98,74),.22,1.3,rough=.95))
# hill with the monastery
cyl((3,70,-2),(3,70,14),34,mat((112,104,92),.15,.15,rough=1),r2=9,seg=14)
st=mat((214,190,160),.08,1,rough=.9); wn=mat((52,40,56),0)
for x,w,h in((-1,6,4.2),(5,7,3.2),(9.5,3,5.4)):
    box((x,68,14+h/2),(w,4,h),st,bev=.12)
    for i in range(int(w/1.2)): box((x-w/2+.8+i*1.2,65.95,14+h*.55),(.45,.1,.95),wn,bev=.04)
def burst(x,y,z,R,seed,off):
    rr=random.Random(seed); p=pulse(off); R=R*(.45+.55*ease(p/.22))*(1-.55*ease((p-.6)/.4))
    for k,(c,f,e) in enumerate((((255,110,30),1.0,1.6),((255,188,44),.68,2.2),((255,244,190),.36,3.0))):
        n=22; V=[(x,y-.03*k,z)]+[(x+math.cos(i*math.tau/n)*R*f*(1 if i%2 else .48)*rr.uniform(.8,1.2),y-.03*k,z+math.sin(i*math.tau/n)*R*f*(1 if i%2 else .48)*rr.uniform(.8,1.2)) for i in range(n)]
        me=bpy.data.meshes.new('x'); me.from_pydata(V,[],[(0,1+i,1+(i+1)%n) for i in range(n)]); me.update(); add(me,mat(c,0,emit=e),7800+k)
    for i in range(26):
        a=rr.uniform(0,math.pi); d=R*rr.uniform(.9,1.3)+rr.uniform(1,2.2)*R*p; q_=(x+math.cos(a)*d,y,z+math.sin(a)*d*.9-R*1.4*p*p); ball(q_,rr.uniform(.025,.065)*R,mat((66,46,44),0),None,(1,.8,rr.uniform(.6,1.3)),sub=1)
burst(-3.3,11,1.6,1.7,3,.28); burst(3.6,15,2.6,1.9,8,.72); burst(-12,66,13,4.2,5,.45)
sb=mat((172,142,98),.14,5,rough=.95)
for row,(n,z) in enumerate(((5,.13),(4,.36),(3,.59))):
    for i in range(n): ball((-2.55+i*.44+row*.22,2.3,z),.24,sb,None,(1.15,.8,.55),sub=4)
for x,y,h in((3.3,4.6,1.5),(3.95,4.8,1.0),(4.6,5.0,1.3)):
    box((x,y,h/2),(.62,.4,h),mat((156,120,104),.2,4,rough=.95),bev=.05)
for i in range(30): box((r.uniform(-3.5,3.5),r.uniform(.4,6),.05),(r.uniform(.06,.18),)*3,mat((112,86,70),0),rot=(r.uniform(0,3),r.uniform(0,3),0))
# ---- the bear carries shells
bx=-.14; wp=tt*math.pi*2.2; lf=[max(0,math.sin(wp))*.13,max(0,-math.sin(wp))*.13]; q=objs(); ball((0,0,-.5),.01,dk); LK=(.0 if tt<.35 else -.030 if tt<1.1 else .030 if tt<D1+.45 else 0.0)
B((bx,0,.98),.54,fur,sc=(1,.82,1.05),sub=6); B((bx,0,1.34),.42,fur,sc=(1.08,.85,.9),sub=5)
for i,sx in enumerate((-1,1)):
    fz=lf[i]; fy=-.20-.14*math.sin(wp+i*math.pi)
    limb((bx+sx*.27,0,.66),(bx+sx*.42,fy+.04,.18+fz),.24,.18); B((bx+sx*.44,fy-.08,.13+fz),.19,fur,sc=(1,1.35,.68),sub=4)
for s in(-1,1): limb((bx+s*.38,-.02,1.42),(bx+s*.72,-.30,1.08),.22,.15); limb((bx+s*.72,-.30,1.08),(bx+s*.52,-.70,1.02),.15,.12)
merge()
for i,sx in enumerate((-1,1)):
    fy=-.20-.14*math.sin(wp+i*math.pi)-.08; fz=lf[i]
    ball((bx+sx*.44,fy-.245,.11+fz),.078,tan,None,(1.1,.35,.75),sub=4)
    for k in(-1,0,1): ball((bx+sx*.44+k*.082,fy-.225,.20+fz-abs(k)*.022),.033,tan,None,(1,.5,1),sub=3)
head(bx,2.04,smile=False,brow=-.075+.02*ease(1-pulse(.28)*3),pup=.78,look=LK)
kh=mat((128,134,70),.08,8,rough=.9); gd=mat((252,202,72),0,rough=.3,metal=.35)
ball((bx+.02,-.06,2.53),.31,kh,None,(1.18,1.02,.40),sub=5); ball((bx+.02,-.14,2.45),.31,kh,None,(1.16,1.05,.17),sub=5); ball((bx+.02,-.43,2.51),.052,gd,None,(1,.4,1),sub=3)
wd=mat((180,124,68),.2,6); wd2=mat((124,82,46),.15,6); br=mat((226,170,60),0,rough=.3,metal=.5); cp=mat((190,96,60),0,rough=.3,metal=.5)
cz=.98; box((bx,-.76,cz),(.98,.34,.34),wd,bev=.025)
for dz in(-.15,.15): box((bx,-.935,cz+dz),(1.0,.025,.07),wd2,bev=.006)
for dx in(-.44,.44): box((bx+dx,-.93,cz),(.07,.025,.36),wd2,bev=.006)
for i in range(5):
    x=bx-.34+i*.17; cyl((x,-.76,cz+.14),(x,-.76,cz+.36),.062,br,seg=24); cyl((x,-.76,cz+.36),(x,-.76,cz+.48),.062,cp,r2=.012,seg=24)
for s in(-1,1):
    soft_([((bx+s*.56,-.83,cz-.015),.09),((bx+s*.545,-.90,cz-.015),.085)],fur,.008)
    for i in range(4):
        soft_([((bx+s*(.55-.17*k/7),-.945-.028*math.sin(math.pi*k/9),cz+.088-i*.069),.0285-.0004*k) for k in range(8)],fur,.005)
for i_,(dx,dz) in enumerate(((.46,2.30),(.50,2.12))): dz-=.30*((tt*.9+i_*.5)%1); ball((bx+dx,-.40,dz),.035,mat((170,224,255),0,emit=.5),None,(.8,.6,1.4),sub=3)
rigged(q,(0,-.10*ease(tt/3.6),.022*abs(math.sin(wp))),1.0,3.0*math.sin(wp))
# ---- a soldier ducks, terrified, hands on his helmet
dk_=ease(tt/.7); tr=math.sin(tt*41)*.012*(dk_)
soldier((1.16+tr,.55,0),-16,((-.2,.75) if tt<.9 else (-.75,.15)),(-.30,-.20,.95),(.30,-.20,.95),mood='terror',mo='scream',tilt=-12+3*math.sin(tt*9),hip=.52-.14*dk_+.008*math.sin(tt*23),feet=((-.26,-.1,0),(.26,.1,0)),lean=10)
area((-2.2,-4,3.6),(0,0,1.5),105,2.0); area((-3,2,2.6),(0,0,1.5),130,1.0,(255,140,70))
sk=max(0,1-pulse(.28)*4)+max(0,1-pulse(.72)*4)*.6; push=ease(tt/3.8)
sx_,sz_=math.sin(F*2.7)*.030*sk,math.cos(F*3.9)*.024*sk
for x_,y_,z_,a_ in((-1.05,.5,3.45,24),(1.0,1.6,3.75,-18),(.30,3.5,4.1,9)):
    d_=Vector((math.sin(math.radians(a_)),0,math.cos(math.radians(a_)))); c_=Vector((x_,y_,z_-.35*((tt*1.3)%1)))
    cyl(tuple(c_),tuple(c_+d_*.34),.085,mat((74,82,66),0,rough=.5),seg=24); cyl(tuple(c_),tuple(c_-d_*.20),.085,mat((52,56,48),0),r2=.012,seg=24)
    for k_ in(-.06,.05): cyl(tuple(c_+d_*.42+Vector((k_,0,0))),tuple(c_+d_*.82+Vector((k_,0,0))),.012,mat((250,250,255),0,emit=.8),r2=.003,seg=8)
aim(cam,(.06+sx_,-7.05+.55*push,1.10+sz_),(.09+sx_,0,1.36+sz_),49)
finish('Shells are exploding.' if tt<D1+.12 else 'Would you trust a bear\nto carry yours?')
