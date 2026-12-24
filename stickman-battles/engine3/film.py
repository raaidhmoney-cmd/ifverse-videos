from show import *
LIB.sethot(.45); LIB.setworldp(0,1.); cv2.setNumThreads(1); SP=rocks()
def fbm2(h,w,sc,seed=0,oct=5):
    r=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); a=.5
    for i in range(oct):
        ny,nx=max(2,int(h/sc)),max(2,int(w/sc)); n=r.rand(ny,nx).astype(np.float32); n=np.pad(n,((3,3),(3,3)),'wrap'); k=cv2.resize(n,None,fx=w/nx,fy=h/ny,interpolation=cv2.INTER_CUBIC); oy,ox=int(round(3*h/ny)),int(round(3*w/nx)); o+=a*k[oy:oy+h,ox:ox+w]; a*=.5; sc=max(2,sc/2)
    return o/(1-.5**oct)
NZ=fbm2(1024,1024,128,3,6)
def G(img,s):
    k=1 if s<4 else (2 if s<10 else (4 if s<28 else 8)); h,w=img.shape[:2]
    if k==1: return cv2.GaussianBlur(img,(0,0),s)
    q=cv2.resize(img,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); hy,hx=np.mgrid[0:H//2,0:W//2].astype(np.float32)*2
def noise(x,y): return cv2.remap(NZ,np.mod(x,1023).astype(np.float32),np.mod(y,1023).astype(np.float32),cv2.INTER_LINEAR)
S=lambda p,c:((p[0]-c[0])*c[2]+W/2,(p[1]-c[1])*c[2]+H/2)
def ramp(q,kind):
    q=q[...,None]
    if kind=='F': q=q*1.22; c=np.array([.86,.035,.002])+np.clip(q*2.2-.35,0,1)*np.array([.75,.36,.01])+np.clip(q*2.2-1.05,0,1)*np.array([.9,1.15,.40]); a=np.clip(q*3.6-.16,0,1)
    elif kind=='I': q=q*1.15; c=np.array([.10,.34,.90])+np.clip(q*2.2-.30,0,1)*np.array([.20,.50,.55])+np.clip(q*2.2-1.,0,1)*np.array([1.4,1.1,.8]); a=np.clip(q*3.2-.16,0,1)
    elif kind=='W': c=np.array([.03,.46,.42])+np.clip(q*2-.5,0,1)*np.array([.75,.45,.45]); a=np.clip(q*1.7-.20,0,.80)
    else: c=np.array([.52,.55,.60])+np.clip(q*1.6-.35,0,1)*np.array([.36,.34,.31]); a=np.clip(q*1.9-.10,0,.88)
    return c.astype(np.float32),a.astype(np.float32)
def put(bg,q,kind,al=1.,roi=None):
    x0,y0=roi; h,w=q.shape; q=cv2.resize(q,(w*2,h*2),interpolation=cv2.INTER_CUBIC); c,a=ramp(np.clip(q,0,1.4),kind); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*w),min(H,y0+2*h)
    if X1<=X0 or Y1<=Y0: return
    d=bg[Y0:Y1,X0:X1]; a=a[Y0-y0:Y1-y0,X0-x0:X1-x0]*al; d*=1-a; d+=c[Y0-y0:Y1-y0,X0-x0:X1-x0]*a
def grid(x0,y0,x1,y1): x0,y0,x1,y1=[int(v)//2*2 for v in(max(-40,x0),max(-40,y0),min(W+40,x1),min(H+40,y1))]; return (x0,y0),(np.mgrid[0:max(2,(y1-y0)//2),0:max(2,(x1-x0)//2)].astype(np.float32)*2+np.array([y0,x0],np.float32)[:,None,None] if x1>x0+4 and y1>y0+4 else None)
def jet(bg,A,B,r0,r1,kind,t,c,k=1.,speed=1500):
    p,q=S(A,c),S(B,c); z=c[2]; r0*=z; r1*=z; m=max(r0,r1)*2.2; o,g=grid(min(p[0],q[0])-m,min(p[1],q[1])-m,max(p[0],q[0])+m,max(p[1],q[1])+m)
    if g is None: return
    Y,X=g; L=math.hypot(q[0]-p[0],q[1]-p[1])+1e-3; ux,uy=(q[0]-p[0])/L,(q[1]-p[1])/L; a=((X-p[0])*ux+(Y-p[1])*uy); b=(-(X-p[0])*uy+(Y-p[1])*ux); u=a/L; n=noise(a/z*1.1-t*speed,b/z*1.6+200); n2=noise(a/z*2.4-t*speed*1.7,b/z*3.3+600); b=b+(n-.5)*r1*1.3*np.clip(u*2,0,1)
    r=r0+(r1-r0)*np.clip(u,0,1); d=np.exp(-(b/r)**2)*(np.clip(a/12+.6,0,1))*np.clip((L-a)/(r1*.5)+.3,0,1); core=np.exp(-(b/(r*.42))**2)*np.clip(a/10+.6,0,1)*np.clip((L-a)/20,0,1); put(bg,(d*np.clip(n*1.5+n2*.9-.55,0,1.5)*.75+core*.52)*k,kind,1.,o)
def blobs(bg,pts,kind,t,c,k=1.,rise=420,al=1.):
    """pts: world x,y,r ; flame tongues or puffs"""
    if not pts: return
    z=c[2]; s=[(*S(p,c),p[2]*z,(p[3] if len(p)>3 else 1.)) for p in pts]; up=2.6 if kind in'FI' else 1.5; o,g=grid(min(p[0]-p[2]*1.9 for p in s),min(p[1]-p[2]*up*1.25 for p in s),max(p[0]+p[2]*1.9 for p in s),max(p[1]+p[2]*1.7 for p in s))
    if g is None: return
    Y,X=g; n=noise((X-540)/z*1.5+c[0]*1.5,(Y-960)/z*1.0+c[1]+t*rise); n2=noise((X-540)/z*3.2+c[0]*3.2+90,(Y-960)/z*2.2+c[1]*2.2+t*rise*1.9); q=np.zeros(X.shape,np.float32); h,w=X.shape
    for x,y,r,a in s:
        i0,i1,j0,j1=max(0,int((x-r*2-o[0])/2)),min(w,int((x+r*2-o[0])/2)+1),max(0,int((y-r*up*1.3-o[1])/2)),min(h,int((y+r*1.8-o[1])/2)+1)
        if i1<=i0 or j1<=j0: continue
        Xs,Ys=X[j0:j1,i0:i1],Y[j0:j1,i0:i1]; dx=(Xs-x+(n[j0:j1,i0:i1]-.5)*r*1.6)/r; dy=(Ys-y)/r
        if kind in'FI': dy=np.where(dy<0,dy/(up*.62),dy*1.15); dx=dx*(1+np.clip(-dy,0,2)*.55)
        else: dy=dy+(n2[j0:j1,i0:i1]-.5)*1.1
        q[j0:j1,i0:i1]=np.maximum(q[j0:j1,i0:i1],np.exp(-(dx*dx+dy*dy)*1.15)*a)
    put(bg,q*np.clip(n*.9+n2*.9-.18,0,1.3)*k,kind,al,o)
# ---------------- skia helpers
def sk(draw,roi=None):
    x0,y0,x1,y1=roi or (0,0,W,H); x0,y0,x1,y1=max(0,int(x0)),max(0,int(y0)),min(W,int(x1)),min(H,int(y1))
    if x1<=x0 or y1<=y0: return None
    sf=skia.Surface(x1-x0,y1-y0); c=sf.getCanvas(); c.clear(0); c.translate(-x0,-y0); draw(c); a=np.array(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); return a,(x0,y0)
def pt(col,a=255,w=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*[int(max(0,min(255,q))) for q in col],int(max(0,min(255,a)))))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def overs(img,r,al=1.):   # skia layer over a uint8/float display image (0..1)
    if r is None: return
    a,(x0,y0)=r; f=a.astype(np.float32)/255; k=f[...,3:]*al; d=img[y0:y0+a.shape[0],x0:x0+a.shape[1]]; d*=1-k; d+=f[...,:3]*k
fnt=[f for f in glob.glob('/root/.claude/skills/**/fonts/*.ttf',recursive=True) if 'Poppins' in f]+[f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if 'Poppins-Black' in f or 'Poppins-ExtraBold' in f]; TF=skia.Typeface.MakeFromFile(fnt[0])
def text(c,s,x,y,sz,c1,c2,rotd=0,ol=9,sp=.03,sc=1.,a=1.):
    f=skia.Font(TF,sz); xs=[];w=0
    for ch in s: xs.append(w); w+=f.measureText(ch)+sz*sp
    c.save(); c.translate(x,y); c.rotate(rotd); c.scale(sc,sc); c.translate(0,sz*.36); b=skia.TextBlob.MakeFromPosTextH(s,[q-(w-sz*sp)/2 for q in xs],0,f)
    if a<1: c.saveLayerAlpha(None,int(255*a))
    c.drawTextBlob(b,3,8,pt((10,10,16),90,ol+4,7)); c.drawTextBlob(b,0,0,pt((16,17,24),255,ol+9)); c.drawTextBlob(b,0,0,pt((255,255,255),255,ol-1)); p=pt(c1); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-sz*.72),skia.Point(0,0)],[skia.Color(*c1),skia.Color(*c2)])); c.drawTextBlob(b,0,0,p)
    if a<1: c.restore()
    c.restore()
# ---------------- particle events
rr=random.Random(9)
DEB=[]   # t0,sprite,x,y,vx,vy,spin,scale,life
def burst(t,x,y,n,kinds,v,ang=(-2.8,-.35),sc=(.25,.6),life=1.6,spin=9):
    for _ in range(n): a=rr.uniform(*ang); q=v*rr.uniform(.35,1.); DEB.append((t+rr.uniform(0,.03),rr.choice(kinds),x+rr.uniform(-14,14),y+rr.uniform(-14,14),math.cos(a)*q,math.sin(a)*q,rr.uniform(-spin,spin),rr.uniform(*sc),life*rr.uniform(.7,1.)))
KR=['k0','k1','k2','k3','k4','k5']; KI_=['s0','s1','s2','s3']; LVK=['lv']
PUF=[]  # t0,x,y,vx,vy,r,life,kind(S steam,D dust),a
def puff(t,x,y,n,sx,sy,v,r=(40,90),life=(.5,1.1),kind='S',a=.9,dt=.05,vx=0):
    for _ in range(n): PUF.append((t+rr.uniform(0,dt),x+rr.uniform(-sx,sx),y+rr.uniform(-sy,sy),vx+rr.uniform(-v,v),rr.uniform(-v*1.1,-v*.1),rr.uniform(*r),rr.uniform(*life),kind,a*rr.uniform(.6,1.)))
burst(1.0,-205,-160,10,KI_,900,(-3.0,-.1),(.16,.34)); puff(1.0,-205,-170,14,40,40,420,(60,120),(.35,.8))
burst(.02,300,-150,7,KR,700,(-2.4,.2),(.22,.42)); burst(.62,330,-120,3,KR,420,(-2.5,-.6),(.16,.28))
for k in range(12): t=2.25+k*.06; x=70+(k/12)**2.2*320; puff(t,x,-6,2,12,4,120,(24,46),(.3,.5),'D',.75,vx=160)
burst(3.02,440,10,8,KR,300,(-1.6,.4),(.14,.32)); burst(3.92,440,14,4,KR,160,(-1.4,.8),(.12,.24)); burst(4.88,440,14,4,KR,160,(-1.4,.8),(.12,.24))
for k in range(9): puff(4.36+k*.07,470+k*52,350,2,40,14,170,(46,90),(.45,.9))
burst(5.12,560,336,6,KI_,300,(-2.9,-.2),(.10,.2))
for k in range(9): puff(5.75+k*.06,566+rr.uniform(-20,20),338,2,30,6,110,(30,60),(.4,.8))
for i in range(5): puff(6.30+i*.05,400+i*110,340,7,60,20,480,(80,150),(.6,1.2)); burst(6.30+i*.05,400+i*110,340,4,KI_,760,(-2.6,-.5),(.18,.40))
burst(6.82,250,-150,4,KI_,520,(-3.0,-1.2),(.10,.2)); puff(6.88,230,0,6,30,6,220,(34,64),(.35,.6),'D',.8)
puff(7.12,-260,0,16,110,8,360,(50,100),(.5,1.),'D',.9); burst(7.12,-260,-6,16,KR,900,(-2.7,-.45),(.16,.40))
for k in range(10): puff(7.2+k*.08,-260+rr.choice([-90,90]),-4,2,14,6,150,(34,64),(.4,.8),'D',.85); burst(7.2+k*.08,-260+rr.choice([-80,80]),-8,1,KR,500,(-2.4,-.7),(.12,.24))
burst(10.56,240,-450,18,KR,900,(-2.8,.6),(.25,.6)); puff(10.56,240,-440,16,60,60,420,(60,120),(.4,.9),'D',.9)
for k in range(7): u=k/6; burst(10.64+u*.10,-250+u*560,-60-u*330,3,KR,360,(-2.4,.2),(.45,.95),1.6); puff(10.64+u*.1,-250+u*560,-60-u*330,4,30,30,200,(60,110),(.4,.9),'D',.85)
puff(11.14,-14,0,10,40,4,280,(36,70),(.35,.7),'D',.85)
for k in range(18): puff(11.98+k*.06,-14,-160,2,40,60,340,(44,90),(.3,.7))
burst(13.05,-14,-130,22,KR+KI_,1200,(-3.1,0),(.2,.5)); puff(13.05,-14,-120,22,50,50,620,(80,150),(.5,1.1))
for x in(-150,170):
    for k in range(6): burst(13.72+k*.05,x,40+k*60,2,KR,260,(-2.6,-.4),(.16,.34)); puff(13.72+k*.05,x,20+k*50,2,16,20,120,(36,64),(.4,.7),'D',.8)
puff(14.46,0,0,10,160,4,200,(30,56),(.3,.5),'D',.8)
for t,x,y in((14.97,-30,-185),(15.31,30,-185),(15.63,-40,-240)): puff(t,x,y,7,16,16,360,(36,70),(.25,.5))
for k in range(30): puff(16.05+k*.056,rr.uniform(-20,20),-215,2,20,30,300,(40,86),(.35,.8))
puff(17.76,0,-200,20,40,40,640,(70,140),(.4,.9)); burst(17.76,0,-200,10,KI_,1000,(-3.1,0),(.2,.4))
puff(19.72,150,-200,22,110,190,260,(50,110),(.4,.9)); burst(19.72,150,-230,16,KI_,900,(-3.1,0),(.12,.28)); burst(20.66,108,-190,14,KI_,800,(-2.6,.5),(.12,.30)); puff(20.66,108,-190,8,30,60,300,(40,80),(.3,.6))
for k in range(9): burst(20.66+k*.006,-80+k*20,-230,3,KI_,680,(-2.9,-.2),(.20,.50)); puff(20.66+k*.008,-80+k*20,-230,1,14,60,200,(40,70),(.3,.6))
for k in range(8): puff(20.72+k*.05,150+k*8,-4,2,30,4,120,(24,44),(.3,.5),'D',.7)
def drawdeb(bg,t,c,front):
    for i,(t0,sp,x,y,vx,vy,w,sc,life) in enumerate(DEB):
        u=t-t0
        if u<0 or u>life or (i%4==0)!=front: continue
        X,Y=x+vx*u*(1-.18*u),y+vy*u+.5*1900*u*u; 
        if Y>LV(t)+75 and vy*u+950*u*u>0: continue
        if sp=='lv': a=math.atan2(vy+1900*u,vx); LIB  ; stamp(bg,SP[sp],c,X,Y,a,sc)
        else: stamp(bg,SP[sp],c,X,Y,w*u,sc)
def drawpuf(bg,t,c,front):
    for kd in'SD':
        P=[]
        for i,(t0,x,y,vx,vy,r,life,k,a) in enumerate(PUF):
            u=t-t0
            if k!=kd or u<0 or u>life or (i%3==0)!=front: continue
            q=u/life; P.append((x+vx*u*(1-.4*q),y+vy*u*(1-.3*q)-30*u,r*(.45+.85*q**.6),a*(1-q)**.8*min(1,u/.04)))
        if P:
            if kd=='S': blobs(bg,P,'S',t,c,1.15,120)
            else:
                m=bg.copy() if False else None; blobsD(bg,P,t,c)
def blobsD(bg,P,t,c):
    global ramp; r0=ramp
    def r_(q,kind): q=q[...,None]; return (np.array([.36,.26,.20])+np.clip(q*1.5-.3,0,1)*np.array([.30,.24,.19])).astype(np.float32),np.clip(q*1.9-.1,0,.85).astype(np.float32)
    ramp=r_; blobs(bg,P,'S',t,c,1.1,90); ramp=r0
# ---------------- backdrop
def backdrop(t,c):
    y=(yy-960)/c[2]+c[1]; r=np.hypot((xx-540)/c[2]*.9,(y+190)*.72)/760.; g=np.clip(1-.17*np.clip(r-.25,0,1.3)**1.4,0,1)[...,None]; bg=g*np.array([.955,.958,.965],np.float32)
    k=.10*np.exp(-((y-900)/260)**2)*np.exp(-(((xx-540)/c[2]+c[0])/620)**2); bg=bg*(1-k[...,None]); return bg.astype(np.float32)
EMB=[(rr.uniform(-800,800),rr.uniform(0,1),rr.uniform(.35,.9),rr.uniform(1.2,2.8),rr.uniform(0,6),rr.uniform(.55,1.5)) for _ in range(46)]
for k in range(8): puff(8.42+k*.05,-200,-890,2,20,40,240,(36,70),(.3,.6))
def embers(c_,t,c,front):
    for x,p,v,r,ph,z in EMB:
        if (z>1.1)!=front: continue
        u=(p+t*v*.10)%1; y=600-u*1700; X=(x+math.sin(t*.8+ph)*40-c[0]*z)*c[2]+540; Y=(y-c[1])*c[2]+960; c_.drawCircle(X,Y,r*z*c[2],pt((120,124,135),95*min(1,u*8)*(1-u)))
def star(c,x,y,r,seed,k,c1=(255,255,255),c2=(255,205,60)):
    q=random.Random(seed); n=11
    for rad,col,o in((r*1.12,(18,18,26),0),(r,c2,0),(r*.62,c1,0)):
        p=skia.Path(); q=random.Random(seed)
        for i in range(n*2): a=math.pi*i/n+seed; R_=rad*(q.uniform(.75,1.15) if i%2==0 else .42); (p.moveTo if i==0 else p.lineTo)(x+math.cos(a)*R_,y+math.sin(a)*R_)
        p.close(); c.drawPath(p,pt(col,255*k))
def ribbons(c_,A,B,t,c,k):
    p,q=S(A,c),S(B,c); L=math.hypot(q[0]-p[0],q[1]-p[1]); c_.save(); c_.translate(*p); c_.rotate(math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))); z=c[2]
    for i in range(15):
        s=((i/15+t*1.5)%1); x=10+s*L; r=(14+s**1.2*118)*z; w=(3+s*8)*z; a=255*k*min(1,s*6,(1-s)*5); st=(i*67-t*900)%360; sw=210+60*math.sin(i*1.7); rc=skia.Rect(x-r*.34,-r,x+r*.34,r); c_.drawArc(rc,st,sw,False,pt((10,95,90),a*.75,w+5)); c_.drawArc(rc,st,sw,False,pt((60,215,195) if i%3 else (255,255,255),a,w))
    r0=random.Random(int(t*30))
    for i in range(16): r=r0.uniform(-1,1); s=r0.uniform(0,.75); l=r0.uniform(.1,.25); f=lambda q_:(q_*L,r*(12+q_**1.2*118)*z); c_.drawLine(*f(s),*f(s+l),pt((30,140,130),150*k,2.4*z))
    c_.restore()
# ---------------- HUD
def heads():
    o={}
    for w in'FIEW':
        J_=solve([0,0,1]+list(PO['idle'])); hd=J_['hd']; im=np.zeros((230,230,4),np.float32); P=[p for p in rig(J_,w,0.) if (p[0]==0 and min(math.hypot(p[3]-hd[0],p[4]-hd[1]),math.hypot(p[6]-hd[0],p[7]-hd[1]))<118 and p[4]<hd[1]+58 and p[7]<hd[1]+58) or (p[0]!=0 and math.hypot(p[3]-hd[0],p[4]-hd[1])<130)]
        for jx,jy in((.25,.25),(.75,.75),(.75,.25),(.25,.75)): draw(P,(hd[0],hd[1]-18,1.15),[],im,.25,jx,jy,110,1,230,230)
        im[...,:3]*=.70; im=ink(im,4); a=im[...,3:].clip(0,1); rgb=tone(im[...,:3]/np.maximum(a,1e-3)); o[w]=(cv2.resize(np.dstack([rgb*a,a]).astype(np.float32),(116,116),interpolation=cv2.INTER_AREA))
    return o
HD=heads(); OUTT=dict(W=11.0,E=13.45,F=21.05); HX=dict(F=(160,190),I=(318,190),E=(762,190),W=(920,190)); HC=dict(F=(235,60,20),I=(60,150,240),E=(125,150,50),W=(20,165,145))
def hud(img,t):
    def d(c):
        for w,(x,y) in HX.items():
            o=t>=OUTT.get(w,99); u=t-OUTT.get(w,99); s=1+(.25*math.exp(-u/.12)*math.cos(u*30) if o else 0); c.drawCircle(x,y,68*s,pt((16,17,24))); c.drawCircle(x,y,61*s,pt((255,255,255))); c.drawCircle(x,y,55*s,pt((175,178,186) if o else HC[w]))
        n=max(0,20-int(t)) if t<20.0 else 0; f=t-int(t); fr=max(0,1-t/20.); hot=t>=15 and t<20.6; s=1+(.20*math.exp(-f/.12) if hot else .05*math.exp(-f/.1)); x,y=540,190
        c.drawCircle(x,y,94*s,pt((16,17,24))); c.drawCircle(x,y,85*s,pt((255,255,255))); c.drawCircle(x,y,75*s,pt((150,18,10) if hot and f<.22 else (26,28,38))); c.drawArc(skia.Rect(x-79*s,y-79*s,x+79*s,y+79*s),-90,360*fr,False,pt((255,60,20) if hot else (255,130,24),255,12)); text(c,str(n),x,y,86,(255,244,210),(255,150,30),0,6,sc=s)
    overs(img,sk(d,(0,60,W,330)))
    for w,(x,y) in HX.items():
        h=HD[w]; o=t>=OUTT.get(w,99); q=h.copy()
        if o: l=q[...,:3].mean(-1,keepdims=True); q[...,:3]=l*.8
        r=img[y-64:y+52,x-58:x+58]; r*=1-q[...,3:]; r+=q[...,:3]
    def x_(c):
        for w,(x,y) in HX.items():
            u=t-OUTT.get(w,99)
            if u>=0: k=min(1,u/.10); s=1+(1-k)*1.2; r=46*s; [c.drawLine(x-r,y-r*g,x+r,y+r*g,pt(col,255*k,wd)) for col,wd in(((16,17,24),24),((255,40,30),14)) for g in(1,-1)]
    overs(img,sk(x_,(0,60,W,330)))
def pop(u,d=.16): return 0 if u<0 else (e_(min(1,u/d),'back'))
def words(img,t,c):
    def d(k):
        if t<2.0: a=1 if t<1.75 else (2.0-t)/.25; text(k,'LAST ONE STANDING WINS',540,372,62,(255,196,40),(240,60,10),0,8,sc=.94+.06*min(1,t/.1),a=max(.01,a))
        for w,x,y,ro,te in(('W',862,470,8,12.2),('E',640,470,-7,14.4),('F',820,1500,-8,22.1)):
            u=t-OUTT[w]
            if 0<=u and t<te: text(k,'OUT!',x,y,120,(255,90,70),(190,10,10),ro,12,sc=2.0-pop(u,.14) if u<.14 else 1.,a=min(1,.2+u/.08,(te-t)/.2))
        u=t-21.42
        if u>=0: text(k,'ICE WINS!',540,400,140,(150,230,255),(20,100,235),-3,13,sc=pop(u,.22)*(1+.015*math.sin(t*9)))
    overs(img,sk(d,(0,290,W,1640)))
# ---------------- one frame
FL=[(400+i*106,i) for i in range(5)]
def lights(t,c,js):
    L=[]
    if t<1. or 11.95<t<13.05: 
        m=(-205,-160) if t<1. else (-14,-150); L.append([m[0]+60,m[1],110,3.,1.1,.2,200]); L.append([m[0]-60,m[1],110,.3,1.2,2.6,200])
    if 16.02<t<17.76: L+=[[30,-215,110,3.,1.,.2,170],[-30,-215,110,.3,1.2,2.8,170]]
    if 18.6<t<19.7: L+=[[-40,-210,120,2.6,.9,.15,200],[-120,-210,110,.3,1.2,2.6,180]]
    return L
def frame(i):
    t=i/FPS; c=cam(t); bg=backdrop(t,c); a=sk(lambda k:embers(k,t,c,False))
    def lin(r,al=1.): 
        q,(x0,y0)=r; f=(q.astype(np.float32)/255); d=bg[y0:y0+q.shape[0],x0:x0+q.shape[1]]; k=f[...,3:]*al; col=f[...,:3]**2.2; d*=1-k; d+=col*k*1.25
    lin(a); LIB.settime(float(t*1.3)); LIB.sethot(.45); L=9000.; bg=np.ascontiguousarray(bg)
    # pillar
    h,an,al=pillar(t)
    if al==1:
        keep=bg.copy() if h<700 else None; wob=math.sin(t*90)*3*math.exp(-abs(t-7.5)*2) if t<8.3 else 0; stamp(bg,SP['P'],c,PX+wob,700-h,0,1.,(0,0)) if an==0 else stamp(bg,SP['P'],c,PX,0,an,1.,(0,0))
        if keep is not None: q_=int(max(0,min(H,S((0,60),c)[1]))); bg[q_:]=keep[q_:]
    # island
    for k,s_ in(('L',-1),('R',1)):
        u=ISL[k](t)
        if u is None: stamp(bg,SP[k],c)
        elif u<1.6:
            sh_=min(u,.18); y=max(0,u-.14); stamp(bg,SP[k],c,s_*(y*70)+math.sin(u*95)*4*(u<.2),.5*1700*y*y+u*20,s_*y*.55,1.,(s_*300,200))
    stamp(bg,SP['C'],c)
    # ice floor
    if 4.36<t<7.3:
        for x,j in FL:
            t0=4.40+j*.085; q=e_(np.clip((t-t0)/.16,0,1),'back') if t>t0 else 0
            if q<=0: continue
            tb=6.30+abs(x-566)/900; u=max(0,t-tb); sag=8*math.exp(-((x-566)/130)**2)*np.clip((t-5.75)/.5,0,1); y_=330+sag+.5*1900*u*u; an_=(1 if j%2 else -1)*u*2.2
            for q_ in(-46,10,58): (u<.9) and stamp(bg,SP[f's{(j+q_)%5}'],c,x+q_,y_+34,math.pi+an_+.05*q_/40,q*(.42+.2*((j*7+q_)%3)/2),(0,14))
            stamp(bg,SP[f'f{j}'],c,x,y_-(1-q)*10,an_,q,(0,20))
    drawpuf(bg,t,c,False); drawdeb(bg,t,c,False)
    # boulder: EARTH holds, throws
    if 8.86<t<9.95:
        if t<9.24: J_=J('E',t); p=((J_['wN'][0]+J_['wF'][0])/2,(J_['wN'][1]+J_['wF'][1])/2-66); s_=pop(t-8.86,.2)
        else: u=t-9.24; J_=J('E',9.24); p=((J_['wN'][0]+J_['wF'][0])/2+1150*u,(J_['wN'][1]+J_['wF'][1])/2-66+80*u+.5*900*u*u); s_=1.
        stamp(bg,SP['B'],c,*p,(t-9.24)*7 if t>9.24 else 0,.82*s_)
    if t<.02+1/FPS*2 or t<.5:   # opening boulder smashed by WIND
        pass
    js={w:J(w,t) for w in'WEIF'}; Ls=lights(t,c,js); order=['W','E','I','F']
    # ground shadows
    top=S((0,0),c)[1]
    for w in order:
        j=js[w]; x=(j['fN'][0]+j['fF'][0])/2; fy=max(j['fN'][1],j['fF'][1])
        gy=330 if (w=='F' and 4.9<t<6.4) else 0
        if abs(x)>(440 if t<13.75 else 205) and gy==0: continue
        k=max(0,1-abs(gy-fy-12)/260)*.42
        if k>.03 and fy<gy+30: X0,Y0=S((x,gy+6),c); rx=88*c[2]; y0,y1=max(0,int(Y0-30)),min(H,int(Y0+30)); 
        else: continue
        if y1>y0: q=np.exp(-((xx[y0:y1]-X0)/rx)**4-((yy[y0:y1]-Y0)/(11*c[2]))**2)*k; bg[y0:y1]*=1-q[...,None]
    mel=0.
    sp=0; tt=[t-.0085,t,t+.0085]
    for w in order:
        if (w=='W' and t>11.2) or (w=='E' and t>13.8) or (w=='F' and t>19.70): continue
        j0,j1=J(w,tt[0]),J(w,tt[2]); c0,c1=cam(tt[0]),cam(tt[2]); mv=max(math.hypot(S(j0[k],c0)[0]-S(j1[k],c1)[0],S(j0[k],c0)[1]-S(j1[k],c1)[1]) for k in('hd','wN','wF','fN','fF','hip')); n=int(min(9,max(2,mv/6))); o=np.zeros((H,W,4),np.float32)
        for k in range(n):
            g=t+((k+.5)/n-.5)*.017; g=max(0,g); P=rig(J(w,g),w,g)
            if w=='I' and mel>0:
                fx=lambda x,y,z,r:(-146+(x+146)*(1+mel*.45),y*(1-mel*.93),z*(1-.5*mel),r*(1-mel*.62)); Q=[]
                for p in P:
                    p=list(p)
                    if p[0]==0: a_=fx(p[3],p[4],p[5],p[9]); b_=fx(p[6],p[7],p[8],p[10]); p[3:6]=a_[:3]; p[6:9]=b_[:3]; p[9],p[10]=a_[3],b_[3]
                    else: a_=fx(p[3],p[4],p[5],1.); p[3:6]=a_[:3]; p[15:19]=[v*(1-mel*.7) for v in p[15:19]]
                    Q.append(p)
                P=Q
            draw(P,cam(g),Ls,o,1/n,((k*.618+.5)%1),((k+.5)/n),110)
        o[...,:3]=np.minimum(o[...,:3],5)*.70; ys,xs=np.where(o[...,3]>.01)
        if len(ys)==0: continue
        y0,y1,x0,x1=max(0,ys.min()-6),min(H,ys.max()+7),max(0,xs.min()-6),min(W,xs.max()+7); q=ink(o[y0:y1,x0:x1],max(2,2.7*c[2]**.7)); d=bg[y0:y1,x0:x1]; d*=1-np.clip(q[...,3:],0,1); d+=q[...,:3]
    if t>19.70:   # FIRE inside the block of ice, pushed over the edge
        u=max(0,t-20.66); x=152+min(u,.42)*330+max(0,u-.42)*210; v=max(0,u-.36); y=.5*2100*v*v; a=min(1.9,2.6*max(0,u-.24)**1.5*2.2); 
        if y<1500:
            o=np.zeros((H,W,4),np.float32); P=rig(solve(raw('F',19.72)[:2]+[-1]+raw('F',19.72)[2:18]),'F',19.7); cc=c
            for q0,q1 in((.25,.25),(.75,.75),(.75,.25)): draw(P,c,[],o,1/3,q0,q1,110)
            o[...,:3]*=.62; o=ink(o,3); ca,sa=math.cos(a),math.sin(a); X0,Y0=S((230,0),c); X1,Y1=S((230+x-152,y),c); M_=np.float32([[ca,-sa,X1-ca*X0+sa*Y0],[sa,ca,Y1-sa*X0-ca*Y0]]); o=cv2.warpAffine(o,M_,(W,H),flags=cv2.INTER_LINEAR); bg*=1-np.clip(o[...,3:],0,1); bg+=o[...,:3]
            k=pop(t-19.70,.12); stamp(bg,SP['cube'],c,152+x-152,y,a,min(1.12,k) if t<19.9 else 1.,(230-152 if t>20.6 else 0,0),.52)
    j=js['F']; hd=j['hd']; hw=0.
    # powers
    mid=lambda a,b:((a['wN'][0]+a['wF'][0])/2+a['s']*26,(a['wN'][1]+a['wF'][1])/2)
    if t<1.02:
        A,B=mid(js['F'],0),mid(js['I'],0); w_=1+.35*t; M_=(-205+12*math.sin(t*23),(A[1]+B[1])/2); jet(bg,A,(M_[0]-8,M_[1]),20,52,'F',t,c,1.3); jet(bg,B,(M_[0]+8,M_[1]),20,52,'I',t,c,1.3)
        blobs(bg,[(M_[0]+44,M_[1]+34,66*w_),(M_[0]+38,M_[1]-50,72*w_),(M_[0]+22,M_[1]-130,44*w_)],'F',t,c,1.2,900); blobs(bg,[(M_[0]-52,M_[1]+30,52*w_),(M_[0]-48,M_[1]-46,54*w_),(M_[0]-40,M_[1]-116,38*w_)],'I',t+3,c,1.2,900); blobs(bg,[(M_[0],M_[1]-6,40*w_)],'S',t,c,1.6,500)
    if 11.98<t<13.08:
        A,B=mid(js['F'],0),mid(js['I'],0); k=min(1,(t-11.98)/.1); w_=1+.35*np.clip((t-12.4)/.6,0,1); q=lambda a,b:a+(b-a)*k; jet(bg,A,(q(A[0],44),q(A[1],-160)),18,56*w_,'F',t,c,1.2); jet(bg,B,(q(B[0],-70),q(B[1],-160)),18,56*w_,'I',t,c,1.2); 
        if k>=1: blobs(bg,[(46,-130,60*w_),(40,-200,44*w_)],'F',t,c,1.1,800); blobs(bg,[(-74,-130,60*w_),(-66,-200,44*w_)],'I',t,c,1.1,800)
    if 4.28<t<4.98:
        A=mid(js['I'],0); k=min(1,(t-4.28)/.09); T_=(500+300*np.clip((t-4.42)/.5,0,1),345); jet(bg,(A[0],A[1]+10),(A[0]+(T_[0]-A[0])*k,A[1]+(T_[1]-A[1])*k),15,42,'I',t,c,1.15)
    if 8.30<t<8.84:   # both shoot up at EARTH, he shrugs it off
        X_,Y_,_=ptop(t); T_=(X_+44,Y_-190); k=min(1,(t-8.30)/.12)
        for w,kd,dy in(('F','F',-30),('I','I',30)): A=mid(js[w],0); jet(bg,A,(A[0]+(T_[0]-A[0])*k,A[1]+(T_[1]+dy-A[1])*k),16,46,kd,t,c,1.15)
        if k>=1: blobs(bg,[(T_[0]+14,T_[1]-20,50),(T_[0]+10,T_[1]-70,36)],'F',t,c,1.1,800); blobs(bg,[(T_[0]+4,T_[1]+40,46)],'I',t,c,1.1,800)
    if 2.16<t<3.06: A=mid(js['W'],0); k=min(1,(t-2.16)/.12,(3.06-t)/.12); B=(js['F']['ch'][0]+30,js['F']['ch'][1]+20); jet(bg,A,B,20,130,'W',t,c,.62*k,900); lin(sk(lambda q:ribbons(q,A,B,t,c,k)))
    if 9.78<t<10.36: A=mid(js['W'],0); k=min(1,(t-9.78)/.1,(10.36-t)/.1); x,y,_=ptop(t); B=(x+30,y+70); jet(bg,A,B,18,96,'W',t,c,.62*k,900); lin(sk(lambda q:ribbons(q,A,B,t,c,k)))
    if 16.02<t<17.78:
        g=np.clip((t-16.)/1.7,0,1); y=(js['F']['wN'][1]+js['I']['wN'][1])/2; blobs(bg,[(22,y+16,(34+34*g)),(30,y-20,30+26*g)],'F',t,c,1.15,800); blobs(bg,[(-22,y+16,(34+34*g)),(-28,y-20,30+26*g)],'I',t,c,1.15,800)
    # FIRE burns
    sq,cq=math.sin(j['q']),math.cos(j['q']); fl=[(hd[0]+sq*80-6,hd[1]-cq*80,25+14*hw),(hd[0]+sq*74+20*cq,hd[1]-cq*74+20*sq,17+10*hw),(hd[0]+sq*70-28*cq,hd[1]-cq*70-28*sq,17+10*hw)]
    if hw>0 and t<20.15 or t>20.15: fl+=[(j['wN'][0],j['wN'][1]-10,24+8*hw),(j['wF'][0],j['wF'][1]-8,20+8*hw)] if hw>0 else []
    elif True: fl+=[(*j['wN'],17),(*j['wF'],15)]
    if t<19.70: blobs(bg,fl,'F',t,c,1.05,620)
    if 18.62<t<19.72:   # FIRE goes all in, then his own fire freezes back to him
        A=mid(js['F'],0); B=mid(js['I'],0); fr=-1 if t<19.40 else e_(np.clip((t-19.40)/.30,0,1),''); k=min(1,(t-18.62)/.08); x1=B[0]+16 if fr<0 else B[0]+16+(A[0]-B[0]-16)*fr; w_=1+.45*np.clip((t-18.7)/.6,0,1)
        jet(bg,A,(A[0]+(x1-A[0])*k,A[1]+(B[1]-A[1])*k),24*w_,74*w_,'F',t,c,1.35)
        if fr<0 and k>=1: blobs(bg,[(x1+26,B[1]+44,60*w_),(x1+20,B[1]-60,66*w_),(x1+30,B[1]-140,46*w_)],'F',t,c,1.2,900); blobs(bg,[(B[0]+4,B[1]+24,38),(B[0]+4,B[1]-34,38)],'I',t,c,1.2,700)
    if 19.40<t<20.72:   # the frozen flame
        q=pop(t-19.40,.26); (t<20.67) and stamp(bg,SP['ff'],c,2,-186,.02,q*(.96+.0*t),(0,20),.97)
    drawpuf(bg,t,c,True); drawdeb(bg,t,c,True)
    def fx(k):
        embers(k,t,c,True)
        for n,(t0,m,x,y) in enumerate(IMP):
            u=t-t0
            if m>=12 and 0<=u<.13: star(k,*S((x,y),c),(70+m*5.2)*c[2]*(.55+u*5),n+int(u*30),1-(u/.13)**2)
        for a_,b_,w,kk in((20.62,20.72,'I','wN'),(14.94,15.05,'F','wN'),(15.28,15.38,'I','wN'),(15.59,15.70,'F','wN'),(6.62,6.86,'F','fN'),(0,0,'F','wN')):
            if a_<t<b_:
                pth=skia.Path(); pts=[S(J(w,t-d*.012)[kk],cam(t-d*.012)) for d in range(7)]; pth.moveTo(*pts[0]); [pth.lineTo(*p) for p in pts[1:]]; k.drawPath(pth,pt((255,120,30) if w=='F' else (90,190,255),130,34*c[2],6)); k.drawPath(pth,pt((255,255,255),190,14*c[2],3))
        if 11.02<t<11.35: u=(t-11.02)/.33; x,y=930,410; r=90*math.sin(u*3.14); [k.drawLine(x-math.cos(a)*r,y-math.sin(a)*r,x+math.cos(a)*r,y+math.sin(a)*r,pt((20,165,145),255,7*(1-u)+2)) for a in(u*1.2,u*1.2+1.57)]
    lin(sk(fx))
    hi=np.clip(bg-1.02,0,3); bg+=G(hi,8)*.16+G(hi,34)*.16; img=tone(bg); img=np.clip(img+(img-.5)*.10*(1-np.abs(img*2-1)),0,1); v=np.clip(np.hypot((xx-540)/760,(yy-960)/1250)-.62,0,1)[...,None]; img=img*(1-.30*v**1.5)
    f=0
    for t0,m in((1.0,.45),(10.56,.35),(13.05,.65),(17.76,.55),(19.72,.35)):
        if 0<=t-t0<.07: f=max(f,m*(1-(t-t0)/.07))
    img=(img*(1-f)+f).astype(np.float32); words(img,t,c); hud(img,t); return (np.clip(img,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        for q in sys.argv[2].split(','): t0=time.time(); im=frame(int(round(float(q)*FPS))); cv2.imwrite(f'/tmp/ref/s_{q}.jpg',im[...,::-1],[1,92]); print(q,round(time.time()-t0,1),flush=True)
    if m=='render':
        import subprocess
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',o+'.part.mp4'],stdin=subprocess.PIPE); t=time.time()
        for i in range(a,b): p.stdin.write(frame(i).tobytes()); (i%15==0) and print(i,round(time.time()-t),flush=True)
        p.stdin.close(); p.wait(); os.rename(o+'.part.mp4',o)
