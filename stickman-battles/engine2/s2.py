from eng import *
t0=time.time(); rr=random.Random(21); LY=1500
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
bg,_,_=studio(0,(1.,.985,.965)); up=np.exp(-np.clip(LY-yy,0,9999)/420)[...,None]; bg=bg*(1-up*.62)+np.array([1.,.60,.26])*up*.62
sm=fbm2(H,W,300,5,6,1.3); hz=np.clip(sm-.42,0,1)*1.5*np.clip((yy-500)/900,0,1); bg=bg*(1-hz[...,None]*.55)+np.array([.50,.22,.12])*hz[...,None]*.55; bg=bg.astype(np.float32)
# ---- lava sea: crust plates in perspective
z=np.clip((yy-LY+26)/(H-LY+26),1e-3,1); per=1/(z*1.0+.10); u=(xx-540)*per*.0085+30; v=per*5.2+9
def vor(u,v,seed):
    X=np.floor(u);Y=np.floor(v);a=np.full(u.shape,9.,np.float32);b=a.copy();idd=np.zeros_like(a)
    for j in(-1,0,1):
        for i in(-1,0,1):
            cx=X+i;cy=Y+j; h1=np.modf(np.abs(np.sin(cx*127.1+cy*311.7+seed)*43758.5453))[0]; h2=np.modf(np.abs(np.sin(cx*269.5+cy*183.3+seed)*43758.5453))[0]; q=np.hypot(cx+h1-u,cy+h2-v); m=q<a; b=np.where(m,a,np.minimum(b,q)); idd=np.where(m,h1,idd); a=np.where(m,q,a)
    return b-a,idd
nw=fbm2(H,W,70,6,5); e,idd=vor(u+nw*1.1,v+nw*.9,3.); crack=np.exp(-(e/.13)**1.2); heat=np.clip(np.exp(-(e/.085)**1.15)*.92+np.clip(nw-.50,0,1)*1.3+.04,0,1.25)
def ramp(h): return np.stack([np.clip(h*2.6,0,1.25),np.clip(h*1.75-.42,0,1.05),np.clip(h*1.5-.95,0,.85)],-1)
lava=ramp(heat); cru=(.10+.13*idd+.16*(nw-.4))[...,None]*np.array([1.,.62,.52]); k=np.clip(heat*2.2-.35,0,1)[...,None]; lava=lava*k+cru*(1-k); lava*=(.80+.45*np.clip((yy-LY)/420,0,1))[...,None]
edge=LY+9*np.sin(xx*.021+1)+6*np.sin(xx*.053); m=np.clip((yy-edge)/3,0,1)[...,None]
hzn=np.exp(-np.abs(yy-edge)/26)[...,None]; bg=bg*(1-hzn*.6)+np.array([1.,.66,.22])*hzn*.6; bg=(bg*(1-m)+lava*m).astype(np.float32)
# ---- island
ROCK=mat('rock',(.42,.34,.31),.78,0,.10,1,4,.020); HOTR=mat('hotr',(.30,.12,.07),.7,0,.1,1,2,.030)
setenv((1.,.97,.95),(.92,.50,.30),(.40,.16,.04),(1,.98,.95)); LIGHTS[:]=[[330,1640,240,2.4,.80,.14,300],[760,1640,240,2.4,.80,.14,300]]
TOP=1262
isl=[cap((215,TOP+66,0),(720,TOP+66,0),72,72,ROCK,30.),cap((290,TOP+150,20),(660,TOP+150,20),92,92,ROCK,50.),cap((370,TOP+260,10),(600,TOP+260,10),86,82,ROCK,50.),cap((430,TOP+350,0),(545,TOP+345,0),66,60,ROCK,40.),cap((180,TOP+60,-20),(230,TOP+70,0),44,60,ROCK,30.),cap((725,TOP+60,-10),(782,TOP+52,-10),58,36,ROCK,30.)]
LI=layer(isl,zmax=130)
# flatten the top edge
LI*= np.clip((yy-(TOP-4+5*np.sin(xx*.05)))/2,0,1)[...,None]
# EARTH's pillar, tilting
R2=ROCK; pill=[cap((330,TOP+30,-30),(262,860,-30),62,54,ROCK,14.),cap((262,850,-30),(258,842,-30),76,72,ROCK,22.)]
LP=layer(pill,zmax=90)
E1=mat('e1',(.52,.36,.22),.55,0,.35,1,4,.034); E2=mat('e2',(.30,.52,.16),.5,0,.5,1,1); F1=mat('f1',(.95,.16,.03),.14,0,1,1,1); F2=mat('f2',(1.,.52,.08),.2,.35,.9,.6,6,.02); I1=mat('i1',(.42,.72,.95),.04,0,1,.7,3,.030,.94); I2=mat('i2',(.80,.94,1.),.03,0,1,.6,3,.045,.95); W1=mat('w1',(.78,.93,.88),.08,0,1,1,1); W2=mat('w2',(.10,.62,.52),.12,0,1,1,1)
LIGHTS[:]=[[540,1660,320,1.9,.62,.12,420]]
EA=layer(fig(dict(hip=(0,120),ch=(-6,-26),hd=(-14,-160),aN=((26,-44),(118,-116),(60,-262),'fist'),aF=((-40,-44),(-124,-120),(-74,-262),'fist'),lN=((14,126),(96,196),(62,312),(48,16)),lF=((-10,126),(-104,190),(-72,312),(44,16))),E1,E2,GOLD,EYE,o=(262,496),s=.80,face=1,look=.1))
BO=layer([cap((206,202,30),(300,194,30),88,96,ROCK,30.),cap((250,146,10),(255,148,10),70,70,ROCK,30.)],zmax=150)
IC=layer(fig(dict(hip=(0,120),ch=(-26,-40),hd=(-60,-170),aN=((10,-56),(-104,-20),(-206,40),2.75),aF=((-50,-50),(-150,-70),(-226,-6),2.75),lN=((14,126),(104,170),(66,330),(-54,18)),lF=((-10,126),(-96,220),(-118,330),(-56,18))),I1,I2,SIL,EYEB,o=(520,966),s=.88,face=-1,look=.25))
WI=layer(fig(dict(hip=(20,120),ch=(-6,-26),hd=(-30,-158),aN=((20,-44),(-96,0),(-190,74),2.5),aF=((-36,-44),(56,-150),(150,-196),-.5),lN=((34,126),(150,150),(236,236),None),lF=((4,130),(84,230),(200,322),None)),W1,W2,SIL,EYEB,o=(790,560),s=.88,face=-1,look=-.08))
FI=layer(fig(dict(hip=(30,150),ch=(8,-10),hd=(56,-128),aN=((-18,-30),(-60,-150),(-74,-268),'fist'),aF=((34,-20),(140,-60),(212,-150),-.9),lN=((44,156),(150,200),(120,320),None),lF=((20,160),(20,290),(-50,370),None)),F1,F2,GOLD,EYE,o=(862,1262+230),s=.80,face=-1,look=.55))
# ---- compose
over(bg,G(np.dstack([LI[...,:3]*0,LI[...,3]*.35]),22)); over(bg,inkit(LP,3))
over(bg,inkit(LI,3,(.10,.03,.02)))
foot=np.exp(-np.abs(yy-(edge+26))/20)*np.exp(-((xx-488)/190)**4); bg+=(foot*1.0)[...,None]*np.array([1.,.55,.14]); bg=bg.astype(np.float32)
# cracks on pillar base + rubble
def cr(c):
    for x,y,a in((300,1120,.2),(300,1120,2.8),(296,980,.4),(296,980,3.0)):
        q=skia.Path(); q.moveTo(x,y)
        for i in range(4): x+=math.cos(a)*18+rr.uniform(-5,5); y+=math.sin(a)*18+rr.uniform(-14,14); q.lineTo(x,y)
        c.drawPath(q,pt((30,14,10),255,6)); c.drawPath(q,pt((255,150,40),255,2.2))
over(bg,sk(cr))
sd=np.zeros((H,W),np.float32)
for cx,w_ in((432,70),(596,70)): sd=np.maximum(sd,.6*np.exp(-((xx-cx)/w_)**2-((yy-TOP-6)/12)**2))
bg*=(1-sd)[...,None]
over(bg,inkit(BO,3)); over(bg,inkit(EA,3))
# wind blast: swirling ribbons from WIND's hand toward FIRE
def wind(c):
    x0,y0,x1,y1=628,668,866,1286; L=math.hypot(x1-x0,y1-y0); a0=math.degrees(math.atan2(y1-y0,x1-x0))
    c.save(); c.translate(x0,y0); c.rotate(a0)
    p=skia.Path(); p.moveTo(0,-14); p.cubicTo(L*.4,-52,L*.7,-120,L*.98,-150); p.lineTo(L*.98,150); p.cubicTo(L*.7,120,L*.4,52,0,14); p.close(); c.drawPath(p,pt((70,205,185),62,0,20))
    for i in range(20):
        s=i/19; x=20+s*(L-30); r=16+s**1.25*138; st=(i*67)%360; sw=200+60*math.sin(i*1.7); rc=skia.Rect(x-r*.34,-r,x+r*.34,r); w=4+s*9
        c.drawArc(rc,st,sw,False,pt((22,142,128),120,w+5,2)); c.drawArc(rc,st,sw,False,pt((120,232,214) if i%3 else (255,255,255),235,w))
    for i in range(16):
        r=rr.uniform(-1,1); s=rr.uniform(.1,.7); l=rr.uniform(.12,.3); f=lambda q:(20+q*(L-30),r*(16+q**1.25*138)); c.drawLine(*f(s),*f(s+l),pt((255,255,255),170,3))
    c.restore()
over(bg,sk(wind)); over(bg,inkit(WI,3))
# ICE beam freezing the lava on the left
def ib(c):
    for w_,a_,bl,col in((92,70,30,(120,210,255)),(50,150,14,(150,225,255)),(24,255,5,(235,252,255))): c.drawLine(300,1016,96,LY+66,pt(col,a_,w_,bl))
    for i in range(80):
        t=rr.random(); x,y=300+(96-300)*t+rr.gauss(0,30),1016+(LY+66-1016)*t+rr.gauss(0,30); r=rr.uniform(2,8); a=rr.uniform(0,3); q=skia.Path()
        for k in range(4): b=a+k*1.571; f=r*(1.7 if k%2 else .7); (q.moveTo if k==0 else q.lineTo)(x+math.cos(b)*f,y+math.sin(b)*f)
        q.close(); c.drawPath(q,pt((255,255,255),240)); c.drawPath(q,pt((60,150,220),200,1.2))
FLOE=mat('floe',(.55,.82,.98),.05,0,1,.6,3,.022,.95); LIGHTS[:]=[[96,LY+10,200,.5,.85,1.1,220]]; pr=[cap((-10,LY+92,0),(214,LY+92,0),44,34,FLOE,14.)]
for x,y,h,w_,t in((30,LY+70,150,20,-.25),(92,LY+66,210,26,.05),(150,LY+72,128,20,.28),(200,LY+84,74,15,.5),(-6,LY+80,86,18,-.5)): pr.append(sh(4,FLOE,(x+math.sin(t)*h*.4,y-h*.36,10),rot(0,.5,math.pi-t),(w_,h*.62,w_*.7,h*.62)))
IFL=layer(pr,zmax=90); over(bg,sk(ib)); over(bg,G(np.dstack([IFL[...,:3]*0+IFL[...,3:]*np.array([.6,.9,1.],np.float32)*.5,IFL[...,3]*.5]),18)); over(bg,inkit(IFL,3,(.03,.18,.34)))
over(bg,inkit(IC,3,(.03,.12,.26)))
# flames on FIRE
def flame(c):
    for i in range(46):
        cx,cy=rr.choice([(905,1300),(1032,1368),(880,1470),(920,1395),(960,1600)]); x,y=cx+rr.gauss(0,26),cy-rr.uniform(-10,80); r=rr.uniform(7,20); q=skia.Path(); q.moveTo(x-r*.55,y); q.cubicTo(x-r*.8,y-r,x-r*.1,y-r*1.2,x+r*.12,y-r*2.4); q.cubicTo(x+r*.35,y-r*1.3,x+r*.95,y-r,x+r*.5,y); q.cubicTo(x+r*.3,y+r*.6,x-r*.3,y+r*.6,x-r*.55,y); c.drawPath(q,pt((235,60,8),225)); c.save(); c.translate(x,y); c.scale(.55,.58); c.translate(-x,-y); c.drawPath(q,pt((255,196,60),245)); c.restore()
over(bg,sk(flame))
over(bg,inkit(FI,3))
# embers, lava splashes
def emb(c):
    for i in range(150):
        x,y=rr.uniform(0,W),LY+40-rr.random()**1.8*1150; r=rr.uniform(1.5,6)*(1-.4*(LY-y)/1200); c.drawCircle(x,y,r*2.6,pt((255,120,20),70,0,5)); c.drawCircle(x,y,r,pt((255,rr.randint(120,215),40),245))
over(bg,sk(emb))
LV=mat('lv',(1.,.45,.05),.25,.25,.9,.4,6,.03); LIGHTS[:]=[]; pr=[]
for cx,cy in((690,LY+130),(250,LY+215)):
    for i in range(9): a=rr.uniform(-2.5,-.6); q=rr.uniform(20,150); r=rr.uniform(6,17); x,y=cx+math.cos(a)*q*.8,cy+math.sin(a)*q; pr.append(cap((x,y,30),(x-math.cos(a)*r*1.8,y-math.sin(a)*r*1.8,30),r,r*.45,LV))
for i in range(0,len(pr),9): q=layer(pr[i:i+9]); addl(bg,G(q,16),.5); over(bg,inkit(q,2,(.45,.08,.0)))
# HUD
over(bg,sk(lambda c:(c.drawCircle(540,196,104,pt((16,17,24),255)),c.drawCircle(540,196,92,pt((255,255,255),255)),c.drawCircle(540,196,80,pt((26,28,38),255)),c.drawArc(skia.Rect(454,110,626,282),-90,234,False,pt((255,96,24),255,16)),text(c,"13",540,232,100,(255,240,200),(255,140,20),0,7,white=False),text(c,"LAST ONE STANDING",540,1800,66,(255,214,90),(255,84,10),0,11))))
finish(bg,'img_lava.png',.30,.96,1.05); print(time.time()-t0)
