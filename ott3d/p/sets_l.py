from kit import *; import kit
src=open('old_plates.py').read(); a=src.index('def tank('); b=src.index('def tent('); c=src.index('def field(')
code=src[a:b].replace("def tank(z0,rot=0):","def tank(z0,rot=0,cap=True,ant=True):").replace("A(cyl((-.75,.55,2.8),(-.78,.55,4.0)","ant and A(cyl((-.75,.55,2.8),(-.78,.55,4.0)").replace("A(cyl((-2.95,-.75,1.68),(-3.03,-.75,1.69),.15","cap and A(cyl((-2.95,-.75,1.68),(-3.03,-.75,1.69),.15")
i0=code.index('def hedge('); i1=code.index('def wall('); code=code[:i0]+code[i1:]; exec(code); exec(src[b:c])
CAMS=dict(A=((0,-17,3.4),(0,0,5.0),28,0),J=((0,-9.6,3.5),(0,6,2.9),25,0),B=((0,-7.2,2.5),(0,2,2.3),26,0),Q=((.8,-5.6,2.1),(.9,2,1.75),26,0),N=((0,-4.9,1.62),(0,6,1.6),28,0),C=((0,-2.2,31),(0,0,0),28,0),D=((0,-17,-1.6),(0,0,-1.6),28,0),K=((0,-13,.6),(0,0,.6),26,0),S=((0,-7,2.3),(0,6,2.2),24,0),E=((0,-7.8,2.4),(0,2,2.4),26,0),G=((0,-9,3.6),(0,6,1.6),26,0),H=((0,-11,4.6),(0,4,1.6),27,0),I=((0,-9,2.5),(0,2,2.6),26,0),T=((0,-.01,20),(0,0,0),50,0),U=((0,-14,2.2),(0,0,1.2),34,0))
def smooth(a,b,x): x=min(max((x-a)/(b-a),0),1); return x*x*(3-2*x)
lc=lambda y:1.0+1.6*math.sin(y*.09)+(y-6)*.12*(y>6)
LC=lambda y:1.0+1.6*np.sin(y*.09)+(y-6)*.12*(y>6)
base=lambda x,y:.05*np.sin(x*1.3)+.05*np.cos(y*1.1)+np.maximum(0,y-22)*.05
def flowers(P,z,s=1):
    cs=[mat((255,252,240),0),mat((255,214,72),0),mat((240,72,58),0),mat((160,126,232),0)]
    for k in range(4):
        q=P[k::4]; zz=z[k::4]; V=[];n=len(q)
        for i in range(5): a=i*2*np.pi/5+RG.uniform(0,6,n); r=RG.uniform(.03,.05,n)*s; c=np.stack([q[:,0],q[:,1],zz],1); e=np.stack([np.cos(a)*r,np.sin(a)*r,r*.35],1); t=np.stack([-np.sin(a)*r*.55,np.cos(a)*r*.55,0*r],1); V.append(np.stack([c,c+e*.6+t,c+e*1.15,c+e*.6-t],1))
        V=np.concatenate(V).reshape(-1,3); mesh(V,np.arange(len(V)).reshape(-1,4),cs[k])
def hills(col=((120,180,104),(104,166,98),(140,192,112)),far=70,trees=1):
    for i,(x,y,r) in enumerate(((-36,far,24),(4,far+16,32),(44,far+2,26))): ball((x,y,-9),r,mat(col[i],.14,.25),sc=(1.5,1,1),bump=.12,sub=5)
    if trees:
        B=[(x,y,2.2+1.1*RG.random(),RG.uniform(1.6,2.8)) for x,y in zip(np.linspace(-42,46,40)+RG.uniform(-1,1,40),RG.uniform(44,56,40))]
        for b in B: ball(b[:3],b[3]*.95,mat((78,142,84),.15,1),7500,bump=.3,sub=3)
        leaves(B,((70,130,80),(96,164,88),(138,196,104)),260,.3)
def field(wall_=1,gx=(-9,9),gy=(-9,13),road=True,fl=1300,dens=1.):
    fg=lambda x,y:base(x,y)-(.12*np.clip((1.95-np.abs(x-LC(y)))/.5,0,1) if road else 0)
    ground(150,mat((112,178,66),.2,1.1),0,lambda x,y:float(fg(x,y)),300); hills()
    if road:
        n=170; y=np.linspace(-16,54,n)
        def strip(o,w,lift,m,g,j=0):
            c=LC(y)+o; e0=c-w-RG.uniform(0,j,n); e1=c+w+RG.uniform(0,j,n); V=np.stack([np.stack([e0,y,base(e0,y)+lift],1),np.stack([c,y,base(c,y)+lift+(.03 if w>1 else 0)],1),np.stack([e1,y,base(e1,y)+lift],1)],1).reshape(-1,3); i=np.arange(n-1)[:,None]*3; F=np.concatenate([i+np.array((0,1,4,3)),i+np.array((1,2,5,4))]); o_=mesh(V,F,m,g,smooth=True); return o_
        strip(0,1.68,.0,mat((214,178,126),.16,1.6),7500,.1)
        for q in(-.66,.66): s_=strip(q,.2,.045,mat((186,148,102),.18,2.4),7500,.03); s_.visible_shadow=False
        yy=RG.uniform(-9,13,340); xx=LC(yy)+RG.uniform(-1.55,1.55,340)
        for i in range(340): ball((xx[i],yy[i],float(base(xx[i],yy[i]))+.025),RG.uniform(.018,.05),mat(((190,170,140),(158,140,118),(218,200,168))[i%3],0),7500,sc=(1.2,1,.6),sub=2)
    def spread(n,gap=1.74): P=np.stack([RG.uniform(*gx,n),RG.uniform(*gy,n)],1); return P[np.abs(P[:,0]-LC(P[:,1]))>gap] if road else P
    A=(gx[1]-gx[0])*(gy[1]-gy[0])/396*dens
    for c,n in(((84,160,50),8200),((122,194,66),7600),((66,138,50),6000),((158,212,86),2600)): P=spread(int(n*A)); grass(P,fg(P[:,0],P[:,1]),c,.07,.18)
    if road: 
        y=RG.uniform(-9,14,1900); P=np.stack([LC(y)+np.where(RG.random(1900)<.5,-1,1)*RG.uniform(1.64,1.86,1900),y],1); grass(P,fg(P[:,0],P[:,1]),(80,156,52),.1,.24)
    P=spread(int(fl*A),1.9); flowers(P,fg(P[:,0],P[:,1])+RG.uniform(.1,.18,len(P)))
def poles():
    pw=mat((134,98,68),.18,4,stretch=(1,1,.3))
    for i in range(5):
        y=5+i*8; x=lc(y)+3.0; cyl((x,y,0),(x,y,5.6),.09,pw); box((x,y,5.1),(1.3,.1,.12),pw); [cyl((x+q,y,5.15),(x+q,y,5.32),.05,mat((210,226,232),0)) for q in(-.5,.5)]
        if i<4:
            for q in(-.5,.5):
                x2=lc(y+8)+3.0
                for j in range(8): t0,t1=j/8,(j+1)/8; sg=lambda t:5.3-.5*4*t*(1-t); cyl((x+(x2-x)*t0+q,y+8*t0,sg(t0)),(x+(x2-x)*t1+q,y+8*t1,sg(t1)),.012,mat((60,54,58),0),g=7500,seg=6)
def house2(x,y,w,d,h,rot,c=(240,224,192),rc=(196,92,62)):
    house(x,y,w,d,h,rot,c,rc); R=math.radians(rot); T=lambda u,v,z:(x+u*math.cos(R)-v*math.sin(R),y+u*math.sin(R)+v*math.cos(R),z)
    for i in range(int(w/.42)): u=-w/2+.2+i*.42; box(T(u,-d/2-.05,.16+.02*(i%2)),(.4,.16,.34),mat(((176,166,150),(196,186,168),(160,150,138))[i%3],.08,3),(0,0,R),bev=.05)
    for k in range(3):
        u=-w/3+k*w/3; box(T(u,-d/2-.16,h*.62-.66),(1.0,.2,.16),mat((150,96,62),.1,3),(0,0,R),bev=.03); B=[(*T(u+q,-d/2-.18,h*.62-.52),.13) for q in(-.35,-.12,.12,.35)]; leaves(B,GREENS[1],60,.05); P=np.array([T(u+q,-d/2-.27,0)[:2] for q in RG.uniform(-.45,.45,12)]); flowers(P,h*.62-.5+RG.uniform(0,.18,12),2.2)
    B=[(*T(-w/2+.25+RG.uniform(-.2,.35),-d/2-.03,z),.3) for z in np.arange(.3,h*.95,.24)]; leaves(B,GREENS[0],70,.07)
    q=T(w*.28,.1,h+d*.5+.75); box((q[0],q[1],q[2]),(.74,.74,.14),mat((206,140,106),.1,3),(0,0,R),bev=.03)
def church(x,y):
    st=mat((226,214,190),.12,1.4); box((x,y,5),(3.2,3.2,10),st); cyl((x,y,10),(x,y,18),2.5,mat((96,112,150),.16,2.5,stretch=(1,1,3)),r2=.05,seg=4); box((x,y,10.05),(3.6,3.6,.24),mat((200,186,160),.1,2)); dk_=mat((66,62,76),0)
    box((x,y-1.65,7.4),(.95,.16,1.6),dk_); cyl((x,y-1.57,8.2),(x,y-1.73,8.2),.475,dk_,seg=32); cyl((x,y-1.55,5.2),(x,y-1.75,5.2),.72,mat((250,246,232),0),seg=40); box((x,y-1.8,5.42),(.08,.05,.48),dk_); box((x+.15,y-1.8,5.2),(.36,.05,.08),dk_)
    for z in np.arange(.4,9.8,.8):
        for s in(-1,1): box((x+s*1.5,y-1.52,z),(.5 if int(z/.8)%2 else .34,.24,.38),mat((206,192,164),.08,3),bev=.03)
    cyl((x,y,18),(x,y,19.2),.05,dk_); box((x,y,18.8),(.7,.08,.08),dk_)
def village(trees=1):
    house2(-6.6,15,6.4,4.6,3.6,14); house2(9.6,18,6.0,4.4,3.3,-20,(244,230,206),(132,112,122)); house2(-14,24,6,4.4,3.4,30,(228,200,164)); church(3.2,34)
    if trees:
        for i,(x,y,h) in enumerate(((-10.5,11,5.2),(-2.6,21,5.4),(6.6,13.5,4.8),(13,13,6),(-17,16,6.5),(17,24,7),(-6,30,6.5),(9,30,7),(-24,26,7.5),(26,30,8))): tree2(x,y,0,h,i%3,1 if y<22 else .6)
def haybales():
    hay=mat((236,194,96),.28,9,stretch=(1,6,1)); hs=mat((210,164,74),.2,8)
    for x,y,a in((-9.4,8.4,.3),(-8.0,9.6,1.2),(11.6,10.6,-.4)): d=Vector((math.cos(a),math.sin(a),0))*.62; cyl(Vector((x,y,.72))-d,Vector((x,y,.72))+d,.74,hay,seg=48); cyl(Vector((x,y,.72))-d*1.02,Vector((x,y,.72))+d*1.02,.5,hs,seg=40)
def crates(L=((4.4,1.9,.4,.2),(5.3,2.3,.4,-.3),(4.8,2.1,1.2,.5))):
    cr=mat((186,138,84),.18,3,stretch=(1,1,4)); dk_=mat((140,98,58),.1,3)
    for x,y,z,r in L:
        g=grp(); box((x,y,z),(.76,.76,.76),cr,(0,0,r),bev=.03); c,s=math.cos(r),math.sin(r)
        for u,w,zz,sz in((0,-.39,.33,(.8,.06,.12)),(0,-.39,-.33,(.8,.06,.12)),(-.34,-.39,0,(.12,.06,.8)),(.34,-.39,0,(.12,.06,.8)),(-.39,0,.33,(.06,.8,.12)),(-.39,0,-.33,(.06,.8,.12))): box((x+u*c-w*s,y+u*s+w*c,z+zz),sz,dk_,(0,0,r),bev=.015,g=g)
def barrel(x,y): cyl((x,y,0),(x,y,1.05),.36,mat((108,128,72),.08,2),seg=40); [cyl((x,y,q),(x,y,q+.06),.385,mat((80,96,54),0),seg=40) for q in(.3,.7)]
def sign(x,y,z,tx,w,h=.5,rz=0,post=True,ts=.8,col=(250,244,226),tc=(62,46,44)):
    g=grp(); 
    if post: cyl((x,y+.08,0),(x,y+.08,z+h*.7),.08,mat((128,90,60),.12,3),seg=20)
    box((x,y,z),(w,.1,h),mat(col,0),(0,0,rz),bev=.03,g=g); c=bpy.data.curves.new('t','FONT'); c.body=tx; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); o.pass_index=g; bpy.context.scene.collection.objects.link(o); c.materials.append(mat(tc,0)); bpy.context.view_layer.update(); k=w*ts/o.dimensions.x; o.scale=(k,k,k); o.location=(x+math.sin(rz)*.056,y-math.cos(rz)*.056,z); o.rotation_euler=(math.pi/2,0,rz); o.visible_shadow=False
    try: c.font=bpy.data.fonts.load('/home/claude/tt/t2d/toon2d/fonts/Poppins-ExtraBold.ttf',check_existing=True); bpy.context.view_layer.update(); o.scale=(1,1,1); bpy.context.view_layer.update(); k=w*ts/o.dimensions.x; o.scale=(k,k,k)
    except Exception as e: print(e)
def fleet(L):
    R=tank(0,ant=False); c=bpy.data.collections.new('tk'); obs=[R]+list(R.children)
    for o in obs: c.objects.link(o); bpy.context.scene.collection.objects.unlink(o)
    for x,y,z,r,s in L: e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=c; bpy.context.scene.collection.objects.link(e); e.location=(x,y,z); e.rotation_euler=(0,0,math.radians(r)); e.scale=(s,s,s)
def bags(pts,rows,r=.34,c=(206,182,136)):
    for (x,y,a) in pts:
        for k in range(rows):
            for q in((-.5,.5) if k%2==0 else(0,)): ball((x+q*r*1.9*math.cos(a)+RG.uniform(-.03,.03),y+q*r*1.9*math.sin(a),r*.34+k*r*.62),r,mat(tuple(int(v*RG.choice((.92,1,1.06))) for v in c),.12,4),None,sc=(1.05,.62,.42),bump=.12,sub=4).rotation_euler=(0,0,a+RG.uniform(-.06,.06))
def water(z,m=((64,136,168)),rough=.12,size=160,y0=None):
    o=ground(size,mat(m,.08,.5,rough=rough),z,lambda x,y:.03*math.sin(x*1.7+y*.6)+.025*math.sin(y*3.1-x*.5)+.016*math.sin(x*5+y*4),420); return o
def truck(x,y):
    od=mat((112,126,68),.1,1.6,rough=.5); ol=mat((132,146,80),.1,1.6,rough=.45); bk=mat((44,42,46),.05,3,rough=.7); wh=mat((250,248,240),0); mt=mat((150,154,158),.05,3,rough=.35); gl=mat((150,206,226),0,rough=.08)
    b=lambda l,s,m,**k:box((x+l[0],y+l[1],l[2]),s,m,**k)
    b((.3,0,.95),(6.2,1.9,.3),bk,bev=.05); b((-2.0,0,1.5),(1.7,1.8,.9),ol,bev=.16); b((-.75,0,2.0),(1.3,1.95,1.9),od,bev=.16); b((-.75,-.95,2.35),(.9,.1,.75),gl,bev=.05); b((-.75,-1.0,1.5),(1.0,.04,.6),ol,bev=.03); b((-1.42,0,2.4),(.1,1.6,.7),gl,bev=.03)
    b((-2.9,0,1.05),(.16,2.0,.3),bk,bev=.05); [cyl((x-2.86,y+s*.6,1.65),(x-2.98,y+s*.6,1.65),.2,wh,seg=32) for s in(-1,1)]; b((-2.88,0,1.45),(.06,.9,.6),mt,bev=.03)
    b((1.7,0,1.25),(3.5,2.05,.3),od,bev=.05); b((1.7,-1.02,1.5),(3.5,.08,.4),ol,bev=.03)
    for wx in(-1.95,.95,2.55):
        for s in(-1,1): Y=y+s*.95; cyl((x+wx,Y-.16*s,.55),(x+wx,Y+.16*s,.55),.55,bk,seg=56); cyl((x+wx,Y+.1*s,.55),(x+wx,Y+.2*s,.55),.3,od,seg=40); cyl((x+wx,Y+.15*s,.55),(x+wx,Y+.24*s,.55),.1,mt,seg=20)
    bm=bmesh.new(); o=Vector((x-.75,y-1.035,1.52)); vs=[bm.verts.new(o+(Vector((1,0,0))*math.sin(k*math.pi/5)+Vector((0,0,1))*math.cos(k*math.pi/5))*(.3 if k%2==0 else .12)) for k in range(10)]; bm.faces.new(vs); me=bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); add(me,wh)
    cb=mat((120,88,58),.12,3); b((1.7,.1,3.05),(3.3,1.0,3.1),cb,bev=.08); [b((1.7+q*1.6,-.42,3.05),(.12,.08,3.1),mat((92,66,44),0),bev=.02) for q in(-1,1)]; ri=mat((238,206,120),.05,2,rough=.3); dk_=mat((52,44,50),.05,3); cn=mat((94,88,96),.05,3,rough=.5)
    for i in range(2):
        for j in range(2):
            X=x+1.7+(i-.5)*1.56; Z=3.05+(j-.5)*1.5; Y=y-.42; cyl((X,Y+.02,Z),(X,Y-.12,Z),.72,ri,seg=64); cyl((X,Y-.06,Z),(X,Y-.13,Z),.64,dk_,seg=64); cyl((X,Y-.09,Z),(X,Y-.15,Z),.54,cn,seg=64); cyl((X,Y-.12,Z),(X,Y-.2,Z),.22,dk_,seg=48); ball((X,Y-.17,Z),.17,cn,sc=(1,.5,1),sub=4)
def boat():
    wd=mat((150,112,74),.16,3,stretch=(.4,1,3)); dkw=mat((112,80,54),.12,3); n=28; V=[];F=[]
    for i in range(n+1):
        t=i/n*2-1; w=.8*(1-abs(t)**3.2)**.6 if abs(t)<1 else .02; x=t*3.1; lift=.34*abs(t)**2.6
        for s in(-1,1): V+=[(x,s*w,.95+lift),(x,s*w*.8,.35+lift*.8),(x,s*w*.3,.0+lift*.9)]
    f=lambda i,s,k:i*6+(0 if s<0 else 3)+k
    for i in range(n):
        for s in(-1,1):
            for k in(0,1): q=(f(i,s,k),f(i+1,s,k),f(i+1,s,k+1),f(i,s,k+1)); F.append(q if s<0 else q[::-1])
        F.append((f(i,-1,2),f(i+1,-1,2),f(i+1,1,2),f(i,1,2)))
    mesh(np.array(V,F32),np.array(F),wd,None,smooth=True)
    for i in range(n):
        for s in(-1,1): beam(V[f(i,s,0)],V[f(i+1,s,0)],.12,dkw,g=9000+(s>0))
        beam(np.array(V[f(i,-1,1)])+(0,-.03,.12),np.array(V[f(i+1,-1,1)])+(0,-.03,.12),.05,dkw,g=9002)
def dozer(x,y):
    ye=mat((236,176,52),.1,1.6,rough=.45); yd=mat((206,146,40),.1,1.6,rough=.5); bk=mat((46,44,48),.05,3,rough=.7); mt=mat((146,150,156),.06,3,rough=.35); st=mat((104,74,50),.08,3)
    b=lambda l,s,m,**k:box((x+l[0],y+l[1],l[2]),s,m,**k)
    for sy in(-1,1):
        b((0,sy*1.0,.6),(3.7,.5,1.0),bk,bev=.4); r=.55; S=3.7-1.0; n=30; L=2*S+2*math.pi*r; tg=[grp(),grp()]
        for i in range(n):
            d=(i+.5)/n*L
            if d<S: X,Z,a=-S/2+d,.6+r,0
            elif d<S+math.pi*r: q=(d-S)/r; X,Z,a=S/2+r*math.sin(q),.6+r*math.cos(q),q
            elif d<2*S+math.pi*r: X,Z,a=S/2-(d-S-math.pi*r),.6-r,math.pi
            else: q=(d-2*S-math.pi*r)/r; X,Z,a=-S/2-r*math.sin(q),.6-r*math.cos(q),math.pi+q
            b((X,sy*1.04,Z),(L/n*.86,.66,.13),mat((92,90,92),.08,3),rot=(0,a,0),bev=.03,g=tg[i%2])
        for wx in(-1.2,-.4,.4,1.2): cyl((x+wx,y+sy*1.26,.55),(x+wx,y+sy*1.38,.55),.33,ye,seg=48); cyl((x+wx,y+sy*1.36,.55),(x+wx,y+sy*1.44,.55),.12,yd,seg=24)
    b((.75,0,1.5),(1.9,1.35,1.0),ye,bev=.14); [b((.75+q*.3,-.69,1.55),(.1,.05,.5),bk,bev=.02) for q in(-1.5,-.5,.5,1.5)]; b((1.72,0,1.5),(.1,1.0,.7),bk,bev=.03); cyl((x+.9,y+.2,1.95),(x+.9,y+.2,2.75),.09,bk,seg=24); b((-.85,0,1.25),(1.5,1.5,.5),yd,bev=.1); b((-1.35,0,1.95),(.25,.95,1.0),st,bev=.1); b((-.8,0,1.6),(.9,.95,.25),st,bev=.08)
    b((2.55,0,.85),(.2,3.3,1.3),mt,bev=.05); b((2.62,0,.24),(.14,3.3,.16),bk,bev=.02); [beam((x+.3,y+s*1.42,.75),(x+2.5,y+s*1.42,.6),.16,yd) for s in(-1,1)]

SUN=dict(day=((50,6,-36),4.5,(255,234,196),(170,205,255),.8),gold=((58,8,-46),4.6,(255,206,148),(190,186,232),.85),dusk=((58,6,-40),2.5,(255,186,160),(140,136,214),.9))
def light(k): r,e,c,wc,ws=SUN[k]; world(wc,ws); sun(r,e,c)
DAY=dict(cols=((30,120,230),(96,176,248),(214,238,250)),lo=(158,192,240)); HZ=((214,232,244),26,90,.45)
FNT='/home/claude/tt/t2d/toon2d/fonts/Poppins-ExtraBold.ttf'
def text(t,x,y,z,w,c,rot=(math.pi/2,0,0),g=7500,maxh=None,emit=0):
    q=bpy.data.curves.new('t','FONT'); q.body=t; q.align_x='CENTER'; q.align_y='CENTER'; q.font=bpy.data.fonts.load(FNT,check_existing=True); o=bpy.data.objects.new('t',q); o.pass_index=g; bpy.context.scene.collection.objects.link(o); q.materials.append(mat(c,0,emit=emit)); bpy.context.view_layer.update(); k=w/o.dimensions.x
    if maxh: k=min(k,maxh/max(.01,o.dimensions.y))
    o.scale=(k,k,k); o.location=(x,y,z); o.rotation_euler=rot; return o
def cobbles(x0,x1,y0,y1,s=.34,cols=((176,168,164),(150,146,150),(198,188,176)),z=0,c0=(112,104,104)):
    """rows of rounded paving stones"""
    ground(1,mat(c0,.1,2),0).hide_render=True
    b=box(((x0+x1)/2,(y0+y1)/2,z-.06),(x1-x0,y1-y0,.1),mat(c0,.15,3),g=7500); nx=int((x1-x0)/s); ny=int((y1-y0)/(s*.8)); I,J=np.meshgrid(np.arange(nx),np.arange(ny)); I=I.ravel();J=J.ravel(); n=len(I)
    cx=x0+(I+.5+.5*(J%2))*s+RG.uniform(-.02,.02,n); cy=y0+(J+.5)*s*.8+RG.uniform(-.02,.02,n); hw=s*.45*RG.uniform(.88,1,n); hd=s*.36*RG.uniform(.88,1,n); h=.035+RG.uniform(0,.03,n); cl=RG.integers(0,3,n)
    P=[]
    for (r,zz) in((1,0),(.98,.6),(.72,1)):
        for a in range(8): t=a*math.pi/4+math.pi/8; k=1.08; P.append(np.stack([cx+hw*r*k*np.clip(math.cos(t)*1.15,-1,1),cy+hd*r*k*np.clip(math.sin(t)*1.15,-1,1),z-.01+h*zz],1))
    V=np.stack(P,1); F=[(q*8+a,q*8+(a+1)%8,q*8+8+(a+1)%8,q*8+8+a) for q in(0,1) for a in range(8)]+[(16,17,18,19),(16,19,20,23),(20,21,22,23)]; F=np.array(F)
    for c in range(3): m=cl==c; v=V[m]; mesh(v.reshape(-1,3),(np.arange(len(v))[:,None,None]*24+F[None]).reshape(-1,4),mat(cols[c],.12,3,rough=.6),smooth=True)
def townhouse(x,y,rot,w,d,floors,c,rc,shut=(74,130,150),shop=None,timber=False,door=True,awn=((214,70,60),(250,244,230)),box_=True):
    """facade looks towards -y before turning by rot degrees"""
    R=bpy.data.objects.new('H',None); bpy.context.scene.collection.objects.link(R); ps=[]; A=ps.append; fr=mat((252,248,238),0); gl=mat((86,132,168),.1,1,rough=.08); st=mat((214,204,188),.1,2); wd=mat((122,78,50),.18,3); sh=mat(shut,.08,3); wl=mat(c,.08,1.1); h0=4.0; fh=3.1; H=h0+fh*floors; f=-d/2; rh=w*.62
    A(box((0,0,H/2),(w,d,H),wl)); A(box((0,f-.06,.28),(w+.1,.2,.56),st)); A(box((0,f-.1,h0-.12),(w+.16,.3,.22),st,bev=.03)); A(box((0,f-.08,H-.05),(w+.2,.3,.24),st,bev=.03))
    bm=bmesh.new(); r=w/2+.32; ov=.38
    v=[bm.verts.new(p) for p in((-w/2,f,H),(w/2,f,H),(0,f,H+rh),(-w/2,-f,H),(w/2,-f,H),(0,-f,H+rh))]; [bm.faces.new([v[i] for i in q]) for q in((0,1,2),(4,3,5),(0,3,4,1))]; me=bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free(); A(add(me,wl))
    rm=mat(rc,.2,5,stretch=(1,3,3)); sl=math.atan2(rh,w/2); L=math.hypot(rh,w/2)+.45
    for s in(-1,1): A(box((s*(w/4+.12),0,H+rh/2+.05),(L,d+ov*2,.2),rm,(0,s*sl,0),bev=.03))
    A(cyl((0,f-ov-.02,H+rh+.12),(0,-f+ov,H+rh+.12),.14,mat(tuple(int(q*.85) for q in rc),.1,3),seg=16)); A(cyl((0,f-.02,H+rh*.42),(0,f-.14,H+rh*.42),.42,fr,seg=32)); A(cyl((0,f-.1,H+rh*.42),(0,f-.18,H+rh*.42),.32,gl,seg=32)); A(box((w*.26,.6,H+rh*.75),(.7,.7,1.7),mat((186,112,84),.15,4),bev=.03))
    n=max(2,int(w/1.75)); X=[(-w/2+w*(i+.5)/n) for i in range(n)]
    def win(u,z,W=.86,HH=1.6,s_=True):
        A(box((u,f-.05,z),(W+.24,.16,HH+.24),fr,g=8000)); A(box((u,f-.1,z),(W,.14,HH),gl,g=8001)); A(box((u,f-.17,z),(.07,.06,HH),fr,g=8000)); A(box((u,f-.17,z+HH*.14),(W,.06,.07),fr,g=8000)); A(box((u,f-.16,z-HH/2-.16),(W+.4,.34,.11),st,bev=.02))
        if s_: [A(box((u+q*(W/2+.335),f-.07,z),(.38,.1,HH+.2),sh,bev=.02)) for q in(-1,1)]; [A(box((u+q*(W/2+.335),f-.13,z+k*.4),(.28,.03,.26),mat(tuple(int(a*.8) for a in shut),0),g=7500)) for q in(-1,1) for k in(-1,0,1)]
    for k in range(floors):
        z=h0+fh*k+fh*.52
        for i,u in enumerate(X):
            win(u,z,s_=w/n>1.7 and not timber)
            if box_ and (i+k)%2==0:
                A(box((u,f-.34,z-.98),(1.0,.3,.24),wd,bev=.03)); co,si=math.cos(math.radians(rot)),math.sin(math.radians(rot)); T=lambda a,b:(x+a*co-b*si,y+a*si+b*co); leaves([(*T(u+q,f-.36),z-.8,.17) for q in(-.36,-.12,.12,.36)],GREENS[1],46,.06); P=np.array([T(u+q,f-.46-e) for q,e in zip(RG.uniform(-.46,.46,12),RG.uniform(0,.14,12))]); flowers(P,z-.72+RG.uniform(0,.2,12),2.4)
    if timber:
        t=mat((104,66,46),.15,4); [A(box((-w/2+w*i/n,f-.06,h0+fh*floors/2),(.2,.14,fh*floors),t)) for i in range(n+1)]; [A(box((0,f-.06,h0+fh*k+.1),(w,.14,.2),t)) for k in range(floors+1)]
        for k in range(floors):
            for i in range(n):
                s=1 if (i+k)%2 else -1; q=beam((-w/2+w*(i+.5-.42*s)/n,f-.05,h0+fh*k+.2),(-w/2+w*(i+.5+.1*s)/n,f-.05,h0+fh*k+.75),.14,t); A(q)
        for s in(-1,1): A(beam((s*w*.44,f-.05,H+.1),(s*.1,f-.05,H+rh*.9),.18,t))
    if shop:
        A(box((-w*.12,f-.05,1.95),(w*.62,.2,2.5),wd,bev=.04)); A(box((-w*.12,f-.13,1.95),(w*.56,.16,2.2),gl,g=8001)); [A(box((-w*.12+q*w*.187,f-.22,1.95),(.09,.08,2.2),wd)) for q in(-.5,.5)]; m=9; aw=w*.7
        for i in range(m): A(box((-w*.12-aw/2+aw*(i+.5)/m,f-.75,3.42),(aw/m,1.35,.07),mat(awn[i%2],.03,3),(-.42*-1,0,0),g=7700+i%2))
        A(box((-w*.02,f-.12,3.98),(w*.86,.16,.62),mat((62,72,96),.08,3),bev=.04))
    elif not door:
        for u in X: win(u,2.1,s_=False)
    if door:
        dx=w*.33 if shop else 0; A(box((dx,f-.05,1.55),(1.5,.2,3.1),st,bev=.04)); A(box((dx,f-.13,1.45),(1.14,.14,2.8),mat(shut,.12,3),bev=.03)); [A(box((dx+q*.27,f-.21,z),(.4,.05,.9),mat(tuple(int(a*.82) for a in shut),0),bev=.03)) for q in(-1,1) for z in(.95,2.1)]; A(ball((dx+.42,f-.24,1.45),.06,mat((236,196,96),0,rough=.25))); A(box((dx,f-.35,.1),(1.7,.7,.2),st,bev=.03))
        if not shop: [win(u,2.1,s_=False) for u in X if abs(u)>1.1]
    for o in ps: o.parent=R
    R.location=(x,y,0); R.rotation_euler=(0,0,math.radians(rot))
def lamp(x,y,lit=False,h=5.0):
    ir=mat((52,58,68),.05,3,rough=.4); cyl((x,y,0),(x,y,.5),.2,ir,r2=.13); cyl((x,y,.4),(x,y,h),.07,ir); cyl((x,y,h),(x,y,h+.7),.2,mat((255,226,150),0,emit=7 if lit else .6),r2=.3,seg=6,g=7500); cyl((x,y,h+.7),(x,y,h+1.05),.4,ir,r2=.04,seg=6); cyl((x,y,h-.08),(x,y,h+.04),.26,ir,seg=6); [beam((x-.45,y,h-.7),(x+.45,y,h-.7),.06,ir)]
    if lit: point((x,y-.5,h+.3),360,(255,196,120),.4)
def pavement(x0,x1,y0,y1): box(((x0+x1)/2,(y0+y1)/2,.06),(x1-x0,y1-y0,.16),mat((206,196,180),.1,1.4),bev=.04); [box((x,(y0+y1)/2,.145),(.03,y1-y0,.01),mat((164,154,142),0),g=7500) for x in np.arange(x0+.9,x1-.3,.9)]; [box(((x0+x1)/2,y,.145),(x1-x0,.03,.01),mat((164,154,142),0),g=7500) for y in np.arange(y0+.9,y1-.3,.9)]
def towerhall(x,y,s=1):
    """distant brick tower that closes the street"""
    br=mat((190,92,70),.14,2); st=mat((226,212,186),.08,2); gr=mat((96,150,130),.14,3); b=lambda l,z,m,**k:box((x+l[0]*s,y+l[1]*s,l[2]*s),tuple(q*s for q in z),m,**k); b((0,0,6),(9,4,12),br); b((0,-.4,9),(3.6,3.8,18),br)
    for z in(5.8,11.8,17.6): b((0,-.42,z),(3.9,4.1,.4),st)
    cyl((x,y-.4*s,18*s),(x,y-.4*s,26*s),2.6*s,gr,r2=.05,seg=4); cyl((x,y-2.36*s,14.6*s),(x,y-2.5*s,14.6*s),1.15*s,mat((252,246,230),0),seg=40); b((0,-2.55,14.95),(.12,.05,.75),mat((40,36,48),0)); b((.25,-2.55,14.6),(.55,.05,.12),mat((40,36,48),0))
    for u in(-3.4,3.4):
        for z in(3.2,8.6): b((u,-2.05,z),(1.1,.1,2.4),mat((78,100,130),0,rough=.1)); b((u,-2.02,z),(1.4,.1,2.7),st)
def boots(x,y,z,c,s=1,a=0):
    m=mat(c,.12,3,rough=.35); g=grp(); cyl((x,y,z+.1*s),(x,y,z+.62*s),.13*s,m,g=g,r2=.16*s); ball((x+.13*s*math.cos(a),y-.13*s*math.sin(a)-.02,z+.1*s),.15*s,m,g,sc=(1.5,.95,.72)); box((x+.06*s,y,z+.015*s),(.42*s,.22*s,.04*s),mat((70,46,36),0),g=g)
def bigdoor(x,y,z0,w,h):
    st=mat((226,212,186),.08,2); wd=mat((112,70,46),.2,3,stretch=(3,1,.4)); ir=mat((52,50,58),.05,3,rough=.4)
    box((x,y,z0+h/2),(w+.9,.5,h+.5),st,bev=.06); cyl((x,y+.25,z0+h),(x,y-.25,z0+h),w/2+.45,st,seg=48); box((x,y-.24,z0+h/2),(w,.2,h),wd); cyl((x,y-.1,z0+h),(x,y-.325,z0+h),w/2,wd,seg=48); box((x,y-.36,z0+h*.62),(.09,.06,h*1.2),mat((70,44,32),0))
    for s in(-1,1):
        for q in(.22,.52,.82): box((x+s*w*.25,y-.36,z0+h*q),(w*.4,.06,.13),ir,bev=.02); [ball((x+s*w*.25+e*w*.15,y-.4,z0+h*q),.05,ir) for e in(-1,0,1)]
        cyl((x+s*.22,y-.36,z0+h*.42),(x+s*.22,y-.42,z0+h*.42),.13,mat((232,190,92),0,rough=.25,metal=.4),seg=24)
def gothic(x,y,z,w,h,m,st,g=8001): box((x,y,z),(w+.3,.2,h+.2),st); cyl((x,y+.1,z+h/2),(x,y-.1,z+h/2),w/2+.15,st,seg=40); box((x,y-.08,z),(w,.16,h),m,g=g); cyl((x,y,z+h/2),(x,y-.15,z+h/2),w/2,m,g=g,seg=40); box((x,y-.18,z+w*.2),(.08,.05,h+w*.6),st,g=8000); [box((x,y-.18,z+q*h),(w,.05,.07),st,g=8000) for q in(-.3,.05,.4)]
def hall(lit=False):
    br=mat((196,96,70),.1,1.6); st=mat((230,216,190),.08,2); gl=mat((255,206,116),0,emit=2.2) if lit else mat((86,128,164),.08,1,rough=.08); bk=mat((164,74,56),.05,4)
    box((0,8,6),(24,4,12),br); box((0,6.6,9),(6.6,5,18),br)
    for z in np.arange(.4,12,.42):                                  # brick courses
        for s in(-1,1):
            for u in np.arange(3.7,11.8,1.1):
                if RG.random()<.33: box((s*(u+RG.uniform(-.3,.3)),5.98,z),(.52,.05,.2),bk,g=7500)
        for u in np.arange(-3,3.1,.9):
            if RG.random()<.36 and (abs(u)>2.2 or z>6.2): box((u+RG.uniform(-.2,.2),4.08,z),(.52,.05,.2),bk,g=7500)
    for z in(1.0,6.4): box((0,5.9,z),(24.2,.3,.34),st,bev=.03); box((0,4.0,z),(6.9,.3,.34),st,bev=.03)
    box((0,5.8,11.9),(24.4,.6,.5),st,bev=.04); [box((u,5.8,12.5),(.7,.6,.8),br,bev=.03) for u in np.arange(-11.5,11.6,1.3) if abs(u)>3.4]; cyl((0,6.6,18),(0,6.6,25),4.8,mat((92,146,128),.14,3),r2=.05,seg=4)
    for s in(-1,1):
        for u in(5.0,7.4,9.8): gothic(s*u,5.96,3.5,1.25,2.6,gl,st); gothic(s*u,5.96,8.8,1.25,2.9,gl,st)
        gothic(s*2.35,4.06,8.9,1.0,2.6,gl,st)
    gothic(0,4.06,9.1,1.5,3.2,gl,st); bigdoor(0,3.95,.9,3.0,3.1); box((0,3.7,6.05),(5.4,.2,.95),mat((52,62,88),.06,3),bev=.04); text('TOWN HALL',0,3.585,6.05,4.6,(255,222,132),maxh=.62)
    for i in range(5): box((0,3.0-i*.55,.9-.09-i*.18),(6.6+i*.5,1.2+i*.5,.18),mat((214,202,184),.1,2),bev=.03)
    for s in(-1,1): cyl((s*2.5,3.35,.9),(s*2.5,3.35,2.6),.09,mat((60,58,66),0)); cyl((s*2.5,3.35,2.6),(s*2.5,3.35,3.15),.17,mat((255,226,150),0,emit=8 if lit else .8),r2=.25,seg=6,g=7500); cyl((s*2.5,3.35,3.15),(s*2.5,3.35,3.4),.32,mat((60,58,66),0),r2=.04,seg=6)
    if lit: [point((s*2.5,2.7,3.0),240,(255,196,120),.3) for s in(-1,1)]
def room(wall,wains,floor=(170,112,70),w=11,h=7.5,y=3,rug=None):
    wm=mat(wall,.05,1.5); box((0,y+.1,h/2),(w,.2,h),wm); [box((s*w/2,0,h/2),(.2,14,h),wm) for s in(-1,1)]; ww=mat(wains,.16,3,stretch=(2.4,1,.5)); box((0,y-.05,.95),(w,.14,1.9),ww); box((0,y-.14,1.92),(w,.2,.12),ww,bev=.02); box((0,y-.12,.12),(w,.16,.24),ww,bev=.02)
    for i in range(int(w/1.1)): box((-w/2+.6+i*1.1,y-.15,1.0),(.8,.06,1.3),mat(tuple(int(q*.9) for q in wains),.1,3),bev=.03)
    for i in range(24): box((-w/2+.25+i*.47,-2,-.05),(.45,12,.1),mat(tuple(int(q*(1,.94,1.05)[i%3]) for q in floor),.16,3,rough=.4,stretch=(3,.4,1)),bev=.01)
    ce=mat(tuple(int(q*.86+20) for q in wall),.05,1.5); o=box((0,-2,h+.1),(w,14,.2),ce); o.visible_shadow=False
    for yy in np.arange(-3.2,y,1.9): o=box((0,yy,h-.12),(w,.26,.3),ww,bev=.03); o.visible_shadow=False
    if rug: box((0,-.6,.015),(5.6,4.2,.04),mat(rug,.08,4),bev=.02,g=7500); box((0,-.6,.03),(5.1,3.7,.04),mat((240,206,130),0),g=7500); box((0,-.6,.04),(4.9,3.5,.04),mat(rug,.08,4),g=7500)
def window(x,y,z,w,h,cur=(186,56,54),glow=(196,226,250)):
    fr=mat((250,244,230),0); box((x,y,z),(w+.3,.16,h+.3),fr,bev=.03); box((x,y-.06,z),(w,.12,h),mat(glow,0,emit=1.5),g=8001); box((x,y-.14,z),(.09,.06,h),fr); [box((x,y-.14,z+q*h),(w,.06,.09),fr) for q in(-.17,.17)]
    if cur:
        for s in(-1,1): [cyl((x+s*(w/2+.02+i*.13),y-.22,z-h/2-.5),(x+s*(w/2+.02+i*.12),y-.22,z+h/2+.35),.085,mat(cur,.08,3),g=7600) for i in range(4)]
        cyl((x-w/2-.7,y-.24,z+h/2+.38),(x+w/2+.7,y-.24,z+h/2+.38),.055,mat((232,190,92),0,rough=.3))
def mug(x,y,z): gl=mat((250,190,60),.03,3,rough=.15); cyl((x,y,z),(x,y,z+.34),.13,gl,seg=24); [ball((x+a,y+b,z+.38),.09,mat((255,252,240),0),7500) for a,b in((-.06,0),(.06,.02),(0,-.05),(0,.06))]; cyl((x+.13,y,z+.27),(x+.24,y,z+.24),.028,gl); cyl((x+.24,y,z+.26),(x+.24,y,z+.08),.028,gl); cyl((x+.24,y,z+.1),(x+.13,y,z+.07),.028,gl)
def sausage(x,y,z): cyl((x,y,z),(x,y,z+.03),.26,mat((250,248,242),0),seg=32); [ball((x+q,y+q*.4,z+.09),.085,mat((206,112,66),.1,4,rough=.35),sc=(2.1,.9,.9)) for q in(-.06,.09)]; ball((x-.12,y-.14,z+.05),.06,mat((244,200,60),0),7500)
def street(k):
    cobbles(-4.4,4.4,-9,30); pavement(-7.2,-4.4,-9,30); pavement(4.4,7.2,-9,30); C=((244,212,150),(232,150,120),(168,206,196),(240,228,204),(226,186,206),(188,206,150))
    L=[(5.6,2,0,1,'BAKERY'),(5.0,3,1,0,None),(6.0,2,2,1,'CIGARS'),(5.2,3,3,0,None),(6,2,4,0,None)]; y=-4.6
    for i,(w,f,c,tb,sh) in enumerate(((5.6,2,0,False,'SHOE REPAIR'),(5.2,3,2,False,None),(6.0,2,3,True,None),(5.4,3,1,False,None),(6,2,5,True,None),(5.6,3,0,False,None))):
        townhouse(-7.2-2.5,y+w/2,90,w,5,f,C[c],((176,84,62),(120,98,116),(168,96,70))[i%3],((74,130,150),(96,140,90),(150,84,70))[i%3],sh,tb); 
        if sh: text(sh,-7.2+.24,y+w/2-.1,3.98,4.0,(255,222,132),(math.pi/2,0,math.pi/2),maxh=.42)
        y+=w+.12
    y=-4.2
    for i,(w,f,c,tb,sh) in enumerate(((5.4,2,3,True,'BAKERY'),(5.6,3,4,False,None),(5.2,2,0,False,None),(6.0,3,2,False,None),(5.6,2,3,True,None),(5.6,3,1,False,None))):
        townhouse(7.2+2.5,y+w/2,-90,w,5,f,C[c],((120,98,116),(176,84,62),(168,96,70))[i%3],((150,84,70),(74,130,150),(96,140,90))[i%3],sh,tb,awn=((74,130,170),(250,244,230)))
        if sh: text(sh,7.2-.24,y+w/2+.1,3.98,3.6,(255,222,132),(math.pi/2,0,-math.pi/2),maxh=.42)
        y+=w+.12
    towerhall(.6,38,1.0); [lamp(s*4.9,yy) for s,yy in((-1,1.0),(1,5.5),(-1,11),(1,16),(-1,22))]; barrel(5.4,1.6); barrel(6.1,1.9); crates(((-5.6,3.2,.52,.2),(-5.5,3.3,1.3,.5)))

STEEL=(150,164,184); BRASS=(236,190,96)
def nightwin(x,y,z,w,h,cur=(60,92,140)):
    fr=mat((236,230,214),0); box((x,y,z),(w+.32,.16,h+.32),fr,bev=.03); box((x,y-.05,z),(w,.1,h),mat((52,84,176),0,emit=.95),g=8001); cyl((x+w*.22,y-.105,z+h*.28),(x+w*.22,y-.115,z+h*.28),.24,mat((255,246,206),0,emit=5),g=7500,seg=40)
    T=mat((24,34,82),0); r=random.Random(5)
    u=-w/2
    while u<w/2-.05: q=min(r.uniform(.24,.42),w/2-u); hh=r.uniform(.35,.95); box((x+u+q/2,y-.108,z-h/2+hh/2),(q,.02,hh),T,g=7500); [box((x+u+q*k,y-.12,z-h/2+hh*e),(.06,.01,.08),mat((255,206,110),0,emit=3),g=7500) for k,e in((.3,.5),(.68,.72)) if r.random()<.75]; u+=q
    b=x-w*.28; box((b,y-.112,z-h/2+.62),(.2,.02,1.24),T,g=7500); cyl((b,y-.112,z-h/2+1.24),(b,y-.112,z-h/2+1.6),.15,T,g=7500,r2=.01,seg=4); cyl((b,y-.12,z-h/2+1.05),(b,y-.13,z-h/2+1.05),.075,mat((255,232,160),0,emit=4),g=7500)
    box((x,y-.14,z),(.09,.06,h),fr,g=8000); [box((x,y-.14,z+q*h),(w,.05,.08),fr,g=8000) for q in(-.17,.17)]
    if cur:
        for s in(-1,1): [cyl((x+s*(w/2+.08+i*.14),y-.24,z-h/2-.6),(x+s*(w/2+.04+i*.12),y-.24,z+h/2+.4),.09,mat(cur,.08,3),g=7600) for i in range(4)]
        cyl((x-w/2-.7,y-.26,z+h/2+.43),(x+w/2+.7,y-.26,z+h/2+.43),.055,mat(BRASS,0,rough=.3))
def radio(x,y,z,s=1,g=None):
    """seventies wooden receiver with a glowing dial"""
    wd=mat((168,92,52),.18,4,rough=.3,stretch=(3,1,1)); cr=mat((240,226,196),0); bk=mat((48,42,52),.05,3)
    box((x,y,z+.42*s),(1.75*s,.6*s,.84*s),wd,bev=.07*s); box((x-.38*s,y-.31*s,z+.42*s),(.78*s,.05*s,.62*s),bk,bev=.02); [box((x-.38*s,y-.345*s,z+(.18+q*.1)*s),(.72*s,.03*s,.035*s),mat((206,168,106),0),g=7500) for q in range(6)]
    box((x+.42*s,y-.31*s,z+.58*s),(.72*s,.05*s,.32*s),mat((255,206,104),0,emit=4.5),g=7500); [box((x+(.12+q*.075)*s,y-.345*s,z+.62*s),(.012*s,.02,.1*s*(1.5 if q%4==0 else 1)),bk,g=7500) for q in range(9)]; box((x+.50*s,y-.35*s,z+.58*s),(.022*s,.02,.3*s),mat((230,50,44),0,emit=1),g=7500)
    [cyl((x+q*s,y-.30*s,z+.22*s),(x+q*s,y-.42*s,z+.22*s),.12*s,mat(BRASS,0,rough=.25,metal=.3),seg=28) for q in(.2,.64)]; cyl((x+.7*s,y+.1*s,z+.84*s),(x+1.25*s,y+.15*s,z+2.3*s),.018*s,mat((210,216,226),0,metal=.4)); ball((x+1.25*s,y+.15*s,z+2.3*s),.04*s,mat((210,216,226),0))
def chest(x0,x1,z0,z1,y,nx,nz,smash=0,seed=2,depth=.5):
    """wall of small numbered deposit boxes; smash = share of doors torn off"""
    r=random.Random(seed); w=(x1-x0)/nx; h=(z1-z0)/nz; fr=mat((92,104,128),.08,3,rough=.35,metal=.3); box(((x0+x1)/2,y+depth/2,(z0+z1)/2),(x1-x0+.14,depth,z1-z0+.14),fr); dc=[mat(c,.07,3,rough=.28,metal=.35) for c in((176,188,206),(160,174,196),(190,200,214))]; hole=mat((22,22,36),0); br=mat(BRASS,0,rough=.25,metal=.3)
    for i in range(nx):
        for k in range(nz):
            x=x0+(i+.5)*w; z=z0+(k+.5)*h
            if r.random()<smash:
                box((x,y-.012,z),(w*.86,.03,h*.84),hole,g=7500); e=r.random()
                if e<.42: a=r.uniform(.8,1.9); box((x-w*.43+w*.4*math.cos(a),y-.03-w*.4*math.sin(a),z),(w*.82,.03,h*.8),dc[r.randrange(3)],(0,0,-a))
                elif e<.6: (lambda A_:(box((x,y-.17,z-h*.12),(w*.76,.42,h*.40),dc[r.randrange(3)],(A_,0,0)),box((x,y-.18,z-h*.12+h*.205),(w*.62,.34,.012),hole,(A_,0,0),g=7500)))(r.uniform(.12,.34))
            else: box((x,y-.03,z),(w*.90,.06,h*.88),dc[r.randrange(3)],bev=.012); cyl((x+w*.28,y-.05,z),(x+w*.28,y-.085,z),min(w,h)*.10,mat((58,64,86),0),seg=14,g=7500); box((x-w*.12,y-.065,z+h*.12),(w*.34,.015,h*.24),mat((232,234,240),0),g=7500)
def vaultdoor(x,y,z,r,swing=0,inner=False):
    """round steel door with a wheel and bolts; faces -y"""
    st=mat((168,180,200),.07,2,rough=.24,metal=.35); dkk=mat((104,118,142),.07,2,rough=.3,metal=.35); br=mat(BRASS,.03,3,rough=.2,metal=.35)
    R=bpy.data.objects.new('D',None); bpy.context.scene.collection.objects.link(R); ps=[]; A=ps.append; c=r
    A(cyl((c,0,0),(c,-.42,0),r,st,seg=72)); A(cyl((c,-.40,0),(c,-.52,0),r*.86,dkk,seg=72)); A(cyl((c,-.50,0),(c,-.60,0),r*.74,st,seg=72))
    for q in range(16): a=q*math.pi/8; A(cyl((c+r*.92*math.cos(a),-.41,r*.92*math.sin(a)),(c+r*.92*math.cos(a),-.50,r*.92*math.sin(a)),r*.045,br,seg=16))
    for q in range(8): a=q*math.pi/4+math.pi/8; A(beam((c+r*.34*math.cos(a),-.64,r*.34*math.sin(a)),(c+r*.70*math.cos(a),-.64,r*.70*math.sin(a)),r*.075,br))
    A(cyl((c,-.58,0),(c,-.72,0),r*.32,dkk,seg=48)); A(cyl((c,-.70,0),(c,-.98,0),r*.07,br,seg=24))
    for q in range(5): a=q*2*math.pi/5+.3; A(beam((c,-.93,0),(c+r*.36*math.cos(a),-.93,r*.36*math.sin(a)),r*.05,br)); A(ball((c+r*.38*math.cos(a),-.93,r*.38*math.sin(a)),r*.06,br))
    bm=bmesh.new(); me=bpy.data.meshes.new('t'); n,mm=48,10; V=[]; 
    for i in range(n):
        for k in range(mm): a=i*2*math.pi/n; b=k*2*math.pi/mm; q=r*.36+r*.035*math.cos(b); V.append((c+q*math.cos(a),-.93+r*.035*math.sin(b),q*math.sin(a)))
    F=np.array([(i*mm+k,i*mm+(k+1)%mm,((i+1)%n)*mm+(k+1)%mm,((i+1)%n)*mm+k) for i in range(n) for k in range(mm)]); A(mesh(np.array(V),F,br,g=None,smooth=True))
    for o in ps: o.parent=R
    R.location=(x-r,y,z); R.rotation_euler=(0,0,-swing)
def bank_room(smash=0,open_=0):
    wl=mat((128,140,164),.08,1.4); Wb=box((0,3.1,2.4),(11,.2,4.8),wl); [box((s*5.0,0,2.4),(.2,14,4.8),wl) for s in(-1,1)]; ce=box((0,-2,4.85),(11,14,.2),mat((112,124,148),.05,1)); ce.visible_shadow=False
    fl=mat((176,164,152),.1,1.2,rough=.35); H=(1.35,-.35)
    for i in range(-6,6):
        for k in range(-8,4):
            x,y=i*.95+.475,k*.95+.475
            if math.hypot(x-H[0],y-H[1])<.98: continue
            box((x,y,-.06),(.93,.93,.12),mat(((186,174,160),(150,140,136))[(i+k)%2],.1,2,rough=.3),bev=.012,g=7700+(i+k)%2)
    for i in range(-2,8):
        for k in range(-6,5):
            X_,Y_=(int(math.floor(H[0]/.95))-1)*.95+(i+2.5)*.2375*1.2,(int(math.floor(H[1]/.95))-1)*.95+(k+6.5)*.2375*1.2; .80<math.hypot(X_-H[0],Y_-H[1])<1.5 and box((X_,Y_,-.09),(.30,.30,.12),mat((168,157,148),.12,2),g=7700)
    ms=mat((166,155,144),.1,1.2,rough=.35); [box((H[0]+a,H[1]+b,-.095),(w_,h_,.16),ms,g=7700) for a,b,w_,h_ in((-1.75,0,1.7,5.2),(1.75,0,1.7,5.2),(0,1.75,1.9,1.7),(0,-1.75,1.9,1.7))]
    r=random.Random(3); box((H[0],H[1],-1.6),(2.6,2.6,.1),mat((58,44,46),.2,3)); [box((H[0]+a*1.2,H[1]+b*1.2,-1.0),(2.4 if b else .1,2.4 if a else .1,1.6),mat((112,78,62),.3,2.4)) for a,b in((1,0),(-1,0),(0,1))]
    for q in range(26): a=q*2*math.pi/26; d=1.0+r.uniform(-.08,.16); s=r.uniform(.16,.34); box((H[0]+d*math.cos(a),H[1]+d*.95*math.sin(a),r.uniform(.0,.1)),(s,s*.8,s*.55),mat(((168,156,146),(126,108,100),(196,184,170))[q%3],.15,3),(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3)),bev=.02)
    for q in range(22): a=r.uniform(0,6.28); d=r.uniform(1.3,2.3); s=r.uniform(.05,.13); box((H[0]+d*math.cos(a),H[1]+d*.8*math.sin(a),s*.35),(s,s,s*.7),mat((150,132,122),.1,3),(0,0,a),bev=.008)
    chest(-4.8,-1.75,.25,4.15,2.75,7,9,smash,2); chest(1.75,4.8,.25,4.15,2.75,7,9,smash,3)
    if open_: chest(-1.55,1.55,.25,4.15,2.75,7,9,smash,7)             # the wall opposite the door: nothing but broken boxes
    else:
        st=mat((184,194,210),.06,2,rough=.3,metal=.3); Wr=cyl((0,3.3 if open_ else 3.05,2.2),(0,2.72,2.2),1.62,st,seg=72)
        if open_:                                                                      # looking out into the corridor the staff came from
            hc=cyl((0,1.5,2.2),(0,4.4,2.2),1.42,st,seg=96); hc.hide_render=True
            for w_ in(Wb,Wr): b_=w_.modifiers.new('b','BOOLEAN'); b_.object=hc; b_.operation='DIFFERENCE'; b_.solver='EXACT'
            cw=mat((236,216,176),.06,1.4); box((0,9.4,3),(12,.2,7),cw); box((0,9.25,.95),(12,.1,1.9),mat((112,140,132),.16,1.1,rough=.3)); [box((e*4.6,6.3,3),(.2,6,7),cw) for e in(-1,1)]; box((1.9,9.15,1.85),(2.0,.16,3.7),mat((130,78,56),.15,2),bev=.04); ball((1.2,9.0,1.8),.1,mat(BRASS,0)); box((0,6.3,6.0),(12,6.2,.2),cw)
            for i in range(-5,6):
                for q in range(4,10): box((i*.95,q*.95+.1,-.05),(.94,.94,.1),mat(((226,216,200),(96,110,116))[(i+q)%2],.08,2,rough=.22),g=7700+(i+q)%2)
            point((0,6.2,4.6),420,(255,226,172),.6)
        else: cyl((0,2.75,2.2),(0,2.70,2.2),1.42,mat((120,134,158),.06,2,rough=.3,metal=.35),seg=72,g=8001)
        if not open_:
            [box((0,2.66,2.2),(2.3,.08,.2),mat((170,182,202),0,rough=.25,metal=.3),(0,a,0),bev=.02) for a in(0,math.pi/3,-math.pi/3)]; cyl((0,2.68,2.2),(0,2.5,2.2),.42,st,seg=48); [cyl((1.3*math.cos(q*math.pi/6),2.70,2.2+1.3*math.sin(q*math.pi/6)),(1.3*math.cos(q*math.pi/6),2.6,2.2+1.3*math.sin(q*math.pi/6)),.08,mat(BRASS,0,rough=.25,metal=.3),seg=16) for q in range(12)]
    if smash>.5:
        for q in range(34): x=r.uniform(-4.4,4.4); y=r.uniform(-2.6,2.2); s=r.uniform(.22,.4); (math.hypot(x-H[0],y-H[1])>1.5) and abs(x)>.5 and box((x,y,.04+r.uniform(0,.05)),(s,s*.7,.05 if q%3 else .22),mat(((176,188,206),(150,166,192),(246,240,222),(160,174,196))[q%4],.08,3,rough=.35),(r.uniform(-.12,.12),r.uniform(-.12,.12),r.uniform(0,3)),bev=.01)
def police_sign(x,y,z): box((x,y,z),(2.6,.12,.62),mat((38,70,160),0),bev=.05); text('POLICE',x,y-.07,z,2.0,(255,255,255),maxh=.4)
def section(): 
    """cut through the street: shop on the left, tunnel under it, vault on the right"""
    F=0.0; er=mat((150,94,66),.26,.9); er2=mat((118,72,56),.26,1.1); D=3.2; yb=D
    def slab(x0,x1,z0,z1,m=er): box(((x0+x1)/2,F+D/2,(z0+z1)/2),(x1-x0,D,z1-z0),m)
    # earth around the rooms: tunnel z -3.35..-1.75 from -5.2 to 2.9; vault room 1.2..5.2, z -.9..1.9; corridor 5.75..10
    slab(-16,16,-19,-3.35); slab(-14,-5.2,-3.35,-.15); slab(-3.9,1.75,-1.75,-.15); slab(2.95,14,-3.35,-1.05); slab(-3.9,1.2,-.15,-.14)
    box((-4.55,yb,-1.7),(1.5,.2,3.3),er2); box((-1.2,yb,-2.55),(8.4,.2,1.7),er2); box((2.35,yb,-1.4),(1.3,.2,2.0),er2)
    r=random.Random(8)
    for q in range(130):
        x,z=r.uniform(-9,9),r.uniform(-12,-.4)
        if (-5.5<x<3.3 and -3.6<z<-1.5) or (-5.5<x<-3.6 and z>-3.6) or (1.4<x<3.2 and z>-3.6) or x>1.0 and z>-1.2: continue
        s=r.uniform(.10,.32); ball((x,F-.02,z),s,mat(((176,150,134),(196,172,150),(132,104,96))[q%3],.15,2),sc=(1.3,.35,.9),bump=.2)
    wd=mat((186,122,72),.2,3,stretch=(1,1,3)); 
    for x in(-3.4,-1.9,-.4,1.1): [box((x+s*0,F+.25+e*1.9,-2.55),(.16,.16,1.6),wd) for s in(0,) for e in(0,1)]; box((x,F+1.2,-1.82),(.2,2.3,.16),wd)
    for x in(-2.6,-1.1,.4): cyl((x,F+1.4,-1.78),(x,F+1.4,-1.98),.03,mat((40,36,46),0)); ball((x,F+1.4,-2.06),.10,mat((255,226,150),0,emit=14),g=7500); point((x,F+.9,-2.3),46,(255,190,110),.12)
    fl=mat((196,132,82),.16,3,stretch=(3,1,1)); st=mat((182,176,176),.08,1.6)
    # shop
    box((-9.1,F+D/2,-.08),(7.8,D,.16),fl); box((-3.75,F+D/2,-.08),(.5,D,.16),fl); box((-7,yb,2.0),(12,.2,4.0),mat((206,150,96),.08,2)); box((-6.8,F+D/2,4.1),(7.4,D,.22),st); [box((x,F+D/2,2.0),(.3,D,4.0),mat((176,90,72),.14,2)) for x in(-10.4,-3.35)]
    for i,z in enumerate((1.6,2.6)):
        box((-7.6,yb-.3,z),(3.4,.5,.08),wd)
        for k in range(5): box((-8.9+k*.65,yb-.35,z+.27),(.46,.3,.42),mat(((160,70,50),(206,140,70),(90,64,56),(190,60,64),(120,80,56))[(k+i)%5],.1,3,rough=.35),bev=.06); cyl((-8.9+k*.65-.1,yb-.35,z+.5),(-8.9+k*.65+.1,yb-.35,z+.5),.03,mat((70,44,36),0))
    point((-6.4,F+.6,3.4),190,(255,200,130),.3)
    for k in range(6): ball((-3.8+RG.uniform(-.2,.2)-1.9*(k%2),F+.7+.3*k*.5,.12),.3,er2,bump=.3,sc=(1.3,1,.7))
    # restaurant between: closed, dark
    box((-1.1,yb-.2,2.0),(4.3,.2,4.0),mat((92,104,140),.06,2)); box((-1.1,F+D/2,-.02),(4.3,D,.1),st); box((-1.1,F+D/2,4.1),(4.4,D,.22),st)
    for x in(-2.2,-.2): cyl((x,F+1.4,.05),(x,F+1.4,.85),.05,mat((60,60,76),0)); cyl((x,F+1.4,.85),(x,F+1.4,.93),.5,mat((214,74,66),.05,2),seg=40); [cyl((x+e,F+1.4,.05),(x+e,F+1.4,.55),.17,mat((70,78,104),0)) for e in(-.75,.75)]
    # vault room
    vw=mat((132,144,168),.06,2); box((3.4,yb,.5),(4.6,.2,3.0),vw); box((3.4,F+D/2,2.05),(4.9,D,.35),st); box((1.32,F+D/2,.8625),(.34,D,2.025),st); box((4.1,F+D/2,-.98),(2.3,D,.16),st); chest(1.7,4.9,-.55,1.65,yb-.35,8,6,.35,5,.3); point((3.2,F+.7,1.3),120,(255,214,150),.25)
    # door wall, seen from the side
    sm=mat((172,184,204),.06,2,rough=.25,metal=.35); box((5.5,F+D/2-.012,.4075),(.5,D,2.935),sm); box((5.5,F-.02,.5),(.34,.08,2.6),mat((112,126,150),0,rough=.3,metal=.3),bev=.03); [cyl((5.2,F+.8,.5+q),(5.02,F+.8,.5+q),.1,mat(BRASS,0,metal=.3,rough=.25)) for q in(-.8,0,.8)]; cyl((5.75,F+1.3,.5),(6.0,F+1.3,.5),.12,mat(BRASS,0,metal=.3,rough=.25)); cyl((5.98,F+1.3,.5),(6.06,F+1.3,.5),.55,mat(BRASS,0,metal=.3,rough=.25),seg=40)
    # corridor with stairs
    box((8.4,yb,.8),(5.4,.2,3.6),mat((206,190,160),.06,2)); box((8.4,F+D/2,-.98),(5.4,D,.16),mat((190,180,170),.1,2)); box((7.68,F+D/2,2.05),(3.65,D,.35),st); [box((9.4+i*.42,F+D/2,-.8+i*.3),(.44,D,.3),st) for i in range(10)]; point((7.4,F+.7,1.5),190,(226,236,255),.3)
    # street level above the bank
    box((8.0,yb-.2,3.6),(12.6,.2,3.0),mat((224,206,172),.08,2)); box((3.4,yb-.4,3.5),(2.6,.2,1.7),mat((90,130,170),0,rough=.1)); box((3.4,yb-.52,4.75),(3.6,.1,.6),mat((36,84,76),0),bev=.04); text('BANK',3.4,yb-.59,4.75,1.6,(255,222,140),maxh=.4)
    box((0,F+D/2,6.6),(30,D,4.8),mat((176,92,76),.12,1.6)); box((0,F-.1,9.0),(30,.5,.4),st,bev=.03); [box((x,F-.12,4.55),(3.7,.2,.62),mat(c,0),bev=.05) and text(t_,x,F-.24,4.55,w_,(255,226,150),maxh=.4) for x,c,t_,w_ in((-6.8,(112,54,50),'LEATHER SHOP',3.1),(-1.1,(60,64,110),'CHICKEN',2.0),(5.2,(34,88,80),'BANK',1.5))]; [box((x,F-.02,6.6),(1.1,.1,1.5),mat((255,214,130),0,emit=1.2) if i%3==0 else mat((66,88,132),0,rough=.1),g=8001) for i,x in enumerate(np.arange(-10,11,2.0))]

def rig():
    """an oil platform: braced legs, deck, derrick, cabin, crane, pipes"""
    y0=0; rd=mat((222,74,48),.10,2,rough=.45); ye=mat((250,186,52),.08,2,rough=.45); st=mat((120,128,150),.10,2,rough=.4,metal=.2); dk=mat((70,72,96),.10,2); wh=mat((244,238,224),.06,2); wd=mat((156,112,78),.16,3)
    for x in(-2.9,0,2.9):
        for y in(-2.0,2.0): cyl((x,y,-3.2),(x,y,2.2),.24,ye,seg=24); cyl((x,y,.25),(x,y,.6),.33,rd,seg=24)
    for y in(-2.0,2.0):
        for a,b in((-2.9,0),(0,2.9)): beam((a,y,-.6),(b,y,2.0),.13,ye); beam((b,y,-.6),(a,y,2.0),.13,ye)
    box((0,0,2.4),(7.4,5.4,.42),rd,bev=.05); box((0,0,2.64),(7.2,5.2,.08),st); [box((x,-2.72,2.4),(.5,.03,.42),wh,g=7500) for x in np.arange(-3.3,3.5,1.1)]
    for z in(3.0,3.4): beam((-3.6,-2.6,z),(3.6,-2.6,z),.06,wh); beam((-3.6,2.6,z),(3.6,2.6,z),.06,wh); beam((-3.6,-2.6,z),(-3.6,2.6,z),.06,wh); beam((3.6,-2.6,z),(3.6,2.6,z),.06,wh)
    [cyl((x,-2.6,2.6),(x,-2.6,3.44),.045,wh) for x in np.arange(-3.6,3.7,.9)]
    # derrick
    B,Tp,z0,z1=1.35,.42,2.7,10.8; n=6; P=lambda q,sx,sy:(.55+sx*(B+(Tp-B)*q),.2+sy*(B+(Tp-B)*q),z0+(z1-z0)*q)
    for sx in(-1,1):
        for sy in(-1,1): beam(P(0,sx,sy),P(1,sx,sy),.17,rd)
    for i in range(n):
        q,r=i/n,(i+1)/n
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): beam(P(r,*a),P(r,*b),.10,wh if i%2 else rd); beam(P(q,*a),P(r,*b),.075,rd); beam(P(q,*b),P(r,*a),.075,rd)
    box((.55,.2,10.95),(1.25,1.25,.25),ye,bev=.04); cyl((.55,.2,11.0),(.55,.2,12.1),.05,wh); ball((.55,.2,12.15),.16,mat((255,70,50),0,emit=5),7500); cyl((.55,.2,-3),(.55,.2,10.7),.09,st); box((.55,.2,6.4),(.55,.5,.9),ye,bev=.06)
    # cabin and gear
    box((-2.35,.7,3.75),(2.0,2.4,2.1),wh,bev=.06); box((-2.35,.7,4.9),(2.3,2.7,.2),mat((58,110,170),.08,2),bev=.04); [box((x,-.53,4.0),(.6,.06,.7),mat((255,220,130),0,emit=1.6),g=7500) for x in(-2.8,-1.95)]
    [cyl((2.6,y,2.7),(2.6,y,4.0),.42,mat(c,.08,2,rough=.4),seg=32) for y,c in((-1.6,(66,130,190)),(-.6,(250,186,52)))]; cyl((-3.2,-1.9,2.7),(-3.2,-1.9,3.6),.3,mat((66,130,190),.08,2),seg=28)
    beam((3.0,1.4,2.7),(3.0,1.4,6.0),.24,ye); beam((3.0,1.4,5.8),(5.6,.2,7.6),.16,ye); cyl((5.6,.2,7.6),(5.6,.2,5.2),.03,dk)
SK=dict(cols=((52,58,150),(126,92,190),(246,128,130),(255,196,112),(255,232,164)),hor=.60,cl=((200,360,110),(860,250,86),(640,560,60)),hi=(255,226,190),lo=(170,110,190),glow=((800,960,620,(255,236,170),190),),light=(.5,.35,.6),seed=5)
def shore():
    r=random.Random(3); gm=mat((86,132,88),.16,.6); mesh_=ball((0,86,-7),30,gm,sc=(4,1,.42),bump=.1,sub=5); sd=mat((222,186,130),.1,1); box((0,57.5,.1),(200,3,.5),sd,bev=.2)
    B=[]
    for i in range(64): x=-60+i*1.9+r.uniform(-.8,.8); B.append((x,60+r.uniform(0,5),2.2+r.uniform(0,2.2),r.uniform(1.7,3.0)))
    for b in B: ball(b[:3],b[3]*.94,mat((64,112,92),.16,1),7500,bump=.3,sub=3)
    leaves(B,((54,96,92),(92,140,96),(190,176,104)),330,.32)
    for x in(-21,-14.5,15.5,22,29): cyl((x,59,0),(x+.4,59,8.8),.34,mat((112,82,78),.1,2),r2=.2); leaves([(x+.4+a,59,9+b,c) for a,b,c in((0,0,2.0),(-1.5,-.8,1.5),(1.6,-.6,1.6),(.2,1.3,1.4))],((60,100,90),(104,146,96),(214,186,110)),330,.34)

SALT=((214,196,226),(196,176,216),(232,218,236))
def rocks(n,x0,x1,y0,y1,z,c,s=(.1,.4),seed=1):
    r=random.Random(seed)
    for _ in range(n): e=r.uniform(*s); ball((r.uniform(x0,x1),r.uniform(y0,y1),z+e*.2),e,mat(c[_%len(c)],.1,2),sc=(1.2,1,.8),bump=.25,sub=2)
def barge(z=0,top=True):
    hu=mat((176,66,54),.10,2,rough=.45); dk=mat((84,88,112),.10,2); ye=mat((250,190,70),.08,2); wh=mat((240,234,222),.05,2); g=grp()
    box((0,0,z+.25),(6.2,2.3,1.1),hu,bev=.16); box((0,0,z+.84),(6.0,2.1,.12),dk,bev=.03); [box((s*2.9,0,z+.98),(.18,2.1,.24),ye,bev=.03) for s in(-1,1)]; [box((0,s*1.06,z+.98),(5.9,.12,.24),ye,bev=.03) for s in(-1,1)]
    for i,c in enumerate(((70,132,186),(246,176,70),(96,158,116))): box((-1.8+i*1.75,0,z+1.42),(1.45,1.5,1.0),mat(c,.10,2,rough=.5),bev=.05); [box((-1.8+i*1.75+q,-.77,z+1.42),(.07,.04,.86),mat(K_dk(c),.05,2),g=7500) for q in(-.45,-.15,.15,.45)]
    [cyl((s*2.6,-1.18,z+.45),(s*2.6,-1.34,z+.45),.3,mat((44,42,52),.05,3),seg=28) for s in(-1,0,1)]
def K_dk(c): return tuple(int(v*.7) for v in c)
def tug():
    hu=mat((52,108,150),.10,2,rough=.4); wh=mat((246,240,226),.05,2); rd=mat((222,74,48),.1,2); wd=mat((190,140,92),.14,3)
    V=[];F=[]; n=24
    for i in range(n+1):
        t=i/n*2-1; w=1.05*(1-max(0,t)**3.2)**.6*(1-.25*max(0,-t)**4); lift=.55*max(0,t)**2.4; x=t*3.0
        for s in(-1,1): V+=[(x,s*w,1.0+lift),(x,s*w*.86,.3+lift*.6),(x,s*w*.4,-.5)]
    f=lambda i,s,k:i*6+(0 if s<0 else 3)+k
    for i in range(n):
        for s in(-1,1):
            for k in(0,1): q=(f(i,s,k),f(i+1,s,k),f(i+1,s,k+1),f(i,s,k+1)); F.append(q if s<0 else q[::-1])
        F.append((f(i,-1,0),f(i+1,-1,0),f(i+1,1,0),f(i,1,0)))
    mesh(np.array(V,F32),np.array(F),hu,None,smooth=False); [beam(V[f(i,-1,0)],V[f(i+1,-1,0)],.14,wh,g=9100) for i in range(n)]
    box((-1.5,0,1.9),(1.6,1.5,1.5),wh,bev=.08); box((-1.5,0,2.72),(1.9,1.8,.16),rd,bev=.04); cyl((-1.9,0,2.8),(-1.9,0,3.9),.26,rd,seg=28); cyl((-1.9,0,3.6),(-1.9,0,3.95),.29,mat((44,42,52),0),seg=28); [box((-1.5+q,-.77,2.1),(.5,.05,.55),mat((150,214,240),0,rough=.1),g=7500) for q in(-.4,.35)]
    [cyl((q,-1.0,1.0),(q,-1.0,1.65),.04,wh) for q in(-.4,.5,1.4,2.1)]; beam((-.6,-1.0,1.65),(2.3,-.85,1.75),.05,wh); [cyl((q,-1.12,.7),(q,-1.26,.7),.26,mat((44,42,52),.05,3),seg=28) for q in(-1.8,.1,1.5)]
def tunnel(w=3.4,h=5.0,y1=34):
    r=random.Random(2); fl=mat((150,130,170),.2,1.2); box((0,y1/2-6,-.1),(14,y1+16,.2),fl)
    ms=[mat(c,.16,1.6,rough=.5) for c in SALT]
    for y in np.arange(-7,y1,1.25):
        for s in(-1,1):
            for z in np.arange(.5,h,1.05): e=r.uniform(-.14,.14); box((s*(w+.7+e),y+r.uniform(-.1,.1),z),(1.5,1.32,1.12),ms[r.randrange(3)],(r.uniform(-.06,.06),r.uniform(-.06,.06),r.uniform(-.08,.08)),bev=.09)
        for x in np.arange(-w,w+.5,1.2): box((x,y,h+.35+r.uniform(-.12,.12)),(1.3,1.34,.9),ms[r.randrange(3)],(r.uniform(-.06,.06),r.uniform(-.06,.06),0),bev=.09)
    box((0,y1,2.5),(12,.3,8),mat((60,48,96),.1,1))
    wd=mat((168,112,72),.18,3)
    for y in np.arange(-3,y1-2,5.4): [box((s*(w-.12),y,h/2),(.34,.34,h),wd,bev=.04) for s in(-1,1)]; box((0,y,h-.12),(2*w,.38,.36),wd,bev=.04); point((0,y,h-1.1),240,(255,196,112),.25)
    for s in(-1,1): beam((s*.62,-8,.05),(s*.62,y1,.05),.09,mat((150,150,170),0,rough=.3,metal=.4))
    [box((0,y,.02),(1.9,.24,.06),wd) for y in np.arange(-7,y1,.8)]; rocks(40,-w+.2,-1.2,-5,20,0,SALT,(.07,.26),3); rocks(40,1.2,w-.2,-5,20,0,SALT,(.07,.26),4)
def lakeland(gap=False):
    """round lake seen from above, with fields, woods and a canal"""
    r=random.Random(8); RX,RY=8.6,13.6
    def f(x,y):
        a=math.atan2(y,x); e=math.hypot(x/RX,y/RY)/(1+.06*math.sin(3*a+1)+.04*math.sin(5*a)); c=(abs(y-9.2-.5*math.sin(x*.4))-.95)*1.6 if x>3 else 9; return float(min(.55,max(-.45,min((e-1)*5,c))))
    ground(64,mat((122,178,88),.22,.35),0,f,760); wa=water(0,((40,100,176)),.14,70)
    B=[]
    for _ in range(330):
        x,y=r.uniform(-15,15),r.uniform(-21,21)
        if f(x,y)>.5 and abs(y-9.2)>1.5: B.append((x,y,.55+r.uniform(0,.3),r.uniform(.45,.85)))
    for b in B: ball(b[:3],b[3]*.93,mat((66,122,72),.16,1),7500,bump=.3,sub=2)
    leaves(B,((58,112,70),(96,160,76),(168,200,96)),90,.17)
    for x,y,c in((-9.4,10.6,(222,96,72)),(9.7,-11.8,(236,196,110)),(-10,-9.5,(108,150,206))): 
        if f(x,y)>.3: box((x,y,1.0),(1.4,1.1,1.0),mat((244,234,214),.05,2)); [box((x,y+s*.32,1.62),(1.6,.82,.12),mat(c,.1,2),(s*-.6,0,0)) for s in(-1,1)]
def derrick(rd,wh,st):
    [box((x,3.0,.18),(.8,.3,.36),(rd if i%2 else wh),bev=.02) for i,x in enumerate(np.arange(-8,8.1,.8))]; [cyl((x,3.0,.3),(x,3.0,1.7),.06,wh) for x in np.arange(-8,8.1,1.6)]; [cyl((-8,3.0,z),(8,3.0,z),.05,wh,g=7500) for z in(1.0,1.68)]
    for s in(-1,1): beam((.9+s*2.5,1.7,0),(.9+s*1.75,1.9,9),.3,rd); [beam((.9+s*(2.5-.083*z),1.75,z),(.9-s*(2.5-.083*(z+2.6)),1.8,z+2.6),.13,rd) for z in(0,2.6,5.2)]
    [beam((-1.5+.08*z,1.75,z),(3.3-.08*z,1.75,z),.16,wh) for z in(2.6,5.2)]
    [cyl((x,y,0),(x,y,1.35),.48,mat(c,.1,2,rough=.4),seg=36) and [cyl((x,y,z),(x,y,z+.07),.51,mat(c,0),seg=36) for z in(.4,.85)] for x,y,c in((-3.3,1.9,(66,130,190)),(-2.4,2.3,(66,130,190)),(-3.0,.9,(250,186,52)))]
def go(k,q=1,sp=28):
    NB=k.endswith('_bg'); OK=k; k=k.replace('_bg','')
    kit.Q=q; reset(int(1080*OVER*q*SS),int(1920*OVER*q*SS)); cam(CAMS[k[-1]]); st=mat((120,128,150),.10,2,rough=.4,metal=.2); wd=mat((172,120,80),.2,3,stretch=(.5,2,1)); wh=mat((244,238,224),.06,2)
    dawn=lambda:(sun((62,0,42),3.4,(255,206,150)),world((150,140,214),.85)); day=lambda:(sun((44,14,-36),3.3,(255,240,208)),world((166,196,240),.95)); mine=lambda:(sun((40,20,-40),.35,(170,170,255)),world((104,84,168),.62)); NV=dict(cols=((30,20,60),(60,40,100)))
    DS=dict(cols=((70,150,232),(128,196,246),(206,236,250)),hor=.62,cl=((240,330,96),(850,250,100),(560,560,56)),seed=4)
    if k=='A': dawn(); water(0,((52,96,170)),.10,400); shore(); point((9,40,5),2600,(255,200,120),3.); finish(k,sp,sky2(**SK),((250,176,160),45,130,.42),far=200,sat=1.2,con=1.08)
    elif k=='J':
        water(0,((52,96,170)),.10,400); shore(); dawn(); [box((r_,y,.92),(3.7,.52,.14),mat(((186,130,86),(168,114,76),(200,146,98))[int(y*3)%3],.16,3),(0,0,r_*.4),bev=.03) for y,r_ in((y,random.Random(int(y*10)).uniform(-.05,.05)) for y in np.arange(-9,14.5,.56))]
        for y in np.arange(-7.5,14.6,3.6): [cyl((s*1.75,y,-1),(s*1.75,y,1.9),.19,wd,seg=20) and cyl((s*1.75,y,1.9),(s*1.75,y,1.98),.23,mat((250,190,70),0),seg=20) for s in(-1,1)]
        [cyl((s*1.75,y,1.6),(s*1.75,y+3.6,1.6),.05,mat((236,214,170),0),g=7500) for s in(-1,1) for y in np.arange(-7.5,12,3.6)]; finish(k,sp,sky2(**SK),((250,176,160),45,130,.42),far=200,sat=1.2,con=1.08)
    elif k=='TA': dawn(); rig(); point((-5,-7,5),500,(255,196,130),1.); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k in('B','Q'):
        dawn(); water(-7,((52,96,170)),.10,400); shore(); rd=mat((222,74,48),.10,2,rough=.45); ye=mat((250,186,52),.08,2,rough=.45)
        for i in range(-6,7):
            for j in range(-7,4): box((i*1.3,j*1.3,-.1),(1.27,1.27,.2),mat(((128,136,164),(114,122,150))[(i+j)%2],.10,2,rough=.35),bev=.03)
        if not NB:
            [box((x,3.0,.18),(.8,.3,.36),(rd if i%2 else wh),bev=.02) for i,x in enumerate(np.arange(-8,8.1,.8))]; [cyl((x,3.0,.3),(x,3.0,1.7),.06,wh) for x in np.arange(-8,8.1,1.6)]; [cyl((-8,3.0,z),(8,3.0,z),.05,wh,g=7500) for z in(1.0,1.68)]
            for s in(-1,1): beam((.9+s*2.5,1.7,0),(.9+s*1.75,1.9,9),.3,rd); [beam((.9+s*(2.5-.083*z),1.75,z),(.9-s*(2.5-.083*(z+2.6)),1.8,z+2.6),.13,rd) for z in(0,2.6,5.2)]
            [beam((-1.5+.08*z,1.75,z),(3.3-.08*z,1.75,z),.16,wh) for z in(2.6,5.2)]
        cyl((.9,.6,0),(.9,.6,.32),1.0,ye,seg=48); cyl((.9,.6,.32),(.9,.6,.5),.62,st,seg=40); [box((.9+.8*math.cos(a),.6+.8*math.sin(a),.36),(.18,.18,.12),mat((60,58,76),0)) for a in np.arange(0,6.2,1.05)]
        NB or [cyl((x,y,0),(x,y,1.35),.48,mat(c,.1,2,rough=.4),seg=36) and [cyl((x,y,z),(x,y,z+.07),.51,mat(c,0),seg=36) for z in(.4,.85)] for x,y,c in((-3.3,1.9,(66,130,190)),(-2.4,2.3,(66,130,190)),(-3.0,.9,(250,186,52)))]
        box((3.9,1.2,1.0),(1.5,1.2,2.0),mat((70,140,130),.08,2),bev=.06); [cyl((3.55+i*.45,.58,1.45),(3.55+i*.45,.52,1.45),.17,wh,seg=28) for i in range(3)]; finish(OK,sp,sky2(**SK),((250,176,160),45,130,.42),far=200,sat=1.2,con=1.08)
    elif k in('TB','TQ'): dawn(); derrick(mat((222,74,48),.10,2,rough=.45),wh,st); point((-5,-5,5),260,(255,196,130),1.); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k=='C': sun((38,20,-30),3.1,(255,228,186)); world((160,176,236),.8); lakeland(); finish(k,sp,sky2(**DS),None,far=200,sat=1.2,con=1.08)
    elif k=='TT': sun((38,20,-30),3.1,(255,228,186)); world((160,176,236),.9); barge(); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k=='TU': dawn(); barge(); point((-4,-6,4),300,(255,206,150),1.); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k=='TF': pass
    elif k in('D','K'):
        r=random.Random(5); mud=mat((132,84,66),.2,.8); rk=mat((104,82,110),.2,.7); 
        def pebbles(n,x0,x1,z0,z1,c,s=(.2,.6)): 
            for _ in range(n): e=r.uniform(*s); ball((r.uniform(x0,x1),-.05,r.uniform(z0,z1)),e,mat(c[_%len(c)],.1,2),sc=(1.3,.35,.8),bump=.15,sub=3)
        if k=='D':
            dawn(); shore(); box((0,28.3,-2.5),(150,56,5),mat((66,134,214),.08,.25,rough=.3)); box((0,10,-9.8),(40,20,10),mud); box((0,10,-22),(40,20,14.4),rk); [box((0,-.02,z),(40,.06,.10),mat((98,58,54),0),g=7500) for z in(-7.2,-9.4)]
            pebbles(34,-9,9,-9,-5.6,((160,112,84),(110,70,60),(186,146,112))); pebbles(20,-9,9,-15.4,-13,((140,120,146),(84,66,96))); point((0,-6,2),900,(255,214,170),2.)
        else:
            mine(); world((120,104,176),.75); ms=[mat(c,.16,1.2,rough=.5) for c in SALT]; box((0,8,9.2),(40,16,8.4),rk); box((0,8,-7.5),(40,16,9.0),mat((92,74,120),.2,.7)); box((0,8.5,1),(40,.4,9),mat((150,124,186),.2,.6))
            pebbles(24,-9,9,5.8,12,((140,120,146),(84,66,96))); pebbles(16,-9,9,-9,-3.8,((140,120,160),(74,58,98)))
            for x in(-7.6,-2.6,2.6,7.6):
                for z in np.arange(-2.6,5.2,1.0): box((x+r.uniform(-.1,.1),3.2,z),(1.7+.5*(abs(z-1)/3),2.6,1.05),ms[r.randrange(3)],(0,0,r.uniform(-.08,.08)),bev=.1)
            [box((x,.5,5.1+r.uniform(-.1,.1)),(1.25,1.4,.5),ms[r.randrange(3)],bev=.1) for x in np.arange(-9,9.1,1.2)]; [box((x,.6,-3.05),(1.25,1.5,.2),ms[r.randrange(3)],bev=.05) for x in np.arange(-9,9.1,1.2)]
            for x in(-5.1,0,5.1): cyl((x,1.2,4.8),(x,1.2,4.1),.04,mat((40,40,50),0)); ball((x,1.2,3.95),.24,mat((255,224,150),0,emit=7),7500); point((x,.6,3.3),420,(255,190,104),.3)
            rocks(50,-9,9,.2,5,-2.95,SALT,(.1,.4),6); point((0,-6,1),500,(200,180,255),2.)
        finish(k,sp,sky2(**(SK if k=='D' else NV)),None,far=200,sat=1.2,con=1.09)
    elif k in('S','N'): mine(); tunnel(); point((0,-5,3.4),160,(190,180,255),1.); finish(k,sp,sky2(**NV),((84,60,130),12,40,.5),sat=1.2,con=1.10)
    elif k=='E':
        mine(); tunnel(4.6,6.2,3.2); dkm=mat((52,46,84),.1,1); ye=mat((250,186,52),.08,2,rough=.45); box((0,3.1,2.6),(4.0,.5,5.4),ye,bev=.06); box((0,2.9,2.45),(3.3,.5,4.7),mat((66,56,104),.1,1)); box((0,2.7,.06),(3.3,1.2,.12),st)
        [cyl((x,2.55,.1),(x,2.55,4.7),.05,st) for x in(-1.55,1.55)]; [beam((-1.6,2.62,z),(1.6,2.62,z),.05,st) for z in(1.6,3.2)]; [cyl((x,2.63,.1),(x,2.63,4.7),.028,st,g=7500) for x in np.arange(-1.4,1.5,.35)]
        box((0,2.6,5.75),(3.6,.16,.72),mat((38,96,150),0),bev=.05); text('ELEVATOR',0,2.5,5.75,2.9,(255,250,236),maxh=.4); ball((0,2.45,4.55),.2,mat((255,236,170),0,emit=6),7500); point((0,1.6,4.3),420,(255,206,130),.3)
        box((3.1,2.55,3.2),(.9,.2,1.1),mat((230,60,50),.05,2),bev=.05); cyl((3.1,2.4,3.3),(3.1,2.2,3.3),.34,mat((255,214,90),0,rough=.3),seg=36); point((-3.0,-2,3.6),260,(255,190,110),.5); finish(k,sp,sky2(**NV),None,sat=1.2,con=1.10)
    elif k=='G':
        dawn(); water(0,((52,96,170)),.10,400); shore()
        def f(x,y): return float(.9*min(1,max(0,(x-.6-.8*math.sin(y*.5)+.25*y)*2))-.25*(x<.4))
        ground(60,mat((116,170,80),.22,.8),0,lambda x,y:(f(x,y) if -14<y<22 else -.4),300); P=np.stack([RG.uniform(.6,9,5200),RG.uniform(-7,14,5200)],1); z=np.array([f(*p) for p in P]); m=z>.7; grass(P[m],z[m],(98,160,64),.1,.24); grass(P[m][::3],z[m][::3],(170,196,84),.1,.26); rocks(40,-.4,1.4,-6,8,.1,((186,150,120),(150,116,100)),(.1,.35),4); finish(k,sp,sky2(**SK),((250,176,160),45,130,.42),far=200,sat=1.2,con=1.08)
    elif k=='TG': dawn(); tree2(0,0,0,5.2,1); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k=='H':
        day(); water(0,((54,140,200)),.12,300); 
        def f(x,y): return -.4 if -2.6<y<4.2 else min(.9,.9*min(abs(y+2.6),abs(y-4.2))*1.6-.1)
        ground(90,mat((124,184,78),.22,.8),0,lambda x,y:float(f(x,y)),400); P=np.stack([RG.uniform(-9,9,9000),RG.uniform(-9,14,9000)],1); z=np.array([f(*p) for p in P]); m=z>.5; grass(P[m],z[m],(92,164,58),.1,.25); grass(P[m][::3],z[m][::3],(166,204,80),.1,.26); flowers(P[m][::9],z[m][::9]+.16,1.2)
        [tree2(x,y,.8,h,c) for x,y,h,c in((-6.5,9,5.5,0),(-2.6,11,6.2,2),(2.4,9.6,5.4,1),(6.6,11,6.4,0),(11,10,5.6,2),(-11,11,6,1))]; hills(); rocks(30,-9,9,-2.9,-2.4,.0,((196,184,170),(160,150,144)),(.1,.3),4); rocks(30,-9,9,4.0,4.6,.0,((196,184,170),(160,150,144)),(.1,.35),5); finish(k,sp,sky2(**DS),((206,228,246),30,90,.45),far=200,sat=1.2,con=1.08)
    elif k=='TH': day(); tug(); finish(k,sp,None,None,far=200,sat=1.2,con=1.08)
    elif k=='I':
        day(); ground(120,mat((206,176,136),.2,.8),0,None); hills(); P=np.stack([RG.uniform(-10,10,2600),RG.uniform(2.5,14,2600)],1); P=P[np.abs(P[:,0])>4.4]; grass(P,P[:,0]*0,(98,170,64),.1,.26); rocks(50,-7,7,-7,3,0,((226,214,232),(190,170,150)),(.05,.18),4)
        rf=mat((206,82,62),.12,2); pl=mat((238,226,204),.10,1.2); st2=mat((214,90,60),.1,2); box((0,5.2,2.9),(7.6,4,5.8),pl,bev=.04); [box((x,3.17,2.9),(.05,.04,5.7),mat((206,190,168),0),g=7500) for x in np.arange(-3.6,3.7,.6)]; [box((0,5.2+s*1.25,6.5),(8.2,2.9,.2),rf,(s*-.5,0,0)) for s in(-1,1)]
        box((0,3.12,2.35),(4.0,.3,4.7),mat((250,186,52),.08,2),bev=.05); box((0,3.0,2.25),(3.4,.2,4.4),mat((56,46,92),.1,1)); box((0,2.98,5.25),(3.4,.14,.66),mat((38,96,150),0),bev=.05); text('SALT MINE',0,2.88,5.25,2.8,(255,250,236),maxh=.36); point((0,1.2,3.6),60,(255,206,130),1.)
        for s in(-1,1): beam((s*2.2+.0,8.5,5),(s*.9,8.5,14.6),.34,st2); beam((s*2.2,8.5,8),(-s*1.3,8.5,11.6),.18,st2)
        cyl((0,8.2,14.6),(0,8.7,14.6),1.35,mat((60,66,90),0,rough=.4),seg=48); cyl((0,8.05,14.6),(0,8.2,14.6),1.05,mat((250,186,52),0),seg=48); [tree2(x,9,0,h,c) for x,h,c in((-6.6,6,0),(6.8,6.6,2))]; [cyl((x,1.9,0),(x,1.9,1.3),.46,mat(c,.1,2,rough=.4),seg=36) for x,c in((-3.6,(66,130,190)),(3.7,(96,158,116)))]; finish(k,sp,sky2(**DS),((206,228,246),30,90,.45),far=200,sat=1.2,con=1.08)
if __name__=='__main__':
    for k in sys.argv[3:]: go(k,float(sys.argv[1]),int(sys.argv[2])); print('DONE',k,flush=True)
