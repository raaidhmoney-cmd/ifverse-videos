from scene_duel import *
from concurrent.futures import ThreadPoolExecutor
# ---- speed ramps: (scene frames, playback speed)
SEG=[(0,45,1.15),(45,53,1.0),(53,60.5,.21),(60.5,96,1.75),(96,109,1.05),(109,127,1.1),(127,133,.25),(133,165,1.35),(165,191,1.05),(191,211,1.05),(211,224,1.0),(224,235,.40)]
TM=[]; 
for a,b,s in SEG:
    n=max(1,round((b-a)/s)); TM+=[(a+(b-a)*i/n,(b-a)/n) for i in range(n)]
NM=len(TM); NT=NM+13   # + flash and cut to black
def fbm2(h,w,sc,seed=0,oct=5,ax=1.):
    r=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); a=.5
    for i in range(oct):
        n=r.rand(max(2,int(h/sc)+2),max(2,int(w/sc/ax)+2)).astype(np.float32); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); a*=.5; sc=max(2,sc/2)
    return o/(1-.5**oct)
NZ=fbm2(1024,2048,120,5,6); NZF=fbm2(1024,1024,46,9,5)
def G(img,s):
    k=1 if s<4 else (2 if s<10 else (4 if s<28 else 8)); h,w=img.shape[:2]
    if k==1: return cv2.GaussianBlur(img,(0,0),s)
    q=cv2.resize(img,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
def loadplate():
    p='dplate.npy' if os.path.exists('dplate.npy') else 'dprev.npy'; a=np.load(p).astype(np.float32); return a
PL=loadplate(); PK=PL.shape[1]/1920.
D2=cv2.resize(np.load('depth2.npy'),(PL.shape[1],PL.shape[0]),interpolation=cv2.INTER_LINEAR)
# ---- sky with real-looking high cloud, lit from the sun
def paintsky(P):
    h,w=P.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32)/PK; hor=678.; m0=cv2.dilate((D2>3000).astype(np.float32),np.ones((int(13*PK)|1,)*2,np.uint8)); lm=P.min(-1); m=(np.clip((lm-.42)/.75,0,1)*(m0>.3)); m=np.maximum(m,cv2.erode((D2>3000).astype(np.float32),np.ones((int(11*PK)|1,)*2,np.uint8)))[...,None]; P=np.minimum(P,1.1)
    el=np.clip((hor-yy)/hor,0,1); pv=1/(el+.07); u=np.mod((xx-SX)*pv*.55+900,2047).astype(np.float32); v=np.mod(pv*210+80,1023).astype(np.float32); c=cv2.remap(NZ,u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); c2=cv2.remap(NZ,np.mod(u*2.3+300,2047).astype(np.float32),np.mod(v*2.3,1023).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); d=np.clip((c*.75+c2*.25-.49)*5.5,0,1)*np.clip(el*7,0,1)
    r=np.hypot(xx-SX,(yy-SY)*1.15); g=np.exp(-r/150)*2.3+np.exp(-r/480)*.62
    sky=np.stack([.20+.72*(1-el)**2.4,.27+.33*(1-el)**2.6,.46-.02*(1-el)**2],-1)*.55+g[...,None]*np.array([1.,.62,.30]); cl_=np.stack([.20+g*1.9+.30*(1-el),.15+g*1.05+.10*(1-el),.20+g*.50],-1); dd=(d*.80)[...,None]; sky=sky*(1-dd)+cl_*dd
    disc=np.clip((26-r)/5,0,1); sky+=(disc*18)[...,None]*np.array([1.,.80,.52])
    fog=np.clip((np.minimum(np.where(D2>3000,900,D2),900)-26)/560,0,1)[...,None]**.62*.66; fc=np.array([1.25,.80,.47])*(.26+.80*np.exp(-np.hypot(xx-SX,yy-560)/520))[...,None]; Q=P*np.array([1.,.93,.86])*.92; Q=Q*(1-fog)+fc*fog; return (Q*(1-m)+sky*m).astype(np.float32)
PL=paintsky(PL)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32); HOR=678.
def background(c):
    cx,cy,z=c; xf=(XX-960)/z+cx; yf=(YY+OY-540)/z+cy; zb=1+(z-1)*.52; cxb=960+(cx-960)*.45; cyb=540+(cy-540)*.52
    xb=(XX-960)/zb+cxb; yb=(YY+OY-540)/zb+cyb; k=np.clip((yb-HOR)/(GY-HOR),0,1); yg=yb*(1-k)+yf*k; xg=xb*(1-k)+xf*k; yg=np.where(yf>GY,yf,yg); xg=np.where(yf>GY,xf,xg)
    # keep inside the plate
    return cv2.remap(PL,(xg*PK).astype(np.float32),(yg*PK).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),(zb,cxb,cyb)
W2S=lambda p,c:((p[0]-c[0])*c[2]+960,(p[1]-c[1])*c[2]+540-OY)
def toscr(P,c):
    Q=np.array([p[:24]+[0]*(24-len(p)) for p in P],np.float32); z=c[2]; m=Q[:,0]==0; Q[:,3]=(Q[:,3]-c[0])*z+960; Q[:,4]=(Q[:,4]-c[1])*z+540-OY; Q[:,5]*=z; Q[:,2]*=z; Q[m,6]=(Q[m,6]-c[0])*z+960; Q[m,7]=(Q[m,7]-c[1])*z+540-OY; Q[m,8]*=z; Q[m,9:11]*=z
    t=Q[:,0]; Q[np.isin(t,[4,5,6]),15:19]*=z; q=t==2; Q[q,15:19]*=z; q=t==3; Q[q,15:18]*=z; q=t==1; Q[q,15:17]*=z; Q[q,18:20]*=z
    return np.ascontiguousarray(Q)
def drawsdf(P,c,lights,out,zb,wt,jx,jy,shadow=1):
    Q=toscr(P,c); m=Q[:,0]==0; r=np.where(m,np.maximum(Q[:,9],Q[:,10]),np.abs(Q[:,15:19]).max(1)*1.6)+6; x0=np.minimum(Q[:,3],np.where(m,Q[:,6],1e9))-r; x1=np.maximum(Q[:,3],np.where(m,Q[:,6],-1e9))+r; y0=np.minimum(Q[:,4],np.where(m,Q[:,7],1e9))-r; y1=np.maximum(Q[:,4],np.where(m,Q[:,7],-1e9))+r
    L=np.array([[*W2S(l[:2],c),l[2]*c[2],*l[3:6],l[6]*c[2]] for l in lights]+[[0]*7],np.float32)
    LIB.duel(F(Q),len(Q),F(MT),F(L),len(lights),W,H,int(x0.min()),int(y0.min()),int(x1.max())+1,int(y1.max())+1,jx,jy,float(75*c[2]),F(out),F(zb),wt,shadow)
CL0={1:np.array([.36,.012,.008],np.float32),0:np.array([.13,.30,.60],np.float32)}; CL1={1:np.array([.07,.045,.04],np.float32),0:np.array([.62,.80,.95],np.float32)}
def drawcape(g,fire,c,lights,out,wt,jx,jy,zt):
    q=upcloth(g,UPK).reshape(-1,3); V=q.reshape(UH,UW,3); du=np.gradient(V,axis=1); dv=np.gradient(V,axis=0); n=np.cross(du,dv); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6
    S=V.copy(); S[...,0]=(V[...,0]-c[0])*c[2]+960; S[...,1]=(V[...,1]-c[1])*c[2]+540-OY; S[...,2]*=c[2]; S=np.ascontiguousarray(S.astype(np.float32)); n=np.ascontiguousarray(n.astype(np.float32)); L=np.array([[*W2S(l[:2],c),l[2]*c[2],*l[3:6],l[6]*c[2]] for l in lights]+[[0]*7],np.float32)
    LIB.cloth(F(S),F(n),F(UVG),TRI.ctypes.data_as(ip),len(TRI),W,H,jx,jy,F(CL0[fire]),F(CL1[fire]),F(L),len(lights),F(out),wt,F(zt))
# ---- soldiers: 20 v 20, small, behind the duel
def army():
    r=random.Random(77); S=[]
    for red in(1,0):
        for i in range(20):
            row=[44,48,52,57,63][i%5]; sg=-1 if red else 1; x=sg*(1.0+abs(r.gauss(0,1))*5.2+(i%5)*.6)+(r.uniform(-3,3) if r.random()<.35 else 0); S.append((row,x,red,r.uniform(0,30),r.choice(['fight','fight','run','block']),r.uniform(.92,1.1)))
    return sorted(S,key=lambda s:-s[0])
ARMY=army()
def soldier(red,x,yb,h,mode,ph,f):
    s=1 if red else -1; k=h/330.; t=(f+ph); 
    if mode=='fight': q=(t%26)/26; sw=2.5-3.0*(q/.3)**2 if q<.3 else -.5+3.0*((q-.3)/.7); bob=math.sin(t*.5)*6; hp=(math.sin(t*.24+ph)*10,150+bob); hn=(60+30*math.cos(sw),30+60*math.sin(sw)); hf=(58,16); fn=(58,0); ff=(-62,0); le=.18-.2*math.sin(q*6.28)
    elif mode=='block': sw=1.9+.3*math.sin(t*.3); hp=(math.sin(t*.2)*8,140+4*math.sin(t*.4)); hn=(-10,96); hf=(70,34); fn=(52,0); ff=(-66,0); le=-.08
    else: p=t*.5; sw=2.4; hp=(((t*4.2)%170)-85,152+8*abs(math.sin(p))); hn=(-20+20*math.cos(p),30); hf=(50,20); fn=(math.cos(p)*66,max(0,math.sin(p))*50); ff=(-math.cos(p)*66,max(0,-math.sin(p))*50); le=.34
    fx=hp[0] if mode=='run' else 0; X=lambda a,b:(x+s*a*k,yb-b*k); hip=X(*hp); ch=X(hp[0]+math.sin(le)*78,hp[1]+math.cos(le)*78); hd=X(hp[0]+math.sin(le)*78+10+math.sin(le)*40,hp[1]+math.cos(le)*78+52); g=lambda a:X(hp[0]+math.sin(le)*78+a[0],hp[1]+math.cos(le)*78+a[1]-6)
    kn,an=ik(hip,X(fx+fn[0],fn[1]+8),78*k,80*k,-s); kf,af=ik(hip,X(fx+ff[0],ff[1]+8),78*k,80*k,-s); en,wn=ik(ch,g(hn),58*k,58*k,s); ef,wf=ik(ch,g(hf),58*k,58*k,s); b='sr' if red else 'sb'; m='sh'; z=lambda p,q=0:(p[0],p[1],q*k)
    P=[cap(z(hip,-8),z(kf,-10),11*k,10*k,b),cap(z(kf,-10),z(af,-12),10*k,9*k,m),cap(z(ch,-10),z(ef,-14),9*k,8*k,b),cap(z(ef,-14),z(wf,-10),8*k,8*k,m),cap(z(hip),z(ch),14*k,20*k,m,6*k),cap(z(hip,8),z(kn,12),12*k,10*k,b),cap(z(kn,12),z(an,12),10*k,9*k,m),cap(z(hd),(hd[0]+1,hd[1],0),29*k,29*k,b),cap((hd[0]-s*4*k,hd[1]-9*k,0),(hd[0]-s*2*k,hd[1]-10*k,0),29*k,28*k,m),cap(z(ch,12),z(en,18),9*k,8*k,b),cap(z(en,18),z(wn,20),8*k,8*k,m)]
    d=(s*math.cos(sw),-math.sin(sw)); P.append(cap(z((wn[0]+d[0]*8*k,wn[1]+d[1]*8*k),22),z((wn[0]+d[0]*120*k,wn[1]+d[1]*120*k),22),4.2*k,1.6*k,'bl')); P.append(sh(3,m,(wf[0]+s*6*k,wf[1],8*k),rot(.15,.9*s,.3),(32*k,5*k,0)))
    return P
def armylayer(f,c,bgc):
    zb,cxb,cyb=bgc; acc=np.zeros((H,W,4),np.float32); ys=sorted(int(y) for y in PJ['g'])
    for row,x,red,ph,mode,sz in ARMY:
        a,b=PJ['g'][str(row if row%2==0 else row-1)],None; u=(x+30)/2; i=max(0,min(29,int(u))); px=a[i][0]+(a[i+1][0]-a[i][0])*(u-i); ppm=(a[1][0]-a[0][0])/2; py=a[0][1]
        X=(px-cxb)*zb+960; k=min(1,max(0,(py-HOR)/(GY-HOR))); Y=((py-cyb)*zb*(1-k)+(py-c[1])*c[2]*k)+540-OY; hh=ppm*3.0*sz*zb
        if X<-120 or X>W+120: continue
        L=np.zeros((H,W,4),np.float32) if False else acc; P=soldier(red,X,Y,hh,mode,ph,f); Q=np.array([p[:24]+[0]*(24-len(p)) for p in P],np.float32); m=Q[:,0]==0
        x0,x1=int(X-hh*.9),int(X+hh*.9); y0,y1=int(Y-hh*1.35),int(Y+6); t=np.zeros((H,W,4),np.float32) if False else None
        # local buffer
        wx,wy=max(8,x1-x0),max(8,y1-y0); Q[:,3]-=x0; Q[:,4]-=y0; Q[m,6]-=x0; Q[m,7]-=y0; Q=np.ascontiguousarray(Q); o=np.zeros((wy,wx,4),np.float32); zz=np.zeros((wy,wx),np.float32); l=np.zeros((1,7),np.float32); LIB.duel(F(Q),len(Q),F(MT),F(l),0,wx,wy,0,0,wx,wy,.5,.5,float(40*hh/330),F(o),F(zz),1.,0)
        hz=.10+.008*(row-44); o[...,:3]=o[...,:3]*(1-hz)+o[...,3:]*np.array([.72,.44,.25],np.float32)*hz
        X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if X1<=X0 or Y1<=Y0: continue
        s=o[Y0-y0:Y1-y0,X0-x0:X1-x0]; d=acc[Y0:Y1,X0:X1]; d*=1-s[...,3:]; d+=s
        # long shadow toward camera
    return acc
# ---- deterministic particles
def bursts():
    B=[]; r=np.random.RandomState(5)
    def add(f0,p,n,col,sp,ang=(0,6.283),life=(10,30),g=.55,size=(1.,2.6),kind='spark',grow=0): B.append(dict(f=f0,p=p,n=n,col=col,g=g,kind=kind,grow=grow,a=r.uniform(*ang,n),s=sp*r.gamma(1.6,.5,n),l=r.uniform(*life,n),w=r.uniform(*size,n),t=r.uniform(0,1,n)))
    def hit(f):
        a,b=solve(state(f,True),True),solve(state(f,False),False); p,q,u,v=[np.array(x) for x in(a['base'],a['tip'],b['base'],b['tip'])]; d1,d2=q-p,v-u; den=d1[0]*d2[1]-d1[1]*d2[0]
        if abs(den)<1e-3: return tuple((q+v)/2)
        t=((u-p)[0]*d2[1]-(u-p)[1]*d2[0])/den; w=((u-p)[0]*d1[1]-(u-p)[1]*d1[0])/den
        return tuple(p+d1*t) if -.1<=t<=1.1 and -.1<=w<=1.1 else tuple((p+d1*min(1,max(0,t))+u+d2*min(1,max(0,w)))/2)
    H1=hit(54); add(54,H1,150,(9,3.4,.7),34,life=(8,34)); add(54,H1,80,(1.2,4.4,9),30,life=(8,26),g=.3); add(54,H1,60,(.9,.9,1.),5,life=(20,46),kind='smoke',size=(26,60),g=-.03,grow=1.6)
    for k in range(57,97,2): add(k,hit(k),14,(9,3.6,.8),14,life=(5,18))
    H2=hit(128); add(128,H2,150,(9,3.3,.7),34,life=(8,30)); add(128,H2,90,(1.2,4.4,9),30,life=(8,30),g=.4); add(128,H2,50,(.9,.9,1.),5,life=(18,40),kind='smoke',size=(26,60),g=-.03,grow=1.6)
    H3=hit(232.2); add(231.8,H3,150,(9,3.3,.7),34,life=(8,30)); add(231.8,H3,110,(1.2,4.4,9),32,life=(8,30)); return B,H1,H2,H3,hit
BU,H1,H2,H3,hitpt=bursts()
def dustevents():
    r=np.random.RandomState(8); E=[]
    def e(f,x,n,sx=60,vy=-1.2,vx=0,s=(30,80),l=(18,44),a=.5): 
        for i in range(n): E.append((f+r.uniform(-1,1),x+r.normal(0,sx),GY-r.uniform(0,18),vx+r.normal(0,1.5),vy*r.uniform(.2,1.4),r.uniform(*s),r.uniform(*l),a*r.uniform(.5,1),r.randint(0,900)))
    for fire in(1,0):
        for f in range(0,45,2): J=state(f,fire); e(f,J[7] if J[8]<J[10] else J[9],4,16,-1.3,-1.4 if fire else 1.4,(20,58),(16,34),.55)
        for f in range(211,226,2): J=state(f,fire); e(f,J[0],5,24,-1.4,-1.5 if fire else 1.5,(24,66),(16,34),.55)
    e(57,850,22,50,-1.6); e(54,1170,20,70,-1.2,1.); 
    for f in range(58,98,4): e(f,1290,3,18,-.8,1.2,(18,46),(14,30),.5)
    e(143,1370,40,60,-2.2,1.6,(34,96),(20,46),.7)
    for f in range(143,158): e(f,state(f,0)[7],5,30,-1.4,2.2,(24,70),(18,40),.6)
    for f in range(176,192,2): e(f,900,4,120,-1.6,0,(24,60),(18,40),.4)
    for f in range(199,212,2): e(f,1500,4,120,-1.6,0,(24,60),(18,40),.4)
    return E
DUST=dustevents()
def rgbadd(bg,xy,rad,col,k=1.):
    x,y=xy; r=int(rad*3.2)+2; x0,x1,y0,y1=max(0,int(x)-r),min(W,int(x)+r),max(0,int(y)-r),min(H,int(y)+r)
    if x1<=x0 or y1<=y0: return
    d=((XX[y0:y1,x0:x1]-x)**2+(YY[y0:y1,x0:x1]-y)**2)/(rad*rad); bg[y0:y1,x0:x1]+=(np.exp(-d)*k)[...,None]*np.array(col,np.float32)
def particles(bg,f,c,dt):
    lay=np.zeros((H,W,3),np.float32); sm=np.zeros((H//4,W//4),np.float32)
    for b in BU:
        t=f-b['f']
        if t<0 or t>60 or shot(b['f'])[0]!=shot(f)[0]: continue
        m=(t<b['l']); 
        if not m.any(): continue
        for a,s,l,w in zip(b['a'][m],b['s'][m],b['l'][m],b['w'][m]):
            dr=.93; pos=lambda q:(b['p'][0]+math.cos(a)*s*(1-dr**q)/(1-dr),b['p'][1]+math.sin(a)*s*(1-dr**q)/(1-dr)+.5*b['g']*q*q)
            if b['kind']=='spark':
                p=pos(t); q=pos(max(0,t-1.1)); 
                if p[1]>GY: p=(p[0],2*GY-p[1]*1-(p[1]-GY)*-.6); q=p
                A,Bp=W2S(p,c),W2S(q,c); fd=(1-t/l)**.7; cv2.line(lay,(int(A[0]*8),int(A[1]*8)),(int(Bp[0]*8),int(Bp[1]*8)),[v*fd for v in b['col']],max(1,int(round(w*c[2]*.85))),cv2.LINE_AA,3)
            else:
                p=W2S(pos(t),c); r=(w*(1+b['grow']*t/l))*c[2]/4; cv2.circle(sm,(int(p[0]/4),int(p[1]/4)),max(1,int(r)),float(.10*(1-t/l)),-1)
    bg+=np.minimum(lay,7)+G(np.minimum(lay,7),4)*.30+G(np.minimum(lay,7),16)*.12
    if sm.max()>0: a=cv2.resize(G(sm,4),(W,H))[...,None]; bg*=1-np.clip(a,0,.7); bg+=np.clip(a,0,.7)*np.array([.95,.90,.92],np.float32)
def dust(f,c,front):
    q=np.zeros((H//4,W//4),np.float32); sn=shot(f)[0]
    for i,(f0,x,y,vx,vy,s,l,a,sd) in enumerate(DUST):
        if (i%3==0)!=front: continue
        t=f-f0
        if t<0 or t>l or shot(max(0,f0))[0]!=sn: continue
        u=t/l; p=W2S((x+vx*t*(1-.35*u),y+vy*t*(1-.4*u)),c); r=s*(.45+1.1*u**.6)*c[2]/4; X,Y=p[0]/4,p[1]/4; R_=int(r*2)+1; x0,x1,y0,y1=max(0,int(X)-R_),min(W//4,int(X)+R_),max(0,int(Y)-R_),min(H//4,int(Y)+R_)
        if x1<=x0 or y1<=y0: continue
        gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=((gx-X)**2+((gy-Y)*1.15)**2)/(r*r); n=NZF[(gy*4.2/c[2]+sd+t*1.5).astype(int)%1024,(gx*4.2/c[2]+sd*3-t*2*np.sign(vx+.01)).astype(int)%1024]; q[y0:y1,x0:x1]+=np.exp(-d*1.3)*np.clip(n*2.6-.75,0,1.4)*a*min(1,t/3+.2)*(1-u)**1.3
    return cv2.resize(np.clip(q,0,.92),(W,H),interpolation=cv2.INTER_CUBIC)
def ember_field(bg,f,c):
    r=np.random.RandomState(3); lay=np.zeros((H,W,3),np.float32); n=150
    x=r.uniform(-200,2200,n); y=r.uniform(0,900,n); v=r.uniform(.6,2.2,n); s=r.uniform(.8,2.6,n); z=r.uniform(.6,2.2,n); k=r.rand(n)
    for i in range(n):
        X=(x[i]+f*v[i]*2.2+math.sin(f*.07+i)*18-960-(c[0]-960)*z[i])*(.6+.4*c[2])+960; Y=((y[i]-f*v[i]*1.3+math.sin(f*.11+i*2)*10)%900)-60; col=(7,2.9,.7) if k[i]<.68 else (1.6,1.1,.7); fl=.6+.4*math.sin(f*.8+i*5); cv2.circle(lay,(int((X%2100-90)*8),int(Y*8)),int(s[i]*z[i]*6),[q*fl for q in col],-1,cv2.LINE_AA,3)
    bg+=G(lay,1.1)+G(lay,7)*1.1
def energy(f,c,fire,pw):
    """heat density of the sword fire / frost, advected from past blade positions"""
    q=np.zeros((H//2,W//2),np.float32); r=random.Random(int(f*7)+(1 if fire else 2)); n=int(260*min(2.2,.55+pw)); sn=shot(f)[0]; a0=shot(f)[2]; cache={}
    for i in range(n):
        rr=random.Random(i*31+(7 if fire else 5)); life=(5+9*rr.random())*(1 if fire else 1.3); ph=rr.random(); age=((f/life+ph)%1.)*life; tb=max(a0,f-age); kb=round(tb*2)/2
        if kb not in cache: J=solve(state(min(kb,N-1.01),fire),fire); cache[kb]=J
        J=cache[kb]; u=.03+.97*rr.random()**.8; bx=J['base'][0]+(J['tip'][0]-J['base'][0])*u; by=J['base'][1]+(J['tip'][1]-J['base'][1])*u; w=age/life
        if fire: bx+=math.sin(age*.7+i)*5*w+rr.gauss(0,4); by-=age*(3.0+2.4*rr.random())*(.6+.35*pw)
        else: bx+=rr.gauss(0,5)+math.sin(age*.4+i)*7*w; by+=age*(.5+.9*rr.random())*(1-1.1*max(0,pw-1))
        p=W2S((bx,by),c); R_=(15*(1-w)**.7+3)*c[2]*(.62+.25*pw)*(1 if fire else .95)/2; cv2.circle(q,(int(p[0]*4),int(p[1]*4)),max(4,int(R_*8)),float((1-w)**1.2),-1,cv2.LINE_AA,3) if 0 else None
        x,y=p[0]/2,p[1]/2; k=int(R_*2)+2; x0,x1,y0,y1=max(0,int(x)-k),min(W//2,int(x)+k),max(0,int(y)-k),min(H//2,int(y)+k)
        if x1<=x0 or y1<=y0: continue
        gy,gx=np.ogrid[y0:y1,x0:x1]; q[y0:y1,x0:x1]+=np.exp(-((gx-x)**2+((gy-y)*.72)**2)/(R_*R_))*(1-w)**1.1*.42
    yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); s=2/c[2]; n1=cv2.remap(NZF,np.mod(xx*s*1.5+(0 if fire else 300),1023).astype(np.float32),np.mod(yy*s*1.1+f*(9 if fire else -3),1023).astype(np.float32),cv2.INTER_LINEAR); n2=cv2.remap(NZF,np.mod(xx*s*2.9+500,1023).astype(np.float32),np.mod(yy*s*2.2+f*(17 if fire else -5),1023).astype(np.float32),cv2.INTER_LINEAR); am=11*c[2]
    q=cv2.remap(q,xx+(n1-.5)*am*1.5,yy+(n2-.5)*am,cv2.INTER_LINEAR); q=q*np.clip(.10+1.9*(n1*.6+n2*.4),0,1.7); q=1.05*(1-np.exp(-q*.62)) ; return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
def ramp(q,fire):
    if fire: return np.stack([np.clip(q*4.6,0,6.0),np.clip((q-.17)*2.1,0,2.9),np.clip((q-.70)*1.3,0,1.2)],-1)
    return np.stack([np.clip((q-.62)*.9,0,1.3),np.clip((q-.14)*1.45,0,2.3),np.clip(q*2.7,0,4.2)],-1)
def shock(bg,f,p,f0,c,k=1.,both=True):
    t=f-f0
    if t<0 or t>13 or shot(f0)[0]!=shot(f)[0]: return bg
    X,Y=W2S(p,c); d=np.hypot(XX-X,YY-Y); th=np.arctan2(YY-Y,XX-X); r=(30+330*(1-math.exp(-t/3.6)))*c[2]; w=(20+t*7)*c[2]*.6; amp=(1-t/13)**1.5*k*min(1,t/1.2+.15)
    # air distortion
    pr=np.exp(-((d-r)/w)**2)*amp*30; bg=cv2.remap(bg,(XX-np.cos(th)*pr).astype(np.float32),(YY-np.sin(th)*pr).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    n=cv2.remap(NZ,np.mod((th/6.2832+.5)*2047+t*3,2047).astype(np.float32),np.mod(d*.55/c[2]-t*16,1023).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); mx=np.clip((XX-X)/(260*c[2])+.5,0,1)[...,None]
    body=.62*np.exp(-np.maximum(0,d-r*.80)/(w*1.0))*np.clip((d/r),0,1)**1.8*np.clip(n*3.1-1.02,0,1.8)*amp; warm=ramp(body*.95,True); cold=ramp(body*1.25,False); bg=bg*(1-np.clip(body,0,.75)[...,None]*.5)+warm*(1-mx)+cold*mx
    fl=math.exp(-t/.75)*k; bg+=((np.exp(-(d/(30*c[2]))**2)*4.5+np.exp(-d/(40*c[2]))*.6)*fl)[...,None]*np.array([1.,.86,.70],np.float32); bg+=(np.exp(-np.abs(YY-Y)/(2.6*c[2]))*np.exp(-np.abs(XX-X)/(480*c[2]))*4*fl)[...,None]*np.array([.75,.86,1.],np.float32)
    return bg.astype(np.float32)
def lightsat(f):
    L=[]; r=random.Random(int(f*3)); JF,JI=solve(state(f,True),True),solve(state(f,False),False)
    for J,col in((JF,(1.,.40,.09)),(JI,(.16,.50,1.))):
        k=(1.3+3.2*J['pw'])*(.86+.28*r.random()); 
        for u in(.35,.85): p=[J['base'][i]+(J['tip'][i]-J['base'][i])*u for i in(0,1)]; L.append([*p,75,*[v*k for v in col],78])
    for h,f0 in((H1,54),(H2,128)):
        t=f-f0
        if 0<=t<12 and shot(f0)[0]==shot(f)[0]: a=5*math.exp(-t/2.2)+.8; L.append([*h,95,a,a*.80,a*.60,95])
    if 57<=f<97: p=hitpt(f); a=6*(.5+r.random()); L.append([*p,80,a,a*.7,a*.4,70])
    return L
def aces(x): return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
VG=np.clip(np.hypot((XX-960)/1180,(YY-402)/620),0,1.4)
CAPES=None
HAL=[(.5,.33),(.25,.67),(.75,.11),(.125,.44),(.625,.78),(.375,.22),(.875,.56),(.06,.89)]
def frame(i,sub=None):
    global CAPES
    if CAPES is None: CAPES=sim()
    if i>=NM:
        t=i-NM; img=np.zeros((1080,1920,3),np.uint8)
        if t<4: img[OY:OY+H]=int(255*[1,.96,.55,.18][t])
        return img
    f,dt=TM[i]; LIB.settime(float(f*.012)); c=cam(f); bg,bc=background(c); bg=bg.copy()
    A=armylayer(f,c,bc); s=2.1*bc[0]**1.7; A=G(A,s) if s>.8 else A; bg=bg*(1-A[...,3:])+A[...,:3]
    # battle haze drifting between armies and duel
    hz=cv2.resize(NZ,(W*2//2,H))[:, :]; hx=np.roll(hz,int(f*3),1); band=np.exp(-((YY+OY-((GY-60-c[1])*c[2]+540))/(150*c[2]))**2); a=(np.clip(hx*1.9-.62,0,1)*band*.42)[...,None]; bg=bg*(1-a)+np.array([.80,.49,.28],np.float32)*a
    d0=dust(f,c,False)[...,None]; bg=bg*(1-d0*.85)+d0*.85*np.array([.82,.50,.29],np.float32); bg=bg.astype(np.float32)
    sub=sub or (8 if dt>.8 else 4)
    L=lightsat(f); jit=HAL; sn,a0,b0=shot(f)[0],shot(f)[2],shot(f)[3]; order=[True,False]
    lay=[]
    for fire in order: lay.append((np.zeros((H,W,4),np.float32),np.zeros((H,W,4),np.float32)))
    vis={'D1':[True],'D2':[False]}.get(sn,[True,False]); zt=np.zeros((H,W),np.float32)
    for k in range(sub):
        g=min(b0-1e-3,max(a0,f+(k/sub-.5+.5/sub)*dt*.6)); cc=cam(g) if dt>.5 else c; jx,jy=jit[k]
        for fire in vis:
            J=solve(state(g,fire),fire); C_,B_=lay[0 if fire else 1]; w=0 if fire else 1; j=int(g); u=g-j; j1=min(j+1,b0-1) ; cp=CAPES[w,j]*(1-u)+CAPES[w,j1]*u
            drawcape(cp,1 if fire else 0,cc,L,C_,1/sub,jx,jy,zt); zb=np.zeros((H,W),np.float32); drawsdf(rig(J,fire),cc,L,B_,zb,1/sub,jx,jy)
    # ground shadows: the sun is behind them, so shadows fall toward the camera
    gy=int(round((GY-c[1])*c[2]+540-OY)); sha=np.zeros((H,W),np.float32)
    for q in(0,1):
        m=np.maximum(lay[q][0][...,3],lay[q][1][...,3]); 
        if m.max()==0: continue
        M_=np.float32([[1,0.34,-.34*gy],[0,-1/.92,gy*(1+1/.92)]]); sha=np.maximum(sha,cv2.warpAffine(m,M_,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP))
    if gy<H+50: 
        rr=np.clip((YY-gy)/(260*c[2]),0,1); s1,s2=G(sha,3),G(sha,16); sh_=(s1*(1-rr)+s2*rr)*(YY>=gy-2); bg*=1-sh_[...,None]*np.array([.72,.66,.56],np.float32)*(1-.35*rr[...,None])
        ct=np.zeros((H,W),np.float32)
        for fire in vis:
            p=state(f,fire)
            for x,h in((p[7],p[8]),(p[9],p[10])): X=(x-c[0])*c[2]+960; w=42*c[2]; ct=np.maximum(ct,np.exp(-((XX-X)/w)**2-((YY-gy)/(8*c[2]))**2)*max(0,1-h/60))
        bg*=1-ct[...,None]*.62
        # coloured light pools from the blades
        for l in L: X,Y=W2S((l[0],GY),c); hh=GY-l[1]; k=1/(1+(hh/(l[6]*1.6))**2); e=np.exp(-((XX-X)/(210*c[2]))**2-((YY-gy-20)/(64*c[2]))**2)*(YY>gy-60)*k*.16; bg+=e[...,None]*np.array(l[3:6],np.float32)*np.array([.5,.36,.25],np.float32)
    bg=bg.astype(np.float32)
    for q in((0,1) if sn!='C' else (0,1)):
        for l in lay[q]: bg=bg*(1-np.clip(l[...,3:],0,1))+l[...,:3]
    # light wrap from the sky around the figures
    al=np.clip(np.maximum.reduce([lay[0][0][...,3],lay[0][1][...,3],lay[1][0][...,3],lay[1][1][...,3]]),0,1)
    for fire in vis:
        pw=state(f,fire)[13]; q=energy(f,c,fire,pw); e=ramp(q,fire); bg=bg*(1-np.clip(q*(.55 if fire else .25),0,.8)[...,None])+e; bg+=G(e.astype(np.float32),26)*.22+G(e.astype(np.float32),70)*.10
    bg=bg.astype(np.float32); bg=shock(bg,f,H1,54,c); bg=shock(bg,f,H2,128,c,1.); 
    bg=shock(bg,f,H3,231.8,c,1.15)
    # power-up aura columns
    for fire,f0,x in((True,176,900),(False,199,1500)):
        t=f-f0
        if sn==('D1' if fire else 'D2') and t>=0:
            X=(x-c[0])*c[2]+960; k=min(1,t/5); w=(120+20*math.sin(f))*c[2]; n=cv2.remap(NZF,np.mod(XX/c[2]*1.2,1023).astype(np.float32),np.mod(YY/c[2]*.8+f*24,1023).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=np.exp(-((XX-X)/w)**2)*np.clip(n*2.8-1.05,0,1.2)*k*.60; e=ramp(b,fire).astype(np.float32)*(.14+.86*(1-al))[...,None]; bg+=e*.8+G(e,34)*.22
    bg=bg.astype(np.float32); particles(bg,f,c,dt); ember_field(bg,f,c)
    d1=dust(f,c,True)[...,None]; bg=bg*(1-d1*.80)+d1*.80*np.array([.78,.48,.28],np.float32); bg=bg.astype(np.float32)
    # god rays + sun bloom
    X,Y=(SX-bc[1])*bc[0]+960,(SY-bc[2])*bc[0]+540-OY; sm=cv2.resize(bg,(W//8,H//8),interpolation=cv2.INTER_AREA); br=np.clip(sm-1.7,0,7); o=br.copy(); X8,Y8=np.float32(X/8),np.float32(Y/8); yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32)
    for st in np.float32([.10,.06,.035,.02]): o=(o+cv2.remap(o,xx+(X8-xx)*st,yy+(Y8-yy)*st,cv2.INTER_LINEAR)+cv2.remap(o,xx+(X8-xx)*st*2,yy+(Y8-yy)*st*2,cv2.INTER_LINEAR)+cv2.remap(o,xx+(X8-xx)*st*3,yy+(Y8-yy)*st*3,cv2.INTER_LINEAR))/3.55
    bg+=cv2.resize(G(o,1.2),(W,H),interpolation=cv2.INTER_CUBIC)*.11
    bg=np.nan_to_num(np.maximum(bg,0),nan=0,posinf=20)
    hi=np.clip(bg-1.4,0,16); bg=bg+G(hi,9)*.07+G(hi,40)*.06; st=cv2.resize(np.clip(bg-7,0,14),(W//4,H//2),interpolation=cv2.INTER_AREA); st=cv2.resize(cv2.GaussianBlur(st,(0,0),sigmaX=52,sigmaY=.8),(W,H)); bg+=st*np.array([.10,.15,.24],np.float32); bg=np.nan_to_num(np.maximum(bg,0))
    x=bg*.58; mxx=x.max(-1,keepdims=True)+1e-5; x=.42*aces(x)+.58*(x/mxx)**.92*aces(mxx*.90); l=x.mean(-1,keepdims=True); x=l+(x-l)*1.18; x=x**(1/2.2); sd=(1-x)*x; x=x+sd*(np.array([-.035,.006,.055])*(1-l)**2+np.array([.050,.008,-.050])*l); x=np.clip((x-.44)*1.24+.415,0,1); x*=1-.42*np.clip(VG-.45,0,1)[...,None]**1.5
    # chromatic edge + grain
    M1=lambda s:np.float32([[s,0,960*(1-s)],[0,s,402*(1-s)]]); x=x.astype(np.float32); x[...,0]=cv2.warpAffine(x[...,0],M1(1.0009),(W,H),borderMode=cv2.BORDER_REFLECT); x[...,2]=cv2.warpAffine(x[...,2],M1(.9991),(W,H),borderMode=cv2.BORDER_REFLECT)
    g=np.random.RandomState(i).normal(0,1,(H//2+1,W//2+1)).astype(np.float32); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR); x+=g[...,None]*.016
    img=np.zeros((1080,1920,3),np.uint8); img[OY:OY+H]=(np.clip(x,0,1)*255+.5).astype(np.uint8); return img
if __name__=='__main__':
    m=sys.argv[1]
    if m=='still':
        for q in sys.argv[2].split(','): t=time.time(); im=frame(int(q)); cv2.imwrite(f'/tmp/ref/m{int(q):03d}.jpg',im[...,::-1],[1,92]); print(q,TM[int(q)] if int(q)<NM else '',round(time.time()-t,1),flush=True)
    if m=='info': print(NM,NT,NT/FPS)

    if m=='render':
        import subprocess
        cv2.setNumThreads(1); a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',o+'.part.mp4'],stdin=subprocess.PIPE); t=time.time()
        for i in range(a,b): p.stdin.write(frame(i).tobytes()); (i%10==0) and print(i,round(time.time()-t),flush=True)
        p.stdin.close(); p.wait(); os.rename(o+'.part.mp4',o)
