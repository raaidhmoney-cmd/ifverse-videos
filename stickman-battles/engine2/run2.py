exec(open('frame1.py').read())
rng=random.Random(11); nr=np.random.RandomState(3)
t0=time.time()
def over(bg,L,a=1.): bg*= (1-L[...,3:]*a); bg+=L[...,:3]*a
def G(img,s):
    k=4 if s>=6 else 1
    if k==1: return cv2.GaussianBlur(img,(0,0),s)
    q=cv2.resize(img,(img.shape[1]//k,img.shape[0]//k),interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(img.shape[1],img.shape[0]),interpolation=cv2.INTER_LINEAR)
def sk(draw):
    sf=skia.Surface(W,H); c=sf.getCanvas(); c.clear(0); draw(c)
    a=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType) if False else np.array(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))
    a=a.astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def pt(col,a=255,w=0,blur=0,cap_=True):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(a)))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
# ---- studio background
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
r=np.hypot((xx-560)/900,(yy-880)/1250)
g=np.clip(1.0-.20*np.clip(r-.35,0,1)**1.5,0,1)
bg=np.stack([g*.992,g*.994,g*1.0],-1)
fl=np.clip((yy-FY)/420,0,1); m=(yy>FY)[...,None]
bg=np.where(m,bg*(0.93+.07*fl[...,None]),bg)
hd=np.hypot(xx-HAND[0],yy-HAND[1])
tint=np.exp(-(hd/330)**2)[...,None]*.34
bg=bg*(1-tint)+np.array([1,.45,.50],np.float32)*tint
bg=bg.astype(np.float32)
# ---- field arcs + pull streaks (behind)
def field(c):
    for i in range(9):
        if i==4: continue
        k=(i-4)/4; col=(225,30,60) if i<5 else (40,90,235)
        spread=560*k; p=skia.Path(); p.moveTo(HAND[0]+16,HAND[1])
        p.cubicTo(HAND[0]+150,HAND[1]+spread*1.25,HAND[0]+430,HAND[1]+spread*1.35,HAND[0]+700,HAND[1]+spread*.55)
        c.drawPath(p,pt(col,38,16,7)); c.drawPath(p,pt(col,120,3.2))
    for i in range(48):
        a=rng.uniform(-1.25,1.2); d0=rng.uniform(170,800); l=rng.uniform(40,170)*(d0/500+.4)
        x,y=HAND[0]+math.cos(a)*d0,HAND[1]+math.sin(a)*d0
        if y+math.sin(a)*l>FY-20: continue
        c.drawLine(x,y,x+math.cos(a)*l,y+math.sin(a)*l,pt((90,95,115),rng.uniform(30,95),rng.uniform(1.5,4)))
over(bg,sk(field))
# ---- scrap
def piece(kind,x,y,s,d=0):
    R=rot(rng.uniform(-.9,.9),rng.uniform(-.9,.9),rng.uniform(0,6.28)); mt=rng.choice([IRON,SIL,GUN,BRASS,COPPER,IRON,SIL])
    if kind=='gear': pr=[sh(1,mt,(x,y,0),R,(s,s*.20,rng.choice([10,12,14]),s*.20,s*.26))]; e=1.35*s
    if kind=='nut': pr=[sh(3,mt,(x,y,0),R,(s,s*.55,s*.55))]; e=1.5*s
    if kind=='bolt':
        A=np.array(R).reshape(3,3); ax=A[2]
        q=lambda t:(x+ax[0]*t,y+ax[1]*t,ax[2]*t)
        pr=[sh(3,mt,q(-s),R,(s*.62,s*.26,0)),cap(q(-s*.8),q(s*1.2),s*.30,s*.30,mt)]
        pr+=[cap(q(t),q(t+.01),s*.36,s*.36,mt) for t in np.arange(-.1*s,1.2*s,s*.2)]; e=1.9*s
    if kind=='chain':
        a=rng.uniform(-.4,.4)-.5; pr=[]
        for i in range(5):
            cx,cy=x+math.sin(-a)*0+math.cos(a)*(i-2)*s*1.15,y+math.sin(a)*(i-2)*s*1.15+((i-2)**2)*s*.10
            pr.append(sh(5,mt,(cx,cy,0),rot(0,(math.pi/2-.3)*(i%2)+.15,-a+math.pi/2) if 0 else (np.array(rot(0,0,a-math.pi/2)).reshape(3,3)[[0,1,2]] if i%2==0 else np.array(rot(0,0,a-math.pi/2)).reshape(3,3)[[2,1,0]]*[[1],[1],[-1]]).ravel().tolist(),(s*.42,s*.42,s*.15)))
        e=4*s
    if kind=='sword':
        a=math.atan2(HAND[1]-y,HAND[0]-x)-math.pi/2+rng.uniform(-.25,.25); Rz=rot(.5,.55,a); A=np.array(Rz).reshape(3,3)
        q=lambda t:(x+A[1][0]*t,y+A[1][1]*t,A[1][2]*t)
        pr=[sh(4,BLADE,(x,y,0),Rz,(s*.16,s,s*.07,s*.35)),sh(2,BRASS,q(-s*1.02),Rz,(s*.34,s*.055,s*.09,s*.04)),cap(q(-s*1.05),q(-s*1.4),s*.07,s*.07,DGUN),cap(q(-s*1.44),q(-s*1.45),s*.10,s*.10,BRASS)]; e=1.6*s
    if kind=='wrench':
        A=np.array(R).reshape(3,3); q=lambda t:(x+A[1][0]*t,y+A[1][1]*t,A[1][2]*t)
        pr=[sh(2,mt,(x,y,0),R,(s*.13,s*.8,s*.08,s*.05)),sh(3,mt,q(s*.95),R,(s*.32,s*.10,s*.17)),sh(3,mt,q(-s*.95),R,(s*.26,s*.10,s*.13))]; e=1.4*s
    return pr,(x-e,y-e,x+e,y+e),e
def mblur(L,ang,n):
    n=int(n)|1
    if n<4: return L
    k=np.zeros((n,n),np.float32); c=n//2
    cv2.line(k,(int(round(c-math.cos(ang)*c)),int(round(c-math.sin(ang)*c))),(int(round(c+math.cos(ang)*c)),int(round(c+math.sin(ang)*c))),1,1,cv2.LINE_AA)
    k/=k.sum(); return cv2.filter2D(L,-1,k)
def put(kind,x,y,s,mb=0,dof=0,ink=True,bgim=None):
    pr,bb,e=piece(kind,x,y,s); L=layer(pr,bb,zmax=e+4)
    if ink: L=inkit(L,2)
    if mb:
        a=math.atan2(HAND[1]-y,HAND[0]-x); Bm=mblur(L,a,mb); L=np.maximum(Bm,0)*.55+L*.45 if mb<26 else Bm
    if dof: L=G(L,dof)
    over(bg,L)
def inkit(L,w,col=(.05,.055,.08)):
    a=cv2.GaussianBlur(cv2.dilate(L[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,2*w+1))),(0,0),.7)
    o=np.zeros_like(L); o[...,3]=a
    for j in range(3): o[...,j]=a*col[j]
    return L+o*(1-L[...,3:])
far=[('gear',770,660,46),('nut',892,596,26),('bolt',1016,700,26),('nut',1000,560,24),('gear',1034,905,30),('bolt',700,1180,24),('nut',610,1230,22),('nut',800,1330,20),('gear',660,1370,34),('wrench',560,560,60),('nut',690,480,20)]
for k,x,y,s in far: put(k,x,y,s,mb=11)
# ---- fighters, shadow, reflection
A,ba=magnet_fighter(); Bp,bb=steel_fighter()
LA=inkit(layer(A,ba),3); LB=inkit(layer(Bp,bb),3)
# blade is hidden below floor line, soft edge
both=LB.copy(); both=both*(1-LA[...,3:])+LA
refl=np.zeros_like(both); n=H-FY; refl[FY:H]=both[FY-n:FY][::-1]
refl[FY:H]*=np.clip(1-np.arange(n)/330,0,1)[:,None,None]**1.4*.42
g1=np.clip((yy-FY)/110,0,1)[...,None]; g2=np.clip((yy-FY-110)/170,0,1)[...,None]; r1,r2=G(refl,3.2),G(refl,9); rb=refl*(1-g1)+r1*g1; rb=rb*(1-g2)+r2*g2; rb[:FY]=0; over(bg,rb)
sha=np.zeros((H,W),np.float32)
for cx,w_,a_ in((104,100,.75),(486,105,.8),(934,70,.6),(250,330,.30),(800,300,.24)):
    sha=np.maximum(sha,a_*np.exp(-((xx-cx)/w_)**2-((yy-FY-6)/(11+w_*.06))**2))
bg*= (1-sha*.72)[...,None]
# furrow
def furrow(c):
    p=skia.Path(); p.moveTo(905,FY-2); rr=random.Random(5); xs=list(range(905,1100,16))
    for x in xs: p.lineTo(x,FY-3-rr.uniform(0,7))
    for x in xs[::-1]: p.lineTo(x,FY+10+rr.uniform(0,16))
    p.close(); c.drawPath(p,pt((255,150,40),150,14,8)); c.drawPath(p,pt((38,36,44),255))
    for ang,l in((.35,150),(.9,90),(2.5,120),(2.95,180),(.1,110)):
        x,y=934,FY+6; q=skia.Path(); q.moveTo(x,y)
        for i in range(5): x+=math.cos(ang)*l/5+rr.uniform(-8,8); y+=abs(math.sin(ang))*l/9+rr.uniform(-3,6); q.lineTo(x,y)
        c.drawPath(q,pt((60,60,70),210,3.2))
F=sk(furrow); over(bg,F)
bg[FY-1:FY+1]*=.86
# ---- energy behind hand
def halo(c):
    for rad,a,w in((150,70,3),(205,45,2.4),(268,30,2)): c.drawCircle(HAND[0],HAND[1],rad,pt((230,30,70),a*2,w))
over(bg,sk(halo))
over(bg,LB); over(bg,LA)
# ---- 3D health bars
def bar(pts,fill,mfill,frame,hh=23):
    pr=[]; n=len(pts)
    for i in range(n-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0)/2+2.2; c=((x0+x1)/2,(y0+y1)/2)
        R=rot(0,0,a); pr.append(sh(2,frame,(*c,0),R,(l,hh,9,1.2)))
        if 0<i<n-2: pr.append(sh(2,mfill if fill(i/(n-1)) else DGUN,(*c,7),R,(l,hh-9,9,1.2)))
    return pr
def bez(p,n): 
    o=[]
    for i in range(n+1):
        t=i/n;u=1-t; o.append(tuple(u**3*p[0][j]+3*u*u*t*p[1][j]+3*u*t*t*p[2][j]+t**3*p[3][j] for j in(0,1)))
    return o
M=np.vstack([M,[[.25,.62,1.0,.2,.35,.9,0],[1.,.09,.13,.2,.30,.9,0]]]).astype(np.float32)
I=rot(0,0,0)
def straight(x0,x1,y,mf,frac,left=True):
    cx,hw=(x0+x1)/2,(x1-x0)/2; fw=(hw-14)*frac; fc=(x0+14+fw) if left else (x1-14-fw)
    pr=[sh(2,DGUN,(cx,y,0),I,(hw,24,9,5)),sh(2,IRON,(cx,y,1),I,(hw-3,21,9,4)),sh(2,DGUN,(cx,y,4),I,(hw-9,15,8,3)),sh(2,mf,(fc,y,8),I,(fw,11,8,5))]
    return layer(pr,(x0-6,y-34,x1+6,y+34),zmax=30)
def gloss(L,x0,x1,y):
    m=((yy>y-8)&(yy<y-3)&(xx>x0+20)&(xx<x1-20)).astype(np.float32)[...,None]*.33*(L[...,3:]>0); m=G(m,1.2); m=m if m.ndim==3 else m[...,None]
    L[...,:3]=L[...,:3]*(1-m)+m*L[...,3:]; return L
def stamp(Lb): over(bg,G(np.dstack([Lb[...,:3]*0,Lb[...,3]*.35]),10)); over(bg,inkit(Lb,3))
stamp(gloss(straight(44,452,140,12,.70),44,452,140))
C=np.array(bez(((1040,134),(850,112),(742,178),(668,384)),600),np.float32); seg=np.hypot(*np.diff(C,axis=0).T); arc=np.concatenate([[0],np.cumsum(seg)]); LEN=arc[-1]
S0=gloss(straight(1040-LEN,1040,140,11,.56,left=False),1040-LEN,1040,140)
y0,y1,x0,x1=60,440,600,1080; gx,gy=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]
T_=np.gradient(C,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True)
d2=(gx[...,None]-C[None,None,:,0])**2+(gy[...,None]-C[None,None,:,1])**2; k=d2.argmin(-1)
dx,dy=gx-C[k,0],gy-C[k,1]; along=arc[k]+dx*T_[k,0]+dy*T_[k,1]; perp=dx*T_[k,1]-dy*T_[k,0]
q=cv2.remap(S0,(1040-along).astype(np.float32),(140+perp).astype(np.float32),cv2.INTER_CUBIC,borderValue=0)
Lb=np.zeros((H,W,4),np.float32); Lb[y0:y1,x0:x1]=np.clip(q,0,1); stamp(Lb)
# popped bolts of the bar
for x,y,s in((604,400,17),(640,470,15)): put('bolt',x,y,s,mb=9)
# ---- stuck + near scrap
for k,x,y,s in(('nut',446,872,26),('gear',404,812,34),('bolt',364,872,22)): put(k,x,y,s)
for k,x,y,s,b in(('sword',800,520,118,13),('sword',742,1215,104,13),('bolt',640,1130,38,13),('nut',1040,1010,32,13),('chain',560,1330,36,11),('gear',610,570,40,11)): put(k,x,y,s,mb=b)
# sparks + debris
def sparks(c):
    rr=random.Random(8)
    for i in range(95):
        a=rr.uniform(-1.25,-.05) if rr.random()<.8 else rr.uniform(-2.9,-1.3); d=rr.uniform(10,210)*(1.0 if a>-1.3 else .6); l=rr.uniform(12,52)
        x,y=938+math.cos(a)*d,FY-8+math.sin(a)*d*1.1+d*d*.0008
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l+l*.12; w=rr.uniform(2,5)
        c.drawLine(x,y,x2,y2,pt((230,70,0),235,w+3)); c.drawLine(x,y,x2,y2,pt((255,205,60),255,w))
    c.drawCircle(938,FY-8,44,pt((255,170,40),190,0,24)); c.drawCircle(938,FY-8,16,pt((255,255,225),255,0,7))
over(bg,sk(sparks))
for i in range(12):
    a=rng.uniform(-1.4,-.1); d=rng.uniform(60,230); s=rng.uniform(6,15); x,y=950+math.cos(a)*d*.6,FY-10+math.sin(a)*d
    over(bg,inkit(layer([sh(2,IRON,(x,y,0),rot(rng.uniform(0,3),rng.uniform(0,3),0),(s,s*.7,s*.6,2))],(x-26,y-26,x+26,y+26),zmax=28),2))
# hand flash
def flash(c):
    c.drawCircle(HAND[0]+62,HAND[1]-4,58,pt((255,60,90),110,0,30)); c.drawCircle(HAND[0]+62,HAND[1]-4,15,pt((255,255,255),245,0,8))
    rr=random.Random(4)
    for i in range(9):
        a=rr.uniform(0,6.28); x,y=HAND[0]+62,HAND[1]-4; q=skia.Path(); q.moveTo(x,y)
        for j in range(6): x+=math.cos(a)*19+rr.uniform(-11,11); y+=math.sin(a)*19+rr.uniform(-11,11); q.lineTo(x,y)
        c.drawPath(q,pt((225,20,70),220,6.5)); c.drawPath(q,pt((255,235,240),255,2.6))
over(bg,sk(flash))
# dust
def dust(c):
    rr=random.Random(6)
    for i in range(26):
        x=rr.choice([rr.uniform(20,190),rr.uniform(410,560),rr.uniform(860,1070)]); c.drawCircle(x,FY-rr.uniform(-4,34),rr.uniform(14,40),pt((186,186,196),rr.uniform(30,80),0,14))
over(bg,sk(dust))
# foreground, out of focus
put('bolt',1010,330,46,mb=17,dof=1.6)
# ---- text
import glob
fp1=[f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if 'Poppins-Black.ttf' in f or 'Poppins-ExtraBold.ttf' in f]
fp1=fp1[0] if fp1 else [f for f in glob.glob('/root/.claude/skills/**/fonts/*.ttf',recursive=True) if 'Poppins' in f][0]
tf=skia.Typeface.MakeFromFile(fp1)
def text(c,s,x,y,sz,c1,c2,rotd=0,ol=10,sp=.045):
    f=skia.Font(tf,sz); xs=[];w=0
    for ch in s: xs.append(w); w+=f.measureText(ch)+sz*sp
    c.save(); c.translate(x-0,y); c.rotate(rotd)
    b=skia.TextBlob.MakeFromPosTextH(s,[q-w/2 for q in xs],0,f)
    c.drawTextBlob(b,3,9,pt((10,10,16),90,ol+4,7)); c.drawTextBlob(b,0,0,pt((16,17,24),255,ol+8)); c.drawTextBlob(b,0,0,pt((255,255,255),255,ol-2))
    p=pt(c1); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-sz*.72),skia.Point(0,0)],[skia.Color(*c1),skia.Color(*c2)])); c.drawTextBlob(b,0,0,p); c.restore()
def txt(c):
    text(c,"MAGNET",150,226,44,(255,70,80),(190,0,24),0,8); text(c,"STEEL",950,226,44,(150,175,205),(66,82,108),0,8)
    text(c,"MAX FIELD!",306,440,86,(255,84,92),(196,0,30),-6,13)
over(bg,sk(txt))
# finishing: tiny bloom, contrast
b=G(np.clip(bg-.93,0,1),14); img=np.clip(bg+b*.5,0,1)
img=np.clip((img-.5)*1.04+.5,0,1)
cv2.imwrite('frame_A.png',(img[...,::-1]*255+.5).astype(np.uint8)); print('total s',round(time.time()-t0,1))
