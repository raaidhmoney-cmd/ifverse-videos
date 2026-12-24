import sys,os; os.chdir('/home/claude/studio/usb2/f3'); BASE,OUTJ=sys.argv[1:3]; sys.argv=['x','KC']; _s=open('compf.py').read(); exec(_s[:_s.index('def frame(f)')])
I=json.load(open(BASE+'.json')); raw=np.nan_to_num(np.maximum(np.load(BASE+'.npy'),0),posinf=30); a=cv2.resize(raw,(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0).astype(np.float32); d=cv2.resize(np.load(BASE+'_d.npy'),(W,H),interpolation=cv2.INTER_LINEAR); t=7.3; L=np.zeros((H,W,3),np.float32)
f_,i_=I['p2']['f'],I['p2']['i']; cx,cy=I['c2'][:2]; hf,hi=f_['hand'][:2],i_['hand'][:2]; rnd=random.Random(4)
# depth air: people far away sink into warm smoke and cold mist
sx=np.clip((xx-W*.36)/(W*.28),0,1)[...,None]; AIR=np.array([.12,.036,.018],np.float32)*(1-sx)+np.array([.022,.070,.13],np.float32)*sx; k=np.clip((d-8.6)/16,0,1)**.8*.62; k=np.where(d>400,0,np.where(d>60,.55,k)); n=scr(T1,0,0,W,H,120,40)*.6+scr(T2,0,0,W,H,300,90)*.4; k=G((k*(.72+.6*n)).astype(np.float32),2)[...,None]; a=a*(1-k)+AIR*k
behind=np.clip((d-8.3)/.8,0,1)[...,None]
for y0,h,am in((760,60,.55),(640,90,.40)): n=scr(T1,0,0,W,H,y0,0,1.2)*.65+scr(T2,0,0,W,H,-y0,60)*.35; m=G((np.exp(-((yy-y0)/h)**2)*np.clip(n*2.4-.85,0,1)*am).astype(np.float32),3)[...,None]*(behind if y0<700 else np.clip((d-6.8)/1.6,0,1)[...,None]); a=a*(1-m)+m*AIR*2.2
glow=np.zeros((H,W,3),np.float32)
def put(pts,kd,k_,rise,occ=.35,mask=None):
    global a
    o=flame(pts,kd,t,k_,rise)
    if o:
        s,q,c=o; mk=1. if mask is None else mask[s]; a[s]=a[s]*(1-np.clip(q*occ*mk,0,.85))+c*mk; glow[s]+=c*mk
for bx,by,bz in I['bz2']: s_=900/bz; put([(bx+rnd.gauss(0,.22*s_*.5),by-rnd.uniform(-.05,.45)*s_*.6,rnd.uniform(.10,.22)*s_*.7) for _ in range(16)],'F' if bx<W/2 else 'I',.85,1.3,.3,np.clip((d-7.9)/.6,0,1)[...,None])
# fire: a torrent that starts narrow at the fist and opens towards the middle
MB=np.clip((d-8.1)/.15,0,1).astype(np.float32); MB=cv2.GaussianBlur(MB,(0,0),1.5)[...,None]; ln=cx-hf[0]; P=[]
for i in range(150): u=.04+.96*rnd.random()**.75; w_=12+58*u**1.3; P.append((hf[0]-6+ln*.97*u,hf[1]+(cy-hf[1])*u+rnd.gauss(0,.42)*w_-6*u,rnd.uniform(.35,.75)*w_+8))
put(P,'F',1.25,.75,.5)
bk=f_['back'][:2]; put([(bk[0]+rnd.gauss(0,14),bk[1]-rnd.uniform(-10,60),rnd.uniform(10,22)) for _ in range(20)],'F',.9,1.3)
hd=f_['head'][:2]; put([(hd[0]-rnd.uniform(-40,90),hd[1]-rnd.uniform(20,96),rnd.uniform(16,34)) for _ in range(30)],'F',.95,1.3,.3,MB)
gx,gy=I['ft'][0][:2]; put([(gx+rnd.uniform(-330,250),gy+rnd.uniform(6,40),rnd.uniform(10,26)) for _ in range(46)],'F',.70,1.3,.3,.35+.65*MB)                       # fire licking over the floor
# ice: a cold beam carrying the lances
ln2=hi[0]-cx; put([(hi[0]+6-ln2*.97*u,hi[1]+(cy-hi[1])*u+rnd.gauss(0,.40)*(8+44*u),rnd.uniform(.35,.7)*(10+46*u)+6) for u in [rnd.random()**.8 for _ in range(120)]],'I',.80,.7,.12)
BK=np.clip((d-7.62)/.12,0,1)[...,None]; BK=G(BK.astype(np.float32),1.2)[...,None] if BK.ndim==2 else BK
x=i_['back'][:2]; put([(x[0]+rnd.gauss(0,14),x[1]-rnd.uniform(-14,40),rnd.uniform(14,30)) for _ in range(20)],'I',.85,1.1,.12)
FM=((d>6.5)&(d<8.05)&(yy<gy-70)).astype(np.float32); FM=cv2.GaussianBlur(FM,(0,0),2)[...,None]; a+=(G(glow,16)*.26+G(glow,60)*.20)*(1-.80*FM)+G(glow,170)*.14
# where they meet
a=burst(a,L,I,cx,cy,.16,2.0,.80,None,3,150,46,.75,.62)
dd=np.hypot(xx-cx,yy-cy); th=np.arctan2(yy-cy,xx-cx)
for i in range(90):
    an=rnd.uniform(0,6.283); q0=rnd.uniform(30,250); ln=rnd.uniform(10,60)*(.4+q0/330); kb=rnd.uniform(.3,1); c_=COLS['F'] if math.cos(an)<rnd.uniform(-.5,.5) else COLS['I']; line(L,cx+math.cos(an)*q0,cy+math.sin(an)*q0*.85,cx+math.cos(an)*(q0+ln),cy+math.sin(an)*(q0+ln)*.85,rnd.choice([1,1,2,2,3]),[v*kb for v in c_])
st=np.exp(-((xx-cx)/(70+.25*np.maximum(0,cy-yy)))**2)*np.exp(-np.maximum(0,cy-yy)/300)*(yy<cy+30)*np.clip(scr(T1,0,0,W,H,60,500)*2.6-.95,0,1)*.55; st=G(st.astype(np.float32),4)[...,None]; a=a*(1-st)+st*(np.array([1.0,.62,.42],np.float32)*(1-np.clip((xx-cx)/90+.5,0,1)[...,None])+np.array([.55,.78,1.],np.float32)*np.clip((xx-cx)/90+.5,0,1)[...,None])
# sparks and frost in the air
for e in range(230):
    kb=rnd.uniform(.12,.9)
    fx=rnd.random()<.5; x=rnd.gauss(.27 if fx else .75,.20)*W; y=rnd.uniform(.03,.97)*H; z=rnd.random(); l_=rnd.uniform(2,16)*(1+z); an=rnd.uniform(-2.2,-.9) if fx else rnd.uniform(.6,2.4); line(L,x,y,x+math.cos(an)*l_,y+math.sin(an)*l_,rnd.choice([1,1,2,3] if z>.6 else [1,1,2]),[v*kb for v in COLS['F' if fx else 'I']])
for e in range(26):
    fx=rnd.random()<.5; x=rnd.uniform(0,.45)*W+(0 if fx else .55*W); y=rnd.uniform(.05,.95)*H; R_=rnd.uniform(7,24); q=np.hypot(xx-x,yy-y); a+=(np.clip((R_-q)/2,0,1)*(.6+.4*np.clip(q/R_,0,1)**3)*rnd.uniform(.05,.22))[...,None]*np.array(BIG['F' if fx else 'I'],np.float32)
FM=((d>6.5)&(d<8.05)&(yy<gy-70)).astype(np.float32); FM=cv2.GaussianBlur(cv2.dilate(FM,np.ones((5,5))),(0,0),2)[...,None]; L*=1-.82*FM
a+=L*.9+G(L,3)*.5+G(L,12)*.35
# finish
hi_=np.clip(a-1.1,0,8); a=a+G(hi_,6)*.12+G(hi_,26)*.13+G(hi_,90)*.12; x=a*1.12; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.12; x+=np.clip(1-l_*2,0,1)*np.array([-.012,.002,.022],np.float32); x=np.clip((x-.45)*1.16+.435,0,1); v=np.clip(np.hypot((xx-960)/1150,(yy-540)/720)-.45,0,1)[...,None]; x*=1-.60*v**1.3; x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.2))*.45; b=int(H*.055); x=np.clip(x,0,1); x[:b]=0; x[-b:]=0; cv2.imwrite(OUTJ,(x*255+.5).astype(np.uint8)[...,::-1],[1,95])
