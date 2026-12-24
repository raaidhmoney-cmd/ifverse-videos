import numpy as np, cv2, json, math, random, sys, os, subprocess, OpenEXR
cv2.setNumThreads(2); W,H=1920,1080
SH=sys.argv[1]; NF={'A':62,'B':82,'C1':29,'C2':29,'D':69}[SH]; FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else None
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def fbm(h,w,sc,seed,oct=5):   # tiles in both directions, so it can scroll
    q=np.random.RandomState(seed); o=np.zeros((h,w),np.float32); k=.5; t=0
    for i in range(oct):
        a,b=max(2,round(h/sc)),max(2,round(w/sc)); n=np.pad(q.rand(a,b).astype(np.float32),2,'wrap'); fy,fx=h/a,w/b; m=np.float32([[1/fx,0,1.5],[0,1/fy,1.5]]); o+=k*cv2.warpAffine(n,m,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); t+=k; k*=.52; sc=max(3,sc/2)
    return o/t
T1,T2=fbm(1024,2048,170,4),fbm(1024,2048,60,9)
def scr(T,x0,y0,x1,y1,ox,oy,s=1.): return cv2.remap(T,np.mod(xx[y0:y1,x0:x1]*s+ox,2048),np.mod(yy[y0:y1,x0:x1]*s+oy,1024),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def G(im,s):
    k=1 if s<3 else 2 if s<8 else 4 if s<20 else 8 if s<50 else 16; h,w=im.shape[:2]
    if k==1: return cv2.GaussianBlur(im,(0,0),s)
    q=cv2.resize(im,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(w,h),interpolation=cv2.INTER_LINEAR)
def rd(f): p=OpenEXR.File(f'fr/{SH}{f:03d}.exr').channels(); return np.maximum((p['RGBA'] if 'RGBA' in p else p['RGB']).pixels[...,:3].astype(np.float32),0)
def ex(f): return 0<=f<NF and os.path.exists(f'fr/{SH}{f:03d}.json')
J=lambda f: json.load(open(f'fr/{SH}{f:03d}.json'))
g8=lambda x:(np.clip(cv2.cvtColor(x,cv2.COLOR_RGB2GRAY),0,1)**.45*255).astype(np.uint8)
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def mblur(a,f):   # half-open shutter: smear every pixel along its own motion
    if SH in('A',): return a
    nb=f+1 if ex(f+1) else f-1
    if not ex(nb): return a
    b=rd(nb); h,w=a.shape[:2]; s=.5; qa,qb=[cv2.resize(g8(v),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for v in(a,b)]; fl=DIS.calc(qa,qb,None); bk=DIS.calc(qb,qa,None)
    hh,ww=qa.shape; gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32)); bk2=cv2.remap(bk,gx+fl[...,0],gy+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); er=np.hypot(*(fl+bk2).transpose(2,0,1)); mg=np.hypot(fl[...,0],fl[...,1]); ok=np.clip(1.6-er/(1.5+.35*mg),0,1); fl*=(ok*np.minimum(1,34/(mg+1e-3)))[...,None]; fl=cv2.GaussianBlur(fl,(0,0),2.2); fl=cv2.resize(fl,(w,h))/s
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); o=np.zeros_like(a); K=9
    for i in range(K): u=(i/(K-1)-.5)*.5; o+=cv2.remap(a,X+fl[...,0]*u,Y+fl[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o/K
def flame(pts,kind,t,k=1.,rise=1.):
    x0=int(max(0,min(p[0]-p[2]*3.2 for p in pts))); x1=int(min(W,max(p[0]+p[2]*3.2 for p in pts))); y0=int(max(0,min(p[1]-p[2]*6 for p in pts))); y1=int(min(H,max(p[1]+p[2]*2.6 for p in pts)))
    if x1-x0<4 or y1-y0<4: return None
    up=560 if kind=='F' else -90; X,Y=xx[y0:y1,x0:x1],yy[y0:y1,x0:x1]; n1=scr(T1,x0,y0,x1,y1,0,t*up*.7); n2=scr(T2,x0,y0,x1,y1,300,t*up); q=np.zeros_like(X)
    for x,y,rad in pts:
        a0,a1,b0,b1=max(x0,int(x-rad*3))-x0,min(x1,int(x+rad*3)+1)-x0,max(y0,int(y-rad*5))-y0,min(y1,int(y+rad*2.4)+1)-y0
        if a1<=a0 or b1<=b0: continue
        s=np.s_[b0:b1,a0:a1]; dx=(X[s]-x+(n2[s]-.5)*rad*2.6)/rad; dy=(Y[s]-y+(n1[s]-.5)*rad)/rad; dy=np.where(dy<0,dy/(2.3*rise),dy*1.1); dx=dx*(1+np.clip(-dy,0,2)*.6); q[s]=np.maximum(q[s],np.exp(-(dx*dx+dy*dy)*1.2))
    q=q*np.clip(n2*2.2-.28,0,1.35)*k; return (np.s_[y0:y1,x0:x1],q[...,None],tone(q[...,None],kind))
def tone(q3,kind):
    if kind=='F': c=np.array([.9,.05,.0],np.float32)*np.clip(q3*2.6,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([2.2,.75,.05],np.float32)+np.clip(q3*2.2-1.15,0,1)*np.array([3.2,2.7,1.1],np.float32)
    else: c=np.array([.02,.16,.55],np.float32)*np.clip(q3*2.4,0,1.2)+np.clip(q3*2.2-.45,0,1)*np.array([.25,.95,1.7],np.float32)+np.clip(q3*2.2-1.15,0,1)*np.array([2.2,2.5,2.4],np.float32)
    return c.astype(np.float32)
lp=lambda p,q,u:(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u)
def line(L,x0,y0,x1,y1,w,col):
    if max(x0,x1)<-50 or min(x0,x1)>W+50 or max(y0,y1)<-50 or min(y0,y1)>H+50: return
    cv2.line(L,(int(x0*8),int(y0*8)),(int(x1*8),int(y1*8)),col,int(max(1,round(w))),cv2.LINE_AA,3)
R=random.Random({'A':1,'B':2,'C1':3,'C2':4,'D':5}[SH]); nE={'A':170,'B':130,'C1':120,'C2':120,'D':200}[SH]
EM=[dict(x=R.gauss(0,1),y=R.random(),v=R.uniform(35,150),w=R.uniform(12,45),p=R.uniform(0,6.28),s=R.choice([1,1,2,2,3]),f=R.uniform(.3,1),z=R.uniform(.6,1.6),ice=(R.random()<.45) if SH in 'ABD' else SH=='C2',big=R.random()<(.16 if SH=='B' else .05),R=R.uniform(8,26)) for _ in range(nE)]
SPK=[dict(a=R.uniform(0,6.283),v=abs(R.gauss(0,1))*520+70,k=R.uniform(.16,.34),w=R.choice([1,1,2,2,3]),ice=R.random(),life=R.uniform(9,34)) for _ in range(520)]
SHD=[dict(a=R.gauss(-.15,.85),v=R.uniform(240,1050),s=R.uniform(6,26),r=R.uniform(0,3.1),w=R.uniform(-.25,.25)) for _ in range(64)]
VO=json.load(open('vo.json')) if os.path.exists('vo.json') else {}
EXP={'A':.80,'B':.92,'C1':.98,'C2':.90,'D':.86}[SH]
def frame(f):
    I=J(f); t=I['t']; a=cv2.resize(mblur(rd(f),f),(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0); blast=None
    hor=I['gnd'][0][1]
    if SH=='B':   # the one who speaks glows
        for who,(cx,cy) in dict(fire=(565-12*f/81,405),ice=(1298+16*f/81,405)).items():
            e=np.interp(f/24,*VO[who]) if who in VO else 0
            if e>.01: br=np.clip(a.max(-1)-.75,0,2.5); m=np.exp(-(((xx-cx)/150)**2+((yy-cy)/140)**2))*br*e; c=np.array([2.4,.85,.12] if who=='fire' else [.5,1.3,2.2],np.float32); g=m[...,None]*c; a+=g*.75+G(g,14)*.7+G(g,45)*.6
    # dust: a low drifting layer, thicker when the armies run
    base={'A':(hor-330,85,.34),'B':(720,150,.20),'C1':(500,70,.40),'C2':(500,70,.40),'D':(880,120,.30)}[SH]; n=scr(T1,0,0,W,H,t*46*(1 if SH!='C2' else -1),-t*14)*.65+scr(T2,0,0,W,H,-t*70,-t*30)*.35
    m=np.exp(-((yy-base[0])/base[1])**2)*np.clip(n*2.3-.82,0,1)*base[2]; 
    if SH[0]=='C': gr=.25+.75*min(1,f/20); m=m*gr+np.exp(-((yy-(560+9*f))/(60+5*f))**2)*np.exp(-((xx-960)/620)**2)*np.clip(n*2.4-.95,0,1)*.45*gr
    m=G(m.astype(np.float32),3)[...,None]; a=a*(1-m)+m*np.array([.86,.62,.42],np.float32)
    glow=np.zeros((H,W,3),np.float32)
    if 'fire2' in I:
        P=[];Q=[]; pr=[J(f-i) if ex(f-i) else I for i in(0,1,2)]
        for h,(pj,kk) in enumerate(zip(pr,(1,.8,.6))):
            for key,L_ in(('fire2',P),('ice2',Q)):
                b,tp=pj[key]; ln=math.hypot(tp[0]-b[0],tp[1]-b[1]); sc=ln/1.05; mv=math.hypot(tp[0]-I[key][1][0],tp[1]-I[key][1][1])
                if h and (mv<6 or mv>230): continue
                n_=30; r=random.Random(5)
                for i in range(n_): x,y=lp(b,tp,i/(n_-1)); L_.append((x+r.gauss(0,.03*sc),y-r.uniform(-.02,.08)*sc-h*4,r.uniform(.045,.10)*sc*kk))
        for z,k,rs,cv,L_ in(('F',.92,1.25,.35,P),('I',.60,.8,.15,Q)):
            o=flame(L_,z,t,k*(.9+.1*math.sin(f*1.9)),rs)
            if o: s,q,c=o; a[s]=a[s]*(1-np.clip(q*cv,0,.85))+c; glow[s]+=c
        a+=G(glow,18)*.24+G(glow,70)*.14
    L=np.zeros((H,W,3),np.float32); kal=None
    if SH=='D':
        l=I['l']; tl=l-9.; hx,hy=I['hit2'][:2]; mk=cv2.imread(f'fr/D{f:03d}_m.png',-1); kal=cv2.resize(mk[...,3],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255.
        if f>=13:
            rt=(f-13)/24.; dd=np.hypot(xx-hx,yy-hy); th=np.arctan2(yy-hy,xx-hx); gw=1-math.exp(-(tl+.35)*.62); dec=math.exp(-max(0,rt-.25)*1.25); sd=np.clip((xx-hx)/200+.5,0,1)
            u=np.mod((th+math.pi)/6.2832*2048,2048).astype(np.float32); n=cv2.remap(T1,u,np.mod(dd*.5-rt*230,1024).astype(np.float32),1,borderMode=cv2.BORDER_WRAP); n2=cv2.remap(T2,u,np.mod(dd*.42-rt*400+300,1024).astype(np.float32),1,borderMode=cv2.BORDER_WRAP)
            b=np.exp(-np.maximum(0,dd-180*gw)/(20+(75+120*n)*gw))*np.clip(n*2.1+n2*1.6-1.42-.35*(1-dec),0,1.3)*np.clip(dd/(70*gw+8),0,1)*.80*dec*(1-kal*.90)
            for kd,w_ in(('F',1-sd),('I',sd)): q=(b*w_)[...,None]; c=tone(q,kd); a=a*(1-np.clip(q*.6,0,.85))+c; a+=G(c,18)*.06+G(c,70)*.05
            # shock wave bends the picture
            if rt<.9:
                rr=60+rt*1250; am=26*math.exp(-rt*3.2)*np.exp(-((dd-rr)/70)**2); a=cv2.remap(a,xx-np.cos(th)*am,yy-np.sin(th)*am,1,borderMode=cv2.BORDER_REPLICATE)
            for p in SPK:
                q1=1-math.exp(-p['k']*(tl+.25)); q0=1-math.exp(-p['k']*max(0,tl+.25-.55)); br=max(0,1-tl/p['life'])*(.55+.45*math.sin(p['a']*50+f*1.3))
                if br<=0: continue
                ic=math.cos(p['a'])>p['ice']*1.4-.7; ca,sa=math.cos(p['a']),math.sin(p['a']); g_=1.5*(tl+.25)**2; g0=1.5*max(0,tl-.3)**2
                line(L,hx+ca*p['v']*q0*1.7,hy+sa*p['v']*q0*1.7+g0,hx+ca*p['v']*q1*1.7,hy+sa*p['v']*q1*1.7+g_,p['w'],[v*br*1.3 for v in((1.3,3.4,6) if ic else (7,2.6,.5))])
            r=random.Random(f)   # the blades keep grinding
            for i in range(int(30*math.exp(-rt*.4))): an=r.uniform(-2.9,-.2); q=r.uniform(5,150); ln=r.uniform(12,60); line(L,hx+math.cos(an)*q,hy+math.sin(an)*q,hx+math.cos(an)*(q+ln),hy+math.sin(an)*(q+ln)+4,r.choice([1,1,2]),[v*r.uniform(.4,1) for v in((1.3,3.4,6) if r.random()<.4 else (7,2.6,.5))])
            core=5.5*math.exp(-rt*1.5)+1.6+.7*math.sin(f*2.3); a+=((np.exp(-(dd/30)**2)*core+np.exp(-dd/70)*(.75*math.exp(-rt*2)+.16)))[...,None]*(1-kal*.35)[...,None]*np.array([1.,.88,.74],np.float32); a+=(np.exp(-np.abs(yy-hy)/2.4)*np.exp(-np.abs(xx-hx)/520)*(2.8*math.exp(-rt*1.4)+.35))[...,None]*np.array([.55,.78,1.],np.float32)
            for p in SHD:
                q1=1-math.exp(-.17*(tl+.3)); x,y=hx+math.cos(p['a'])*p['v']*q1*1.5,hy+math.sin(p['a'])*p['v']*q1*1.2+2.6*(tl+.3)**2; s=p['s']*(.35+1.35*q1); an2=p['r']+p['w']*tl*3; fd=max(0,min(1,(17-tl)/5.))
                if fd<=0 or s<3: continue
                p4=np.array([[math.cos(an2)*s*1.6,math.sin(an2)*s*1.6],[-math.sin(an2)*s*.4,math.cos(an2)*s*.4],[-math.cos(an2)*s,-math.sin(an2)*s],[math.sin(an2)*s*.35,-math.cos(an2)*s*.35]])+[x,y]; X0,Y0,X1,Y1=max(0,int(x-s*2-6)),max(0,int(y-s*2-6)),min(W,int(x+s*2+6)),min(H,int(y+s*2+6))
                if X1<=X0 or Y1<=Y0: continue
                t0=np.zeros((Y1-Y0,X1-X0),np.float32); cv2.fillConvexPoly(t0,((p4-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t2=t0*0; cv2.fillConvexPoly(t2,((p4[:3]-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t0,t2=[cv2.GaussianBlur(v,(0,0),max(.6,s*.05))[...,None] for v in(t0,t2)]; z=a[Y0:Y1,X0:X1]; z*=1-t0*.82*fd; z+=((np.array([.30,.62,.95])*(1-t2)+np.array([1.05,1.35,1.5])*t2)*t0*.82*fd).astype(np.float32)
    # embers and frost
    zm=1+(f/NF)*(.16 if SH!='B' else .10)
    for e in EM:
        cx=(560 if not e['ice'] else 1360) if SH in 'ABD' else 960; x=cx+e['x']*(.33*W if SH!='B' else .22*W)+e['w']*math.sin(t*1.3+e['p'])+(34*t if SH!='C2' else -34*t)*e['z']; y=((e['y']*1200-e['v']*t*(1 if not e['ice'] else -.45))%1200)-60; x=960+(x-960)*zm; y=540+(y-540)*zm; fl=e['f']*(.6+.4*math.sin(t*9*e['z']+e['p']*3))
        if e['big']:
            R_=e['R']*zm; X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4))
            if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*fl*.30)[...,None]*np.array((.25,.65,1.1) if e['ice'] else (1.5,.52,.09),np.float32)
            continue
        vx=(34 if SH!='C2' else -34)*e['z']+e['w']*1.3*math.cos(t*1.3+e['p']); vy=-e['v'] if not e['ice'] else e['v']*.45; line(L,x,y,x-vx*.03,y-vy*.03,e['s'],[v*fl for v in((1.2,2.4,3.6) if e['ice'] else (7,2.6,.5))])
    km=1. if kal is None else (1-kal*.6)[...,None]; a+=(L*.85+G(L,3)*.5+G(L,12)*.35)*km
    if SH=='D' and f>=13: fz=math.exp(-(f-13)/.85)*1.15; a=a*(1+fz*.6)+fz*np.array([1.,.93,.82],np.float32)*.75
    if SH=='D' and f>=59: k=((f-58)/10.)**2.2; dd=np.hypot(xx-I['hit2'][0],yy-I['hit2'][1]); a+=(k*9*np.exp(-dd/(90+900*k)))[...,None]*np.array([.92,.97,1.],np.float32)+k*2.2
    hi=np.clip(a-1.15,0,8); a=a+G(hi,6)*.10+G(hi,26)*.12+G(hi,90)*.10
    lf=np.clip(1-xx/W,0,1)**2*np.clip(1-yy/H,0,1); a+=(lf if SH!='C2' else lf[:,::-1])[...,None]*np.array([.16,.085,.03],np.float32)
    x=a*EXP; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.18; x+=np.clip(1-l_*2,0,1)*np.array([-.020,.004,.030],np.float32)+np.clip(l_*2-1,0,1)*np.array([.028,.008,-.030],np.float32); x=np.clip((x-.45)*1.18+.435,0,1); v=np.clip(np.hypot((xx-960)/1150,(yy-540)/760)-.45,0,1)[...,None]; x*=1-.50*v**1.4
    x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.3))*.55; rs=np.random.RandomState(f*7+ord(SH[0])); g=cv2.resize(rs.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),(W,H)); x+=g[...,None]*.011
    if SH=='A' and f<10: x*=min(1,(f+1)/10)
    b=int(H*.055); x=np.clip(x,0,1); x[:b]=0; x[-b:]=0; return (x*255+.5).astype(np.uint8)
if __name__=='__main__':
    import time
    if FR:
        for f in FR: t0=time.time(); im=frame(f); cv2.imwrite(f'/tmp/ref/c_{SH}{f:03d}.jpg',im[...,::-1],[1,90]); print(SH,f,round(time.time()-t0,1),flush=True)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 v_{SH}.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait(); print('ok',SH)
