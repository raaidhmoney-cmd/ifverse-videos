# powers: VIKING = ice, KNIGHT = crimson fire.  All pure functions of time.
FC=((92,2,22),(236,18,48),(255,104,84),(255,240,214)); LC=((10,52,96),(16,150,216),(120,226,250),(244,254,255))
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
    glow(w,p,R*2.2,C_[1],95*(1-u))
    if C_ is FC:
        BL_=[(r.uniform(0,6.283),r.uniform(.15,1.),r.uniform(.30,.62),r.random()) for _ in range(20)]
        for k,(c,q,cut) in enumerate(((C_[0],1.14,.80),((170,8,34),1.03,.78),(C_[1],.92,.74),(C_[2],.70,.60),(C_[3],.46,.40))):
            v=max(0,1-(u/cut)**1.7)
            if v<=0 or u>.725: continue       # no dark drops left over: they would look like blood
            for a_,e,z_,h in BL_: Q=R*e*(.45*g+.75*q3(2)); w.drawPath(blob(p[0]+math.cos(a_)*Q,p[1]+math.sin(a_)*Q-70*u*h,R*z_*q*g*(v**(.45+.5*h)),h*50+s),fill(c,255))
            w.drawPath(blob(p[0],p[1],R*.62*q*g*v**.6,s),fill(c,255))
        grp()
        for i in range(12): an=r.uniform(0,6.283); v=R*r.uniform(4.,9.5); X=p[0]+math.cos(an)*v*(1-math.exp(-5*d))/5*2.4; Y=p[1]+math.sin(an)*v*(1-math.exp(-5*d))/5*2.4+520*d*d; tongue(w,(X,min(Y,-3)),math.atan2(-math.sin(an)*(1-u)-u,-math.cos(an)),R*r.uniform(.3,.62)*(1-u),R*r.uniform(.12,.22)*(1-u),s+i+40,d*2,C_,1)
        flush(w)
    else: iceblast(w,p,d,R,s)
def wave(w,p,d,R,C_,life=.42,sy=1.,W_=34):
    if .034<=d<life:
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

def shard(w,p,ang,L,W_,al=1.,sh=0):          # a crystal: dark edge, bright side, shadow side
    if L<4 or al<=.02: return
    ca,sa=math.cos(ang),math.sin(ang); f=lambda u,v:(p[0]+ca*u-sa*v,p[1]+sa*u+ca*v); a,b,c,d,e=f(-L*.10,0),f(L*.30,-W_*.5),f(L,0),f(L*.38,W_*.5),f(L*.34,W_*.06)
    q=path_of([a,b,c,d],True); st=stroke(LC[0],max(3.,min(9.,W_*.12)),255*al); st.setStrokeJoin(skia.Paint.kMiter_Join); w.drawPath(q,st); w.drawPath(path_of([a,b,c,e],True),fill((214,248,255),255*al)); w.drawPath(path_of([a,e,c,d],True),fill((74,190,236),255*al)); w.drawPath(path_of([f(L*.10,-W_*.10),f(L*.32,-W_*.34),f(L*.72,-W_*.12)],True),fill((255,255,255),255*al))
def iceblast(w,p,d,R,s,life=.6):
    if d<0 or d>life: return
    u=d/life; r=rnd(int(s)); g=1-(1-min(1,d/.10))**3; glow(w,p,R*2.1,LC[1],95*(1-u))
    for i in range(14): a_=r.uniform(0,6.283); q=R*(.5+1.5*(1-(1-u)**3))*r.uniform(.5,1.1); w.drawCircle(p[0]+math.cos(a_)*q,p[1]+math.sin(a_)*q,R*r.uniform(.16,.36)*(1-u)**.8,fill((226,246,255),210*(1-u)))
    if u<.55:
        k=(1-u/.55)**.55
        for i in range(13): an=i*.4833+r.uniform(-.16,.16); shard(w,(p[0]+math.cos(an)*R*.10,p[1]+math.sin(an)*R*.10),an,R*(1.55 if i%3==0 else 1.0)*r.uniform(.85,1.15)*g*(.5+.5*k),R*.34*k)
        w.drawCircle(*p,R*.34*g*k,fill((255,255,255)))
    for i in range(16): an=r.uniform(0,6.283); v=R*r.uniform(4.,11.); X=p[0]+math.cos(an)*v*(1-math.exp(-4*d))/4*2.; Y=p[1]+math.sin(an)*v*(1-math.exp(-4*d))/4*2.+900*d*d; shard(w,(X,min(-2,Y) if p[1]<0 else Y),an+r.uniform(-9,9)*d,R*r.uniform(.16,.42)*(1-u*u),R*r.uniform(.07,.15)*(1-u*u))
def spikes(w,x0,x1,t0,t,H_=230,s=1,dur=.42,hold=.75):      # a row of ice spears runs over the floor
    n=int(abs(x1-x0)/46); sg=1 if x1>x0 else -1; r=rnd(s); w.save(); w.clipRect(skia.Rect.MakeLTRB(-9000,-4000,9000,4))
    for i in range(n):
        u=i/n; ti=t0+dur*u; h=H_*(.55+.75*u)*r.uniform(.6,1.25); wd=r.uniform(52,92); le=r.uniform(-.24,.24)+sg*.22; d=t-ti
        if d<=0: continue
        k=min(1,d/.07); k=k*(1.12-.12*min(1,d/.16)); bk=d-hold
        if bk<0: shard(w,(x0+sg*46*i-math.sin(le)*h*k*.26,h*k*.26),-1.57+le,h*k*1.26,wd)
        elif bk<.5:
            for q in range(3): shard(w,(x0+sg*46*i+(q-1)*60*bk*3,min(0,-h*(.2+.3*q)-260*bk+1700*bk*bk)),-1.57+le+bk*7*(q-1),h*.36*(1-bk*1.6),wd*.6*(1-bk*1.6))
    w.restore()
def column(w,x,h,wd,t,s,al=1.,cut=None):          # a pillar of ice you can stand on
    if h<4: return
    r=rnd(s); pts=[(-wd*.62,0),(-wd*.54,-h*.34),(-wd*.60,-h*.62),(-wd*.5,-h+20),(-wd*.44,-h),(wd*.44,-h),(wd*.5,-h+18),(wd*.56,-h*.55),(wd*.52,-h*.25),(wd*.64,0)]; w.save(); w.translate(x,0)
    q=stroke(LC[0],10); q.setStrokeJoin(skia.Paint.kMiter_Join); pa=path_of(pts,True); w.drawPath(pa,q); w.drawPath(pa,fill((112,210,244))); w.drawPath(path_of([(-wd*.62,0),(-wd*.54,-h*.34),(-wd*.60,-h*.62),(-wd*.5,-h+20),(-wd*.44,-h),(-wd*.10,-h),(-wd*.16,-h*.5),(-wd*.06,0)],True),fill((198,242,255))); w.drawPath(path_of([(wd*.22,-h+6),(wd*.44,-h),(wd*.5,-h+18),(wd*.56,-h*.55),(wd*.52,-h*.25),(wd*.64,0),(wd*.30,0),(wd*.26,-h*.5)],True),fill((44,158,218)))
    for i in range(5): y=-h*r.uniform(.08,.92); a=r.uniform(-.4,.34)*wd; w.drawPath(path_of([(a,y),(a+wd*.12,y-26),(a+wd*.05,y-62)]),stroke((255,255,255),5,220))
    w.drawLine(-wd*.30,-h*.12,-wd*.34,-h*.78,stroke((255,255,255),9,230)); w.drawOval(skia.Rect.MakeLTRB(-wd*.5,-h-13,wd*.5,-h+13),fill(LC[0])); w.drawOval(skia.Rect.MakeLTRB(-wd*.47,-h-10,wd*.47,-h+9),fill((236,252,255))); w.restore()
    for i in range(4): sg=(-1,1,-1,1)[i]; shard(w,(x+sg*wd*(.34+.10*i),-6),-1.57+sg*(.30+.12*i),min(h*.5,120+40*r.random()),46)
def silh(M_,t):
    P_,g,an,r=M_.rig(t); q=lambda n:(float(P_[J[n],0]),float(P_[J[n],1])); up=(q('head')[0]-q('neck')[0],q('head')[1]-q('neck')[1]); L=math.hypot(*up) or 1; hc=(q('neck')[0]+up[0]/L*62,q('neck')[1]+up[1]/L*62); return [([q('hip'),q('chest'),q('neck')],62)]+[([q('neck'),q('el'+s),q('ha'+s)],36) for s in'LR']+[([q('hip'),q('kn'+s),q('ft'+s),q('to'+s)],42) for s in'LR'],hc,g,math.radians(an)
def ghost(w,M_,t,C_,al,wl=250):
    if al<=.02: return
    L_,hc,g,an=silh(M_,t); w.saveLayerAlpha(None,int(255*al))
    for c,k in((C_[0],1.25),(C_[1],1.),(C_[2],.5)):
        for l,wd in L_: q=stroke(c,wd*k); q.setStrokeJoin(skia.Paint.kRound_Join); w.drawPath(path_of(l),q)
        w.drawCircle(*hc,55*(.6+.4*k),fill(c)); w.drawLine(*g,g[0]+math.cos(an)*wl,g[1]+math.sin(an)*wl,stroke(c,16*k))
    w.restore()
def ghosts8(w,M_,t,C_,n=5,st=.022,a=.62): [ghost(w,M_,t-st*i,C_,a*(1-i/(n+1))) for i in range(n,0,-1)]
def beast(w,p,sc,t,kind,face,op,al=1.,run=0.,C_=None):      # lion of fire / wolf of ice
    if al<=.02 or sc<.05: return
    LI=kind=='lion'; C_=FC if LI else LC; w.save(); w.translate(*p); w.scale(sc*face,sc); w.saveLayerAlpha(None,int(255*al))
    def pc(q,c,wd=13): pa=path_of(q,True); s_=stroke(C_[0],wd); s_.setStrokeJoin(skia.Paint.kRound_Join); w.drawPath(pa,s_); w.drawPath(pa,fill(c))
    ph=t*2.6*6.283; body=[(-60-i*62,70+34*math.sin(ph*.5-i*.55)*run+i*7) for i in range(10)]
    # shoulders, legs
    for j,(bx_,dl,c) in enumerate(((-120,2.2,C_[0]),(-470,1.1,C_[0]),(-70,0.,C_[1]),(-420,3.4,C_[1]))):
        sw=math.sin(ph+dl)*run; kx,ky=bx_+70*sw+20,240+26*math.cos(ph+dl)*run; fx_,fy_=bx_+190*sw+34,400-70*max(0,math.cos(ph+dl))*run
        for c2,wd in((C_[0],92),(c if j>1 else mix(C_[0],C_[1],.45),70)):
            q=stroke(c2,wd); q.setStrokeJoin(skia.Paint.kRound_Join); w.drawPath(path_of([(bx_,90),(kx,ky),(fx_,fy_)]),q); w.drawOval(skia.Rect.MakeLTRB(fx_-46-(wd-70)/3,fy_-22-(wd-70)/3,fx_+74+(wd-70)/3,fy_+34+(wd-70)/3),fill(c2))
        for e in range(3): pc([(fx_+40+e*16-10,fy_+16),(fx_+66+e*16,fy_+44),(fx_+44+e*16+4,fy_+24)],C_[3],6)
    for c2,k in((C_[0],1.13),(C_[1],1.)):
        for i in range(len(body)-1,-1,-1): w.drawCircle(*body[i],(150-i*7.5)*k,fill(c2))
    for i in range(len(body)): w.drawCircle(body[i][0],body[i][1]+44,(88-i*6),fill(C_[2]))
    grp()
    for i in range(13): b=body[min(9,i*10//13)]; (tongue(w,(b[0]-10,b[1]-96),-1.57-1.0-.3*nz1(i+t*3,4),190+110*nz1(i*2+t*5,3),96,i,t,C_,1) if LI else None)
    tb=body[-1]; [tongue(w,(tb[0]-20-j*30,tb[1]-20+j*8),math.pi+.35*math.sin(t*9+j),240,110-j*14,60+j,t,C_,1) for j in range(4)] if LI else None
    flush(w)
    if not LI:
        for i in range(15): b=body[min(9,i*10//15)]; shard(w,(b[0]-(i%2)*24,b[1]-84),-1.57-.95+.22*math.sin(i*2.1+t*8),150+70*math.sin(i*1.7)**2,62)
        for j in range(5): shard(w,(tb[0]-10,tb[1]-10),math.pi+.30*math.sin(t*9)+(j-2)*.20,260-22*abs(j-2),70)
    # mane
    if LI:
        grp()
        for ring_ in(1,0):
            for i in range(17): a_=1.05+i*.262; R=150+60*ring_; tongue(w,(-40+math.cos(a_)*R*.62,0+math.sin(a_)*R*.72),a_+.35*(1 if math.sin(a_)>0 else -.35),(190+90*nz1(i+t*5,ring_))*(1+.25*ring_),118,i+ring_*30,t,C_,1)
        flush(w)
    else:
        for ring_ in(1,0):
            for i in range(13): a_=1.0+i*.33; R=110+50*ring_; shard(w,(-50+math.cos(a_)*R*.55,10+math.sin(a_)*R*.6),a_+.42*(1 if math.sin(a_)>0 else -.4),(170+60*ring_)*(1+.12*math.sin(t*10+i*2)),84)
    j=.10+.52*op; hx_,hy_=(-6,52); R2=lambda x,y:(hx_+(x-hx_)*math.cos(j)-(y-hy_)*math.sin(j),hy_+(x-hx_)*math.sin(j)+(y-hy_)*math.cos(j)); D_=(250,60,70) if not LI else (255,214,120)
    if LI:
        pc([(-96,-86),(-128,-150),(-84,-184),(-36,-150),(-30,-100)],C_[1]); pc([(-88,-104),(-104,-146),(-78,-160),(-52,-134)],C_[0],1)
        pc([R2(*v) for v in((-30,30),(50,46),(130,40),(176,26),(184,54),(150,96),(60,116),(-30,100))],C_[1]); pc([R2(*v) for v in((20,44),(120,40),(160,30),(120,66),(40,72))],(60,0,14),2)
        for x_ in(150,112,76): pc([R2(x_-13,42),R2(x_+2,42-(48 if x_==150 else 26)),R2(x_+13,40)],C_[3],6)
        pc([(-90,-60),(-50,-122),(20,-138),(78,-118),(140,-78),(186,-62),(208,-34),(200,2),(150,22),(70,34),(0,62),(-70,70),(-104,10)],C_[1]); pc([(96,-104),(142,-76),(186,-60),(206,-34),(198,0),(150,18),(92,20),(70,-30)],C_[2],1); pc([(160,-68),(206,-52),(212,-26),(180,-30)],C_[0],3)
        for x_ in(172,128,92): pc([(x_-14,14),(x_+2,14+(64 if x_==172 else 30)),(x_+14,10)],C_[3],6)
        pc([(30,-84),(94,-62),(88,-42),(44,-52)],C_[3],10); w.drawCircle(70,-60,8,fill(C_[0])); pc([(10,-112),(70,-100),(110,-66),(60,-80)],C_[0],1)
        for i in range(3): w.drawLine(120,-8+i*10,150,-14+i*12,stroke(C_[0],4))
    else:
        for q in([(-20,-86),(-4,-206),(44,-96)],[(-84,-70),(-104,-216),(-20,-104)]): pc(q,C_[1]); 
        pc([(-76,-90),(-88,-170),(-44,-110)],C_[0],1)
        pc([R2(*v) for v in((-30,34),(70,42),(190,22),(216,14),(220,38),(180,72),(70,100),(-36,96))],C_[1]); pc([R2(*v) for v in((20,44),(150,28),(200,20),(150,52),(40,72))],(6,20,60),2)
        for x_ in(190,150,112,76): pc([R2(x_-11,34),R2(x_+2,34-(46 if x_==190 else 24)),R2(x_+11,30)],C_[3],6)
        pc([(-100,-40),(-60,-108),(10,-122),(70,-92),(112,-62),(210,-52),(250,-40),(252,-14),(228,4),(120,20),(40,34),(-10,64),(-80,72),(-116,20)],C_[1]); pc([(-40,20),(60,-10),(150,-26),(240,-20),(226,2),(120,18),(30,32),(-20,60),(-70,60)],C_[3],1); pc([(216,-54),(252,-42),(254,-18),(226,-26)],C_[0],3)
        for x_ in(214,170,130,94): pc([(x_-12,8),(x_+2,10+(56 if x_==214 else 28)),(x_+12,4)],C_[3],6)
        pc([(24,-74),(90,-52),(84,-34),(38,-44)],(255,250,170),10); w.drawCircle(66,-50,8,fill(C_[0])); pc([(4,-102),(66,-88),(104,-56),(52,-70)],C_[0],1)
    if op>.5:
        for i in range(5): R=60+((t*3+i/5)%1)*300; w.drawArc(skia.Rect.MakeLTRB(240-R,30-R,240+R,30+R),-32,64,False,stroke(C_[2],12*(1-R/360),200*(1-R/360)))
    w.restore(); w.restore()
def ks(t,K): return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
