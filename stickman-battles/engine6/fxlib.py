from met5 import *
rnd=random.Random
VIO=(140,60,255); BLU=(70,190,255); GRN=(60,215,70)
def jp(F_,t,n): p=F_.at(t)[J[n]]; return (float(p[0]),float(p[1]))
def midp(a,b,u=.5): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def sparks(cv,p,d,seed,n,pal,sp=1500,life=.42,g=2300,ang=None,spread=180,w=7):
    r=rnd(seed)
    for _ in range(n):
        a=math.radians(r.uniform(0,360) if ang is None else ang+r.gauss(0,spread)); v=sp*r.uniform(.25,1); L=life*r.uniform(.5,1.1); k=5.; c=r.choice(pal); ww=w*r.uniform(.5,1.1)
        if d>=L or d<0: continue
        f=lambda q:(p[0]+math.cos(a)*v*(1-math.exp(-k*q))/k,min(-4,p[1]+math.sin(a)*v*(1-math.exp(-k*q))/k+g*q*q*.5)); x0,x1=f(max(0,d-.022)),f(d); u=d/L; cv.drawLine(*x0,*x1,stroke(c,ww*(1-u*.8),255*(1-u**3)))
def puffs(cv,p,d,seed,n,sz=60,dirx=0,life=.6,col=(176,170,166),spr=160,a=150):
    r=rnd(seed)
    for _ in range(n):
        L=life*r.uniform(.6,1.15); u=d/L
        if not 0<=u<1: 
            r.random(); r.random(); r.random(); continue
        vx=r.gauss(0,1)*spr+dirx*r.uniform(.3,1.1); vy=-r.uniform(10,150); q=sz*r.uniform(.5,1.2); k=(1-math.exp(-4*d))/4; x,y=p[0]+vx*k*3,p[1]-q*.35+vy*k; R=q*(.6+1.1*u); al=a*(1-u)**1.4; radial(cv,x,y,R,[C(col,al),C(col,al*.55),C(col,0)],[0,.55,1])
def field(cv,p,t,k,dirx=1):       # the pull of a magnet, seen
    for i in range(6):
        u=((t*2.6+i/6)%1); R=60+250*u; al=230*k*(1-u)*min(1,u*6); c=mix(VIO,BLU,u)
        for w_,a_ in((15,.22),(6,1.)): q=stroke(c,w_*(1-.4*u),al*a_); cv.drawArc(skia.Rect.MakeLTRB(p[0]-R*.62,p[1]-R,p[0]+R*.62,p[1]+R),-58 if dirx>0 else 122,116,False,q)
    radial(cv,p[0],p[1],130,[C((255,255,255),220*k),C(VIO,120*k),C(VIO,0)],[0,.3,1])
def lines(cv,a,b,t,k,seed=3):      # field lines from hand to body
    for i in range(7):
        s=(i-3)/3.; h=s*260; ph=(t*3.2+i*.37)%1; path=skia.Path(); path.moveTo(*b); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; path.cubicTo(b[0]-(b[0]-a[0])*.2,b[1]+h,a[0]+(b[0]-a[0])*.2,a[1]+h,*a); c=mix(VIO,BLU,abs(s)); q=stroke(c,5.5,190*k); q.setPathEffect(skia.DashPathEffect.Make([70,46],116*ph*-1 if 0 else 116*(1-ph))); cv.drawPath(path,stroke(c,14,34*k)); cv.drawPath(path,q)
def trail(cv,F_,t,n,col,w0,a0=150,back=.085):
    ps=[jp(F_,max(0,t-back*i/8),n) for i in range(9)]; L=sum(math.hypot(ps[i][0]-ps[i+1][0],ps[i][1]-ps[i+1][1]) for i in range(8)); k=clamp((L-70)/170)
    if k<=0: return
    pts=[ps[0]]
    for i in range(1,9):
        if math.hypot(ps[i][0]-pts[-1][0],ps[i][1]-pts[-1][1])>3: pts.append(ps[i])
    if len(pts)<3: return
    n_=len(pts); L_,R_=[],[]
    for i,q in enumerate(pts):
        u=pts[max(0,i-1)]; v=pts[min(n_-1,i+1)]; dx,dy=u[0]-v[0],u[1]-v[1]; m=math.hypot(dx,dy) or 1; wd=w0*.5*(1-i/(n_-1))**.7; L_.append((q[0]-dy/m*wd,q[1]+dx/m*wd)); R_.append((q[0]+dy/m*wd,q[1]-dx/m*wd))
    path=skia.Path(); path.moveTo(*L_[0]); 
    for i in range(1,n_-1): path.quadTo(*L_[i],(L_[i][0]+L_[i+1][0])/2,(L_[i][1]+L_[i+1][1])/2)
    path.lineTo(*pts[-1])
    for i in range(n_-2,0,-1): path.quadTo(*R_[i],(R_[i][0]+R_[i-1][0])/2,(R_[i][1]+R_[i-1][1])/2)
    path.lineTo(*R_[0]); path.close(); p=skia.Paint(AntiAlias=True); c0,c1=pts[0],pts[-1]; p.setShader(skia.GradientShader.MakeRadial(skia.Point(*c0),max(40,max(math.hypot(q[0]-c0[0],q[1]-c0[1]) for q in pts)),[C(col,min(255,a0*k*1.25)),C(col,a0*k*.5),C(col,0)],[0,.5,1])); cv.drawPath(path,p); cv.drawCircle(*c0,w0*.5,fill(col,a0*k*.8))
def ring(cv,p,d,R,c,w,life=.35):
    u=d/life
    if 0<=u<1: r=R*(1-(1-u)**3); cv.drawCircle(*p,r,stroke(c,w*(1-u)+1,220*(1-u)))
def bar(cv,x0,x1,y,v,g,c,rev,bend):
    L=x1-x0; n=40; pts=[]; x,yy=(x1,y) if rev else (x0,y); s=-1 if rev else 1
    for i in range(n+1): pts.append((x,yy)); a=bend*(i/n)**1.3; x+=s*math.cos(a)*L/n; yy+=math.sin(a)*L/n
    def seg(u0,u1,w,col,dy=0,sh=None):
        i0,i1=u0*n,u1*n; q=[]; 
        for i in np.linspace(i0,i1,30): k=min(n-1,int(i)); f=i-k; q.append((pts[k][0]+(pts[k+1][0]-pts[k][0])*f,pts[k][1]+(pts[k+1][1]-pts[k][1])*f+dy))
        p=skia.Paint(AntiAlias=True,Color=C(col) if sh is None else C(col,sh)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); cv.drawPath(path_of(q),p)
    seg(0,1,54,(16,18,28)); seg(.008,.992,47,(74,82,108)); seg(.012,.988,42,(38,43,60),2); seg(.022,.978,31,(9,10,15)); o=lambda q:.026+q*.948
    # empties toward the middle of the screen
    if g>v: seg(o(0),o(g),25,(255,255,255))
    seg(o(0),o(v),25,mix(c,(0,0,0),.25)); seg(o(0),o(v),21,c); seg(o(0)+.008,o(v)-.008 if v>.05 else o(v),6,(255,255,255),-6,120)
