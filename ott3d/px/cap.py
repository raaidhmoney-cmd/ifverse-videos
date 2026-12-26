from px import *
def cap(par,z0=.60,white=(250,248,242),h=.016,fine=True):
    g=D.G((-1.42,-1.62,.1),(1.42,1.45,1.62),h); x,y,z=g.x,g.y,g.z; el=lambda a,b,cy=0:(np.sqrt((x/a)**2+((y-cy)/b)**2)-1)*min(a,b)
    z1=z0+.25; n=lambda f,s:sum(np.sin(x*f*a+y*f*b+z*f*c+p)*w for a,b,c,p,w in((1.1,.6,.9,s,.5),(-.7,1.3,.5,s*2,.3),(.4,-.9,1.7,s*3,.2)))
    cr=D.ell(g,(0,.02,z0+.47),(1.22,1.26,.27)); cone=I(I(el(.95,.99,.06)-(z-z1)*.62,(z-(z0+.50)),.05),-(z-(z1-.05)),.02); d=U(cr,cone,.16); d=U(d,D.ell(g,(0,-.35,z0+.62),(.62,.62,.20)),.25); d=d+.010*n(5.5,1.)+.006*n(11,2.)
    v,f=g.mesh(d); obj('crown',v,f,M(white,rough=.78,sheen=.5,bump=('weave',26,.10),sss=.05),None,par)
    ring=lambda a,b,zc,r:np.sqrt(((np.sqrt((x/a)**2+((y-.02)/b)**2)-1)*min(a,b))**2+(z-zc)**2)-r
    v,f=g.mesh(ring(1.215,1.255,z0+.47,.020)); obj('pipe',v,f,M((236,230,216),rough=.6),None,par)
    band=I(np.abs(el(.935,.975,.05))-.028,np.abs(z-(z0+.125))-.135,.02); v,f=g.mesh(band); obj('band',v,f,M((26,36,84),rough=.7,sheen=.5,bump=('weave',40,.22)),None,par)
    # visor: a curved patent-leather tongue
    zs=z0+.03-.22*x*x+.24*(y+.92)-.05*(y+.92)**2; vis=I(np.abs(z-zs)-.020,I(D.np.sqrt((x/.86)**2+((y+.28)/1.00)**2)*.86-.86,-el(.92,.96,.05)),.016); vis=I(vis,y+.30,.05); v,f=g.mesh(vis); obj('visor',v,f,M((16,16,24),rough=.16,coat=1.,spec=.6),None,par)
    P=[]; 
    for i in range(41): a=math.radians(-64+128*i/40); px,py=.845*math.sin(a),-.28-.985*math.cos(a); P.append((px,py,z0+.03-.22*px*px+.24*(py+.92)-.05*(py+.92)**2+.004))
    strands('edge',[(np.array(P),1.)],.020,M((250,196,70),rough=.28,metal=1.),par)
    # gold cord with two buttons, and the badge
    gold=M((255,190,60),rough=.22,metal=1.); rope=[]
    for k in range(2):
        Q=[]
        for i in range(160): a=math.radians(-78+156*i/159); r_=.012; w=i*.62+k*math.pi; Q.append(((.985)*math.sin(a),.05-(1.025)*math.cos(a)+r_*math.cos(w)*-1,z0+.045+r_*math.sin(w)))
        rope.append((np.array(Q),1.6))
    strands('cord',rope,.0125,gold,par); [ball_((s*.965,-.16,z0+.05),.045,gold,par,(.5,1,1)) for s in(-1,1)]
    gb=D.G((-.55,-1.55,z0+.18),(.55,-.75,z0+.78),.0075); zc=z0+.44; X,Z=gb.x,gb.z-zc; sh=lambda a:I(a,np.abs(gb.y+1.262-.02*np.cos(X*3)+X*X*.42-.22*np.abs(Z+.03))-.028,.014)
    disc=np.sqrt(X**2+(Z*.92)**2)-.105; ringd=np.abs(np.sqrt(X**2+(Z*.92)**2)-.115)-.014; w_=None
    for s in(-1,1):
        for q in range(4): a=D.poly(X*s,Z,[(.10,.055-.040*q),(.40-.055*q,.095-.050*q),(.375-.055*q,.055-.050*q),(.10,.022-.040*q)])-.006; w_=a if w_ is None else np.minimum(w_,a)
    star=D.poly(X,Z,[(r_*math.sin(math.radians(36*i)),r_*math.cos(math.radians(36*i))) for i,r_ in enumerate([.072,.032]*5)])
    v,f=gb.mesh(sh(w_)); obj('wings',v,f,gold,None,par); v,f=gb.mesh(I(disc,np.abs(gb.y+1.262-.22*np.abs(Z+.03))-.036,.01)); obj('disc',v,f,M((30,44,110),rough=.25,coat=1),None,par); v,f=gb.mesh(I(ringd,np.abs(gb.y+1.262-.22*np.abs(Z+.03))-.05,.012)); obj('ring',v,f,gold,None,par); v,f=gb.mesh(I(star,np.abs(gb.y+1.262-.22*np.abs(Z+.03))-.052,.01)); obj('star',v,f,gold,None,par)
def ball_(c,r,m,par=None,sc=(1,1,1),seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r); o=bpy.context.object; o.location=c; o.scale=sc; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.parent=par; return o
