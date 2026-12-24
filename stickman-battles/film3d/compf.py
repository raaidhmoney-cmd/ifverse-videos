import sys; _a=sys.argv; sys.argv=['x','A']; exec(open('compv.py').read().split("if __name__")[0]); sys.argv=_a
SH=sys.argv[1] if len(sys.argv)>1 else 'R0'
NFR=dict(R0=80,LF=44,LI=44,WF=42,WI=42,A=62,B=82,AR=44,AF=36,HT=52,C1=29,C2=29,D=77,MW=64,V1=43,V2=43,V3=42,KC=62,KP1=34,KP2=28,KR=40,DR=48,RV=72,LO=64,DM=48,DK=70)
NF=NFR.get(SH,1); DIR=lambda: 'fr' if SH in('A','B') or (SH in('C1','C2') and not os.path.exists(f'ff/{SH}028.json')) else 'ff'
DD=DIR(); RR=dict(D=77,KR=26).get(SH,NF)
def rd1(f): p=OpenEXR.File(f'{DD}/{SH}{f:03d}.exr').channels(); return np.maximum((p['RGBA'] if 'RGBA' in p else p['RGB']).pixels[...,:3].astype(np.float32),0)
have=lambda f: os.path.exists(f'{DD}/{SH}{f:03d}.json')
def near(f):
    a=f; b=f
    while a>=0 and not have(a): a-=1
    while b<=f+4 and not have(b): b+=1
    return a,b
def rd(f):
    if have(f): return rd1(f)
    a_,b_=near(f)
    if not have(b_): return rd1(a_)
    u=(f-a_)/(b_-a_); a,b=rd1(a_),rd1(b_); qa,qb=g8(a),g8(b); s=.5; ha=[cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for q in(qa,qb)]; fl,bk=DIS.calc(ha[0],ha[1],None),DIS.calc(ha[1],ha[0],None); h,w=qa.shape
    fl,bk=[cv2.resize(cv2.GaussianBlur(v,(0,0),1.2),(w,h))/s for v in(fl,bk)]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); wp=lambda im,v,k:cv2.remap(im,X-v[...,0]*k,Y-v[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A,B=wp(a,fl,u),wp(b,bk,1-u); d=np.abs(A-B).mean(-1); m=np.clip((d-.12)*4,0,1); m=cv2.GaussianBlur(m,(0,0),3)[...,None]   # where the two guesses disagree, keep the nearer frame
    return np.maximum((A*(1-u)+B*u)*(1-m)+(A if u<.5 else B)*m,0)
def J(f):
    if have(f): return json.load(open(f'{DD}/{SH}{f:03d}.json'))
    a_,b_=near(f)
    if not have(b_): return json.load(open(f'{DD}/{SH}{a_:03d}.json'))
    a,b=[json.load(open(f'{DD}/{SH}{q:03d}.json')) for q in(a_,b_)]; return {k:mixj(a[k],b[k]) for k in a if k in b}
def ex(f): return 0<=f<RR and near(f)[0]>=0 and have(near(f)[1]) or have(f)
ACTION=SH in('C1','C2','D','MW','V1','V2','V3','KC','KR','AF','HT','KP1','KP2','B','WF','WI')
_mb=mblur
def mblur(a,f):
    global SH
    if not ACTION: return a
    return _mb(a,f)
def tone(q3,kind):
    f=lambda *v:np.array(v,np.float32)
    if kind=='F': c=f(.9,.05,.0)*np.clip(q3*2.6,0,1.2)+np.clip(q3*2.2-.45,0,1)*f(2.2,.75,.05)+np.clip(q3*2.2-1.15,0,1)*f(3.2,2.7,1.1)
    elif kind=='P': c=f(.30,.01,.60)*np.clip(q3*2.5,0,1.2)+np.clip(q3*2.2-.45,0,1)*f(1.1,.18,2.2)+np.clip(q3*2.2-1.15,0,1)*f(2.4,1.7,3.2)
    else: c=f(.02,.16,.55)*np.clip(q3*2.4,0,1.2)+np.clip(q3*2.2-.45,0,1)*f(.25,.95,1.7)+np.clip(q3*2.2-1.15,0,1)*f(2.2,2.5,2.4)
    return c.astype(np.float32)
EXP=dict(R0=.92,LF=.92,LI=.90,WF=1.0,WI=.90,A=.80,B=.92,AR=.98,AF=.94,HT=.92,C1=.98,C2=.90,D=.86,MW=1.05,V1=.90,V2=.90,V3=.90,KC=.88,KP1=.88,KP2=.86,KR=.86,DR=1.15,RV=.92,LO=.84,DM=1.05,DK=1.0)[SH]
R=random.Random(sum(map(ord,SH))); nE=dict(R0=60,LF=120,LI=120,WF=110,WI=110,A=170,B=130,AR=80,AF=60,HT=150,C1=120,C2=120,D=200,MW=170,V1=140,V2=140,V3=140,KC=170,KP1=260,KP2=260,KR=200,DR=24,RV=40,LO=110,DM=70,DK=150)[SH]
side={'LF':0,'WF':0,'C1':0,'KP1':0,'HT':.15,'LI':1,'WI':1,'AR':1,'C2':1,'KP2':1,'DR':.5,'DM':2,'DK':2}.get(SH,.45)
EM=[dict(x=R.gauss(0,1),y=R.random(),v=R.uniform(35,150)*(4.5 if SH in('KP1','KP2') else 1),w=R.uniform(12,45),p=R.uniform(0,6.28),s=R.choice([1,1,2,2,3]),f=R.uniform(.3,1),z=R.uniform(.6,1.6),k='P' if side==2 else 'I' if R.random()<side else 'F',big=R.random()<(.14 if SH in('B','AR','HT','DK','WF','WI','LF','LI') else .05),R=R.uniform(8,26)) for _ in range(nE)]
COLS=dict(F=(7,2.6,.5),I=(1.2,2.4,3.6),P=(3.0,.7,6.)); BIG=dict(F=(1.5,.52,.09),I=(.25,.65,1.1),P=(.8,.2,1.4))
VO=json.load(open('vo.json')); VF=json.load(open('vof.json')) if os.path.exists('vof.json') else {}
SUBS=dict(R0=[('Two kings.  One river.',.45,3.2,(.96,.93,.86))],LF=[('But the river was already dead.',.15,1.84,(.96,.93,.86))],LI=[('But the river was already dead.',-1,.75,(.96,.93,.86))],
 B=[('You stole our river.',VO['tf'],VO['tf']+1.55,(1.,.80,.55)),('No. You did.',VO['ti'],3.42,(.72,.90,1.))],HT=[('WAR!',36/24.,52/24.,(1.,.70,.35))],LO=[("The river... it's back.",.55,2.6,(.72,.90,1.))],DK=[("Now... it's my turn.",1.35,2.95,(.84,.66,1.))])
def proj(I,v):
    loc,rot,lens=I['cam']; cx,cy,cz=[math.cos(q) for q in rot]; sx,sy,sz=[math.sin(q) for q in rot]
    Rm=np.array([[cy*cz,sx*sy*cz-cx*sz,cx*sy*cz+sx*sz],[cy*sz,sx*sy*sz+cx*cz,cx*sy*sz-sx*cz],[-sy,sx*cy,cx*cy]]); p=Rm.T@(np.array(v)-np.array(loc)); k=lens/36.*W; return (W/2+p[0]/-p[2]*k,H/2-p[1]/-p[2]*k,-p[2])
def swords(I,f,keys):
    out=[]; pr=[J(f-i) if ex(f-i) else I for i in(0,1,2)]
    for key,kind in keys:
        if key not in I: continue
        pts=[]; path=[(0.,I[key][0],I[key][1])]
        for h in(1,2):
            if key not in pr[h] or key not in pr[h-1]: break
            (b0,t0_),(b1,t1_)=pr[h-1][key],pr[h][key]; mv=math.hypot(t1_[0]-t0_[0],t1_[1]-t0_[1]); n_=min(16,int(mv/24)+1) if mv>6 else 0
            for s_ in range(1,n_+1): u=s_/n_; path.append((h-1+u,lp(b0,b1,u),lp(t0_,t1_,u)))
        for age,b,tp in path:
            sc=math.hypot(tp[0]-b[0],tp[1]-b[1])/1.05; kk=1. if age==0 else .80-.22*age; r=random.Random(5+int(age*97)); n_=30 if age==0 else 26
            if sc<8: continue
            for i in range(n_): u=i/(n_-1); u=u if age==0 else .25+.75*u; x,y=lp(b,tp,u); pts.append((x+r.gauss(0,.03*sc),y-r.uniform(-.02,.08)*sc-age*4,r.uniform(.045,.10)*sc*kk))
        out.append((kind,pts))
    return out
def burst(a,L,I,hx,hy,rt,tl,g,kal,f,n=520,shards=64,ring=1.,sz=1.):
    """impact: ring of fire and ice, shock wave, sparks, splinters"""
    dd=np.hypot(xx-hx,yy-hy); th=np.arctan2(yy-hy,xx-hx); gw=1-math.exp(-(tl+.35)*.62); dec=math.exp(-max(0,rt-.25)*1.25); sd=np.clip((xx-hx)/200+.5,0,1); K=0 if kal is None else kal
    if ring>0:
        u=np.mod((th+math.pi)/6.2832*2048,2048).astype(np.float32); nn=cv2.remap(T1,u,np.mod(dd*.5/sz-rt*230,1024).astype(np.float32),1,borderMode=cv2.BORDER_WRAP); n2=cv2.remap(T2,u,np.mod(dd*.42/sz-rt*400+300,1024).astype(np.float32),1,borderMode=cv2.BORDER_WRAP)
        b=np.exp(-np.maximum(0,dd/sz-180*gw)/(20+(75+120*nn)*gw))*np.clip(nn*2.1+n2*1.6-1.42-.35*(1-dec),0,1.3)*np.clip(dd/((70*gw+8)*sz),0,1)*.80*dec*(1-K*.90)*ring
        for kd,w_ in(('F',1-sd),('I',sd)): q=(b*w_)[...,None]; c=tone(q,kd); a=a*(1-np.clip(q*.6,0,.85))+c; a+=G(c,18)*.06+G(c,70)*.05
    if rt<.9: rr=60+rt*1250; am=26*g*math.exp(-rt*3.2)*np.exp(-((dd-rr)/70)**2); a=cv2.remap(a,(xx-np.cos(th)*am).astype(np.float32),(yy-np.sin(th)*am).astype(np.float32),1,borderMode=cv2.BORDER_REPLICATE)
    for p in SPK[:n]:
        q1=1-math.exp(-p['k']*(tl+.25)); q0=1-math.exp(-p['k']*max(0,tl+.25-.55)); br=max(0,1-tl/p['life'])*(.55+.45*math.sin(p['a']*50+f*1.3))
        if br<=0: continue
        ic=math.cos(p['a'])>p['ice']*1.4-.7; ca,sa=math.cos(p['a']),math.sin(p['a']); g_=1.5*(tl+.25)**2; g0=1.5*max(0,tl-.3)**2; vv=p['v']*1.7*sz
        line(L,hx+ca*vv*q0,hy+sa*vv*q0+g0,hx+ca*vv*q1,hy+sa*vv*q1+g_,p['w'],[v*br*1.3 for v in(COLS['I'] if ic else COLS['F'])])
    core=(5.5*math.exp(-rt*1.5*(1 if ring>=1 else 4))+(1.6+.7*math.sin(f*2.3))*(ring>=1))*g; a+=((np.exp(-(dd/(30*sz))**2)*core+np.exp(-dd/(70*sz))*(.75*math.exp(-rt*2*(1 if ring>=1 else 3))+.16*(ring>=1))*g))[...,None]*(1-K*.62)[...,None]*np.array([1.,.88,.74],np.float32) if kal is not None else ((np.exp(-(dd/(30*sz))**2)*core+np.exp(-dd/(70*sz))*.75*g*math.exp(-rt*5)))[...,None]*np.array([1.,.88,.74],np.float32)
    a+=(np.exp(-np.abs(yy-hy)/2.4)*np.exp(-np.abs(xx-hx)/520)*(2.8*math.exp(-rt*(1.4 if ring>=1 else 6))+.35*(ring>=1))*g)[...,None]*np.array([.55,.78,1.],np.float32)
    for p in SHD[:shards]:
        q1=1-math.exp(-.17*(tl+.3)); x,y=hx+math.cos(p['a'])*p['v']*q1*1.5*sz,hy+math.sin(p['a'])*p['v']*q1*1.2*sz+2.6*(tl+.3)**2; s=p['s']*(.35+1.35*q1)*sz; an2=p['r']+p['w']*tl*3; fd=max(0,min(1,(17-tl)/5.)); shard(a,x,y,s,an2,fd)
    return a
def shard(a,x,y,s,an2,fd):
    if fd<=0 or s<3: return
    p4=np.array([[math.cos(an2)*s*1.6,math.sin(an2)*s*1.6],[-math.sin(an2)*s*.4,math.cos(an2)*s*.4],[-math.cos(an2)*s,-math.sin(an2)*s],[math.sin(an2)*s*.35,-math.cos(an2)*s*.35]])+[x,y]; X0,Y0,X1,Y1=max(0,int(x-s*2-6)),max(0,int(y-s*2-6)),min(W,int(x+s*2+6)),min(H,int(y+s*2+6))
    if X1<=X0 or Y1<=Y0: return
    t0=np.zeros((Y1-Y0,X1-X0),np.float32); cv2.fillConvexPoly(t0,((p4-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t2=t0*0; cv2.fillConvexPoly(t2,((p4[:3]-[X0,Y0])*8).astype(np.int32),1.,cv2.LINE_AA,3); t0,t2=[cv2.GaussianBlur(v,(0,0),max(.6,s*.05))[...,None] for v in(t0,t2)]; z=a[Y0:Y1,X0:X1]; z*=1-t0*.82*fd; z+=((np.array([.30,.62,.95])*(1-t2)+np.array([1.05,1.35,1.5])*t2)*t0*.82*fd).astype(np.float32)
def mist(a,cy,h,k,t,col,vx=46,vy=-14,mx=None,thr=.82):
    n=scr(T1,0,0,W,H,-t*vx,-t*vy)*.65+scr(T2,0,0,W,H,-t*vx*1.5,-t*vy*2)*.35; m=np.exp(-((yy-cy)/h)**2)*np.clip(n*2.3-thr,0,1)*k
    if mx: m=m*np.exp(-((xx-mx[0])/mx[1])**2)
    m=G(m.astype(np.float32),3)[...,None]; return a*(1-m)+m*np.array(col,np.float32)
DUST=(.86,.62,.42)
def finish(a,I,f,t):
    a=np.maximum(a,0); hi=np.clip(a-1.15,0,8); a=a+G(hi,6)*.10+G(hi,26)*.12+G(hi,90)*.10; lf=np.clip(1-xx/W,0,1)**2*np.clip(1-yy/H,0,1)
    if SH not in('DM','DK','DR'): a+=(lf if SH not in('C2','LI','WI') else lf[:,::-1])[...,None]*np.array([.16,.085,.03],np.float32)
    x=a*EXP; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.18; x+=np.clip(1-l_*2,0,1)*np.array([-.020,.004,.030],np.float32)+np.clip(l_*2-1,0,1)*np.array([.028,.008,-.030],np.float32); x=np.clip((x-.45)*1.18+.435,0,1); v=np.clip(np.hypot((xx-960)/1150,(yy-540)/760)-.45,0,1)[...,None]; x*=1-.50*v**1.4
    x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.3))*.55; rs=np.random.RandomState(f*7+ord(SH[0])+ord(SH[-1])); g=cv2.resize(rs.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),(W,H)); x+=g[...,None]*.010
    for txt,t0,t1,col in SUBS.get(SH,[]):
        k=float(np.clip(min((f/24-t0+.08)/.12,(t1-f/24)/.12),0,1))
        if k>0: m,sh=sub(txt); x=x*(1-sh*.75*k)*(1-m*k)+m*k*np.array(col,np.float32)
    fade=1.
    if SH=='R0': fade=min(1,(f+2)/14.)
    if SH=='DR': wh=math.exp(-f/3.6); x=x*(1-wh)+wh
    if SH=='KR' and f>=24: wh=min(1,(f-23)/3.); x=x*(1-wh)+wh
    if SH=='RV' and f>NF-1: pass
    b=int(H*.055); x=np.clip(x*fade,0,1); x[:b]=0; x[-b:]=0; return (x*255+.5).astype(np.uint8)
def frame(f):
    if f>=RR and SH=='KR': x=np.ones((H,W,3),np.float32); b=int(H*.055); x[:b]=0; x[-b:]=0; return (x*255).astype(np.uint8)
    I=J(f); t=I['t']; raw=rd(f); a=cv2.resize(mblur(raw,f),(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0); L=np.zeros((H,W,3),np.float32); hor=I['gnd'][0][1] if 'gnd' in I else 600; kal=None
    # who speaks, glows
    def aglow(cx,cy,e,c,rad=150):
        nonlocal a
        if e>.01: br=np.clip(a.max(-1)-.75,0,2.5); m=np.exp(-(((xx-cx)/rad)**2+((yy-cy)/(rad*.93))**2))*br*e; g=m[...,None]*np.array(c,np.float32); a=a+g*.42+G(g,14)*.42+G(g,45)*.42
    if SH=='B':
        hd=dict(fire=I['hd'][0][:2],ice=I['hd'][1][:2]) if 'hd' in I else dict(fire=(565-12*f/81,405),ice=(1298+16*f/81,405))
        for who,(cx,cy) in hd.items(): aglow(cx,cy,np.interp(f/24,*VO[who]),[2.4,.85,.12] if who=='fire' else [.5,1.3,2.2])
    if SH in VF and I.get('hs'):
        q=1 if SH=='LO' else 0; aglow(I['hs'][q][0],I['hs'][q][1],np.interp(f/24,*VF[SH]),dict(HT=[2.4,.85,.12],LO=[.5,1.3,2.2],DK=[1.3,.35,2.6])[SH],{'HT':260,'LO':70,'DK':210}[SH])
    # air
    if SH=='A': a=mist(a,hor-330,85,.34,t,DUST)
    elif SH=='B': a=mist(a,800,120,.05,t,DUST)
    elif SH in('C1','C2'):
        gr=.25+.75*min(1,f/20); a=mist(a,520,60,.26*gr,t,DUST,46 if SH=='C1' else -46); a=mist(a,610+11*f,45+4*f,.30*gr,t+3,DUST,46,-20,(960,620),.95)
    elif SH=='D': a=mist(a,880,120,.30,t,DUST)
    elif SH in('V1','V2','V3','KC'): a=mist(a,900,110,.30,t,DUST); a=mist(a,620,60,.16,t+5,DUST)
    elif SH=='KR': a=mist(a,900,120,.34,t,DUST,120)
    elif SH=='MW': a=mist(a,470,130,.34,t,DUST,60); a=mist(a,620,120,.16,t+4,DUST)
    elif SH in('LF','LI'): bt=.5+.5*max(0,math.sin((f%12)/12*2*math.pi)); a=mist(a,860,110,.34*bt,t,DUST,30 if SH=='LF' else -30,-20)
    elif SH in('WF','WI'): a=mist(a,900-0*f,120,.22,t,DUST if SH=='WF' else (.62,.76,.90))
    elif SH=='R0': a=mist(a,760+2*f,90,.26*(1-f/90.),t,DUST,60)
    elif SH=='RV':
        yf=26-41*(f/71.)**.92; x0,y0,z0=proj(I,(0,max(yf,-13.5),-5.0)); sc=1500/max(z0,3); a=mist(a,y0-.35*sc*.4,.55*sc*.5+20,.75,t*1.4,(.80,.90,.96),30,-90,None,.70); rs=random.Random(f//1)
        for i in range(int(170*min(1,f/14.))): x=rs.uniform(-8,8); px,py,pz=proj(I,(x,yf+rs.uniform(-.8,.8),-5.4+abs(rs.gauss(0,.9)))) if yf>-15 else (0,0,1); s=rs.uniform(.4,1); ln=26*9/max(pz,3)*s; an=rs.uniform(-2.6,-.5); line(L,px,py,px+math.cos(an)*ln,py+math.sin(an)*ln,1 if pz>12 else 2,(1.3*s,1.6*s,1.8*s))
    elif SH=='LO':
        a=mist(a,640,90,.18,t,(.85,.90,.95),20,-16)
        for q in I.get('hs',[]): a=mist(a,q[1]+40,150,.22*min(1,f/20.),t*1.3,(.90,.92,.96),8,-70,(q[0],110),.74)       # both kings steam as they cool
        gl=np.clip(a[...,2]-a[...,0]*1.05-.05,0,1)*np.clip(scr(T2,0,0,W,H,t*60,t*30,2.)*3.2-2.05,0,1)*(yy<760); a+=(gl*3.2)[...,None]*np.array([1.,.93,.80],np.float32)
    elif SH=='DM':
        for g in I['gates']: a=mist(a,g[1]-20,190,.62,t*1.2,(.60,.62,.72),14,-60,(g[0],230),.60)
        a=mist(a,1010,170,.55,t,(.55,.52,.62),40,-20,None,.62)
    elif SH=='DK': a=mist(a,900,120,.26,t,(.30,.20,.46),40)
    elif SH=='DR': a=a*np.array([1.05,.97,.90],np.float32)
    glow=np.zeros((H,W,3),np.float32); I2=dict(I)
    keys=[('fire2','F'),('ice2','I'),('dark2','P')]
    if 'w2' in I:
        for q in range(max(0,f-2),f+1): pass
    kf=dict(F=.92,I=.60,P=.62); bo=1.+(.9*min(1,f/12.) if SH in('KP1','KP2') else 0)+(.8*min(1,max(0,f-35)/4.) if SH=='HT' else 0)
    sw=[] if SH=='DM' else swords(I,f,keys)
    if 'w2' in I and SH!='V3' or SH=='V3' and 'w2' in I:
        kd={'V1':('F',None),'V2':('F','I'),'V3':(None,'F')}[SH]
        for q in(0,1):
            if kd[q]: 
                def JW(g,q=q): return J(g)
                b,tp=I['w2'][q]; path=[]; pj=J(f-1) if ex(f-1) else I; b1,t1=pj['w2'][q]; mv=math.hypot(tp[0]-t1[0],tp[1]-t1[1]); n_=min(14,int(mv/26)+1); r=random.Random(9); pts=[]
                for s_ in range(n_+1):
                    u=s_/max(1,n_); B0,T0=lp(b,b1,u),lp(tp,t1,u); sc=max(40,math.hypot(T0[0]-B0[0],T0[1]-B0[1]))
                    for i in range(12): x,y=lp(B0,T0,i/11.); pts.append((x+r.gauss(0,5),y-r.uniform(-4,14),r.uniform(12,24)*(1-.45*u)*max(.8,sc/110)))
                sw.append((kd[q],pts))
    for kind,pts in sw:
        if not pts: continue
        o=flame(pts,kind,t,kf[kind]*(.9+.1*math.sin(f*1.9))*min(1.5,bo)*(.8 if 'w2' in I else 1),{'F':1.25,'I':.8,'P':1.}[kind]*bo)
        if o: s,q,c=o; a[s]=a[s]*(1-np.clip(q*{'F':.35,'I':.15,'P':.3}[kind],0,.85))+c; glow[s]+=c
    if sw: a+=G(glow,18)*.24+G(glow,70)*.14*bo
    if SH in('KP1','KP2'):   # full power: a column rises around the king
        k='F' if SH=='KP1' else 'I'; key={'F':'fire2','I':'ice2'}[k]; b,tp=I[key]; pw=min(1,f/16.); r=random.Random(3); cx=I['hs'][0][0]; pts=[]
        for i in range(90): u=r.random(); w_=.16+.30*u; pts.append((cx+r.gauss(0,1)*W*w_*.42*(1 if u>.2 else 1.2),H*(1.06-u*.95*pw)+r.uniform(-20,20),r.uniform(34,86)*(.6+.7*u)))
        o=flame(pts,k,t*1.25,.62*pw,1.7)
        if o:
            s,q,c=o; hd=np.exp(-(((xx-cx)/150)**2+((yy-I['hs'][0][1])/170)**2)); body=np.clip(1.25*np.exp(-((xx-cx)/150)**2)*(yy>I['hs'][0][1]-190),0,1); kp=(1-np.clip(np.maximum(hd*1.3,body*.8),0,.92))[...,None][s]; a[s]=a[s]*(1-np.clip(q*.45*kp,0,.8))+c*kp; gg=np.zeros((H,W,3),np.float32); gg[s]=c*kp; a+=G(gg,20)*.16+G(gg,80)*.16
        dd=np.hypot(xx-tp[0],yy-tp[1]); a+=(np.exp(-(dd/60)**2)*3*pw+np.exp(-dd/260)*.5*pw)[...,None]*np.array([1.,.62,.25] if k=='F' else [.45,.8,1.],np.float32)
        if k=='I':
            r=random.Random(11)
            for i in range(46): p0=r.random(); y=(1.1-((p0+f*r.uniform(.012,.030))%1.15))*H; x=cx+math.sin(f*.12+i)*r.uniform(160,700); shard(a,x,y,r.uniform(6,24)*pw,i+f*r.uniform(-.12,.12),.9*pw)
    if SH=='HT':
        hx,hy=I['hitp2'][:2]
        if f>=10: a=burst(a,L,I,hx,hy,(f-10)/24.,(f-10)*.9,.55,None,f,150,16,0.,.42)
        if f>=36:
            e=min(1,(f-35)/3.)*(1-.35*max(0,(f-44)/8.)); dd=np.hypot(xx-I['hs'][0][0],yy-I['hs'][0][1]); a+=(np.exp(-dd/420)*.55*e)[...,None]*np.array([1.,.34,.06],np.float32); r=random.Random(5); pts=[(r.uniform(-60,W+60),H*1.02-abs(r.gauss(0,1))*90*e,r.uniform(40,95)) for i in range(60)]; o=flame(pts,'F',t*1.2,.75*e,1.8)
            if o: s,q,c=o; kp=np.clip(1.25-np.exp(-((xx-I['hs'][0][0])/260)**2),.25,1)[...,None][s]; a[s]=a[s]*(1-np.clip(q*.4*kp,0,.8))+c*kp
    if SH in('AF','HT') and 'arw2' in I and (SH=='AF' or f<10):
        (x0,y0,_),(x1,y1,_)=I['arw2']; r=random.Random(2); n1=0
        for i in range(70): u=(r.random()+f*.045)%1; d_=(x1-x0,y1-y0); ln=math.hypot(*d_)+1e-3; q=u*2.2; X=x0+d_[0]*q; Y=y0+d_[1]*q+math.sin(i*7+f*.6)*(6+34*max(0,q-.5)); b=(1-u)*r.uniform(.4,1); line(L,X,Y,X+d_[0]/ln*r.uniform(8,46),Y+d_[1]/ln*20,r.choice([1,1,2]),(1.0*b,1.9*b,2.8*b))
        for (px,py),c_,s_ in(((x0,y0),(.6,1.3,2.),46),): dd=np.hypot(xx-px,yy-py); a+=(np.exp(-(dd/s_)**2)*1.1)[...,None]*np.array(c_,np.float32)
    if SH=='D':
        l=I['l']; fi=f-8; tl=l-9.; hx,hy=I['hit2'][:2]; mk=cv2.imread(f'{DD}/D{f:03d}_m.png',-1); kal=cv2.resize(mk[...,3],(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255. if mk is not None else np.zeros((H,W),np.float32)
        if fi>=13:
            a=burst(a,L,I,hx,hy,(fi-13)/24.,tl,1.,kal,f); r=random.Random(f)
            for i in range(int(30*math.exp(-(fi-13)/24.*.4))): an=r.uniform(-2.9,-.2); q=r.uniform(5,150); ln=r.uniform(12,60); line(L,hx+math.cos(an)*q,hy+math.sin(an)*q,hx+math.cos(an)*(q+ln),hy+math.sin(an)*(q+ln)+4,r.choice([1,1,2]),[v*r.uniform(.4,1) for v in(COLS['I'] if r.random()<.4 else COLS['F'])])
            fz=math.exp(-(fi-13)/.85)*1.15; a=a*(1+fz*.6)+fz*np.array([1.,.93,.82],np.float32)*.75
        else: kal=None
    if SH in('V1','V2','V3','KC') and 'hit2' in I and I.get('ts',-1)>=0 and I['ts']<60:
        ts=I['ts']; q=J(f-ts) if ts>0 and ex(f-ts) else I; hx,hy=q['hit2'][:2]; tl={'V1':ts*.42,'V2':ts*.42,'V3':ts*.42,'KC':ts*.7}[SH]; a=burst(a,L,I,hx,hy,ts/24.,tl,.75,None,f,260 if SH!='KC' else 380,30,.55,.62 if SH!='KC' else .8); fz=math.exp(-ts/.7)*.55; a=a*(1+fz*.5)+fz*np.array([1.,.93,.82],np.float32)*.5
    if SH=='V3' and 'arrow2' in I: x,y=I['arrow2'][:2]; line(L,x,y,x+190,y-2,2,(1.,2.,3.)); dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/34)**2)*1.6)[...,None]*np.array([.4,.9,1.5],np.float32)
    if SH=='KR' and f>=18:
        (b0,t0),(b1,t1)=I['fire2'],I['ice2']; hx,hy=(t0[0]+t1[0]+b0[0]+b1[0])/4,(t0[1]+t1[1]+b0[1]+b1[1])/4; e=((f-17)/8.)**2; dd=np.hypot(xx-hx,yy-hy); a+=(e*8*np.exp(-dd/(60+700*e*.6)))[...,None]*np.array([.95,.96,1.],np.float32)
        if f>=22: a=burst(a,L,I,hx,hy,(f-22)/24.,(f-22)*1.1,1.2,None,f,520,64,.9,1.15)
    if SH=='DR' and f<20: pass
    # embers and frost
    zm=1+(f/NF)*(.16 if SH!='B' else .10)
    for e in EM:
        bi=e['k']; cx=(560 if bi=='F' else 1360) if SH in('A','B','D','V1','V2','V3','KC','KR','LO','MW','RV','R0') else 960; x=cx+e['x']*(.33*W if SH!='B' else .22*W)+e['w']*math.sin(t*1.3+e['p'])+(34*t if SH not in('C2','LI') else -34*t)%700*e['z']; y=((e['y']*1200-e['v']*t*(1 if bi!='I' or SH=='KP2' else -.45))%1200)-60; x=960+(x-960)*zm; y=540+(y-540)*zm; fl=e['f']*(.6+.4*math.sin(t*9*e['z']+e['p']*3))
        if e['big']:
            R_=e['R']*zm; X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4))
            if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*fl*.26)[...,None]*np.array(BIG[bi],np.float32)
            continue
        vx=34*e['z']+e['w']*1.3*math.cos(t*1.3+e['p']); vy=-e['v'] if bi!='I' or SH=='KP2' else e['v']*.45; line(L,x,y,x-vx*.03,y-vy*.03,e['s'],[v*fl*(.6 if SH in('R0','RV','DR') else 1) for v in COLS[bi]])
    km=1. if kal is None else (1-kal*.6)[...,None]; a+=(L*.85+G(L,3)*.5+G(L,12)*.35)*km
    return finish(a,I,f,t)
if __name__=='__main__':
    import time
    FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else None
    if FR:
        for f in FR: t0=time.time(); im=frame(f); cv2.imwrite(f'/tmp/ref/c_{SH}{f:03d}.jpg',im[...,::-1],[1,90]); print(SH,f,round(time.time()-t0,1),flush=True)
    else:
        os.makedirs('out',exist_ok=True); p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 out/{SH}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait(); os.rename(f'out/{SH}.tmp.mp4',f'out/{SH}.mp4'); print('ok',SH,NF)
