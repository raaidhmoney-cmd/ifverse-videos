import sys,os; os.chdir('/home/claude/studio/usb2/f3'); _n=sys.argv[1]; _a9=sys.argv; sys.argv=['x','V1']; _s=open('compf.py').read(); _s=_s[:_s.index('def frame(f)')].replace("open('compv.py').read()","open('compv.py').read().replace('W,H=1920,1080','W,H=1080,1920')"); exec(_s); sys.argv=_a9; SH=_n
import pickle; TT=pickle.load(open('duel9.pkl','rb'))[SH]['T']; NF=RR=len(TT); NFR={SH:NF}; DD=os.environ.get('RD','f9'); OD=os.environ.get('OD','o9'); os.makedirs(OD,exist_ok=True); ACTION=True; SUBS={}
def part(f,k): 
    q=OpenEXR.File(f'{DD}/{SH}{f:03d}.exr'); return [c for P in q.parts for n,c in P.channels.items() if k in n][0].pixels
def rd1(f): return np.nan_to_num(np.maximum(part(f,'Combined')[...,:3].astype(np.float32),0),posinf=20)
def dep(f):
    a,b=near(f); a=a if a>=0 else b; g=a if (not have(b) or f-a<=b-f) else b; z=part(g,'Depth').astype(np.float32); return cv2.resize(np.minimum(z,9999),(W,H),interpolation=cv2.INTER_LINEAR)
_J=J
def J(f):
    if have(f): return json.load(open(f'{DD}/{SH}{f:03d}.json'))
    a,b=near(f)
    if a<0: return {}
    if not have(b): return json.load(open(f'{DD}/{SH}{a:03d}.json'))
    A,B=[json.load(open(f'{DD}/{SH}{q:03d}.json')) for q in(a,b)]; ha,hb=A.pop('hits'),B.pop('hits'); u=(f-a)/(b-a); o={k:mixu(A[k],B[k],u) for k in A}; o['hits']=[[x[0],x[1],mixu(x[2],y[2],u)] for x,y in zip(ha,hb)] if len(ha)==len(hb) else ha; return o
def mixu(a,b,u): return [mixu(x,y,u) for x,y in zip(a,b)] if isinstance(a,(list,tuple)) else a+(b-a)*u
R=random.Random(sum(map(ord,SH))); EMB=[dict(x=R.random(),y=R.random(),v=R.uniform(40,190),w=R.uniform(10,50),p=R.uniform(0,6.28),s=R.choice([1,2,2,3]),f=R.uniform(.25,1),z=R.uniform(.6,1.6),k='F' if R.random()<.6 else 'I',big=R.random()<.10,R=R.uniform(9,30)) for _ in range(120)]
SG=[(R.uniform(0,6.283),R.random(),R.random(),R.random()) for _ in range(400)]
S0=dict(I1=0,I2=20,S1=40,S2=107,S3=147,S4=165,B1=196,C1=209,C2=237,S5=270,S6=316)[SH]
def frame(f):
    I=J(f); t=TT[f]; tm=(S0+f)/24.; raw=rd(f); a=cv2.resize(mblur(raw,f),(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0).astype(np.float32); d=dep(f); L=np.zeros((H,W,3),np.float32); hA=I['hA'][0]; dF=hA[2]; sc=4.6/max(.8,dF); cold=1 if t<150 else max(.12,1-(t-150)/12.)
    # air: smoke in the distance, a low mist on the stage
    sx=np.clip((xx-W*.3)/(W*.4),0,1)[...,None]; far=np.clip((d-9)/16,0,1)**.8*.50; far=np.where(d>300,0,np.where(d>55,.42,far)); n=scr(T1,0,0,W,H,tm*18,40)*.6+scr(T2,0,0,W,H,-tm*26,90)*.4; k=G((far*(.7+.6*n)).astype(np.float32),2)[...,None]; AIR=np.array([.085,.050,.052],np.float32); a=a*(1-k)+AIR*k
    gy=I['ft'][0][1]; m=G((np.exp(-((yy-gy+10)/110)**2)*np.clip(n*2.5-.95,0,1)*.34*np.clip((d-dF+.9)/1.2,0,1)).astype(np.float32),4)[...,None]; a=a*(1-m)+m*np.array([.34,.34,.38],np.float32)
    BK=cv2.GaussianBlur(np.clip((d-dF-.34)/.1,0,1).astype(np.float32),(0,0),1.5)[...,None]; glow=np.zeros((H,W,3),np.float32); rnd=random.Random(17)
    def put(pts,kd,k_,rise,occ=.32,mask=None,spd=1.):
        nonlocal a
        pts=[p for p in pts if -200<p[0]<W+200 and -300<p[1]<H+300 and p[2]>1]
        if not pts or k_<.02: return
        o=flame(pts,kd,tm*spd,k_,rise)
        if o: s,q,c=o; mk=1. if mask is None else mask[s]; a[s]=a[s]*(1-np.clip(q*occ*mk,0,.85))+c*mk; glow[s]+=c*mk
    def trail(key,n_,r0,jit,rise_,shr=.7,upto=9):      # flames streaming off a moving point: old flames stay where the body was
        H_=I[key]; o=[]
        for i in range(n_):
            u=rnd.random()**1.3*(min(upto,len(H_))-1.001); j=int(u); w=u-j; p=[H_[j][q]+(H_[j+1][q]-H_[j][q])*w for q in(0,1,2)]
            if p[2]<.4: continue
            s_=4.6/p[2]; o.append((p[0]+rnd.gauss(0,jit)*s_,p[1]-(rise_*u*.55+rnd.uniform(-.3,1)*rise_*.5)*s_,rnd.uniform(.55,1.1)*r0*s_*(1-shr*u/8)))
        return o
    ig=0 if t<9 else 1; chg=float(np.interp(t,[109,112,118,120],[0,1,1,0])) if 109<t<120 else 0
    put([(x,y-58*sc*(1 if t<148 else .3),r_) for x,y,r_ in trail('hA',44,40,34,64)],'F',(.95 if ig else .30)*cold,1.35+.5*chg,.4,BK)
    fr=1 if t<66 else 0
    if ig and t<66.5: put(trail('nA',26,25,10,36),'F',.95,1.25)
    if ig: put(trail('bA',26,25 if not 119<t<131 else 34,10,36),'F',.95*cold,1.25)
    if 44<t<54: put(trail('foot',60,44,12,30,.6),'F',1.15*min(1,(t-44)/3)*min(1,(54-t)/2),1.0)                      # the burning kick draws an arc
    put(trail('bB',20,22,9,22,.7,6),'I',.80,1.,.12)
    if t<24 or 28<t<66: put(trail('nB',22,24 if t<24 else 18,9,20,.7,6),'I',.85 if t<24 else .6,1.,.12)
    if t>=147: put([(I['ft'][1][0]+rnd.gauss(0,150)*sc,I['ft'][1][1]-rnd.uniform(-10,30)*sc,rnd.uniform(18,46)*sc) for _ in range(34)],'I',.55*min(1,(t-147)/3),1.2,.10)
    if chg:                                                                                                                    # all his power: a pillar of fire
        hx,hy,hz=I['hipA']; tx,ty,_=I['top']; P=[]; s_=4.6/hz
        for i in range(120): u=rnd.random(); w_=(62+150*u)*s_*(1.1-.2*chg); P.append((hx+(tx-hx)*u+rnd.gauss(0,.62)*w_,hy+150*s_+(ty-hy-150*s_)*u*chg+rnd.uniform(-20,20),rnd.uniform(34,80)*s_*(.6+.6*u)))
        body=cv2.GaussianBlur(((d>dF-.7)&(d<dF+.36)).astype(np.float32),(0,0),4)[...,None]; put([(hx+math.cos(q[0])*300*s_*(.5+.5*min(1,(t-111)/2)),hy+190*s_+math.sin(q[0])*62*s_-q[1]*50*s_,(20+40*q[2])*s_) for q in SG[:70]],'F',1.0*chg,1.5); put(P,'F',.95*chg,1.8,.45,1-.86*body,1.35); dd=np.hypot((xx-hx),(yy-hy-160*s_)*3.2); a+=(np.exp(-(dd/(260*s_))**2)*1.1*chg)[...,None]*np.array([1.,.36,.07],np.float32)
    if 121.4<t<131.8:                                                                                                          # the torrent and the wall
        p0,p1=I['bA'][0],I['wal'][0]; g=min(1,(t-121.4)/2.2); s_=4.6/p0[2]; ex,ey=p0[0]+(p1[0]-p0[0])*g,p0[1]+(p1[1]-p0[1])*g; q0=min(1,(131.8-t)/.8); P=[(p0[0]+(ex-p0[0])*u+(30 if u<.02 else 0),p0[1]+(ey-p0[1])*u+rnd.gauss(0,.34)*(30+84*u**1.1)*s_,rnd.uniform(.45,.9)*(30+80*u**1.1)*s_) for u in[.04+.96*rnd.random()**.85 for _ in range(190)]]; put(P,'F',1.35*q0,.8,.5,None,2.2)
        if g>=1: put([(p1[0]-rnd.uniform(-10,70)*s_,p1[1]+rnd.gauss(0,115)*s_,rnd.uniform(30,74)*s_) for _ in range(60)],'F',1.05*q0,1.7,.4,None,1.6); dd=np.hypot(xx-p1[0],yy-p1[1]); a+=(np.exp(-(dd/(120*s_))**2)*(1.6+.5*math.sin(f*2.7))+np.exp(-dd/(330*s_))*.35)[...,None]*np.array([1.,.66,.40],np.float32)*q0
        if g>=1:
            r2=random.Random(f)
            for i in range(60): an=r2.uniform(-4.4,-1.9) if r2.random()<.8 else r2.uniform(0,6.28); q=r2.uniform(10,260)*s_; ln=r2.uniform(14,90)*s_; k2=r2.uniform(.3,1)*q0; line(L,p1[0]+math.cos(an)*q,p1[1]+math.sin(an)*q,p1[0]+math.cos(an)*(q+ln),p1[1]+math.sin(an)*(q+ln)+6,r2.choice([1,2,3]),[v*k2 for v in(COLS['F'] if r2.random()<.7 else COLS['I'])])
            n2=scr(T1,0,0,W,H,tm*30,tm*260); st=np.exp(-((xx-p1[0])/(120*s_))**2)*np.clip((p1[1]+60-yy)/80,0,1)*np.exp(-np.maximum(0,p1[1]-yy)/(520*s_))*np.clip(n2*2.6-.9,0,1)*.60*min(1,(t-123.6)/2); st=G(st.astype(np.float32),5)[...,None]; a=a*(1-st)+st*np.array([.70,.66,.68],np.float32)
    FM=cv2.GaussianBlur(((d>dF-.7)&(d<dF+.34)).astype(np.float32),(0,0),3)[...,None]; a+=(G(glow,18)*.26+G(glow,60)*.18)*(1-(.66 if not chg else .86)*FM)+G(glow,170)*.13
    if 66.4<t<82:   # frost breath off the caught arm
        x,y,z=I['nA'][0]; s_=4.6/z; e=min(1,(t-66.4)/4); dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/(58*s_))**2)*1.3+np.exp(-dd/(180*s_))*.34)[...,None]*np.array([.35,.75,1.2],np.float32)*e; mx_=(x+I['eA'][0])/2; q=np.exp(-((xx-mx_)/(230*s_))**2-((yy-y-90*s_)/(150*s_))**2)*np.clip(scr(T2,0,0,W,H,tm*20,-tm*70,.8)*2.6-1.0,0,1)*.5*e; q=G(q.astype(np.float32),5)[...,None]; a=a*(1-q)+q*np.array([.55,.76,.95],np.float32)
    if t<24:
        x,y,z=I['nB'][0]; s_=4.6/z; e=min(1,max(0,(t-6)/8)); dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/(70*s_))**2)*1.2+np.exp(-dd/(220*s_))*.30)[...,None]*np.array([.35,.75,1.2],np.float32)*e
    # blows
    for i,(fi,ty,pos) in enumerate(I['hits']):
        fi=int(round(fi)); ag=f-fi; tl_=TT[f]-TT[min(fi,NF-1)]
        if ag<0 or tl_>13 or pos[2]<.4: continue
        x,y=pos[:2]; s_=4.6/pos[2]; rt=ag/24.
        g_,nn,shd,rg,ss,fz=dict(ignite=(1.,300,0,.75,.70,.8),melt=(.7,240,26,.35,.55,.35),jab=(.6,170,8,0,.42,.35),cross=(.8,240,10,.45,.55,.45),kick=(1.,380,20,.95,.80,.8),catch=(.6,200,26,0,.5,.45),upper=(.8,280,40,.3,.62,.6),roar=(0,0,0,0,.9,.5),wall=(.6,160,10,0,.6,.5),burst=(.8,300,30,.5,.8,.6),smash=(1.1,430,50,.9,.95,1.1),land=(.3,120,20,0,.6,.25),fall=(.2,90,0,0,.5,.15))[ty]
        a=burst(a,L,I,x,y,rt,tl_*.75,g_,None,f,nn,shd if s_<2 else 0,rg,ss*s_); e=math.exp(-ag/.8)*fz*.55; a=a*(1+e*.5)+e*np.array([1.,.93,.84],np.float32)*.6
        if ty in('roar','land','fall','kick','wall'):
            r_=s_*(60+150*(1-math.exp(-tl_/5))); yb=I['ft'][0 if ty in('roar','fall','kick') else 1][1]; al=.55*math.exp(-tl_/7.)*min(1,(ag+1)/2); m=np.exp(-((xx-x)/(r_*1.5))**2-((yy-yb+r_*.12)/(r_*.34))**2)*np.clip(n*2.6-.75,0,1.1)*al; m=G(m.astype(np.float32),4)[...,None]; a=a*(1-m)+m*(np.array([.50,.42,.38],np.float32) if ty!='land' else np.array([.62,.76,.90],np.float32))
    for e in EMB:
        k3=e['k']; x=(e['x']*1400-160+e['w']*math.sin(tm*1.3+e['p'])*2+(44*tm*e['z']))%1400-160; y=((e['y']*2100-e['v']*tm*(1 if k3=='F' else -.5)*1.6)%2100)-90; fl=e['f']*(.6+.4*math.sin(tm*9*e['z']+e['p']*3))
        if e['big']:
            R_=e['R']; X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4))
            if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*fl*.20)[...,None]*np.array(BIG[k3],np.float32)
            continue
        vy=-e['v']*1.6 if k3=='F' else e['v']*.8; line(L,x,y,x-44*e['z']*.04,y-vy*.04,e['s'],[v*fl*.75 for v in COLS[k3]])
    a+=L*.9+G(L,3)*.5+G(L,12)*.35; hi_=np.clip(a-1.1,0,8); a=a+G(hi_,6)*.11+G(hi_,26)*.12+G(hi_,90)*.10
    x=a*1.10; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.14; x+=np.clip(1-l_*2,0,1)*np.array([-.012,.003,.020],np.float32); x=np.clip((x-.45)*1.18+.435,0,1); v=np.clip(np.hypot((xx-540)/800,(yy-960)/1200)-.45,0,1)[...,None]; x*=1-.55*v**1.3; x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.3))*.55; rs=np.random.RandomState(f*7+ord(SH[0])); g=cv2.resize(rs.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),(W,H)); x+=g[...,None]*.008
    if SH=='I1': x*=min(1,(f+2)/5.)
    if SH=='S6' and f>34: x*=1-(f-34)/7.
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else None
    if FR:
        for f in FR: cv2.imwrite(f'/tmp/ref/x_{SH}{f:03d}.jpg',frame(f)[...,::-1],[1,90]); print(SH,f,flush=True)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {OD}/{SH}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait(); os.rename(f'{OD}/{SH}.tmp.mp4',f'{OD}/{SH}.mp4'); print('ok',SH,NF)
