import ctypes, numpy as np, cv2, math, random, time, glob, skia
W,H=1080,1920; S=2
lib=ctypes.CDLL('/home/claude/studio/usb2/metal2.so'); fp=ctypes.POINTER(ctypes.c_float)
lib.render.argtypes=[fp,ctypes.c_int,fp,fp,ctypes.c_int]+[ctypes.c_int]*5+[ctypes.c_float,fp,fp,ctypes.c_int]
lib.setenv3.argtypes=[fp]; lib.settime.argtypes=[ctypes.c_float]
def setenv(key=(1,1,1),gnd=(.62,)*3,rim=(0,0,0),strip=(1,1,1)):
    a=np.array([*key,*gnd,*rim,*strip],np.float32); lib.setenv3(a.ctypes.data_as(fp))
MN={};ML=[]
def mat(n,c,rough=.12,emis=0,coat=1,ao=1,pat=0,sc=1.,alpha=1.):
    MN[n]=len(ML); ML.append([*c,rough,emis,coat,ao,pat,sc,alpha,0,0]); return MN[n]
SIL=mat('sil',(.90,.92,.96),.06,0,.8,1,1); DG=mat('dg',(.15,.18,.25),.18,0,.9,1,1); GOLD=mat('gold',(.98,.68,.22),.12,0,.8,1,1); IRON=mat('iron',(.5,.51,.54),.26,0,.6,1,1)
EYE=mat('eye',(1,.88,.45),.2,1,0,0); EYEB=mat('eyeb',(.45,.92,1),.2,1,0,0); EYEW=mat('eyew',(1,1,1),.2,1,0,0)
def cap(a,b,ra,rb,m,k=0.): return [0,m,k,*a,*b,ra,rb]+[0]*13
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return (np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])@np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]])).ravel().tolist()
def sh(t,m,c,R,dims,k=0.): d=list(dims)+[0]*(9-len(dims)); return [t,m,k,*c,*R,*d]
LIGHTS=[]
def bbox(P,pad=8):
    xs=[];ys=[]
    for p in P:
        if p[0]==0:
            r=max(p[9],p[10]); xs+=[p[3]-r,p[3]+r,p[6]-r,p[6]+r]; ys+=[p[4]-r,p[4]+r,p[7]-r,p[7]+r]
        else: r=max(p[15:20])*1.75; xs+=[p[3]-r,p[3]+r]; ys+=[p[4]-r,p[4]+r]
    return min(xs)-pad,min(ys)-pad,max(xs)+pad,max(ys)+pad
def layer(prims,bb=None,zmax=None,lights=None,ss_=S,wh=None):
    w,h=wh or (W,H); M=np.array(ML,np.float32); P=np.array([p[:24]+[0]*(24-len(p)) for p in prims],np.float32); bb=bb or bbox(prims)
    if zmax is None: zmax=max([max(p[5]+p[9],p[8]+p[10]) if p[0]==0 else p[5]+max(p[15:20])*1.5 for p in prims]+[20])+6
    L=np.array(LIGHTS if lights is None else lights,np.float32).reshape(-1,7)
    x0,y0,x1,y1=max(0,int(bb[0])),max(0,int(bb[1])),min(w,int(bb[2])+1),min(h,int(bb[3])+1); full=np.zeros((h,w,4),np.float32)
    if x1<=x0 or y1<=y0: return full
    # render in a shifted local window to save memory
    Q=P.copy(); Q[:,3]-=x0; Q[:,4]-=y0
    cm=Q[:,0]==0; Q[cm,6]-=x0; Q[cm,7]-=y0; LL=L.copy()
    if len(LL): LL[:,0]-=x0; LL[:,1]-=y0
    ww,hh=x1-x0,y1-y0; out=np.zeros((hh*ss_,ww*ss_,4),np.float32); zb=np.zeros((hh*ss_,ww*ss_),np.float32); LL=np.ascontiguousarray(LL if len(LL) else np.zeros((1,7),np.float32)+1e-3)
    lib.render(Q.ctypes.data_as(fp),len(Q),M.ctypes.data_as(fp),LL.ctypes.data_as(fp),len(L),0,0,ww,hh,ss_,float(zmax),out.ctypes.data_as(fp),zb.ctypes.data_as(fp),ww*ss_)
    full[y0:y1,x0:x1]=cv2.resize(out,(ww,hh),interpolation=cv2.INTER_AREA); return full
def over(bg,L,a=1.): bg*=(1-L[...,3:]*a); bg+=L[...,:3]*a
def addl(bg,L,a=1.): bg+=L[...,:3]*a
def screen(bg,L,a=1.): bg[:]=1-(1-np.clip(bg,0,1))*(1-np.clip(L[...,:3]*a,0,1))
def G(img,s):
    k=4 if s>=6 else 1; h,w=img.shape[:2]
    if k==1: return cv2.GaussianBlur(img,(0,0),s)
    q=cv2.resize(img,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
def sk(draw,wh=None):
    w,h=wh or (W,H); sf=skia.Surface(w,h); c=sf.getCanvas(); c.clear(0); draw(c)
    a=np.array(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def pt(col,a=255,w=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*[int(max(0,min(255,q))) for q in col],int(a)))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def inkit(L,w=3,col=(.05,.055,.08),thr=1.):
    a=cv2.GaussianBlur(cv2.dilate((L[...,3]>.35).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,2*w+1))),(0,0),.8)
    o=np.zeros_like(L); o[...,3]=a
    for j in range(3): o[...,j]=a*col[j]
    # keep transparency inside: only outside the shape
    ins=cv2.erode((L[...,3]>.02).astype(np.float32),np.ones((3,3),np.uint8)); ins=cv2.GaussianBlur(ins,(0,0),.7); o*=(1-ins)[...,None]
    return L+o*(1-L[...,3:])
TF=skia.Typeface.MakeFromFile([f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if 'Poppins-Black.ttf' in f or 'Poppins-ExtraBold.ttf' in f][0]) if [f for f in glob.glob('/usr/share/fonts/truetype/**/*.ttf',recursive=True) if 'Poppins-Black.ttf' in f or 'Poppins-ExtraBold.ttf' in f] else skia.Typeface.MakeFromFile([f for f in glob.glob('/root/.claude/skills/**/fonts/*.ttf',recursive=True) if 'Poppins' in f][0])
def text(c,s,x,y,sz,c1,c2,rotd=0,ol=10,sp=.045,white=True):
    f=skia.Font(TF,sz); xs=[];w=0
    for ch in s: xs.append(w); w+=f.measureText(ch)+sz*sp
    c.save(); c.translate(x,y); c.rotate(rotd); b=skia.TextBlob.MakeFromPosTextH(s,[q-(w-sz*sp)/2 for q in xs],0,f)
    c.drawTextBlob(b,3,9,pt((10,10,16),110,ol+4,7)); c.drawTextBlob(b,0,0,pt((16,17,24),255,ol+8))
    if white: c.drawTextBlob(b,0,0,pt((255,255,255),255,ol-2))
    p=pt(c1); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-sz*.72),skia.Point(0,0)],[skia.Color(*c1),skia.Color(*c2)])); c.drawTextBlob(b,0,0,p); c.restore()
def lp(p,q,t): return tuple(p[i]+(q[i]-p[i])*t for i in range(3))
def fig(J,body,tip,band,eye,o=(0,0),s=1.,face=1,z=0,look=0,horn=None,gl=.54):
    """J: hip,ch,hd (x,y); aN,aF=(sh,el,ha,'fist'|'open'|ang); lN,lF=(hp,kn,ft,toe dx or None)"""
    T=lambda p,zz=0:(o[0]+p[0]*s,o[1]+p[1]*s,z+zz*s); P=[]
    def lim(a,b,c,r0,r1,r2,zz):
        a,b,c=T(a,zz),T(b,zz),T(c,zz); g=lp(b,c,gl); r0,r1,r2=r0*s,r1*s,r2*s
        P.extend([cap(a,b,r0,r1,body,6*s),cap(b,g,r1,r1*.95,body,6*s),cap(lp(b,c,gl+.01),lp(b,c,gl+.05),r1*1.22,r1*1.22,band),cap(lp(b,c,gl+.14),c,r1*1.06,r2,tip,4*s)]); return c
    def arm(A,zz):
        c=lim(A[0],A[1],A[2],26,23,29,zz)
        if A[3]!='fist':
            a0=A[3]
            for da,l in((-1.05,50),(-.5,64),(-.08,68),(.36,62),(.98,46)):
                P.append(cap(c,(c[0]+math.cos(a0+da)*l*s,c[1]+math.sin(a0+da)*l*s,c[2]+6*s),14.5*s,9*s,tip,5*s))
    def leg(A,zz):
        c=lim(A[0],A[1],A[2],33,28,29,zz)
        if A[3] is not None: P.append(cap((c[0],c[1]+12*s,c[2]),(c[0]+A[3][0]*s,c[1]+A[3][1]*s,c[2]),24*s,18*s,tip,6*s))
    arm(J['aF'],-44); leg(J['lF'],-44)
    P.append(cap(T(J['hip']),T(J['ch']),33*s,44*s,body,14*s)); nk=lp(T(J['ch']),T(J['hd']),.55); P.append(cap(T(J['ch']),nk,29*s,20*s,body,12*s))
    P.append(cap(T(J['hd']),T((J['hd'][0]+1,J['hd'][1])),90*s,90*s,body))
    leg(J['lN'],40); arm(J['aN'],50)
    hx,hy=J['hd']; q=math.cos(look),math.sin(look)
    for (a,b) in (((26,-20),(74,3)),) if face==1 else (((-26,-20),(-74,3)),) if face==-1 else (((-50,-6),(-16,6)),((50,-6),(16,6))):
        za=lambda u:math.sqrt(max(0,91**2-u[0]**2-u[1]**2)); ra=lambda u:(u[0]*q[0]-u[1]*q[1],u[0]*q[1]+u[1]*q[0])
        P.append(cap(T((hx+ra(a)[0],hy+ra(a)[1]),za(a)-2),T((hx+ra(b)[0],hy+ra(b)[1]),za(b)-1),9*s,7*s,eye))
    return P
def mblur(L,ang,n):
    n=int(n)|1; k=np.zeros((n,n),np.float32); c=n//2
    cv2.line(k,(int(round(c-math.cos(ang)*c)),int(round(c-math.sin(ang)*c))),(int(round(c+math.cos(ang)*c)),int(round(c+math.sin(ang)*c))),1,1,cv2.LINE_AA); return cv2.filter2D(L,-1,k/k.sum())
def bar(x0,x1,y,mf,frac,left=True):
    I=rot(0,0,0); cx,hw=(x0+x1)/2,(x1-x0)/2; fw=max(6,(hw-14)*frac); fc=(x0+14+fw) if left else (x1-14-fw)
    return layer([sh(2,DG,(cx,y,0),I,(hw,24,9,5)),sh(2,IRON,(cx,y,1),I,(hw-3,21,9,4)),sh(2,DG,(cx,y,4),I,(hw-9,15,8,3)),sh(2,mf,(fc,y,8),I,(fw,11,8,5))],(x0-6,y-34,x1+6,y+34),zmax=30)
def fbm2(h,w,sc,seed=0,oct=5,ax=1.):
    r=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); a=.5
    for i in range(oct):
        n=r.rand(max(2,int(h/sc)+2),max(2,int(w/sc/ax)+2)).astype(np.float32); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); a*=.5; sc=max(2,sc/2)
    return o/(1-.5**oct)
def bolt(c,x,y,x2,y2,rr,col,core=(255,255,240),w=7,br=.35,j=.16,glow=16):
    L=math.hypot(x2-x,y2-y); n=max(4,int(L/26)); nx,ny=-(y2-y)/L,(x2-x)/L; pts=[(x,y)]; d=0
    for i in range(1,n): d=d*.55+rr.uniform(-1,1)*L*j*.55; t=i/n; e=abs(math.sin(math.pi*t))**.5; pts.append((x+(x2-x)*t+nx*d*e,y+(y2-y)*t+ny*d*e))
    pts.append((x2,y2)); p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    c.drawPath(p,pt(col,150,w*2.4,glow)); c.drawPath(p,pt(col,255,w)); c.drawPath(p,pt(core,255,w*.45))
    if w>3:
        for q in pts[1:-1]:
            if rr.random()<br: a=math.atan2(y2-y,x2-x)+rr.uniform(-1.1,1.1); l=rr.uniform(.12,.32)*L; bolt(c,*q,q[0]+math.cos(a)*l,q[1]+math.sin(a)*l,rr,col,core,w*.5,.2,j,glow*.6)
def finish(bg,name,bloom=.5,thr=.93,con=1.04,vig=0.):
    b=G(np.clip(bg-thr,0,3),14)+G(np.clip(bg-thr,0,3),40)*.6; img=bg+b*bloom
    if vig: h,w=bg.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); img=img*(1-vig*np.clip(np.hypot((x-w/2)/w*1.5,(y-h/2)/h*1.4)-.45,0,1)**1.4)[...,None]
    img=np.where(img<.85,img,.85+.15*(1-np.exp(-(np.maximum(img,.85)-.85)/.15))); img=np.clip((img-.5)*con+.5,0,1)
    cv2.imwrite(name,(img[...,::-1]*255+.5+np.random.RandomState(1).uniform(-.5,.5,img.shape)).clip(0,255).astype(np.uint8))
def studio(FY,tint=(1,1,1),c=(560,880)):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.hypot((xx-c[0])/900,(yy-c[1])/1250); g=np.clip(1-.22*np.clip(r-.35,0,1)**1.5,0,1)
    if FY: g=np.where(yy>FY,g*(.92+.08*np.clip((yy-FY)/420,0,1)),g)
    return np.stack([g*t for t in tint],-1).astype(np.float32),yy,xx
def reflect(both,FY,yy,k=.42,fade=330):
    r=np.zeros_like(both); n=H-FY; r[FY:]=both[FY-n:FY][::-1]*(np.clip(1-np.arange(n)/fade,0,1)[:,None,None]**1.4*k)
    g1=np.clip((yy-FY)/110,0,1)[...,None]; g2=np.clip((yy-FY-110)/170,0,1)[...,None]; o=r*(1-g1)+G(r,3.2)*g1; o=o*(1-g2)+G(r,9)*g2; o[:FY]=0; return o
