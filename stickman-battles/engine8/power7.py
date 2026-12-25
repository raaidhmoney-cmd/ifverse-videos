# powers: SAMURAI = blue lightning, SPARTAN = golden fire.  All pure functions of time.
FC=((120,24,6),(255,92,12),(255,186,32),(255,250,214)); LC=((14,30,120),(34,96,255),(92,196,255),(240,252,255))
def nz1(x,s=0):
    i=math.floor(x); f=x-i; f=f*f*(3-2*f); h=lambda k:((math.sin((k+s*57.3)*127.1)*43758.5453)%1); return h(i)+(h(i+1)-h(i))*f
BUF=[None]
def grp(): BUF[0]=[]
def flush(w):        # flames that belong together melt into one fire
    B_,BUF[0]=BUF[0],None
    for k in range(4):
        for pa,c,a_ in B_[k::4]: w.drawPath(pa,fill(c,a_))
def tongue(w,p,ang,L,W_,s,t,C_=FC,al=1.):          # one flame: a wavy tear drop, four colours
    if L<3 or al<=.02: return
    ca,sa=math.cos(ang),math.sin(ang)
    for k,(sl,sw) in enumerate(((1.10,1.25),(1.,1.),(.70,.66),(.40,.34))):
        l,wd=L*sl,W_*sw; A_,B_=[],[]
        for i in range(9):
            u=i/8; sway=(nz1(t*7-u*2.2,s)-.5)*wd*1.5*u; r_=wd*.5*math.sin(math.pi*min(1,(u*.82+.18)))**.8*(1-u)**.55*1.35; x=l*u-wd*.12
            A_.append((p[0]+ca*x-sa*(sway+r_),p[1]+sa*x+ca*(sway+r_))); B_.append((p[0]+ca*x-sa*(sway-r_),p[1]+sa*x+ca*(sway-r_)))
        pa=skia.Path(); pa.moveTo(*A_[0]); q=A_+B_[::-1]
        for i in range(1,len(q)): m=((q[i-1][0]+q[i][0])/2,(q[i-1][1]+q[i][1])/2); pa.quadTo(*q[i-1],*m)
        pa.close(); (BUF[0].append((pa,C_[k],(235,245,250,255)[k]*al)) if BUF[0] is not None else w.drawPath(pa,fill(C_[k],(235,245,250,255)[k]*al)))
def glow(w,p,r,c,a=160): radial(w,p[0],p[1],max(1,r),[C(c,a),C(c,a*.45),C(c,0)],[0,.45,1])
def blaze(w,a,b,W_,s,t,n=9,C_=FC,al=1.,up=-1.57,lean=0.):        # fire along a line
    L=math.dist(a,b); 
    grp()
    for i in range(n):
        u=(i+.5)/n; ph=(t*3.1+nz1(i*3.7,s))%1; p=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u); k=.55+.45*math.sin(math.pi*ph); tongue(w,p,up+lean+(nz1(i*1.9+t*2,s)-.5)*.7,W_*(1.5+1.3*nz1(i*2.3+t*5,s))*k,W_*(.75+.4*nz1(i,s+3)),s+i,t,C_,al)
    flush(w)
def bolt7(w,a,b,s,W_=12,amp=.12,al=1.,br=3,C_=LC,n=11):      # comic lightning with a dark edge
    if al<=.02: return
    r=rnd(int(s)); L=math.dist(a,b); nx,ny=-(b[1]-a[1])/(L or 1),(b[0]-a[0])/(L or 1); P_=[]
    for i in range(n+1): u=i/n; o=0 if i in(0,n) else r.uniform(-1,1)*L*amp; P_.append((a[0]+(b[0]-a[0])*u+nx*o,a[1]+(b[1]-a[1])*u+ny*o))
    Q=[(P_,W_)]
    for _ in range(br):
        i=r.randrange(1,n); q=[P_[i]]; an=math.atan2(b[1]-a[1],b[0]-a[0])+r.uniform(-1.1,1.1); l=L*r.uniform(.10,.26)
        for j in range(4): q.append((q[-1][0]+math.cos(an+r.uniform(-.5,.5))*l/4,q[-1][1]+math.sin(an+r.uniform(-.5,.5))*l/4))
        Q.append((q,W_*.5))
    for c,k,a_ in((C_[1],3.2,60),(C_[0],1.75,235),(C_[1],1.25,255),(C_[2],.8,255),(C_[3],.36,255)):
        for q,wd in Q: w.drawPath(path_of(q),stroke(c,max(1.2,wd*k),a_*al))
def crawl(w,a,b,s,t,W_=6,al=1.,n=2):       # small sparks running over a blade
    for i in range(n):
        u=nz1(math.floor(t*22)+i*7,s)*.7; v=u+.18+.2*nz1(math.floor(t*22)+i*3,s+1); f=lambda q:(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q); bolt7(w,f(u),f(min(1,v)),int(t*22)*31+i+s*7,W_,.28,al,1,n=5)
def crescent(w,p,ang,R,k=1.,al=1.,C_=LC):       # a flying cut
    w.save(); w.translate(*p); w.rotate(math.degrees(ang))
    for j,(o,c,a_) in enumerate(((1.12,C_[0],230),(1.,C_[1],255),(.86,C_[2],255),(.66,C_[3],255))):
        pa=skia.Path(); r_=R*o; pa.moveTo(-r_*.55,-r_); pa.cubicTo(r_*.55,-r_*.72,r_*.55,r_*.72,-r_*.55,r_); pa.cubicTo(r_*.08*(1+j*.5),r_*.55,r_*.08*(1+j*.5),-r_*.55,-r_*.55,-r_); pa.close(); w.drawPath(pa,fill(c,a_*al))
    for i in range(5): y=(i-2)*R*.33; w.drawLine(-R*.35-abs(i-2)*R*.1,y,-R*(1.1+.35*((i*37)%5)/5),y,stroke(C_[1],7,130*al))
    w.restore()
def blob(cx,cy,r_,s,n=44): return path_of([(cx+math.cos(v)*r_*(.86+.28*nz1(v*2.1,s)),cy+math.sin(v)*r_*(.86+.28*nz1(v*2.1+7,s))) for v in np.linspace(0,6.283,n+1)[:-1]],True)
def blast(w,p,d,R,s,C_=FC,life=.55):          # fire bursts into boiling clouds, lightning into a jagged star
    if d<0 or d>life: return
    u=d/life; r=rnd(int(s)); g=1-(1-min(1,d/.12))**3; q3=lambda e:1-(1-u)**e
    glow(w,p,R*2.2,C_[1],190*(1-u))
    if C_ is FC:
        BL_=[(r.uniform(0,6.283),r.uniform(.15,1.),r.uniform(.30,.62),r.random()) for _ in range(20)]
        for k,(c,q,cut) in enumerate(((C_[0],1.14,.80),((186,44,8),1.03,.78),(C_[1],.92,.74),(C_[2],.70,.60),(C_[3],.46,.40))):
            v=max(0,1-(u/cut)**1.7)
            if v<=0: continue
            for a_,e,z_,h in BL_: Q=R*e*(.45*g+.75*q3(2)); w.drawPath(blob(p[0]+math.cos(a_)*Q,p[1]+math.sin(a_)*Q-70*u*h,R*z_*q*g*(v**(.45+.5*h)),h*50+s),fill(c,255))
            w.drawPath(blob(p[0],p[1],R*.62*q*g*v**.6,s),fill(c,255))
        grp()
        for i in range(12): an=r.uniform(0,6.283); v=R*r.uniform(4.,9.5); X=p[0]+math.cos(an)*v*(1-math.exp(-5*d))/5*2.4; Y=p[1]+math.sin(an)*v*(1-math.exp(-5*d))/5*2.4+520*d*d; tongue(w,(X,min(Y,-3)),math.atan2(-math.sin(an)*(1-u)-u,-math.cos(an)),R*r.uniform(.3,.62)*(1-u),R*r.uniform(.12,.22)*(1-u),s+i+40,d*2,C_,1)
        flush(w)
    else:
        n=15; A_=[(i*6.283/n+r.uniform(-.13,.13),r.uniform(.75,1.)*(1.75 if i%3==0 else 1.05)) for i in range(n)]
        if u<.62:
            v=(1-u/.62)**.7
            for c,q in((C_[0],1.13),(C_[1],1.),(C_[2],.72),((255,255,255),.46)):
                P_=[]
                for i,(a_,l) in enumerate(A_): a2=(a_+A_[(i+1)%n][0]+(6.283 if i==n-1 else 0))/2; P_+=[(p[0]+math.cos(a_)*R*l*q*g*(.55+.45*v)*(1 if c!=(255,255,255) else .8),p[1]+math.sin(a_)*R*l*q*g*(.55+.45*v)*(1 if c!=(255,255,255) else .8)),(p[0]+math.cos(a2)*R*.46*q*g*v,p[1]+math.sin(a2)*R*.46*q*g*v)]
                w.drawPath(path_of(P_,True),fill(c,255*min(1,v*1.6)))
        for i in range(5):
            a_=r.uniform(0,6.283); l=R*r.uniform(1.5,2.5)*q3(3); st=R*1.1*u; bolt7(w,(p[0]+math.cos(a_)*st,p[1]+math.sin(a_)*st),(p[0]+math.cos(a_)*(l+st*.4),p[1]+math.sin(a_)*(l+st*.4)),int(s)*3+i+int(d*30)*17,5+R*.035*(1-u),.16,(1-u)**.6,1,n=7)
def wave(w,p,d,R,C_,life=.42,sy=1.,W_=34):
    if 0<=d<life:
        u=d/life; r_=R*(1-(1-u)**3); al=(1-u)
        for c,k,a_ in((C_[0],1.5,200),(C_[1],1.1,255),(C_[3],.42,255)): w.drawOval(skia.Rect.MakeLTRB(p[0]-r_,p[1]-r_*sy,p[0]+r_,p[1]+r_*sy),stroke(c,W_*k*(1-u)+1,a_*al))
def aura(w,F_,t,k,C_,s,big=1.):         # power rising from the body
    if k<=.02: return
    p=F_.at(t); hp=p[0]; gy=max(-14.,float(p[:,1].max())); glow(w,(hp[0],hp[1]-40),330*big*k,C_[1],70*k)
    J_=[('head',1.25),('neck',1.),('shL',1.),('shR',1.),('elL',.8),('elR',.8),('hip',1.1),('knL',.8),('knR',.8),('ftL',.9),('ftR',.9),('chest',1.2),('hip',1.3)]
    grp()
    for i,(n,g) in enumerate(J_):
        q=p[J[n]]; ph=(t*2.3+i*.37)%1; b=(q[0]+(nz1(i*5+t,s)-.5)*170*big**.5,q[1]+10); tongue(w,b,-1.57+(nz1(i+t*1.7,s)-.5)*.6,big*g*k*(120+130*nz1(i*2+t*4.5,s)),big*g*k*78,s+i,t,C_,.92)
    flush(w)
def ground(w,x,t,k,C_,s):          # loose stones lift off the floor
    if k<=.02: return
    r=rnd(int(s))
    for i in range(16):
        ph=(t*r.uniform(.7,1.3)+r.random())%1; X=x+r.uniform(-330,330); Y=-ph*r.uniform(160,430); z_=r.uniform(6,15)*(1-ph*.4)*k; w.save(); w.translate(X,Y); w.rotate(t*r.uniform(-300,300)); pa=path_of([(-z_,-z_*.6),(z_*.7,-z_),(z_,z_*.6),(-z_*.4,z_)],True); w.drawPath(pa,fill((96,92,104),255*min(1,(1-ph)*3))); w.drawPath(pa,stroke(C_[1],3,200*(1-ph))); w.restore()
def dragon(w,P_,W_,t,sc,C_=LC,al=1.,jaw=.5):       # P_ = spine, head first
    P_=dens(P_,26*sc); n=len(P_); H_=P_[0]; k_=min(n-1,3); an=math.atan2(H_[1]-P_[k_][1],H_[0]-P_[k_][0]); w.saveLayerAlpha(None,int(255*al))
    rad=lambda i:W_*sc*(.62+.38*min(1,i/6))*(1-(i/max(1,n))**2.2)**.8+2
    for i in range(1,n-1,2):       # fins of fire along the back
        a_=math.atan2(P_[i-1][1]-P_[i+1][1],P_[i-1][0]-P_[i+1][0]); up=a_-math.pi/2 if math.cos(a_)>=0 else a_+math.pi/2; q=P_[i]; tongue(w,(q[0]+math.cos(up)*rad(i)*.5,q[1]+math.sin(up)*rad(i)*.5),up+(1.0 if math.cos(a_)<0 else -1.0)*-.0+(math.pi+a_-up)*.32*0-(.55 if math.cos(a_)<0 else -.55)*-1,rad(i)*2.3,rad(i)*1.2,i,t,C_,1)
    for c,q in((C_[0],1.24),(C_[1],1.),):
        for i in range(n-1,-1,-1): w.drawCircle(*P_[i],rad(i)*q,fill(c))
    for i in range(n-1,-1,-1): a_=math.atan2(P_[max(0,i-1)][1]-P_[min(n-1,i+1)][1],P_[max(0,i-1)][0]-P_[min(n-1,i+1)][0]); dn=a_+math.pi/2 if math.cos(a_)>=0 else a_-math.pi/2; w.drawCircle(P_[i][0]+math.cos(dn)*rad(i)*.34,P_[i][1]+math.sin(dn)*rad(i)*.34,rad(i)*.52,fill(C_[2]))
    for i in range(2,n-1): a_=math.atan2(P_[i-1][1]-P_[i+1][1],P_[i-1][0]-P_[i+1][0])+math.pi/2; r_=rad(i)*.8; w.drawLine(P_[i][0]-math.cos(a_)*r_,P_[i][1]-math.sin(a_)*r_,P_[i][0]+math.cos(a_)*r_,P_[i][1]+math.sin(a_)*r_,stroke(C_[0],2.6*sc,90))
    w.save(); w.translate(*H_); w.rotate(math.degrees(an)); fl=1 if math.cos(an)>=0 else -1; w.scale(sc,sc*fl)
    grp()
    for i in range(7): tongue(w,(-34-(i%2)*14,-44+i*15),math.pi+(i-3)*.20,150+60*nz1(i*3+t*6,2),52,i,t,C_,1)
    flush(w)
    def pc(q,c,wd=9): pa=path_of(q,True); w.drawPath(pa,stroke(C_[0],wd)); w.drawPath(pa,fill(c))
    for q in([(-26,-50),(-74,-92),(-150,-118),(-96,-76),(-44,-30)],[(8,-56),(-28,-112),(-96,-158),(-60,-104),(-10,-40)]): pc(q,C_[3],8)
    j=.30+.42*jaw; R2=lambda x,y:((-20)+(x+20)*math.cos(j)-(y-14)*math.sin(j),14+(x+20)*math.sin(j)+(y-14)*math.cos(j))
    pc([R2(*v) for v in((-34,6),(20,10),(72,10),(112,2),(120,12),(98,34),(48,44),(-10,42))],C_[1])
    for x in(40,62,84,104): pc([R2(x-8,8),R2(x,-14),R2(x+8,6)],(255,255,255),4)
    pc([(-62,-30),(-34,-60),(12,-62),(46,-46),(84,-46),(120,-50),(152,-34),(156,-14),(140,-2),(96,-4),(52,4),(14,18),(-34,30),(-64,14)],C_[1])
    w.drawPath(path_of([(-50,-36),(-26,-52),(10,-54),(44,-38),(100,-40),(140,-34),(96,-24),(30,-20),(-20,-14)],True),fill(C_[2]))
    for x in(62,86,110,134): pc([(x-9,-4),(x+1,24),(x+10,-5)],(255,255,255),4)
    pc([(16,-34),(52,-22),(50,-12),(22,-16)],(255,240,120),6); w.drawCircle(40,-19,5,fill(C_[0])); w.drawCircle(134,-30,5,fill(C_[0]))
    for sg in(-1,1): pa=skia.Path(); pa.moveTo(134,-10); pa.cubicTo(150,30*sg+10,60,70*sg+30*math.sin(t*9),-60,96*sg+40*math.sin(t*7)); w.drawPath(pa,stroke(C_[0],9)); w.drawPath(pa,stroke(C_[2],4.5))
    w.restore(); w.restore()
def dome(w,p,R,t,k,C_=FC):
    if k<=.02: return
    rc=skia.Rect.MakeLTRB(p[0]-R,p[1]-R,p[0]+R,p[1]+R); q=skia.Paint(AntiAlias=True); q.setShader(skia.GradientShader.MakeRadial(skia.Point(*p),R,[C(C_[2],0),C(C_[2],40*k),C(C_[1],150*k)],[0,.72,1])); w.save(); w.clipRect(skia.Rect.MakeLTRB(p[0]-R*1.3,-3000,p[0]+R*1.3,0)); w.drawCircle(*p,R,q)
    for i in range(-5,6):
        for j in range(-5,6):
            X,Y=i*R*.24+(j%2)*R*.12,j*R*.21; d=math.hypot(X,Y)/R
            if d<.98: a_=k*(.15+.85*d*d)*(120+90*math.sin(t*9+i*1.3+j)); s_=R*.12*math.sqrt(1-d*d*.8); w.drawPath(path_of([(p[0]+X+math.cos(v*1.047+.52)*s_,p[1]+Y+math.sin(v*1.047+.52)*s_) for v in range(6)],True),stroke(C_[2],3.5,max(0,a_)))
    for c,wd,a_ in((C_[0],17,220),(C_[1],11,255),(C_[3],4,255)): w.drawCircle(*p,R,stroke(c,wd,a_*k))
    w.restore()
def sky(w,x,y1,s,W_=30,al=1.,h=1900): bolt7(w,(x+rnd(int(s)).uniform(-260,260),y1-h),(x,y1),s,W_,.07,al,6,n=16)
def beam(w,p,k,t,W_=120,C_=FC,h=2600):         # a pillar of light to the sky
    if k<=.02: return
    wd=W_*1.9*k; pt=skia.Paint(AntiAlias=True); c=C_[1]; pt.setShader(skia.GradientShader.MakeLinear([skia.Point(p[0]-wd,0),skia.Point(p[0]+wd,0)],[skia.Color(*c,0),skia.Color(*c,int(130*min(1,k*1.5))),skia.Color(*c,0)])); w.drawRect(skia.Rect.MakeLTRB(p[0]-wd,p[1]-h,p[0]+wd,0),pt)
    for c,q,a_ in((C_[0],1.18,190),(C_[1],1.,255),(C_[2],.66,255),(C_[3],.34,255)): wd=W_*q*k*(1+.06*math.sin(t*50)); w.drawRect(skia.Rect.MakeLTRB(p[0]-wd/2,p[1]-h,p[0]+wd/2,p[1]+(175 if h==2600 else 40)),fill(c,a_*min(1,k*1.5)))
    grp()
    for i in range(12): ph=(t*2.6+i/12)%1; tongue(w,(p[0]+(nz1(i,3)-.5)*W_*1.5*k,p[1]-ph*1500),-1.57,150*k,56*k,i,t,C_,1-ph)
    flush(w)
# ---- who is charged, and how much (0..1)
SAMP=[(0,.95),(.30,1.),(.7,.6),(2.3,.5),(3.2,1.),(3.5,.5),(4.1,.55),(5.5,.6),(5.78,1.),(6.1,.5),(9.0,.5),(12.5,.3),(16.9,.35),(17.9,1.),(18.3,1.),(18.9,.45),(19.55,.7),(20.2,.3),(22.4,.3),(23.2,.8),(23.6,.35),(25,.3),(28.9,.4),(29.7,.9),(32.6,.8),(33.7,1.),(34.31,.9),(34.4,0),(37.6,0),(39.0,.25),(40.3,.5),(40.7,1.),(42.3,1.)]
SPAP=[(0,.95),(.30,1.),(1.2,.8),(1.7,.4),(3.2,1.),(3.5,.8),(4.2,.3),(6.6,.5),(8.0,.45),(10.3,.6),(10.55,1.),(11.2,.35),(12.2,.6),(13.4,1.),(14.0,.7),(15.3,.6),(18.2,.4),(18.5,.15),(20.2,.25),(20.9,.9),(22.4,1.),(23.3,.4),(23.8,.1),(25.0,.25),(27.4,.4),(28.46,1.),(29.4,.6),(32.4,.55),(33.9,.9),(34.3,1.),(34.8,.6),(36.4,.7),(36.7,1.),(37.6,.8),(38.2,.35),(42.3,.5)]
def ks(t,K_): return float(np.interp(t,[a for a,_ in K_],[b for _,b in K_]))
CRSC=[(15.46,15.80),(16.14,16.40),(17.02,0)]            # cuts thrown through the air
def lin(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
RAIN=[(7.95+i*.052,rnd(i+400).uniform(-330,430)) for i in range(24)]          # lightning arrows from the sky
def pw_back(w,t,f):
    a,b=A.at(t),B.at(t); aura(w,A,t,ks(t,SPAP),FC,11,1.3); aura(w,B,t,ks(t,SAMP),LC,47,1.3)
    if 2.4<t<3.45: k=smooth(2.4,3.3,t); ground(w,(a[0,0]+b[0,0])/2,t,k,FC,5); [bolt7(w,(b[0,0]+rnd(int(t*20)+i).uniform(-200,200),0),(b[0,0]+rnd(int(t*20)+i+9).uniform(-240,240),-rnd(int(t*20)+i).uniform(300,900)),int(t*20)*9+i,9*k,.12,.9*k) for i in range(3)]
    if 17.2<t<18.24: k=smooth(17.2,18.1,t); ground(w,b[0,0],t,k,LC,8); [bolt7(w,(b[0,0]+rnd(int(t*18)+i).uniform(-260,260),0),(b[0,0]+rnd(int(t*18)+i+9).uniform(-300,300),-rnd(int(t*18)+i).uniform(400,1000)),int(t*18)*9+i,11*k,.12,.9*k) for i in range(4)]
    if 36.42<t<37.9: tp=swordA(t); q=(tp[0][0]+math.cos(math.radians(tp[1]))*150,tp[0][1]+math.sin(math.radians(tp[1]))*150); beam(w,q,smooth(36.5,36.62,t)*(1-smooth(37.5,37.85,t)),t,110)
    if 28.40<t<29.1:        # his brothers' power flows into the blade
        tp=swordA(t); q=(tp[0][0]+math.cos(math.radians(tp[1]))*110,tp[0][1]+math.sin(math.radians(tp[1]))*110); beam(w,q,smooth(28.44,28.54,t)*(1-smooth(28.8,29.1,t)),t,90)
    if 25.3<t<29.0:       # one after another his brothers catch fire
        x0=hx(A,26.); grp()
        for i,(dx,s_,_) in enumerate(GH):
            z=smooth(25.35+.13*((i*5)%len(GH)),25.75+.13*((i*5)%len(GH)),t)*(1-smooth(28.55,28.9,t))
            if z>.02: [tongue(w,(x0+dx+(l-2)*62*s_,-(60+(l*97)%300)*s_),-1.57+(nz1(i+l+t*2,5)-.5)*.5,(150+120*nz1(i*3+l+t*4,6))*z*s_,74*z*s_,i*5+l,t,FC,.9) for l in range(5)]
        flush(w)
    if 27.6<t<28.6:
        tp=swordA(max(t,28.3)); x0=hx(A,26.)
        for i,(dx,s_,_) in enumerate(GH):
            grp()
            for j in range(6):
                u=clamp((t-27.7-.035*i-.045*j)/.62)
                if 0<u<1: s0=(x0+dx,-330*s_); e=(tp[0][0]+10,tp[0][1]-60); m=((s0[0]+e[0])/2,min(s0[1],e[1])-330); q=((1-u)**2*s0[0]+2*u*(1-u)*m[0]+u*u*e[0],(1-u)**2*s0[1]+2*u*(1-u)*m[1]+u*u*e[1]); tongue(w,q,math.atan2(s0[1]-m[1],s0[0]-m[0])*(1-u)+2.2*u,90,42,i*7+j,t,FC,.95)
            flush(w)
    if t>40.95:
        k=smooth(40.95,41.75,t); X=HXF+60; N_=46; sp=[]
        for j in range(N_):
            u=j/(N_-1); th=-2.35+u*7.2; R=300-90*u; sp.append((X+math.cos(th)*R*1.35-60*(1-u)+20*math.sin(t*3+u*8),-620+math.sin(th)*R*1.02+u*330))
        m=int(N_*(1-k)); dragon(w,sp[m:] if m<N_-6 else sp[-6:],58,t,1.55,LC,min(1,k*14),.6+.4*math.sin(t*7))
    charge(w,t)
def charge(w,t):        # the last power: the three hundred run through him
    if not 33.86<t<35.0: return
    x0=hx(A,34.0); al=smooth(33.86,34.0,t)*(1-smooth(34.62,35.0,t))
    for i in range(9):
        r=rnd(i+70); st=x0-520-190*i*.55-r.uniform(0,120); X=st+(t-33.86)*r.uniform(1750,2150); s_=r.uniform(.98,1.22); p=samp(getc('09_01',-81)[0],.15+((t*1.6+i*.23)%.70)); c=w; c.save(); c.translate(X,-8-(i%3)*8); c.scale(s_,s_); c.saveLayerAlpha(None,int(235*al)); q=lambda n:(float(p[J[n],0]-p[0,0]),-float(p[J[n],1])); hp,nk,hd=q('hip'),q('neck'),q('head'); L=math.dist(nk,hd) or 1; hc=(nk[0]+(hd[0]-nk[0])/L*58,nk[1]+(hd[1]-nk[1])/L*58)
        grp()
        for j in range(7): tongue(c,(hp[0]-20-j*16,hp[1]+60-j*52),math.pi-.25+.1*j,190+40*nz1(j+t*6,i),86,i*9+j,t,FC,.85)
        flush(c)
        for wd,cl_ in((1.28,FC[0]),(1.,FC[1]),(.62,FC[2])):
            for l,w_ in(([hp,nk],54),([hp,q('knL'),q('ftL'),q('toL')],36),([hp,q('knR'),q('ftR'),q('toR')],36),([nk,(nk[0]+60,nk[1]+70),(nk[0]+130,nk[1]+30)],30)): c.drawPath(path_of(l),stroke(cl_,w_*wd))
            c.drawCircle(*hc,54*(.5+.5*wd),fill(cl_))
        [c.drawLine(hc[0]+math.cos(a_)*50,hc[1]+math.sin(a_)*50,hc[0]+math.cos(a_)*104,hc[1]+math.sin(a_)*104,stroke(FC[1] if j%2 else (214,30,14),19)) for j,a_ in enumerate(np.linspace(-3.5,-.6,11))]
        c.drawLine(nk[0]-150,nk[1]+110,nk[0]+430,nk[1]-10,stroke(FC[0],19)); c.drawLine(nk[0]-150,nk[1]+110,nk[0]+430,nk[1]-10,stroke(FC[2],10)); sc_=(nk[0]+118,nk[1]+84); c.drawOval(skia.Rect.MakeLTRB(sc_[0]-92,sc_[1]-140,sc_[0]+92,sc_[1]+140),fill(FC[1])); c.drawOval(skia.Rect.MakeLTRB(sc_[0]-84,sc_[1]-132,sc_[0]+84,sc_[1]+132),stroke(FC[2],12)); c.drawPath(path_of([(sc_[0]-40,sc_[1]+70),(sc_[0],sc_[1]-74),(sc_[0]+40,sc_[1]+70)]),stroke(FC[3],16)); c.restore(); c.restore()
def spirit(w,t):          # a shield as tall as the sky, behind the real one
    if not 33.95<t<34.75: return
    k=ease(clamp((t-33.95)/.22),'back')*(1-smooth(34.5,34.75,t)); s0=shc(t)[0]; R=330*k+4; p=(s0[0]+40,s0[1]-40); al=.92*(1-smooth(34.5,34.75,t))
    glow(w,p,R*1.7,FC[1],150*al)
    grp()
    for i in range(22): an=i*.2856+.12*math.sin(i*4); tongue(w,(p[0]+math.cos(an)*R*.6,p[1]+math.sin(an)*R*.96),an+(-1.57-an+6.283*round((an+1.57)/6.283))*.5,R*.62*(.7+.6*nz1(i+t*5,4)),R*.34,i,t,FC,al)
    flush(w)
    for c,q in((FC[0],1.06),(FC[1],1.),(FC[2],.88),(FC[1],.82)): w.drawOval(skia.Rect.MakeLTRB(p[0]-R*.62*q,p[1]-R*q,p[0]+R*.62*q,p[1]+R*q),fill(c,235*al))
    w.drawPath(path_of([(p[0]-R*.30,p[1]+R*.5),(p[0],p[1]-R*.55),(p[0]+R*.30,p[1]+R*.5)]),stroke(FC[3],R*.13,255*al))
def pw_front(w,t,f):
    kb,ka=ks(t,SAMP),ks(t,SPAP); fa=lambda u:FA(t)(u)
    # ---- weapons that burn
    armed=(t<3.6 or 12.5<t<FLY)
    if armed: a_,b_=fa(60),fa(290); [w.drawLine(*a_,*b_,stroke(c,wd,al*min(1,.35+kb))) for c,wd,al in((LC[1],44,60),(LC[2],24,90))]; crawl(w,a_,b_,3,t,5+6*kb,min(1,.4+kb),3)
    if t<18.22 and not 3.9<t<11.9: tp=spt(t,602); blaze(w,spt(t,520),tp,26+22*ka,21,t,6,FC,min(1,.45+ka),math.pi+math.radians(spearst(t)[0]) if any(th-.2<t<th+.12 for th,_ in THR) else -1.57)
    elif 20.3<t<23.32: blaze(w,spt(t,-340),spt(t,-424),26+26*ka,22,t,7,FC,min(1,.3+ka))
    if t>=28.42 and t<38.4:
        g,an=swordA(t); q=lambda u:(g[0]+math.cos(math.radians(an))*u,g[1]+math.sin(math.radians(an))*u); blaze(w,q(40),q(200),26+18*ka,23,t,8,FC,min(1,.4+ka))
    # ---- fire lances
    for th,h in THR:
        d=t-th+.05
        if 0<=d<.34 and th in(1.27,13.47,16.46,22.42):
            sg=1 if th<18.3 else -1; tip=spt(t,602 if sg>0 else -424); an=math.atan2(tip[1]-gripA(t)[1],tip[0]-gripA(t)[0]); k=1-d/.34
            grp()
            for i in range(9): u=i/8; q=(tip[0]-math.cos(an)*430*u,tip[1]-math.sin(an)*430*u); tongue(w,q,an+math.pi+(nz1(i+t*9,2)-.5)*.5,(260*(1-u*.4))*k,(92*(1-u*.5))*k,i+int(th),t,FC,.95*k**.4)
            flush(w)
    # ---- blade against shaft: the two powers push
    if 2.42<t<3.5:
        kp=spt(t,235); k=smooth(2.42,3.35,t); glow(w,kp,190+230*k,LC[1],150); glow(w,kp,120+170*k,FC[2],190)
        for i in range(9): an=-1.57+(i-4)*.36; tongue(w,kp,an+(nz1(i+t*6,1)-.5)*.5,(110+190*k)*(.6+.7*nz1(i*3+t*7,2)),50+26*k,i,t,LC if i>4 else FC,.95)
        for i in range(4): r=rnd(int(t*24)*5+i); an=r.uniform(0,6.28); bolt7(w,kp,(kp[0]+math.cos(an)*(200+260*k),kp[1]+math.sin(an)*(200+260*k)),int(t*24)*7+i,7+9*k,.14,1)
        w.drawCircle(*kp,(34+34*k)*(1+.12*math.sin(t*80)),fill((255,255,255)))
    if 3.42<t<4.0: wave(w,shpt(3.46,60,0),t-3.46,560,FC,.45,1.,54); blast(w,shpt(3.46,70,0),t-3.46,150,31,FC,.45)
    # ---- arrows of lightning
    for i,(t0,t1_) in enumerate(FL):
        if t0-.36<t<t0 : h,q,dr,ar=bowst(t); k=smooth(t0-.36,t0,t); glow(w,(h[0]-40,h[1]),(120+90*(i==1))*k,LC[1],210); w.drawCircle(h[0]-54,h[1],(15+14*(i==1))*k,fill(LC[3])); crawl(w,(h[0]-70,h[1]),(h[0]+130,h[1]),i,t,7,k,3)
        if t0<=t<t1_:
            p,an=arrp(i,t); an_=math.radians(an); big=2.1 if i==1 else 1.; f_=lambda u,v=0:(p[0]-math.cos(an_)*u-math.sin(an_)*v,p[1]-math.sin(an_)*u+math.cos(an_)*v); glow(w,f_(10),150*big,LC[1],200)
            if i!=1:
                grp()
                for j in range(5): tongue(w,f_(60+j*34),an_+math.pi+(nz1(j+t*9,i)-.5)*.35,120-6*j,46-3*j,j+i*9,t,LC,.95)
                flush(w); crawl(w,f_(-10),f_(320),i+5,t,8,1,3)
            else:
                gr=smooth(t0,t0+.16,t); Ln=int(4+24*gr); sp=[f_(-70+j*34,(26+j*5)*math.sin(j*.42-t*15)*min(1,j/4)) for j in range(Ln)]; dragon(w,sp,50,t,1.12,LC,1.,.5+.5*math.sin(t*16))
            if i==1:
                for j in range(3): bolt7(w,f_(20),f_(rnd(int(t*20)+j).uniform(120,360),rnd(int(t*20)+j+5).uniform(-260,260)),int(t*20)*11+j,8,.16,1)
        blast(w,shpt(max(t,t1_),30+STK[i][0]*.5,STK[i][1]),t-t1_,(86 if i!=1 else 190),60+i,LC,.38 if i!=1 else .6)
    if 7.7<t<9.7:
        x0=hx(A,8.6); k=smooth(7.75,7.92,t)*(1-smooth(9.3,9.6,t)); dome(w,(x0+30,-250),392,t,k)
        for i,(ti,dx) in enumerate(RAIN):
            X=x0+30+dx; R=392; yy=-250-math.sqrt(max(0,R*R-dx*dx)) if abs(dx)<R else -6; d=t-ti
            if -.16<d<0: u=1+d/.16; y=yy-1500*(1-u); w.drawLine(X-26,y-190,X,y,stroke(LC[0],19)); w.drawLine(X-26,y-190,X,y,stroke(LC[1],13)); w.drawLine(X-22,y-160,X,y,stroke(LC[3],5))
            blast(w,(X,yy),d,74,200+i,LC,.30)
    # ---- the shield blows it all away
    if 10.5<t<11.2: p=shpt(10.55,40,0); wave(w,p,t-10.55,720,FC,.5,1.,60); wave(w,p,t-10.66,520,FC,.45,1.,30); blast(w,p,t-10.55,170,77,FC,.42)
    if 12.0<t<13.6:        # he runs on fire
        for i in range(15):
            t0=12.02+i*.09
            if t0<t<t0+.6: d=(t-t0)/.6; tongue(w,(hx(A,t0)-40,-2),-1.57-.3,150*(1-d),66*(1-d),i,t,FC,1)
    # ---- cuts that fly
    for c0,c1 in CRSC[:2]:
        if c0<=t<c1: u=(t-c0)/(c1-c0); s0=bl(c0,215); e=shpt(c1,70,-20); crescent(w,lin(s0,e,u),math.pi+.05,150+40*u,al=1); 
        blast(w,shpt(max(t,c1),60,-20),t-c1,120,int(c1*10),LC,.36)
    for ti in(18.22,23.32): 
        if ti-.13<t<ti+.16: n_=(f-VT(ti))//2; sky(w,bl(ti,200)[0],bl(ti,200)[1],900+n_,44 if ti<20 else 30,1.-max(0,(t-ti)/.16))
        blast(w,bl(ti,200),t-ti,250 if ti<20 else 170,int(ti),LC,.6)
    # ---- the wheel of fire
    if 20.32<t<21.62:
        g=gripA(t); k=smooth(20.32,20.6,t)*(1-smooth(21.45,21.62,t)); a0=math.radians(spearst(t)[0])
        for sg,RR in((math.pi,400),(0,215)):
            grp()
            for i in range(13): an=a0+sg+i*.13; tongue(w,(g[0]+math.cos(an)*RR,g[1]+math.sin(an)*RR),an+1.57+.25,(150-7*i)*k,(80-4*i)*k,i,t,FC,1.)
            flush(w)
        wave(w,g,(t*2.4)%1*.42,430,FC,.42,1.,16*k)
    blast(w,spt(22.42,-415),t-22.42,240,91,FC,.6); wave(w,spt(22.42,-415),t-22.42,520,FC,.45,1.,44)
    # ---- sword fight: every meeting is an explosion of both
    for i,ti in enumerate((.33,19.60,30.05,30.88,31.52,32.23,33.24,33.74)):
        p=bl(ti,215); blast(w,p,t-ti,(150,150,150,170,170,190,200,230)[i],300+i,LC if i%2==0 else FC,.42); blast(w,(p[0]-26,p[1]+22),t-ti-.03,(110,100,110,120,120,130,140,150)[i],340+i,FC if i%2==0 else LC,.40)
        if ti>29 or i==0:
            if ti<t<ti+.24: u=(t-ti)/.24; crescent(w,(p[0]-120-330*u,p[1]+40+90*u),math.pi-.28,120+70*u,al=(1-u)**.6)
            if 0<=t-ti<.12: [bolt7(w,p,(p[0]+math.cos(v)*430,p[1]+math.sin(v)*430),int(ti*10)+j+(f//2)*13,13,.14,1) for j,v in enumerate((-2.6,-1.4,-.3,.7))]
    if 33.34<t<33.76: k=smooth(33.34,33.7,t); sky(w,fa(285)[0],fa(285)[1],int(t*24)+50,18*k,k)
    # ---- the finisher
    spirit(w,t)
    p=shpt(34.31,70,-10); blast(w,p,t-34.31,430,501,FC,.8); wave(w,p,t-34.33,980,FC,.55,1.,86); wave(w,p,t-34.46,700,FC,.5,1.,40)
    if 34.95<t<35.7: X=hx(B,35.); wave(w,(X,-4),t-34.95,560,FC,.55,.12,40); [tongue(w,(X+(i-6)*62,-4),-1.57,190*(1-(t-34.95)/.75)*(.5+nz1(i+t*4,3)),84*(1-(t-34.95)/.75),i,t,FC,1) for i in range(13)]
    # ---- the storm that brings his horse
    if 37.3<t<42.3:
        for i,ti in enumerate((37.72,38.06,38.40,38.72,39.05,39.42,40.62,40.70)):
            d=t-ti
            if 0<=d<.20: X=(XB+1200,XB+760,XB+980,XB+420,XB+620,XB-140,HXF-60,HXF+160)[i]; sky(w,X,-4,700+i+(int(d*60)//4)*31,24 if i<6 else 40,1-d/.2); 
            blast(w,((XB+1200,XB+760,XB+980,XB+420,XB+620,XB-140,HXF-60,HXF+160)[i],-10),d,110 if i<6 else 200,720+i,LC,.4)
        X=horx(t)
        for i in range(12):        # blue fire in its wake
            t0=37.95+i*.12
            if t0<t<t0+.62 and t0<39.35: d=(t-t0)/.62; tongue(w,(horx(t0)+120,-3),-1.57+.5,210*(1-d),88*(1-d),i,t,LC,1)
    if t>40.95:         # the last arrow
        h=(P2(B,t,'chest')[0]-196,P2(B,t,'chest')[1]+4); k=smooth(41.0,42.1,t); p=(h[0]-52,h[1]); glow(w,p,150+330*k,LC[1],220); 
        for i in range(12): an=i*.5236+t*2; R=(260-170*((t*2.2+i*.37)%1))*(.6+.7*k); tongue(w,(p[0]+math.cos(an)*R,p[1]+math.sin(an)*R),an+math.pi,90*k+20,34*k+8,i,t,LC,.9)
        for i in range(5): r=rnd(int(t*24)*5+i); an=r.uniform(0,6.28); bolt7(w,p,(p[0]+math.cos(an)*(160+300*k),p[1]+math.sin(an)*(160+300*k)),int(t*24)*7+i,6+10*k,.15,k)
        w.drawCircle(*p,(16+30*k)*(1+.1*math.sin(t*70)),fill(LC[1])); w.drawCircle(*p,(11+24*k)*(1+.1*math.sin(t*70)),fill((255,255,255)))
def pw_lights(t):
    o=[]; b=B.at(t)[J['chest']]; a=A.at(t)[J['chest']]; ka,kb=ks(t,SPAP),ks(t,SAMP)
    o.append((float(a[0])-120,float(a[1])-60,170,1.0*ka,.45*ka,.08*ka,150)); o.append((float(b[0])+120,float(b[1])-60,170,.10*kb,.38*kb,1.15*kb,150))
    if 2.42<t<3.5: p=spt(t,235); k=smooth(2.42,3.3,t); o.append((p[0],p[1],120,1.2*k,1.1*k,1.2*k,190))
    if t>41: k=smooth(41,42,t); p=P2(B,t,'chest'); o.append((p[0]-250,p[1],110,.4*k,.9*k,1.8*k,240))
    return o
