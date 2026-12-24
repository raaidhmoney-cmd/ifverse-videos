import sys,os; os.chdir('/home/claude/studio/usb2/f3'); K9,BASE,OUTJ=sys.argv[1:4]; sys.argv=['x','KC']; _s=open('compf.py').read(); _s=_s[:_s.index('def frame(f)')].replace("open('compv.py').read()","open('compv.py').read().replace('W,H=1920,1080','W,H=1080,1920')"); exec(_s)
I=json.load(open(BASE+'.json'))['p2']; a=cv2.resize(np.nan_to_num(np.maximum(np.load(BASE+'.npy'),0),posinf=20),(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0).astype(np.float32); d=cv2.resize(np.load(BASE+'_d.npy'),(W,H)); L=np.zeros((H,W,3),np.float32); rnd=random.Random(6); t=5.1; dF=I['hA'][2]; scl=1/dF*4.4
BK=cv2.GaussianBlur(np.clip((d-dF-.45)/.1,0,1).astype(np.float32),(0,0),1.4)[...,None]
fog=np.array([.42,.49,.52],np.float32)
for y0,h,am,far in((1500,190,.60,1),(1250,240,.34,1),(1800,170,.30,0)): n=scr(T1,0,0,W,H,y0*2,60,.9)*.6+scr(T2,0,0,W,H,-y0,60,.9)*.4; m=G((np.exp(-((yy-y0)/h)**2)*np.clip(n*2.3-.75,0,1)*am).astype(np.float32),5)[...,None]*(BK if far else 1); a=a*(1-m)+m*fog*.60
glow=np.zeros((H,W,3),np.float32)
def put(pts,kd,k_,rise,occ=.35,mask=None):
    global a
    o=flame(pts,kd,t,k_,rise)
    if o: s,q,c=o; mk=1. if mask is None else mask[s]; a[s]=a[s]*(1-np.clip(q*occ*mk,0,.85))+c*mk; glow[s]+=c*mk
hx,hy=I['hA'][:2]; vx=(-1 if K9=='G' else 1.0)
put([(hx+rnd.uniform(-85,85)*scl+(-30 if K9=='G' else 30)*scl,hy-rnd.uniform(40,190)*scl,rnd.uniform(24,46)*scl) for _ in range(34)],'F',.95,1.35,.4,BK)
b=I['bA'][:2]; put([(b[0]+rnd.gauss(0,20)*scl,b[1]-rnd.uniform(-20,70)*scl,rnd.uniform(18,38)*scl) for _ in range(24)],'F',1.0,1.3)
b=I['bB'][:2]; put([(b[0]+rnd.gauss(0,18)*scl,b[1]-rnd.uniform(-20,40)*scl,rnd.uniform(16,36)*scl) for _ in range(22)],'I',.9,1.,.12)
FM=((d>dF-.6)&(d<dF+.45)).astype(np.float32); FM=cv2.GaussianBlur(FM,(0,0),3)[...,None]; a+=(G(glow,18)*.26+G(glow,60)*.18)*(1-.7*FM)+G(glow,170)*.10
def spray(cx,cy,n,rm,col,am,b0=0,sp=6.283,g=0):
    for i in range(n):
        an=b0+rnd.uniform(-sp/2,sp/2); q=rnd.uniform(.05,1)**1.2*rm; ln=rnd.uniform(10,80)*(.4+q/rm); kb=rnd.uniform(.25,1)*am; line(L,cx+math.cos(an)*q,cy+math.sin(an)*q+g*(q/rm)**2,cx+math.cos(an)*(q+ln),cy+math.sin(an)*(q+ln)+g*((q+ln)/rm)**2,rnd.choice([1,2,2,3,4]),[v*kb for v in COLS[col]])
if K9=='G':
    x,y=I['wr'][:2]; dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/60)**2)*1.5+np.exp(-dd/190)*.45)[...,None]*np.array([.35,.75,1.2],np.float32); spray(x,y,60,380,'I',.9); spray(I['el'][0],I['el'][1],46,300,'F',.8,2.2,2.4,120)
    n=scr(T2,0,0,W,H,40,300,.8); q=np.exp(-((xx-(x+I['el'][0])/2)/260)**2-((yy-(y+90))/170)**2)*np.clip(n*2.6-1.0,0,1)*.55; q=G(q.astype(np.float32),5)[...,None]; a=a*(1-q)+q*np.array([.62,.82,.98],np.float32)                 # cold breath rolling off the arm
else:
    x,y=I['ct'][:2]; a=burst(a,L,I,x,y,.12,1.6,.85,None,3,150,36,0.,.55); spray(x,y,44,520,'F',1.,2.2,2.2,60); spray(x,y,60,620,'I',1.,4.4,2.4,60)
for e in range(170): fx=rnd.random()<.55; x=rnd.gauss(.30 if fx else .72,.24)*W; y=rnd.uniform(.02,.98)*H; l_=rnd.uniform(3,22); an=rnd.uniform(-2.3,-.8) if fx else rnd.uniform(.6,2.4); kb=rnd.uniform(.1,.8); line(L,x,y,x+math.cos(an)*l_,y+math.sin(an)*l_,rnd.choice([1,2,2,3]),[v*kb for v in COLS['F' if fx else 'I']])
for e in range(22): fx=rnd.random()<.5; x,y=rnd.uniform(0,W),rnd.uniform(0,H); R_=rnd.uniform(9,34); q=np.hypot(xx-x,yy-y); a+=(np.clip((R_-q)/2,0,1)*(.6+.4*np.clip(q/R_,0,1)**3)*rnd.uniform(.04,.18))[...,None]*np.array(BIG['F' if fx else 'I'],np.float32)
a+=L*.9+G(L,3)*.5+G(L,12)*.35; hi_=np.clip(a-1.1,0,8); a=a+G(hi_,6)*.12+G(hi_,26)*.14+G(hi_,90)*.12; x=a*1.02; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.16; x+=np.clip(1-l_*2,0,1)*np.array([-.014,.004,.022],np.float32); x=np.clip((x-.45)*1.26+.41,0,1); v=np.clip(np.hypot((xx-540)/800,(yy-960)/1150)-.45,0,1)[...,None]; x*=1-.62*v**1.3; x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.2))*.45; cv2.imwrite(OUTJ,(np.clip(x,0,1)*255+.5).astype(np.uint8)[...,::-1],[1,95])
