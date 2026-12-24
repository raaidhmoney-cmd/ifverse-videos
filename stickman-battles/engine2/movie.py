import eng; from eng import *
t0=time.time(); eng.W,eng.H=1920,1080; W,H=1920,1080; WH=(W,H); rr=random.Random(13)
pl=cv2.imread('castle_v2.png')[...,::-1].astype(np.float32)/255; D=cv2.resize(np.load('depth.npy'),(W,H),interpolation=cv2.INTER_LINEAR); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); pj=__import__("json").load(open('proj.json'))
sm0=(D>3000).astype(np.float32); core=cv2.erode(sm0,np.ones((9,9),np.uint8)); rowc=np.zeros((H,3),np.float32); last=pl[2,960]
for y in range(H):
    m_=core[y]>0
    if m_.sum()>30: last=np.median(pl[y][m_],axis=0)
    rowc[y]=last
dist=np.abs(pl-rowc[:,None,:]).max(-1); band=(cv2.dilate(sm0,np.ones((9,9),np.uint8))>0)&(core<1); SK=np.where(core>0,1.,np.where(band,np.clip(1-(dist-.045)/.10,0,1),0.)).astype(np.float32)
# ---- sky: storm-lit clouds in perspective
skym=cv2.GaussianBlur(SK,(0,0),.6)[...,None]
hy=372; pv=1/np.clip((hy-yy)/hy+.055,.03,9); cu=((xx-960)*pv*.42+3000); cv_=(pv*330)
base=fbm2(1500,6000,330,3,7); b2=fbm2(1500,6000,90,5,6)
cl=cv2.remap(base*.72+b2*.28,np.mod(cu,5999).astype(np.float32),np.mod(cv_,1499).astype(np.float32),cv2.INTER_LINEAR); c2=cv2.remap(base*.72+b2*.28,np.mod(cu+26*np.sign(960-xx),5999).astype(np.float32),np.mod(cv_+14,1499).astype(np.float32),cv2.INTER_LINEAR)
den=np.clip((cl-.45)*5.2,0,1); lit=np.clip(.55+(cl-c2)*9,0,1); h=np.clip(yy/hy,0,1)[...,None]
sky=np.array([.09,.20,.42])*(1-h)+np.array([.98,.66,.38])*h**2.2+np.array([.22,.30,.42])*(h*(1-h)*2)
cc=np.array([.30,.27,.34])*(1-lit[...,None])+np.array([1.,.80,.58])*lit[...,None]; sky=sky*(1-den[...,None]*.88)+cc*den[...,None]*.88
side=np.clip((960-xx)/960,-1,1)[...,None]; sky*=1+np.where(side>0,side*np.array([.20,.02,-.12]),-side*np.array([-.16,0,.18]))
# ---- plate grade: golden, deeper contrast, haze by depth
g=np.clip(pl,0,1)**1.22; lum=g.mean(-1,keepdims=True); g=lum+(g-lum)*1.16; g=g*np.array([1.05,.97,.88])
D2=np.where(D>3000,cv2.erode(D,np.ones((7,7),np.uint8)),D); hz=np.clip((np.minimum(D2,900)-55)/560,0,1)[...,None]**.75*.72; g=g*(1-hz)+np.array([.93,.67,.45])*hz; bg=(g*(1-skym)+sky*skym).astype(np.float32)
C=(960,300)
# coloured light spill from the clash
for cx,col,a in((610,(1.,.42,.10),.24),(1310,(.16,.55,1.),.26)): f=np.exp(-(((xx-cx)/430)**2+((yy-420)/330)**2))[...,None]*a*(1-skym*.4); bg=bg*(1+f*2.2*np.array(col))+f*np.array(col)*.12
bg=bg.astype(np.float32)
def emb(c):
    for x,y,k in((291,892,0),(1628,893,1)):
        c.drawCircle(x,y,47,pt((92,46,12),255)); p=pt((255,190,84)); p.setShader(skia.GradientShader.MakeLinear([skia.Point(x-40,y-40),skia.Point(x+40,y+40)],[skia.Color(255,216,128),skia.Color(196,116,36)])); c.drawCircle(x,y,44,p); c.drawCircle(x,y,35,pt((150,10,8) if k==0 else (18,62,170),255))
        g=pt((255,214,120))
        if k==0:
            for q_,col in((1.,(255,190,84)),(.52,(255,240,190))):
                q=skia.Path(); q.moveTo(x-15*q_,y+16); q.cubicTo(x-24*q_,y-2*q_,x-6*q_,y-8*q_,x-2,y-30*q_); q.cubicTo(x+4*q_,y-14*q_,x+22*q_,y-6*q_,x+15*q_,y+16); q.cubicTo(x+8*q_,y+26*q_,x-8*q_,y+26*q_,x-15*q_,y+16); q.close(); c.drawPath(q,pt(col))
        else:
            for i in range(6):
                a=i*math.pi/3+math.pi/6; X,Y=x+math.cos(a)*27,y+math.sin(a)*27; c.drawLine(x,y,X,Y,pt((226,246,255),255,4.5))
                for d_ in(-.75,.75): c.drawLine(x+math.cos(a)*16,y+math.sin(a)*16,x+math.cos(a)*16+math.cos(a+d_)*10,y+math.sin(a)*16+math.sin(a+d_)*10,pt((226,246,255),255,3.5))
over(bg,sk(emb,WH)*.96)
# ---- armies
setenv((1.02,.90,.74),(.78,.50,.30),(.50,.26,.10),(1.25,1.0,.72))
RM=mat('rm',(.74,.05,.04),.13,0,1,1,1); BM=mat('bm',(.05,.22,.78),.13,0,1,1,1); HR=mat('hr',(.34,.30,.29),.16,0,.9,1,1); HB=mat('hb',(.62,.70,.80),.12,0,.9,1,1); BL=mat('bl',(.85,.88,.94),.05,0,1,1,1)
def sold(red,x,yb,h,pose,rj):
    s=h/560; b,tp=(RM,HR) if red else (BM,HB); f=1 if red else -1; F=lambda p:(p[0]*f,p[1])
    J={'run':dict(hip=(0,120),ch=(26,-20),hd=(48,-150),aN=((36,-34),(-40,60),(60,120),'fist'),aF=((10,-34),(120,-40),(190,-130),'fist'),lN=((10,124),(110,170),(60,300),(46,14)),lF=((-8,124),(-70,220),(-190,250),(20,30))),
       'strike':dict(hip=(0,120),ch=(18,-26),hd=(34,-158),aN=((30,-44),(-20,-150),(70,-250),'fist'),aF=((-10,-40),(96,-10),(170,-60),'fist'),lN=((14,126),(120,190),(130,312),(46,14)),lF=((-10,126),(-90,210),(-140,312),(44,14))),
       'block':dict(hip=(-10,140),ch=(-26,0),hd=(-24,-130),aN=((-14,-14),(70,60),(150,10),'fist'),aF=((-46,-10),(-120,60),(-70,150),'fist'),lN=((4,146),(110,200),(100,312),(46,14)),lF=((-20,146),(-110,220),(-160,312),(44,14))),
       'kneel':dict(hip=(-10,200),ch=(8,60),hd=(30,-66),aN=((22,46),(100,110),(170,60),'fist'),aF=((-14,46),(-90,120),(-40,210),'fist'),lN=((4,206),(120,210),(110,312),(46,14)),lF=((-20,206),(-50,300),(-170,304),(10,16)))}[pose]
    m=lambda A:(F(A[0]),F(A[1]),F(A[2]),A[3]) ; ml=lambda A:(F(A[0]),F(A[1]),F(A[2]),(A[3][0]*f,A[3][1]))
    K=dict(hip=F(J['hip']),ch=F(J['ch']),hd=F(J['hd']),aN=m(J['aN']),aF=m(J['aF']),lN=ml(J['lN']),lF=ml(J['lF'])); o=(x,yb-330*s)
    P=fig(K,b,tp,GOLD,EYE if red else EYEB,o=o,s=s,face=f); T=lambda p,z=0:(o[0]+p[0]*f*s,o[1]+p[1]*s,z*s)
    hx,hy=J['hd']; P+=[cap(T((hx-22,hy-34),0),T((hx+4,hy-40),0),88*s,86*s,tp),cap(T((hx-52,hy-116),0),T((hx+34,hy-128),0),17*s,24*s,b,14*s)]
    sg=J['aN'][2]; an=rj.uniform(-1.35,-.55) if pose!='kneel' else -.3; dr=(math.cos(an)*f,math.sin(an)); gp=T(sg,60); L=230*s; mid=(gp[0]+dr[0]*L*.62,gp[1]+dr[1]*L*.62,gp[2]); a=math.atan2(dr[1],dr[0])-math.pi/2
    P+=[sh(4,BL,mid,rot(0,.5,a),(20*s,L*.55,9*s,60*s)),sh(2,GOLD,(gp[0]+dr[0]*22*s,gp[1]+dr[1]*22*s,gp[2]),rot(0,0,a),(44*s,9*s,12*s,5*s))]
    sp=T(J['aF'][2],70); P+=[sh(3,tp,sp,rot(.25,.75*f,.3),(92*s,14*s,0)),sh(3,b,(sp[0]+4*f*s,sp[1],sp[2]+14*s),rot(.25,.75*f,.3),(66*s,12*s,0)),cap((sp[0]+10*f*s,sp[1],sp[2]+20*s),(sp[0]+12*f*s,sp[1],sp[2]+22*s),24*s,24*s,GOLD)]
    return P
rows=[]
for red in(1,0):
    n=0; sg=-1 if red else 1; rj=random.Random(40+red)
    for yi,xs in((2,(3.0,6.2,9.4)),(4,(1.9,4.8,7.9,11)),(6,(2.7,5.7,8.8,12.2)),(9,(1.8,4.9,8.2,11.7)),(12,(3.2,6.8,10.4,13.6)),(16,(4.6,))):
        for x in xs:
            gx=sg*(x+rj.uniform(-.4,.4)); fx=(gx+24)/2; i=int(fx); u=fx-i; p0,p1=pj['g'][yi][i],pj['g'][yi][min(24,i+1)]; px=p0[0]+(p1[0]-p0[0])*u; ppm=(p1[0]-p0[0])/2; rows.append((yi,px,p0[1]+rj.uniform(-4,4),ppm*3.5,red,'strike' if x<3.4 and yi%4!=0 else ('block' if x<3.4 else rj.choice(['run','run','strike','run','block' ])),p0[2],rj)); n+=1
    print('soldiers',red,n)
rows.sort(key=lambda r:-r[0]); occ=cv2.GaussianBlur((D>30).astype(np.float32),(0,0),.8)[...,None]
for yi,px,py,hh,red,pose,dep,rj in rows:
    P=sold(red,px,py,hh,pose,rj); L=layer(P,ss_=4 if hh<100 else 3,wh=WH)
    a=L[...,3]; Mx=np.float32([[1,-1.15,1.15*py],[0,-.30,py*1.30]]); 
    # shadow: map mask upward pixels to the ground, leaning right
    inv=np.float32([[1,0,0],[0,1,0]]); src=np.float32([[px,py],[px+100,py],[px,py-100]]); dst=np.float32([[px,py],[px+100,py],[px+150,py-26]]); A_=cv2.getAffineTransform(src,dst); s_=cv2.GaussianBlur(cv2.warpAffine(a,A_,(W,H)),(0,0),1.6+hh*.012); bg*=1-(s_[...,None]*occ)*np.array([.60,.54,.46])
    hzf=min(.28,max(0,(dep-34)/110)); L=L.copy(); L[...,:3]=L[...,:3]*(1-hzf)+L[...,3:]*np.array([.95,.68,.45],np.float32)*hzf; over(bg,(inkit(L,2 if hh>95 else 1,(.06,.03,.03))*occ).astype(np.float32))
bg=bg.astype(np.float32)
# dust + sparks in the melee
def dust(c):
    for i in range(120):
        x=960+rr.gauss(0,250); y=rr.uniform(770,1035); r=rr.uniform(16,58)*(y/900); c.drawCircle(x,y,r,pt((226,176,122),rr.uniform(12,40),0,r*.55))
over(bg,(sk(dust,WH)*occ).astype(np.float32))
def melee(c):
    for x,y in((905,900),(1010,858),(960,985),(935,800),(1040,955)):
        for i in range(26): a=rr.uniform(0,6.28); l=rr.uniform(6,34); q=rr.uniform(3,26); c.drawLine(x+math.cos(a)*q,y+math.sin(a)*q,x+math.cos(a)*(q+l),y+math.sin(a)*(q+l),pt((255,rr.randint(170,235),90),240,rr.uniform(1,2.8)))
        c.drawCircle(x,y,20,pt((255,215,140),200,0,12)); c.drawCircle(x,y,5,pt((255,255,240),255,0,2))
    for red in(1,0):
        for i in range(13):
            sx=rr.uniform(600,860) if red else rr.uniform(1060,1320); ex=1920-sx+rr.uniform(-60,60); sy=rr.uniform(700,860); hgt=rr.uniform(120,250); t=rr.uniform(.18,.85); f=lambda t:(sx+(ex-sx)*t,sy-hgt*4*t*(1-t)); col=(255,130,30) if red else (120,210,255)
            q=skia.Path(); q.moveTo(*f(max(0,t-.13)))
            for k in range(1,9): q.lineTo(*f(max(0,t-.13)+.13*k/8))
            c.drawPath(q,pt(col,120,6,4)); c.drawPath(q,pt(col,235,2.2)); a,b=f(t),f(t+.022); c.drawLine(*a,*b,pt((40,26,20) if red else (225,245,255),255,2.6)); c.drawCircle(*b,4.5,pt((255,230,150) if red else (240,252,255),255,0,2))
over(bg,sk(melee,WH))
# ---- beams + clash
def beam(p,q,cols,w,seed):
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; s=(xx-p[0])*ux+(yy-p[1])*uy; n=(xx-p[0])*-uy+(yy-p[1])*ux; T=fbm2(500,1600,64,seed,6,3.6); T2=fbm2(500,1600,26,seed+1,5,3.0); mu=np.mod(s*1.5+300,1599).astype(np.float32); mv=np.clip(n*1.4+250,0,499).astype(np.float32); f=cv2.remap(T,mu,mv,cv2.INTER_LINEAR); f2=cv2.remap(T2,mu,mv,cv2.INTER_LINEAR)
    t=np.clip(s/L,0,1); ww=w*(.35+.75*t**.8); r=np.abs(n+(f-.5)*w*1.9)/ww; m=np.clip(s/18,0,1)*np.clip((L-s+30)/30,0,1); core=np.exp(-(r/.42)**2); mid=np.exp(-(r/1.0)**2)*(.35+1.15*f); out=np.exp(-(r/2.0)**1.5)*np.clip(f2*2-.45,0,1.4)
    return ((core[...,None]*np.array(cols[0])+mid[...,None]*np.array(cols[1])+out[...,None]*np.array(cols[2]))*m[...,None]).astype(np.float32),np.clip((core+mid*.8+out*.45)*m,0,1)[...,None]
TL,TR=(566,322),(1354,322)
for p,cols,sd in((TL,((1.,.96,.72),(1.,.46,.06),(.85,.12,.01)),3),(TR,((.94,1.,1.),(.22,.68,1.),(.04,.22,.85)),8)):
    e,a=beam(p,C,cols,44,sd); bg=bg*(1-a*.80)+e; bg=bg.astype(np.float32)
d=np.hypot(xx-C[0],yy-C[1]); th=np.arctan2(yy-C[1],xx-C[0]); sn=fbm2(400,2048,40,17,5); spk=cv2.remap(sn,((th/(2*math.pi)+.5)*2047).astype(np.float32),np.clip(d*.22,0,399).astype(np.float32),cv2.INTER_LINEAR); rays=np.clip(spk*2.6-1.0,0,1)**2; mixc=np.clip((xx-C[0])/150+.5,0,1)[...,None]; tone=np.array([1.,.58,.18])*(1-mixc)+np.array([.32,.74,1.])*mixc
bl=np.exp(-(d/40)**2)*1.7; hal=np.exp(-d/92)*.80; bg+=bl[...,None]*np.array([1,.98,.95])+hal[...,None]*(tone*.85+.10)+(rays*np.exp(-d/210)*1.25)[...,None]*tone; ring=np.exp(-((d-196-(spk-.5)*16)/5)**2)*.60+np.exp(-((d-196)/26)**2)*.10; bg+=ring[...,None]*(tone*.6+.4); bg=bg.astype(np.float32)
def shards(c):
    for i in range(240):
        a=rr.uniform(0,6.28); q=rr.uniform(40,360); x,y=C[0]+math.cos(a)*q,C[1]+math.sin(a)*q*.9; l=rr.uniform(5,30); left=x<C[0]; col=(255,rr.randint(120,215),50) if left else (rr.randint(150,225),235,255); c.drawLine(x,y,x+math.cos(a)*l,y+math.sin(a)*l,pt(col,240,rr.uniform(1.2,4)))
addl(bg,sk(shards,WH))
# first falling water drops under the clash
def drops(c):
    for i in range(120): x,y=C[0]+rr.gauss(0,150),C[1]+rr.uniform(70,420); l=rr.uniform(9,26); c.drawLine(x,y,x,y+l,pt((205,238,255),rr.uniform(110,220),rr.uniform(1.4,3)))
over(bg,sk(drops,WH))
# ---- kings
KR=mat('kr',(.80,.04,.035),.09,0,1,1,1); KB=mat('kb',(.05,.24,.86),.08,0,1,1,1); AG=mat('ag',(1.,.70,.24),.10,0,.9,1,1); SW1=mat('sw1',(1.,.52,.12),.1,.62,1,0); SW2=mat('sw2',(.45,.85,1.),.1,.55,1,0); GEM=mat('gem',(.3,1.,.9),.05,.4,1,0)
def cape(x,y,s,f,col,dark):
    c0=np.zeros((H,W,4),np.float32); n=170; out=sk(lambda c:None,WH)
    def dr(c):
        pts=[]
        for i in range(n+1):
            u=i/n; fold=math.sin(u*15+.6)*.5+.5; topx,topy=x+(-34+u*62)*f*s*-1*-1,y-54*s+6*math.sin(u*3)*s
            ex=x-f*(118+u*215)*s*1.0+math.sin(u*9)*9*s; ey=y+(330-u*170)*s+math.sin(u*15+.6)*15*s; pts.append((topx,topy,ex,ey,fold,u))
        for a,b in zip(pts,pts[1:]):
            p=skia.Path(); p.moveTo(a[0],a[1]); mx=(a[0]+a[2])/2-f*34*s; my=(a[1]+a[3])/2-30*s; p.quadTo(mx,my,a[2],a[3]); p.lineTo(b[2]+(-.8*f),b[3]); mx=(b[0]+b[2])/2-f*34*s; my=(b[1]+b[3])/2-30*s; p.quadTo(mx,my,b[0],b[1]); p.close()
            k=.30+.85*a[4]; q=pt([v*k for v in col],255); c.drawPath(p,q)
            c.drawLine(a[2],a[3],b[2],b[3],pt((236,178,72),255,7*s*1.6))
    return sk(dr,WH)
def king(x,yb,s,f,body,sw,eye,tip):
    F=lambda *p:(p[0]*f,p[1]); o=(x,yb-316*s)
    K=dict(hip=F(0,122),ch=F(10,-22),hd=F(26,-156),aN=(F(26,-42),F(120,-34),F(214,6),'fist'),aF=(F(-26,-40),F(-120,20),F(-176,-72),-1.2 if f>0 else -1.94),lN=(F(14,126),F(132,190),F(136,304),(50*f,16)),lF=(F(-12,126),F(-92,210),F(-150,304),(48*f,16)))
    P=fig(K,body,tip,AG,eye,o=o,s=s,face=f,look=0); T=lambda px,py,z=0:(o[0]+px*f*s,o[1]+py*s,z*s)
    # armour
    P+=[cap(T(26,-44,74),T(54,-40,70),31*s,22*s,AG,8*s),cap(T(-30,-44,-52),T(-56,-36,-52),29*s,21*s,AG,8*s)]
    P+=[sh(2,AG,T(6,4,34),rot(.05,.12*f,-.20*f),(35*s,42*s,15*s,14*s)),sh(3,GEM,T(8,-4,52),rot(0,0,.5),(12*s,7*s,0))]
    P+=[sh(2,AG,T(2,96,30),rot(0,0,-.05*f),(37*s,9*s,14*s,6*s)),sh(3,AG,T(4,96,46),rot(0,0,0),(15*s,6*s,0))]
    hx,hy=26,-156
    for i in range(9):
        a=math.pi*(i/8); cx=math.cos(a)*70; z=math.sin(a)*60; P.append(cap(T(hx-4+cx,hy-66+z*.16,z),T(hx-4+cx*1.16,hy-128-(16 if i%2==0 else -16)+z*.10,z*1.08),12*s,2.6*s,AG,4*s))
        if i%2==0: P.append(cap(T(hx-4+cx*1.16,hy-148+z*.10,z*1.08),T(hx-4+cx*1.16,hy-149+z*.10,z*1.08),9*s,9*s,GEM))
    for i in range(16):
        a=math.pi*i/16;b=math.pi*(i+1)/16; g=lambda a:T(hx-4+math.cos(a)*72,hy-62+math.sin(a)*12,math.sin(a)*64); P.append(cap(g(a),g(b),15*s,15*s,AG,3*s))
    hnd=T(214,6,60); tipx=(TL if f>0 else TR); dx,dy=tipx[0]-hnd[0],tipx[1]-hnd[1]; L=math.hypot(dx,dy); a=math.atan2(dy,dx)-math.pi/2; ux,uy=dx/L,dy/L
    P+=[sh(4,sw,(hnd[0]+dx*.55,hnd[1]+dy*.55,hnd[2]),rot(0,.45,a),(19*s,L*.47,9*s,60*s)),sh(2,AG,(hnd[0]+ux*26*s,hnd[1]+uy*26*s,hnd[2]),rot(0,0,a),(52*s,10*s,15*s,6*s)),cap((hnd[0]-ux*44*s,hnd[1]-uy*44*s,hnd[2]),(hnd[0]+ux*20*s,hnd[1]+uy*20*s,hnd[2]),10*s,10*s,DG),cap((hnd[0]-ux*52*s,hnd[1]-uy*52*s,hnd[2]),(hnd[0]-ux*53*s,hnd[1]-uy*53*s,hnd[2]),17*s,17*s,AG)]
    return P
fm=cv2.GaussianBlur(((D<22.3)&(yy>430)).astype(np.float32),(0,0),.9)[...,None]
for x,f,body,sw,eye,tip,col,li in((286,1,KR,SW1,EYE,DG,(214,20,16),(1.,.50,.14)),(1634,-1,KB,SW2,EYEW,HB,(24,92,226),(.22,.66,1.))):
    s=.74; yb=548; eng.LIGHTS[:]=[[C[0]-f*250,C[1]+10,160,li[0]*1.5,li[1]*1.5,li[2]*1.5,330]]
    P=king(x,yb,s,f,body,sw,eye,tip); LK=layer(P,ss_=3,wh=WH); CP=cape(x,yb-316*s,s,f,col,None)
    sd=np.exp(-((xx-x-30)/120)**2-((yy-yb-2)/13)**2)[...,None]*.55; bg=(bg*(1-sd*(1-fm))).astype(np.float32)
    keep=bg.copy(); over(bg,inkit(CP,2,(.05,.02,.03))); over(bg,inkit(LK,3,(.05,.03,.04))); bg=(bg*(1-fm)+keep*fm).astype(np.float32)
    glow=np.dstack([LK[...,:3]*0,LK[...,3]*0]); 
    def sg(c): 
        hx_=x+214*f*s; c.drawLine(hx_+f*30,yb-316*s+6*s,*(TL if f>0 else TR),pt([v*255 for v in li],150,26,15))
    addl(bg,sk(sg,WH),.8)
    for k in range(1): bg+= (np.exp(-(np.hypot(xx-(TL if f>0 else TR)[0],yy-(TL if f>0 else TR)[1])/22)**2)*1.3)[...,None]*np.array([1,.97,.9]); bg=bg.astype(np.float32)
# ---- HUD
KRB=mat('krb',(1.,.12,.06),.2,.4,.9,0); KBB=mat('kbb',(.12,.55,1.),.2,.4,.9,0)
def hud(x0,x1,y,mf,fr,left):
    I=rot(0,0,0); cx,hw=(x0+x1)/2,(x1-x0)/2; fw=(hw-14)*fr; fc=(x0+14+fw) if left else (x1-14-fw)
    return layer([sh(2,AG,(cx,y,0),I,(hw,25,9,6)),sh(2,DG,(cx,y,4),I,(hw-6,18,8,4)),sh(2,mf,(fc,y,8),I,(fw,12,8,5))],(x0-6,y-36,x1+6,y+36),zmax=30,wh=WH,lights=[])
for b in(hud(40,690,58,KRB,.46,True),hud(1230,1880,58,KBB,.46,False)): over(bg,G(np.dstack([b[...,:3]*0,b[...,3]*.45]),12)); over(bg,inkit(b,3))
over(bg,sk(lambda c:(text(c,"FIRE KING",590,134,40,(255,190,70),(240,60,10),0,7),text(c,"ICE KING",1346,134,40,(190,240,255),(40,130,240),0,7),text(c,"20 VS 20",960,100,84,(255,240,190),(255,168,40),0,11,white=False)),WH))
# cinematic finish: bloom, warm-cool split, vignette, light grain
finish(bg,'img_movie.png',.20,.97,1.07,.34); print('t',time.time()-t0)
