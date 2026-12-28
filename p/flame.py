"""smooth 2D flame drawn over a rendered still.  draw(im_bgr, P, tail_dir, length, radius, t)
Every motion is a sum of slow sine waves in t that travel from the head to the tail, so it flows and never jumps."""
import math,numpy as np,cv2,skia
def _path(P,D,L,R,t,seed,head=1.0):
    D=np.array(D,float)/np.linalg.norm(D); N=np.array((-D[1],D[0])); up=np.array((0.,-1.)); n=40; a=[]; b=[]
    for i in range(n+1):
        u=i/n; w=(1-u)**.85*R*(1+.0*u)
        wob=lambda k: u*R*(.55*math.sin(7.0*u-t*14+seed+k)+.28*math.sin(13*u-t*23+seed*2+k*1.7))
        c=np.array(P,float)+D*L*u+up*R*.9*u*u+N*wob(0)*.55
        ea=w*(1+.16*math.sin(11*u-t*19+seed)*u**.3); eb=w*(1+.16*math.sin(9*u-t*17+seed+2.1)*u**.3)
        a.append(c+N*ea); b.append(c-N*eb)
    q=skia.Path(); q.moveTo(*a[0])
    for p in a[1:]: q.lineTo(*p)
    for p in b[::-1]: q.lineTo(*p)
    ang=math.atan2(N[1],N[0])   # round head, facing away from the tail
    for j in range(1,18):
        th=math.pi*j/18; p=np.array(P,float)-N*R*math.cos(th)-D*R*head*math.sin(th)*(1+.18*math.sin(5*th+t*13+seed)*(head<1)); q.lineTo(*p)
    q.close(); return q
LAYERS=((1.0,1.0,(255,74,20,235),.10,0.0),(.80,.80,(255,140,22,255),.08,1.7),(.56,.60,(255,208,44,255),.09,3.1),(.33,.40,(255,248,190,255),.10,4.6))
def draw(im,P,D,L,R,t): return draw_many(im,[(P,D,L,R,t)],1.0)
def draw_many(im,fl,head=.55):
    """several flames drawn as one fire: every outer layer first, then every inner one, so no flame outlines another"""
    H,W=im.shape[:2]; s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0)
    for sc_l,sc_r,col,blur,seed in LAYERS:
        for P,D,L,R,t in fl:
            D=np.array(D,float)/np.linalg.norm(D)
            cv.drawPath(_path(np.array(P,float),D,L*sc_l,R*sc_r,t,seed,head),skia.Paint(AntiAlias=True,Color=skia.Color(*col),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(.5,R*blur))))
    for P,D,L,R,t in fl:
        D=np.array(D,float)/np.linalg.norm(D); N=np.array((-D[1],D[0]))
        for i in range(22):   # sparks drifting back and up, fading in and out
            ph=(t*(1.1+.5*((i*7)%5)/5)+i*.137)%1; side=math.sin(i*2.4+t*5)*R*1.3*ph; p=np.array(P,float)+D*L*(.35+1.1*ph)+N*side+np.array((0,-R*1.6*ph*ph))
            cv.drawCircle(float(p[0]),float(p[1]),max(1.2,R*.085*(1-ph)),skia.Paint(AntiAlias=True,Color=skia.Color(255,196,60,int(255*math.sin(math.pi*ph)))))
    R=max(f[3] for f in fl); t=fl[0][4]
    lay=s.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType); rgb=lay[...,2::-1].astype(np.float32); a=lay[...,3:4].astype(np.float32)/255
    out=im.astype(np.float32)*(1-a)+rgb
    q=cv2.resize(rgb,(W//4,H//4),interpolation=cv2.INTER_AREA); glow=cv2.resize(cv2.GaussianBlur(q,(0,0),max(1.,R/7)),(W,H))
    k=1+.06*math.sin(t*21)+.04*math.sin(t*33)
    return np.clip(out+glow*.55*k*(1-out/255*.55),0,255).astype(np.uint8)
