import sys; sys.path.insert(0,'/home/claude/ott3d'); from lib3d import *; import lib3d, OpenEXR
Q=float(sys.argv[2]) if len(sys.argv)>2 else 1
OVER=1.3; SS=1.5
CAMS=dict(A=((-4.0,-9.9,1.4),(0.1,.2,2.3),27,-2),C=((-1.75,-5.0,1.75),(-1.0,0,2.05),27,2),B=((2.6,-9.0,2.0),(0,2,1.75),26,3))
def passes(out,samples):
    s=bpy.context.scene; s.cycles.samples=samples; s.render.filepath='/tmp/'+out+'.exr'; bpy.ops.render.render(write_still=True)
    ch={k:v.pixels.astype(np.float32) for p in OpenEXR.File('/tmp/'+out+'.exr',separate_channels=True).parts for k,v in p.channels.items()}
    g=lambda t:ch['ViewLayer.'+t]
    return np.dstack([g('Combined.'+c) for c in'RGB']),g('Combined.A')[...,None],np.minimum(g('Depth.Z'),1e4),np.dstack([g('Normal.'+c) for c in'XYZ']),g('Object Index.X')
def finish(out,samples,bgim=None,haze=None,far=70,sat=1.14,con=1.07,ink=(30,20,32)):
    rgb,a,z,N,ID=passes(out,samples); H,W=z.shape; sc=W/(1080*OVER); HO,WO=int(1920*OVER*Q),int(1080*OVER*Q); dn=lambda x:cv2.resize(x,(WO,HO),interpolation=cv2.INTER_AREA)
    srgb=lambda x: np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
    al=np.clip(a,0,1); col=srgb(np.clip(rgb/np.maximum(a,1e-4),0,None)); col=col/(1+np.maximum(col-.86,0)*.62)
    if haze: f=np.clip((z-haze[1])/haze[2],0,haze[3])[...,None]; col=col*(1-f)+np.array(haze[0],np.float32)/255*f
    e=np.zeros((H,W),np.float32); nd=e.copy()
    for dy,dx in((0,1),(1,0)):
        sh=lambda x: np.roll(x,(-dy,-dx),(0,1)); e=np.maximum(e,(sh(ID)!=ID)*.9); e=np.maximum(e,(np.abs(sh(z)-z)>np.minimum(sh(z),z)*.05)*1.); nd=np.maximum(nd,np.clip((1-np.sum(sh(N)*N,2))*1.6-.45,0,1)*.7)
    soft=(ID==7500); soft=cv2.dilate(soft.astype(np.uint8),np.ones((9,9),np.uint8))>0; e=np.maximum(e,nd).astype(np.float32); e[soft]=0; e[:2]=e[-2:]=0; e[:,:2]=e[:,-2:]=0; k=np.ones((3,3),np.uint8); zn=cv2.erode(z,k); e*=np.clip(1.15-zn/far,0,1); near=zn<far*.28
    e=np.where(near,cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),cv2.dilate(e,np.ones((2,2),np.uint8))); e=np.clip(cv2.GaussianBlur(e,(0,0),.7)*1.15,0,1)[...,None]
    gr=lambda im:(lambda g:((g+(im-g)*sat)-.5)*con+.5)(im.mean(2,keepdims=True))
    if bgim is not None:
        im=col*al+cv2.resize(bgim,(W,H),interpolation=cv2.INTER_CUBIC)*(1-al); im=im*(1-e)+np.array(ink,np.float32)/255*e; im=dn(np.clip(gr(im),0,1).astype(np.float32)); z=cv2.resize(z,(WO,HO),interpolation=cv2.INTER_NEAREST)
        np.savez('tank/'+out+'.npz',im=(im*255).astype(np.uint8),z=z.astype(np.float32))
        cv2.imwrite('tank/'+out+'.png',(im[...,::-1]*255).astype(np.uint8))
    else:
        A=np.maximum(al,e); im=np.clip(gr(col),0,1); im=np.where(al>.02,im,0); P=(im*al)*(1-e)+np.array(ink,np.float32)/255*e; P=np.minimum(P,A)
        r=dn(np.dstack([P,A]).astype(np.float32)); P,A=r[...,:3],r[...,3:]; np.save('tank/'+out+'.npy',(r*255).astype(np.uint8)); cv2.imwrite('tank/'+out+'.png',(np.dstack([P+(1-A)*.6,A*0+1])[...,[2,1,0,3]]*255).astype(np.uint8))
def cam(k,over=OVER): l,t,f,r=CAMS[k]; return camera(l,t,f/over,r)
def lights(): world((170,205,255),.8); sun((50,6,-36),4.3,(255,236,200))
def tank(z0,rot=0):
    R=bpy.data.objects.new('T',None); bpy.context.scene.collection.objects.link(R); ps=[]
    ol=mat((124,140,72),.1,1.6,rough=.42); od=mat((96,110,58),.1,1.6,rough=.45); tr=mat((62,60,58),.12,3,rough=.6); wh=mat((150,160,96),.06,2,rough=.4); w=mat((250,248,240),0,rough=.6); bk=mat((34,32,36),0)
    A=ps.append
    A(box((0,0,.98),(4.7,1.7,.8),od,bev=.18))
    bm=bmesh.new(); v=[bm.verts.new(p) for p in((-2.7,-1.25,1.25),(2.75,-1.25,1.25),(2.75,1.25,1.25),(-2.7,1.25,1.25),(-2.4,-1.12,2.02),(1.75,-1.12,2.02),(1.75,1.12,2.02),(-2.4,1.12,2.02))]
    for f in((3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)): bm.faces.new([v[i] for i in f])
    me=bpy.data.meshes.new('h'); bm.to_mesh(me); bm.free(); A(add(me,ol,None,bev=.2))
    for sy in(-1,1):
        A(box((0,sy*1.04,.66),(5.05,.44,1.0),mat((44,42,44),.08,3),bev=.42)); g=grp(); rub=mat((58,56,58),.06,3,rough=.7)
        L=2*(5.3-1.2)+math.pi*1.2; n=40; tg=[grp(),grp()]
        for i in range(n):
            d=(i+.5)/n*L; S=5.3-1.2; r=.6
            if d<S: X,Z,a=-S/2+d,.66+r,0
            elif d<S+math.pi*r: q=(d-S)/r; X,Z,a=S/2+r*math.sin(q),.66+r*math.cos(q),q
            elif d<2*S+math.pi*r: X,Z,a=S/2-(d-S-math.pi*r),.66-r,math.pi
            else: q=(d-2*S-math.pi*r)/r; X,Z,a=-S/2-r*math.sin(q),.66-r*math.cos(q),math.pi+q
            A(box((X,sy*1.08,Z),(L/n*.86,.6,.12),mat((92,88,84),.08,3),(0,a,0),bev=.03,g=tg[i%2]))
        for i in range(6): x=-1.95+i*.78; A(cyl((x,sy*1.3,.44),(x,sy*1.37,.44),.36,rub,seg=56)); A(cyl((x,sy*1.33,.44),(x,sy*1.41,.44),.27,wh,seg=56)); A(cyl((x,sy*1.38,.44),(x,sy*1.46,.44),.1,od,seg=40)); [A(cyl((x+.18*math.cos(q*math.pi/3),sy*1.38,.44+.18*math.sin(q*math.pi/3)),(x+.18*math.cos(q*math.pi/3),sy*1.43,.44+.18*math.sin(q*math.pi/3)),.028,od,seg=12,g=7600+(sy>0))) for q in range(6)]

        A(box((0,sy*1.2,1.3),(5.3,.5,.1),ol,bev=.04))
    A(cyl((-.15,0,1.95),(-.15,0,2.2),1.0,od,seg=72)); t=cyl((-.15,0,2.1),(-.15,0,2.85),1.12,ol,r2=.92,seg=72); b=t.modifiers.new('b','BEVEL'); b.width=.2; b.segments=3; b.limit_method='ANGLE'; A(t)
    A(box((.95,0,2.45),(.45,.95,.6),ol,bev=.14)); A(cyl((1.1,0,2.47),(3.5,0,2.55),.135,ol,r2=.115)); A(cyl((3.4,0,2.545),(3.75,0,2.56),.18,od)); A(cyl((-.45,.25,2.8),(-.45,.25,2.98),.42,od,seg=48)); A(cyl((-.45,.25,2.97),(-.45,.25,3.02),.3,ol,seg=48))
    def star(o,u,vv,r):
        bm=bmesh.new(); o,u,vv=Vector(o),Vector(u),Vector(vv); vs=[bm.verts.new(o+(u*math.sin(k*math.pi/5)+vv*math.cos(k*math.pi/5))*(r if k%2==0 else r*.4)) for k in range(10)]; bm.faces.new(vs); me=bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); A(add(me,w,None))
    star((-.3,-1.225,1.66),(1,0,0),(0,.17,1),.36); star((-.15,-1.06,2.47),(1,0,0),(0,.25,1),.27)
    wd=mat((172,122,72),.12,4); st=mat((150,156,164),.05,3,rough=.35)
    A(cyl((-2.0,-1.3,1.42),(-.9,-1.3,1.42),.035,wd)); A(box((-.78,-1.3,1.42),(.3,.05,.24),st,bev=.04)); A(cyl((.35,-1.27,1.42),(1.2,-1.27,1.42),.03,wd)); A(box((1.26,-1.27,1.42),(.12,.07,.26),st,bev=.02))
    for i in range(9): A(cyl((-2.1+i*.47,-1.15,1.93),(-2.1+i*.47,-1.2,1.93),.028,od,seg=10,g=7610))
    A(box((-1.75,-.55,2.12),(.75,.6,.28),mat((168,146,98),.1,3),bev=.09)); [A(box((-1.75+q,-.55,2.13),(.06,.63,.31),mat((98,70,46),0),bev=.02,g=7612)) for q in(-.2,.2)]
    A(cyl((-.75,.55,2.8),(-.78,.55,4.0),.014,od,seg=8)); A(cyl((-.95,-.42,2.86),(-.95,-.42,3.02),.05,od)); 
    # air valve and patch give the secret away
    A(cyl((-2.62,-.75,1.62),(-2.95,-.75,1.68),.1,bk)); A(cyl((-2.95,-.75,1.68),(-3.03,-.75,1.69),.15,mat((226,66,52),0,rough=.4)))
    A(box((1.35,-1.2,1.62),(.5,.05,.4),mat((168,176,104),.05,2),(.17,0,.12)))
    for o in ps: o.parent=R
    R.location=(0,0,z0); R.rotation_euler=(0,0,math.radians(rot)); return R
rnd=random.Random(11)
def hedge(x0,y0,x1,y1,h,n):
    g=grp(); 
    for i in range(n):
        t=(i+.5)/n; ball((x0+(x1-x0)*t+rnd.uniform(-.2,.2),y0+(y1-y0)*t+rnd.uniform(-.2,.2),h*.45+rnd.uniform(-.1,.12)*h),h*rnd.uniform(.55,.72),mat(rnd.choice(((66,146,66),(84,166,64),(56,132,76))),.22,5),g+i%3,bump=.34,sub=5)
    ctr[0]+=3
def wall(x0,y0,x1,y1,h=.9):
    a,b=Vector((x0,y0,0)),Vector((x1,y1,0)); L=(b-a).length; n=int(L/.62); ang=math.atan2(y1-y0,x1-x0); g=[grp() for _ in range(4)]
    for r in range(3):
        for i in range(n): 
            p=a+(b-a)*((i+(.5 if r%2 else .1)+.2)/n); c=rnd.choice(((196,182,156),(176,164,144),(212,198,168),(160,152,140))); box((p.x,p.y,h*(r+.5)/3),(.58,.42,h/3*.94),mat(c,.1,2),(0,0,ang+rnd.uniform(-.04,.04)),bev=.07,g=g[(i+r*2)%4])
def house(x,y,w,d,h,rot,c=(232,214,180),rc=(176,84,58)):
    R=bpy.data.objects.new('H',None); bpy.context.scene.collection.objects.link(R); ps=[]; A=ps.append; m=mat(c,.1,1.2); tb=mat((116,76,50),.15,3); wi=mat((120,176,206),0,rough=.12); fr=mat((250,246,236),0); sh=mat((74,130,150),.05,2)
    A(box((0,0,h/2),(w,d,h),m)); r=w/2+.35; hh=h; bm=bmesh.new(); rh=d*.62
    v=[bm.verts.new(p) for p in((-r,-d/2-.35,hh-.1),(r,-d/2-.35,hh-.1),(r,d/2+.35,hh-.1),(-r,d/2+.35,hh-.1),(-r,0,hh+rh),(r,0,hh+rh))]
    for f in((0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)): bm.faces.new([v[i] for i in f])
    me=bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); A(add(me,mat(rc,.18,4,stretch=(1,1,3)),None)); A(box((w*.28,.1,hh+rh*.8),(.6,.6,1.5),mat((190,120,90),.12,3)))
    for k in range(3): xx=-w/3+k*w/3; A(box((xx,-d/2,h*.62),(.95,.12,1.15),fr,g=8000)); A(box((xx,-d/2-.05,h*.62),(.72,.1,.92),wi,g=8001)); A(box((xx,-d/2-.1,h*.62),(.07,.06,.92),fr,g=8002)); [A(box((xx+q*.72,-d/2-.05,h*.62),(.4,.08,1.15),sh,g=8003+(q>0))) for q in(-1,1)]
    A(box((0,-d/2-.03,.95),(1.0,.14,1.9),tb)); 
    for q in(-1,1): A(box((q*w/2*.98,-d/2-.02,h/2),(.18,.1,h),tb))
    A(box((0,-d/2-.02,h*.4),(w,.1,.16),tb))
    for o in ps: o.parent=R
    R.location=(x,y,0); R.rotation_euler=(0,0,math.radians(rot))
def tent(x,y,rot):
    m=mat((146,150,92),.08,2); bm=bmesh.new(); v=[bm.verts.new(p) for p in((-1.4,-1.6,0),(1.4,-1.6,0),(0,-1.6,1.9),(-1.4,1.6,0),(1.4,1.6,0),(0,1.6,1.9))]
    for f in((0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)): bm.faces.new([v[i] for i in f])
    me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); o=add(me,m,None,(x,y,0),(0,0,math.radians(rot))); 
def field(front=True):
    lc=lambda y:1.0+1.6*math.sin(y*.09)+(y-6)*.12*(y>6)
    fg=lambda x,y:f(x,y)-.12*max(0,min(1,(1.95-abs(x-lc(y)))/.5))
    f=lambda x,y:.05*math.sin(x*1.3)+.05*math.cos(y*1.1)+max(0,y-22)*.05
    ground(150,mat((122,188,72),.18,1.1),0,fg,300)
    bm=bmesh.new(); L=[]; 
    for i in range(41): y=-16+i*1.7; c=1.0+1.6*math.sin(y*.09)+ (y-6)*.12*(y>6); L.append((bm.verts.new((c-1.7,y,f(c-1.7,y)+.0)),bm.verts.new((c+1.7,y,f(c+1.7,y)+.0))))
    for i in range(40): bm.faces.new((L[i][0],L[i][1],L[i+1][1],L[i+1][0]))
    me=bpy.data.meshes.new('l'); bm.to_mesh(me); bm.free(); add(me,mat((206,172,122),.14,1.6),None)
    for x,y,r in((-34,70,24),(6,84,32),(44,72,26)): ball((x,y,-9),r,mat((120,180,104),.12,.2),sc=(1.5,1,1),bump=.12,sub=4)
    for q in(-.66,.66):                                            # wheel ruts
        bm=bmesh.new(); R_=[]
        for i in range(41): y=-16+i*1.7; c=1.0+1.6*math.sin(y*.09)+(y-6)*.12*(y>6)+q; R_.append((bm.verts.new((c-.2,y,f(c-.2,y)+.014)),bm.verts.new((c+.2,y,f(c+.2,y)+.014))))
        for i in range(40): bm.faces.new((R_[i][0],R_[i][1],R_[i+1][1],R_[i+1][0]))
        me=bpy.data.meshes.new('l'); bm.to_mesh(me); bm.free(); add(me,mat((176,140,96),.16,2),7500)
    rg=np.random.default_rng(4)
    def tufts(P,m,hmin,hmax,blades=5):
        n=len(P); V=[];Fc=[]
        for (x,y) in P:
            z=fg(x,y); h=rg.uniform(hmin,hmax)
            for b in range(blades):
                a=rg.uniform(0,6.283); l=rg.uniform(.25,.75)*h; dx,dy=math.cos(a),math.sin(a); w=.011+.05*h*.35; X,Y=x+dx*.03,y+dy*.03; i=len(V)
                V+=[(X-dy*w,Y+dx*w,z-.02),(X+dy*w,Y-dx*w,z-.02),(X+dx*l*.4-dy*w*.7,Y+dy*l*.4+dx*w*.7,z+h*.6),(X+dx*l*.4+dy*w*.7,Y+dy*l*.4-dx*w*.7,z+h*.6),(X+dx*l,Y+dy*l,z+h)]; Fc+=[(i,i+1,i+3,i+2),(i+2,i+3,i+4)]
        me=bpy.data.meshes.new('gr'); me.from_pydata(V,[],Fc); add(me,m,7500)
    def spread(n,x0,x1,y0,y1,gap=1.72):
        P=np.stack([rg.uniform(x0,x1,n),rg.uniform(y0,y1,n)],1); return [p for p in P if abs(p[0]-lc(p[1]))>gap]
    for c,n in(((96,172,58),5200),((132,200,74),5200),((78,152,56),3600)): tufts(spread(n,-9,9,-9,13),mat(c,.12,2),.07,.17)
    edge=[(lc(y)+sd*rg.uniform(1.66,1.86),y) for sd in(-1,1) for y in rg.uniform(-9,14,900)]; tufts(edge,mat((88,164,58),.14,2),.1,.22)
    FL=spread(420,-9,9,-7,12,1.9); fm=[mat((255,252,240),0),mat((255,214,72),0),mat((236,74,62),0),mat((150,120,220),0)]
    for i,(x,y) in enumerate(FL): z=fg(x,y)+rg.uniform(.1,.17); ball((x,y,z),rg.uniform(.022,.036),fm[i%4],7500,sc=(1,1,.7),sub=1)
    for i in range(260): y=rg.uniform(-9,13); x=lc(y)+rg.uniform(-1.55,1.55); ball((x,y,f(x,y)+.01),rg.uniform(.02,.06),mat(((190,170,140),(158,140,118),(214,196,164))[i%3],0),7500,sc=(1.2,1,.6),sub=1)
    hay=mat((232,190,92),.28,9,stretch=(1,6,1)); hs=mat((206,160,70),.2,8)
    for x,y,a in((-9.4,8.4,.3),(-8.0,9.6,1.2),(11.6,10.6,-.4)): d=Vector((math.cos(a),math.sin(a),0))*.62; cyl(Vector((x,y,.72))-d,Vector((x,y,.72))+d,.74,hay,seg=40); cyl(Vector((x,y,.72))-d*1.02,Vector((x,y,.72))+d*1.02,.5,hs,seg=36)
    pw=mat((134,98,68),.18,4,stretch=(1,1,.3)); pg=grp()
    for i in range(5):
        y=5+i*8; x=lc(y)+3.0; cyl((x,y,0),(x,y,5.6),.09,pw); box((x,y,5.1),(1.3,.1,.12),pw); [cyl((x+q,y,5.15),(x+q,y,5.32),.05,mat((210,226,232),0)) for q in(-.5,.5)]
        if i<4:
            for q in(-.5,.5):
                x2=lc(y+8)+3.0
                for j in range(6): t0,t1=j/6,(j+1)/6; sg=lambda t:5.3-.5*4*t*(1-t); cyl((x+(x2-x)*t0+q,y+8*t0,sg(t0)),(x+(x2-x)*t1+q,y+8*t1,sg(t1)),.012,mat((60,54,58),0),g=7500,seg=6)
    house(-6.6,15,6.4,4.6,3.6,14); house(9.6,18,6.0,4.4,3.3,-20,(240,226,200),(120,104,110)); house(-14,24,6,4.4,3.4,30,(222,196,160))
    box((3.2,34,5),(3.2,3.2,10),mat((214,202,180),.1,1)); cyl((3.2,34,10),(3.2,34,18),2.5,mat((92,110,140),.1,1),r2=.05,seg=4); box((3.2,32.3,7.5),(1,.2,1.8),mat((70,64,74),0))
    for x,y,h in((-10.5,11,5.2),(-2.6,21,5.4),(6.6,13.5,4.8),(13,13,6),(-17,16,6.5),(17,24,7),(-6,30,6.5),(9,30,7),(-24,26,7.5),(26,30,8)): tree(x,y,0,h,rnd.choice(((74,162,70),(100,178,66),(58,140,82))))
s=reset(int(1080*OVER*Q*SS),int(1920*OVER*Q*SS)); k=sys.argv[1]; SP=28 if Q==1 else 8
if k in('A','C'):
    cam(k); lights(); field(); hedge(-15,8.5,-3.2,9.6,1.7,22); hedge(5.4,9.4,17,8,1.7,20); wall(-11,6.4,-3.4,7.4); wall(5.4,7.2,12,6.2)
    tent(-7.6,3.6,28); tent(7.0,4.2,-24)
    cr=mat((170,124,74),.16,3); 
    for x,y,z,r in((4.4,1.9,.4,.2),(5.3,2.3,.4,-.3),(4.8,2.1,1.2,.5)): box((x,y,z),(.8,.8,.8),cr,(0,0,r),bev=.04); box((x,y,z),(.84,.12,.84),mat((120,82,50),0),(0,0,r))
    for x,y in((-4.9,1.6),(-5.6,2.1)): cyl((x,y,0),(x,y,1.05),.36,mat((108,128,72),.08,2)); [cyl((x,y,q),(x,y,q+.06),.385,mat((80,96,54),0)) for q in(.3,.7)]
    for i in range(0):
        x=rnd.uniform(-8,8); y=rnd.uniform(-6,5)
        if abs(x-1)>1.9 and not(abs(x)<3.4 and abs(y)<1.8): ball((x,y,.1),rnd.uniform(.04,.08),mat(rnd.choice(((236,70,60),(255,255,250),(255,216,80))),0),g=7000,sub=2)
    finish(k,SP,sky(int(1080*OVER*Q),int(1920*OVER*Q),(44,136,236),(214,238,250),((250,470,84),(800,360,96),(600,640,50)),hor=.6),((214,232,244),22,90,.5))
if k in('TA','TC'):
    cam(k[1]); lights(); tank(2.12 if k=='TA' else 2.18); ground(60,mat((150,190,100),0),-0.0).visible_camera=False; finish(k,SP)
if k=='B':
    cam(k); lights(); field(); hedge(-16,5.2,-3.4,6.6,1.8,22); hedge(5.6,6.4,17,5,1.8,20); wall(-12,3.3,-3.2,4.5); wall(5.2,4.2,12,3.2)
    cyl((-2.7,2.7,0),(-2.7,2.7,2.7),.09,mat((120,84,56),.1,3)); box((-2.25,2.62,2.35),(1.5,.1,.42),mat((250,244,226),0),(0,0,.05),bev=.03,g=8200); box((-3.05,2.62,1.85),(1.3,.1,.38),mat((250,244,226),0),(0,0,-.06),bev=.03,g=8200)
    for tx,x,y,z,w in(('BOULANGERIE',-2.25,2.56,2.35,1.3),('VILLAGE',-3.05,2.56,1.85,.95)):
        c=bpy.data.curves.new('t','FONT'); c.body=tx; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); o.pass_index=8200; bpy.context.scene.collection.objects.link(o); c.materials.append(mat((62,46,44),0)); bpy.context.view_layer.update(); q=w/o.dimensions.x; o.scale=(q,q*1.25,q); o.location=(x,y-.02,z); o.rotation_euler=(math.pi/2,0,.05 if tx[0]=='B' else -.06)
    finish(k,SP,sky(int(1080*OVER*Q),int(1920*OVER*Q),(44,136,236),(214,238,250),((760,430,90),(250,300,80),(520,600,50)),hor=.6),((214,232,244),22,90,.5))
