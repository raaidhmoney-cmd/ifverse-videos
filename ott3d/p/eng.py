import sys,math,os,random,json; sys.path.insert(0,'/home/claude/ott3d'); sys.path.insert(0,'/home/claude/ott3d/p'); os.chdir('/home/claude/ott3d/p')
import numpy as np,cv2,skia,chars as K
cv2.setNumThreads(1)
import bpy
from mathutils import Vector,Quaternion
import re
W,H,FPS,OVER=1080,1920,30,1.3
CAMS=eval('dict('+re.search(r'CAMS=dict\((.*?)\)\ndef',open('sets.py').read(),re.S)[1]+')'); F32=np.float32
class Cam:
    def __init__(s,loc,tgt,lens,roll=0,w=W,h=H):
        q=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll)); s.R=np.array(q.to_matrix(),F32); s.o=np.array(loc,F32); s.f=lens/36*h; s.w,s.h=w,h; u=s.R[:,0]; v=s.R[:,1]; s.roll=math.degrees(math.atan2(-u[2],v[2])) if abs(v[2])>1e-3 else 0
    def p(s,P): c=(np.asarray(P,F32)-s.o)@s.R; d=-c[...,2]; return s.w/2+s.f*c[...,0]/d, s.h/2-s.f*c[...,1]/d, d
    def pt(s,P): x,y,d=s.p(P); return float(x),float(y),float(d)
def shifted(k,dl=(0,0,0),dt=(0,0,0),lens=0,roll=0,sh=(0,0)):
    l,t,f,r=CAMS[k]; X_=t[0]+dt[0]; return Cam((X_+sh[0],l[1]+dl[1],l[2]+dl[2]+sh[1]),(X_+sh[0]*.3,t[1]+dt[1],t[2]+dt[2]),f+lens,0.)   # always level: the tilted look was rejected
PL={}
import ctypes; _L=ctypes.CDLL('./splat.so'); _p=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
def soften(ds):
    """small depth steps become slopes, so outlines never break up"""
    k9=np.ones((13,13),np.uint8); rg=(cv2.dilate(ds,k9)-cv2.erode(ds,k9))/ds; wt=cv2.GaussianBlur((rg<.075).astype(F32),(0,0),1.5)*(rg<.075); return ds*(1-wt)+cv2.GaussianBlur(ds,(0,0),4.)*wt
def plate(k):
    if k not in PL:
        PL.clear()
        z=np.load(k+'.npz'); im=z['im']; dep=z['z']; tw,th=int(1080*OVER),int(1920*OVER)
        if im.shape[1]!=tw: im=cv2.resize(im,(tw,th),interpolation=cv2.INTER_CUBIC); dep=cv2.resize(dep,(tw,th),interpolation=cv2.INTER_NEAREST)
        g_=cv2.GaussianBlur(im,(0,0),1.5); im=cv2.addWeighted(im,1.55,g_,-.55,0)      # crisper set texture
        h,w=im.shape[:2]; l,t,f,r=CAMS[k]; c=Cam(l,t,f/OVER,r,w,h); ds=np.minimum(cv2.erode(dep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),42).astype(F32)
        ds=soften(ds); k7=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
        X,Y=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5); ray=np.dstack([(X-w/2)/c.f,-(Y-h/2)/c.f,-np.ones_like(X)]).astype(F32)*ds[...,None]
        bg={}
        if os.path.exists(k+'_bg.npz'):                                                                            # same set without lamps and trees: shown where the camera looks past them
            z=np.load(k+'_bg.npz'); i2=cv2.resize(z['im'],(w,h),interpolation=cv2.INTER_CUBIC); d2=cv2.resize(z['z'],(w,h),interpolation=cv2.INTER_NEAREST); i2=cv2.addWeighted(i2,1.55,cv2.GaussianBlur(i2,(0,0),1.5),-.55,0); d2=np.minimum(cv2.erode(d2,k7),42).astype(F32); bg=dict(im2=i2,XW2=np.ascontiguousarray((ray/ds[...,None]*soften(d2)[...,None]@c.R.T+c.o).astype(F32)))
        PL[k]=dict(**bg,im=im,XW=np.ascontiguousarray((ray@c.R.T+c.o).astype(F32)),w=w,h=h,c=c,z=ds,xy=np.empty((h,w,3),F32))
    return PL[k]
HOLE=[None,None]
def solve(k,cam,j=(0,0)):
    p=plate(k); U=np.empty((H,W,2),F32); Z=np.empty((H,W),F32); R=np.ascontiguousarray(cam.R,F32); o=np.ascontiguousarray(cam.o,F32)
    _L.splat(_p(p['XW']),p['h'],p['w'],_p(R),_p(o),ctypes.c_float(cam.f),W,H,ctypes.c_float(j[0]),ctypes.c_float(j[1]),_p(U),_p(Z),_p(p['xy'])); hz=(Z<0).astype(np.uint8); HOLE[0]=hz; HOLE[1]=None
    if 'im2' in p and hz.mean()>2e-4:
        U2=np.empty((H,W,2),F32); Z2=np.empty((H,W),F32); _L.splat(_p(p['XW2']),p['h'],p['w'],_p(R),_p(o),ctypes.c_float(cam.f),W,H,ctypes.c_float(j[0]),ctypes.c_float(j[1]),_p(U2),_p(Z2),_p(p['xy'])); HOLE[1]=U2
    return U
def warp(k,U,blur=0,occ=None):
    p=plate(k); o=cv2.remap(p['im'],U[...,0]-.5,U[...,1]-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); m=None; q=HOLE[0]
    if q is not None and q.any():
        q=cv2.dilate(q,np.ones((3,3),np.uint8)); g=(cv2.GaussianBlur(q*255,(5,5),0)>90)[...,None]
        if HOLE[1] is not None: U2=HOLE[1]; b=cv2.remap(p['im2'],U2[...,0]-.5,U2[...,1]-.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        else: b=cv2.GaussianBlur(cv2.medianBlur(o,15),(0,0),1.2)
        o=np.where(g,b,o)
    if occ: z=cv2.remap(p['z'],U[...,0]-.5,U[...,1]-.5,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); m=cv2.GaussianBlur((z<occ).astype(np.uint8)*255,(3,3),0)
    return (cv2.GaussianBlur(o,(0,0),blur) if blur>.2 else o),m
TK={}
def cut(k,anchor):
    if k not in TK:
        a=np.load(k+'.npy'); h,w=a.shape[:2]; ys,xs=np.where(a[...,3]>8); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; l,t,f,r=CAMS[k[1]] if k!='TZ' else CAMS['M']; c=Cam(l,t,f/OVER,r,w,h); ax,ay,d=c.pt(anchor); TK[k]=[np.ascontiguousarray(a[y0:y1,x0:x1]),ax-x0,ay-y0,d,c.f,c.roll,None]
    return TK[k]
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def outb(x,s=1.9): x=min(max(x,0),1)-1; return x*x*((s+1)*x+s)+1
def ein(x,p=2.5): return min(max(x,0),1)**p
def eout(x,p=3): return 1-(1-min(max(x,0),1))**p
def lerp(a,b,t): return tuple(lerp(p,q,t) for p,q in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*t
def nz(t,s): return math.sin(t*2.1+s)*.5+math.sin(t*3.7+s*2.3)*.3+math.sin(t*6.1+s*1.7)*.2
def shake(t,t0,a): d=t-t0; return (a*math.exp(-7*d)*math.sin(d*62),a*math.exp(-7*d)*math.cos(d*51)) if d>=0 else (0,0)
# ------- light on the 2D actors: warm rim from the sun side, cool form shadow on the other, tint per scene
LT=dict(day=((1,1,1),(255,250,222),.62,(38,40,92),.30,(-1,-1)),gold=((1.03,.95,.86),(255,214,140),.8,(86,40,92),.32,(-1,-.8)),dusk=((1.0,.93,.97),(255,206,164),.62,(48,28,96),.34,(1,-.5)),night=((.95,.95,1.04),(196,222,255),.9,(12,22,80),.36,(1,-1)))
def lit(a,s,L):
    tint,rc,ra,sc,sa,(dx,dy)=L; A=a[...,3].astype(F32)/255; rgb=a[...,:3].astype(F32); lum=rgb.max(2)/np.maximum(A,.05); keep=np.clip((lum-52)/60,0,1); h,w=A.shape
    def sh(d,b): B=cv2.GaussianBlur(A,(0,0),max(.6,b)); return cv2.warpAffine(B,np.float32([[1,0,d*-dx],[0,1,d*-dy]]),(w,h))
    rim=np.clip(1-sh(17*s,3.5*s)*1.05,0,1)*A*keep*ra; form=cv2.warpAffine(cv2.GaussianBlur(A,(0,0),30*s),np.float32([[1,0,46*s*dx],[0,1,46*s*dy]]),(w,h)); form=np.clip((1-form)*1.5,0,1)*A*sa*(.35+.65*keep)
    rgb*=np.array(tint,F32); f=form[...,None]; rgb=rgb*(1-f)+np.array(sc,F32)*A[...,None]*f; f=rim[...,None]; rgb=rgb*(1-f)+np.array(rc,F32)*A[...,None]*f
    g=np.linspace(1.07,.86,h,dtype=F32)[:,None,None]; rgb*=1+(g-1)*(.35+.65*keep[...,None])
    a=a.copy(); a[...,:3]=np.minimum(np.clip(rgb,0,255),a[...,3:].astype(F32)).astype(np.uint8); return a
SC={};CUR=dict(i={},L='day')
def raster(fn,s):
    x0,y0,x1,y1=-250,-160,1650,1960; w,h=int((x1-x0)*s)+2,int((y1-y0)*s)+2; a=np.zeros((h,w,4),np.uint8); S=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType); cv=S.getCanvas(); cv.scale(s,s); cv.translate(-x0,-y0); fn(cv); S.flushAndSubmit(); ys,xs=np.where(a[...,3]>0)
    if not len(ys): return None
    X0,X1,Y0,Y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3; return np.ascontiguousarray(a[Y0:Y1,X0:X1]),x0+X0/s,y0+Y0/s
def sprite(cv,cam,P,h,fn,flip=False,rot=0,foot=1738,sq=1,alpha=1,sx=1,id=None):
    x,y,d=cam.pt(P)
    _l=sys._getframe(1).f_lineno; CUR['i'][_l]=_n=CUR['i'].get(_l,0)+1; i=(_l,_n) if id is None else (_l,'id',id)
    if d<.3: return
    s=cam.f*h/1800/d
    if i not in SC:
        q=min(s,1.5); r=raster(fn,q); SC[i]=None if r is None else (skia.Image.fromarray(lit(r[0],q,LT[CUR['L']]),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),r[1],r[2],q)
    if SC[i] is None: return
    im,ox,oy,q=SC[i]; cv.save(); cv.translate(x,y); cv.rotate(cam.roll+rot); cv.scale((-s if flip else s)*sx,s*sq); cv.translate(ox-700,oy-foot); cv.scale(1/q,1/q); p=skia.Paint(AntiAlias=True)
    if alpha<1: p.setAlphaf(alpha)
    cv.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell()),p); cv.restore()
def cutout(cv,k,anchor,cam,P,rot=0,sx=1,sy=1,scale=1,piv=0,alpha=1,flip=False,blur=0):
    T=cut(k,anchor); a,ax,ay,d0,f0,r0,im=T
    if im is None: T[6]=im=skia.Image.fromarray(a,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)
    x,y,d=cam.pt(P); s=(cam.f/d)/(f0/d0)*scale; cv.save(); cv.translate(x,y); cv.rotate(rot+cam.roll-r0); cv.scale((-s if flip else s)*sx,s*sy); cv.translate(-ax,-ay+piv); p=skia.Paint(AntiAlias=True)
    if alpha<1: p.setAlphaf(alpha)
    if blur: p.setImageFilter(skia.ImageFilters.Blur(blur,blur))
    cv.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.Mitchell()),p); cv.restore()
def shadow(cv,cam,P,rx,ry,a=95,cast=1.5,col=(24,40,62)):
    pts=[]
    for i in range(28): t=i*2*math.pi/28; c,s=math.cos(t),math.sin(t); k=cast if (c*.75+s*.66)>0 else 0; pts.append((P[0]+rx*c+k*.75,P[1]+ry*s+k*.66,(P[2] if len(P)>2 else 0)+.02))
    x,y,d=cam.p(np.array(pts,F32)); p=skia.Path(); p.addPoly([skia.Point(float(u),float(v)) for u,v in zip(x,y)],True); cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(a)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(1.5,float(60/d.mean())))))
def puff(cv,x,y,r,a,col=(236,214,176)):
    if a<=0 or r<=0: return
    for dx,dy,k in((-.55,.12,.62),(.5,.18,.66),(.05,-.28,.8),(-.1,.25,.7)): X,Y,R=x+dx*r,y+dy*r,k*r; cv.drawCircle(X,Y,R*1.15,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(X-R*.25,Y-R*.3),R*1.15,[skia.Color(*[min(255,c+16) for c in col],int(230*a)),skia.Color(*col,int(170*a)),skia.Color(*col,0)],[0,.62,1])))
def burst(cv,cam,P,t,n=18,v=2.2,r=40,col=(236,214,176),life=.8,flat=.35,seed=1):
    g=random.Random(seed)
    for i in range(n):
        a=i*2*math.pi/n+g.uniform(-.2,.2); q=t/(life*g.uniform(.7,1.2)); k=v*g.uniform(.6,1.1)*eout(q); up=g.uniform(.1,.6)*eout(q)
        if 0<q<1: x,y,d=cam.pt((P[0]+k*math.cos(a),P[1]+k*math.sin(a)*flat,P[2]+.1+up)); puff(cv,x,y,(r*.4+r*q)*cam.f/d/190*g.uniform(.7,1.2),(1-q)**.9,col)
def front(cv,cam,t,pts,cols=((60,142,50),(98,178,60),(138,204,80)),fl=True,bl=7):
    cv.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl,bl)))
    for i,(x,y,n) in enumerate(pts):
        u,v,d=cam.pt((x,y,0)); s=cam.f/d; r=random.Random(i*7+3); n=n*2; hd=[]
        for k in range(n):
            a=(k-(n-1)/2)*.085+r.uniform(-.14,.14)+.05*math.sin(t*2.4+k*.6+i); h=s*r.uniform(.3,.62); x0=u+(k-(n-1)/2)*s*.036; w=s*r.uniform(.014,.026); p=skia.Path(); p.moveTo(x0-w,v+s*.05); p.quadTo(x0-w+h*a*.25,v-h*.6,x0+h*a,v-h); p.quadTo(x0+w+h*a*.4,v-h*.5,x0+w,v+s*.05); p.close(); c=cols[k%3]; cv.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,v),skia.Point(0,v-h)],[skia.Color(*[int(q*.7) for q in c],0),skia.Color(*[int(q*.8) for q in c],235),skia.Color(*c)],[0,.42,1])))
            if k%5==2: hd.append((x0+h*a,v-h,s*r.uniform(.06,.08),a))
        for cx,cy,q,a in(hd if fl else()):
            for g in range(5): e=g*2*math.pi/5+a; X,Y=cx+q*.62*math.cos(e),cy+q*.5*math.sin(e); cv.drawOval(skia.Rect.MakeLTRB(X-q*.68,Y-q*.6,X+q*.68,Y+q*.6),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(cx,cy),q*1.5,[skia.Color(150,20,28),skia.Color(230,48,42),skia.Color(255,96,72)],[0,.5,1])))
            cv.drawCircle(cx,cy,q*.3,K.P((40,24,36)))
    cv.restore()
SKY=[None]
def birds(cv,cam,t,col=(52,60,88),y0=17):
    for i in range(5): x,y,d=cam.pt((-14+t*1.5+i*1.5-(i%2)*.4,40,y0+i*.55*(1 if i%2 else -1)+.3*math.sin(t*2+i))); s=.62*cam.f/d; w=.25+.75*abs(math.sin(t*7+i*1.3)); p=skia.Path(); p.moveTo(x-s,y-s*.5*w); p.quadTo(x-s*.4,y-s*.6*w,x,y); p.quadTo(x+s*.4,y-s*.6*w,x+s,y-s*.5*w); cv.drawPath(p,K.P(col,1,max(2.2,s*.17)))
    if SKY[0]: SKY[0](cv)
def rays(cv,cx,cy,q,col=(255,255,255),n=46,r0=(640,800)):
    r=random.Random(int(q*8))
    for i in range(n): a=i*2*math.pi/n+r.uniform(-.05,.05); R=r.uniform(*r0); w=r.uniform(.006,.022); p=skia.Path(); p.moveTo(cx+R*math.cos(a),cy+R*math.sin(a)); p.lineTo(cx+1900*math.cos(a-w),cy+1900*math.sin(a-w)); p.lineTo(cx+1900*math.cos(a+w),cy+1900*math.sin(a+w)); p.close(); cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*col,int(210*(1-q)))))
def shafts(im,t,x0=-120,ang=34,col=(255,238,196),a=.20,n=5,seed=3):
    h,w=H//6,W//6; Y,X=np.mgrid[0:h,0:w].astype(F32); u=(X*6-x0)*math.cos(math.radians(ang))+(-Y*6)*math.sin(math.radians(ang)); v=(X*6-x0)*math.sin(math.radians(ang))+Y*6*math.cos(math.radians(ang)); s=np.zeros((h,w),F32); r=random.Random(seed)
    for i in range(n): c=-520+i*230+r.uniform(-50,50)+16*math.sin(t*.7+i); wd=r.uniform(46,105); s+=np.exp(-((u-c)/wd)**2)*(.6+.4*math.sin(t*.9+i*1.7))
    s*=np.clip(1-v/2100,0,1)**1.2*np.clip((v+500)/600,0,1); s=cv2.resize(cv2.GaussianBlur(s,(0,0),5),(W,H))[...,None]*a; f=im.astype(F32); return (f+(np.array(col,F32)-f)*np.clip(s,0,.5)).astype(np.uint8)
def motes(cv,t,n=26,col=(255,250,220),a=150,seed=5,up=26):
    r=random.Random(seed)
    for i in range(n): x=(r.random()*1180+30*math.sin(t*.8+i)+t*14)%1180-50; y=(r.random()*1980-t*up*r.uniform(.5,1.4))%1980-30; q=r.uniform(2,6.5); k=.5+.5*math.sin(t*2.3+i*1.9); cv.drawCircle(x,y,q*2.4,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),q*2.4,[skia.Color(*col,int(a*k)),skia.Color(*col,0)])))
def arrow(cv,x,y,s,q,col=(255,206,40)):
    """fat bevelled arrow that drops in and bounces, pointing down"""
    if q<=0: return
    k=outb(q/.22,2.2); y=y-420*(1-min(1,k))-(14*abs(math.sin(q*7)) if q>.3 else 0); cv.save(); cv.translate(x,y); cv.scale(s,s); pts=[(-38,-230),(38,-230),(38,-110),(92,-110),(0,0),(-92,-110),(-38,-110)]; sh=K.poly([(a+12,b+16) for a,b in pts]); cv.drawPath(sh,skia.Paint(AntiAlias=True,Color=skia.Color(20,14,30,110),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); K.rpoly(cv,pts,col,16,17); cv.restore()
TF=skia.Typeface.MakeFromFile('/home/claude/tt/t2d/toon2d/fonts/Poppins-ExtraBold.ttf')
def caption(cv,t,CAP):
    """CAP: list of (start,end,text,colour). CAPS words are yellow"""
    for s,e,x,col in CAP:
        if s<=t<e:
            k=.70+.30*outb((t-s)/.15,2.8); F=skia.Font(TF,98); F.setEdging(skia.Font.Edging.kAntiAlias); ws=x.split(' '); sp=F.measureText(' '); hi=[q!=q.lower() and q.strip('.,!?')==q.strip('.,!?').upper() and len(q.strip('.,!?'))>0 for q in ws]; tx=[q.lower() for q in ws]; w=[F.measureText(q) for q in tx]; tot=sum(w)+sp*(len(ws)-1); m=min(1,940/tot); cv.save(); cv.translate(540,1372); cv.rotate(-1.6*(1-min(1,(t-s)/.2))); cv.scale(k*m,k*m); px=-tot/2
            for pas in(0,1,2):
                qx=px
                for q,ww,h_ in zip(tx,w,hi):
                    b=skia.TextBlob.MakeFromString(q,F)
                    if pas==0: p=skia.Paint(AntiAlias=True,Color=skia.Color(18,10,24,120),Style=skia.Paint.kStroke_Style,StrokeWidth=30,StrokeJoin=skia.Paint.kRound_Join,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)); cv.drawTextBlob(b,qx,14,p)
                    elif pas==1: p=skia.Paint(AntiAlias=True,Color=skia.Color(24,16,28),Style=skia.Paint.kStroke_Style,StrokeWidth=27,StrokeJoin=skia.Paint.kRound_Join); cv.drawTextBlob(b,qx,8,p); cv.drawTextBlob(b,qx,0,p)
                    else: c0,c1=((255,232,96),(255,186,24)) if h_ else col; cv.drawTextBlob(b,qx,0,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,-72),skia.Point(0,6)],[skia.Color(*c0),skia.Color(*c1)])))
                    qx+=ww+sp
            cv.restore(); return
yy,xx=np.mgrid[0:H,0:W]; VG=(1-.17*(((xx/W-.5)**2+(yy/H-.5)**2)*2)**1.5)[...,None].astype(F32); LUT0=np.arange(256,dtype=F32)
GR=dict(day=(1.012,1.0,.985),gold=(1.03,1.0,.96),dusk=(1.03,.99,1.02),night=(.97,1.0,1.04))
def grade(im,L):
    q=cv2.resize(cv2.subtract(im,(208,208,208,0)),(W//4,H//4),interpolation=cv2.INTER_AREA).astype(F32); q=cv2.resize(cv2.GaussianBlur(q,(0,0),13),(W,H))*(.42 if L=='day' else .6); f=im.astype(F32)+q; f*=VG; f=f*(1+.05*np.sin(np.clip(f,0,255)/255*2*np.pi-np.pi))*np.float32(GR[L]); return np.clip(f,0,255).astype(np.uint8)
def whip(im,d,dr):
    # mirrored neighbour on each side, so no picture edge ever flies through the frame
    v=1-abs(d+.5)/5.5; n=int(420*v)|1; off=int((d+5 if d<0 else d-5)*(-dr)*(70+6*abs(d))); m=max(3,n); g=np.hstack([im[:,::-1],im,im[:,::-1]]); x0=W-off-m; x0=min(max(x0,0),3*W-W-2*m); return cv2.blur(g[:,x0:x0+W+2*m],(m,1))[:,m:m+W].copy()
def punch(im,d,amp=.16):
    z=1+amp*(1-abs(d)/4 if d>=0 else (d+3)/3); acc=np.zeros(im.shape,F32)
    for i in range(22): k=z*(1+.0036*i*(4-abs(d))); acc+=cv2.warpAffine(im,np.float32([[k,0,540*(1-k)],[0,k,960*(1-k)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    return (acc/22).astype(np.uint8)
def surf(im): a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); return a,skia.Surface(a,colorType=skia.kRGBA_8888_ColorType)
