import numpy as np, cv2, json, math, random, sys
sh=int(sys.argv[1]); src=sys.argv[2]; out=sys.argv[3]; W,H=1920,1080
a=np.load(src+'.npy').astype(np.float32); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC) if a.shape[1]!=W else a; a=np.maximum(a,0); D=cv2.resize(np.load(src+'_d.npy'),(W,H),interpolation=cv2.INTER_NEAREST); I=json.load(open(src+'.json')); r=random.Random(3); np.random.seed(2)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fbm2(h,w,sc,seed=0,oct=6):
    q=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); k=.5
    for i in range(oct): n=q.rand(max(2,int(h/sc)+3),max(2,int(w/sc)+3)).astype(np.float32); o+=k*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); k*=.52; sc=max(2,sc/2)
    return o/(1-.5**oct)
def G(im,s):
    k=1 if s<4 else (2 if s<10 else (4 if s<28 else 8)); h,w=im.shape[:2]
    if k==1: return cv2.GaussianBlur(im,(0,0),s)
    q=cv2.resize(im,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_CUBIC)
N1,N2=fbm2(H,W,170,4),fbm2(H,W,60,9)
# air: warm haze that grows with distance
sky=D>3000; d=np.where(sky,420,D); hz=(1-np.exp(-np.maximum(0,d-9)/190))*.40; hor=I['kings'][0][1]; g=np.exp(-np.abs(yy-hor+60)/260); hc=np.array([.80,.64,.52],np.float32)*(.55+.45*g[...,None]); hz=np.where(sky,.26*g,hz); hz=G(hz.astype(np.float32),1.2)[...,None]; a=a*(1-hz)+hc*hz
if sh==3: a=np.where((D<8.)[...,None],a*.86,a)
# dust drifting low between the armies and the kings
m=np.clip((d-7)/8,0,1)*(~sky)*np.exp(-((yy-hor-20)/95)**2)*np.clip(N1*2.2-.72,0,1)*(.55 if sh==3 else .36); m=G(m.astype(np.float32),3)[...,None]; a=a*(1-m)+m*np.array([.84,.60,.40],np.float32)
def flame(pts,kind,k=1.,rise=1.):
    """pts x,y,r. density of tongues, distorted upward"""
    q=np.zeros((H,W),np.float32)
    for x,y,rad in pts:
        x0,x1,y0,y1=max(0,int(x-rad*3)),min(W,int(x+rad*3)),max(0,int(y-rad*5)),min(H,int(y+rad*2.4))
        if x1<=x0 or y1<=y0: continue
        X,Y=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]; w=(N2[y0:y1,x0:x1]-.5)*rad*2.6; dx=(X-x+w)/rad; dy=(Y-y+(N1[y0:y1,x0:x1]-.5)*rad)/rad; dy=np.where(dy<0,dy/(2.3*rise),dy*1.1); dx=dx*(1+np.clip(-dy,0,2)*.6); q[y0:y1,x0:x1]=np.maximum(q[y0:y1,x0:x1],np.exp(-(dx*dx+dy*dy)*1.2))
    q=q*np.clip(N2*2.2-.28,0,1.35)*k; q3=q[...,None]
    if kind=='F': c=np.array([.9,.05,.0])*np.clip(q3*2.6,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([2.2,.75,.05])+np.clip(q3*2.2-1.15,0,1)*np.array([3.2,2.7,1.1])
    else: c=np.array([.02,.16,.55])*np.clip(q3*2.4,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([.25,.95,1.7])+np.clip(q3*2.2-1.15,0,1)*np.array([2.2,2.5,2.4])
    return q3,c.astype(np.float32)
def add(q,c,cov=.55,bl=.30):
    global a
    a=a*(1-np.clip(q*cov,0,.85))+c; a+=G(c,18)*bl+G(c,70)*bl*.55
lp=lambda p,q,u:(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u); fb,ft=I['fire2']; ib,it=I['ice2']; sc=abs(I['kings'][2][1]-I['kings'][0][1])/2.5   # px per metre
P=[]; n=44
for i in range(n): u=i/(n-1); x,y=lp(fb,ft,u); P.append((x+r.gauss(0,.03*sc),y-r.uniform(-.02,.10)*sc,r.uniform(.045,.10)*sc*(1.15 if sh==3 else .95)))
add(*flame(P,'F',.92,1.25),.35,.26 if sh!=3 else .10)
P=[]
for i in range(34): u=i/33; x,y=lp(ib,it,u); P.append((x+r.gauss(0,.04*sc),y+r.uniform(-.06,.07)*sc,r.uniform(.05,.10)*sc))
add(*flame(P,'I',.62,.8),.15,.30 if sh!=3 else .12)
L=np.zeros((H,W,3),np.float32)
def spark(x,y,an,ln,w,col): cv2.line(L,(int(x*8),int(y*8)),(int((x-math.cos(an)*ln)*8),int((y-math.sin(an)*ln)*8)),col,int(max(1,round(w))),cv2.LINE_AA,3)
if sh==3:
    hx,hy=I['hit2'][:2]; dd=np.hypot(xx-hx,yy-hy); th=np.arctan2(yy-hy,xx-hx)
    side=np.clip((xx-hx)/(150)+.5,0,1)
    ring=np.exp(-np.maximum(0,dd-150)/ (70+90*N1)); n=cv2.remap(N1,np.mod((th+math.pi)/6.2832*1900,W-1).astype(np.float32),np.mod(dd*.55,H-1).astype(np.float32),cv2.INTER_LINEAR); n2=cv2.remap(N2,np.mod((th+math.pi)/6.2832*1900*1.4,W-1).astype(np.float32),np.mod(dd*.42+300,H-1).astype(np.float32),cv2.INTER_LINEAR); b=ring*np.clip(n*2.1+n2*1.6-1.42,0,1.3)*np.clip(dd/70,0,1)*.66*np.where(G((D<8.5).astype(np.float32),2)>.5,.07,1.)
    for kd,mk in(('F',1-side),('I',side)):
        q3=(b*mk)[...,None]
        c=(np.array([.9,.06,.0])*np.clip(q3*2.6,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([2.2,.75,.05])+np.clip(q3*2.2-1.1,0,1)*np.array([3.,2.5,1.])) if kd=='F' else (np.array([.02,.18,.6])*np.clip(q3*2.6,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([.25,.95,1.7])+np.clip(q3*2.2-1.1,0,1)*np.array([2.,2.3,2.2])); add(q3,c.astype(np.float32),.6,.05)
    for i in range(420):
        an=r.uniform(0,6.283); R_=abs(r.gauss(0,1))*290+40; ice=math.cos(an)>r.uniform(-.7,.7); k=max(.15,1-R_/760); spark(hx+math.cos(an)*R_,hy+math.sin(an)*R_+R_*R_*.00035,an,r.uniform(10,70)*(.4+k),r.choice([1,1,2,2,3]),[v*k*1.4 for v in((1.3,3.4,6) if ice else (7,2.6,.5))])
    a+=(np.exp(-(dd/30)**2)*8+np.exp(-dd/60)*.40)[...,None]*np.where(D<6.3,.45,1.)[...,None]*np.array([1.,.88,.74],np.float32); a+=(np.exp(-np.abs(yy-hy)/2.4)*np.exp(-np.abs(xx-hx)/520)*2.6)[...,None]*np.array([.55,.78,1.],np.float32)
    # shards of ice thrown at the camera
    for i in range(46):
        an=r.gauss(-.15,.75); R_=r.uniform(120,640); x,y=hx+math.cos(an)*R_,hy+math.sin(an)*R_*.8; s=r.uniform(5,24)*(R_/420); an2=r.uniform(0,3.1); p=np.array([[math.cos(an2)*s*1.6,math.sin(an2)*s*1.6],[-math.sin(an2)*s*.4,math.cos(an2)*s*.4],[-math.cos(an2)*s,-math.sin(an2)*s],[math.sin(an2)*s*.35,-math.cos(an2)*s*.35]])+[x,y]; lay=np.zeros((H,W,4),np.float32); q=(p*8).astype(np.int32)
        x0,y0,w_,h_=cv2.boundingRect(p.astype(np.float32)); x0-=6;y0-=6;w_+=12;h_+=12; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w_),min(H,y0+h_)
        if X1<=X0 or Y1<=Y0: continue
        t=np.zeros((Y1-Y0,X1-X0),np.float32); cv2.fillConvexPoly(t,((p-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t2=t*0; cv2.fillConvexPoly(t2,((p[[0,1,2]]-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t,t2=[cv2.GaussianBlur(v,(0,0),max(.6,s*.05))[...,None] for v in(t,t2)]; z=a[Y0:Y1,X0:X1]; col=np.array([.30,.62,.95])*(1-t2)+np.array([1.05,1.35,1.5])*t2; z*=1-t*.82; z+=(col*t*.82).astype(np.float32)
# embers and frost in the air
for i in range({1:150,2:110,3:260}[sh]):
    ice=r.random()<.42; ox=(ib[0]+it[0])/2 if ice else (fb[0]+ft[0])/2; x=ox+r.gauss(0,.33*W if sh!=2 else .22*W); y=r.uniform(.05,.98)*H; s=r.choice([1,1,2,2,3])*(1.7 if sh==2 else 1); f=r.uniform(.3,1); e=r.random()
    if sh==2 and e<.30:   # out of focus, close to the lens
        R_=r.uniform(8,26); X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4)); 
        if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*f*.34)[...,None]*np.array((.25,.65,1.1) if ice else (1.5,.52,.09),np.float32)
        continue
    spark(x,y,r.gauss(-1.4,.5),r.uniform(2,11),s,[v*f for v in((1.2,2.4,3.6) if ice else (7,2.6,.5))])
km=np.where(D<8.,.30,1.)[...,None] if sh==3 else 1.
a+=(L*.85+G(L,3)*.5+G(L,12)*.35)*km
# lens: bloom, sun warmth, grade
hi=np.clip(a-1.15,0,8); a=a+G(hi,6)*.10+G(hi,26)*.12+G(hi,90)*.10
sx,sy=I['sun'][:2]; lf=np.clip(1-xx/W,0,1)**2*np.clip(1-yy/H,0,1); a+=lf[...,None]*np.array([.16,.085,.03],np.float32)
x=a*{1:.80,2:.92,3:.80}[sh]; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l=x.mean(-1,keepdims=True); x=l+(x-l)*1.16; x+=np.clip(1-l*2,0,1)*np.array([-.020,.004,.030])+np.clip(l*2-1,0,1)*np.array([.028,.008,-.030]); x=np.clip((x-.45)*1.16+.435,0,1); v=np.clip(np.hypot((xx-960)/1150,(yy-540)/760)-.45,0,1)[...,None]; x*=1-.50*v**1.4
u=G(x.astype(np.float32),1.1); x=x+(x-u)*.45; g=cv2.resize(np.random.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),(W,H)); x+=g[...,None]*.011
b=int(H*.055); x=np.clip(x,0,1); x[:b]=0; x[-b:]=0; cv2.imwrite(out,(x[...,::-1]*255+.5).astype(np.uint8),[1,95])
