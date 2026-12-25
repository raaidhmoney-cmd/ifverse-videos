import sys,os; os.chdir('/home/claude/studio/usb2/f3'); _n=sys.argv[1]; _a9=sys.argv; sys.argv=['x','V1']; _s=open('compf.py').read(); _s=_s[:_s.index('def frame(f)')].replace("open('compv.py').read()","open('compv.py').read().replace('W,H=1920,1080','W,H=1080,1920').replace('p[1]-p[2]*6 for','p[1]-p[2]*7*max(1,rise) for').replace('int(y-rad*5)','int(y-rad*6*max(1,rise))')"); exec(_s); sys.argv=_a9; SH=_n
import pickle; LEN=[(k,len(v['T'])) for p in('duel9i.pkl','duel9.pkl','duel9m.pkl','duel9k.pkl') for k,v in pickle.load(open(p,'rb')).items() if k not in('hits','lands')]; LEN=dict(LEN); ORD=['I0','I1','I2','S1','S2','S3','S4','B1','M1','M2','M3','M4','M5','C1','C2','S5','S6','K1','K2','K3','K4','K5','K6']; TT=pickle.load(open({'K':'duel9k.pkl','M':'duel9m.pkl'}.get(SH[0],'duel9i.pkl' if SH=='I0' else 'duel9.pkl'),'rb'))[SH]['T']; NF=RR=len(TT); NFR={SH:NF}; DD=os.environ.get('RD','f9'); OD=os.environ.get('OD','o9'); os.makedirs(OD,exist_ok=True); ACTION=True; SUBS={}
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
def eul(e):
    cx,cy,cz=[math.cos(v) for v in e]; sx,sy,sz=[math.sin(v) for v in e]
    return np.array([[cy*cz,sx*sy*cz-cx*sz,cx*sy*cz+sx*sz],[cy*sz,sx*sy*sz+cx*cz,cx*sy*sz-sx*cz],[-sy,sx*cy,cx*cy]])
def zraw(f):
    a,b=near(f); a=a if a>=0 else b; g=a if (not have(b) or f-a<=b-f) else b; return np.minimum(np.nan_to_num(part(g,'Depth').astype(np.float32),posinf=5000),5000)
def unp(v,cm): l,e,fo=cm; F=fo/36*H; z=v[2]; return np.array([(v[0]-W/2)/F*z,-(v[1]-H/2)/F*z,-z])@eul(e).T+np.array(l)
def prj(p,cm): l,e,fo=cm; F=fo/36*H; q=(np.array(p)-np.array(l))@eul(e); z=max(.05,-q[2]); return (q[0]/z*F+W/2,-q[1]/z*F+H/2,-q[2])
def flow(a,b,f,nb,cap,sig):     # motion a -> b: the world by the real camera and depth, the fighters by what the eye sees
    h,w=a.shape[:2]; z=zraw(f); A,B=J(f),J(nb); (l0,e0,f0),(l1,e1,f1)=A['cam'],B['cam']; R0,R1=eul(e0),eul(e1); F0,F1=f0/36*h,f1/36*h; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    V=np.stack([(X-w/2)/F0*z,-(Y-h/2)/F0*z,-z],-1); P=V@R0.T.astype(np.float32)+np.array(l0,np.float32); Q=(P-np.array(l1,np.float32))@R1.astype(np.float32); q=np.maximum(.05,-Q[...,2]); fc=np.stack([Q[...,0]/q*F1+w/2-X,-Q[...,1]/q*F1+h/2-Y],-1).astype(np.float32)
    s=.5; qa,qb=[cv2.resize(g8(v),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for v in(a,b)]; fl=cv2.resize(DIS.calc(qa,qb,None),(w,h))/s; zf=max(A['hA'][0][2],A['hB'][2])+.7
    M=((P[...,2]>.07)&(z<zf)).astype(np.float32); r_=fl-fc; mg=np.hypot(r_[...,0],r_[...,1]); r_*=np.minimum(1,cap/(mg+1e-3))[...,None]; k=cv2.GaussianBlur(M,(0,0),sig)[...,None]+1e-3; r_=cv2.GaussianBlur(r_*M[...,None],(0,0),sig)/k; me=cv2.GaussianBlur(M,(0,0),1.6)[...,None]; return fc+r_*me,X,Y
def rd(f):
    if have(f): return rd1(f)
    a_,b_=near(f)
    if not have(b_): return rd1(a_)
    if a_<0: return rd1(b_)
    u=(f-a_)/(b_-a_); a,b=rd1(a_),rd1(b_); fl,X,Y=flow(a,b,a_,b_,60,3.5); bk,_,_=flow(b,a,b_,a_,60,3.5); wp=lambda im,v,k:cv2.remap(im,X-v[...,0]*k,Y-v[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    A,B=wp(a,fl,u),wp(b,bk,1-u); da=cv2.remap(X,X-fl[...,0]*u,Y-fl[...,1]*u,1,borderMode=cv2.BORDER_CONSTANT,borderValue=-1e6)<-10; db=cv2.remap(X,X-bk[...,0]*(1-u),Y-bk[...,1]*(1-u),1,borderMode=cv2.BORDER_CONSTANT,borderValue=-1e6)<-10
    d=np.abs(A-B).mean(-1); m=np.clip((d-.10)*4,0,1); m=cv2.GaussianBlur(m,(0,0),3)[...,None]; o=(A*(1-u)+B*u)*(1-m)+(A if u<.5 else B)*m; da,db=[cv2.GaussianBlur(v.astype(np.float32),(0,0),2)[...,None] for v in(da,db)]; o=o*(1-da)+B*da; o=o*(1-db*(1-da))+A*db*(1-da); return np.maximum(o,0)
def mb11(a,f):      # shutter blur
    nb=f+1 if f+1<NF and have(near(f+1)[1]) else f-1
    if nb<0 or (near(nb)[0]<0): return a
    fl,X,Y=flow(a,rd(nb),f,nb,60,9); mg=np.hypot(fl[...,0],fl[...,1]); fl*=np.minimum(1,90/(mg+1e-3))[...,None]
    mgx=float(np.percentile(np.minimum(mg,90),99)); K=7 if mgx<8 else 13 if mgx<30 else 23; o=np.zeros_like(a)
    for i in range(K): u=(i/(K-1)-.5)*.27; o+=cv2.remap(a,X+fl[...,0]*u,Y+fl[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o/K
def mixu(a,b,u): return [mixu(x,y,u) for x,y in zip(a,b)] if isinstance(a,(list,tuple)) else a+(b-a)*u
R=random.Random(sum(map(ord,SH))); EMB=[dict(x=R.random(),y=R.random(),v=R.uniform(40,190),w=R.uniform(10,50),p=R.uniform(0,6.28),s=R.choice([1,2,2,3]),f=R.uniform(.25,1),z=R.uniform(.6,1.6),k='F' if R.random()<.6 else 'I',big=R.random()<.10,R=R.uniform(9,30)) for _ in range(120)]
SG=[(R.uniform(0,6.283),R.random(),R.random(),R.random()) for _ in range(400)]
S0=sum(LEN[k] for k in ORD[:ORD.index(SH)])
def frame(f):
    I=J(f); t=TT[f]; tm=(S0+f)/24.; raw=rd(f); a=cv2.resize(mb11(raw,f),(W,H),interpolation=cv2.INTER_CUBIC); a=np.maximum(a,0).astype(np.float32); d=dep(f); L=np.zeros((H,W,3),np.float32); hA=I['hA'][0]; dF=hA[2]; sc=4.6/max(.8,dF); cold=1 if t<150 or t>=300 else (max(.12,1-(t-150)/12.) if t<174 else float(np.interp(t,[174,186,198,205.5],[.12,.55,.55,0]))); MS=t>=300
    # air: smoke in the distance, a low mist on the stage
    sx=np.clip((xx-W*.3)/(W*.4),0,1)[...,None]; far=np.clip((d-9)/16,0,1)**.8*.50; far=np.where(d>300,0,np.where(d>55,.42,far)); n=scr(T1,0,0,W,H,tm*18,40)*.6+scr(T2,0,0,W,H,-tm*26,90)*.4; k=G((far*(.7+.6*n)).astype(np.float32),2)[...,None]; AIR=np.array([.085,.050,.052],np.float32); a=a*(1-k)+AIR*k
    gy=I['ft'][0][1]; m=G((np.exp(-((yy-gy+10)/110)**2)*np.clip(n*2.5-.95,0,1)*.34*np.clip((d-dF+.9)/1.2,0,1)).astype(np.float32),4)[...,None]; a=a*(1-m)+m*np.array([.34,.34,.38],np.float32)
    if SH=='K1': l9,e9,f9_=I['cam']; F9=f9_/36*H; R9=eul(e9); pz=R9[2,0]*(xx-W/2)/F9*d-R9[2,1]*(yy-H/2)/F9*d-R9[2,2]*d+l9[2]; kk=G(((pz>.025)&(d<3.55)&(yy>1250)).astype(np.float32),3)[...,None]; a=a*(1-.90*kk)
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
    HM=1-.88*np.clip(1.25-np.hypot(xx-hA[0],yy-hA[1])/(118*sc),0,1)[...,None]**.5; ig=0 if t<9 else 1; chg=float(np.interp(t,[109,112,118,120],[0,1,1,0])) if 109<t<120 else 0
    put([(x,y-58*sc*(1 if t<148 or t>180 else .3),r_) for x,y,r_ in trail('hA',44,40,34,64)],'F',(.95 if ig else .30)*cold,1.35+.5*chg,.4,BK)
    fr=1 if t<66 else 0
    if ig and t<66.5: put(trail('nA',26,25,10,36),'F',.95,1.25,.32,HM)
    if ig: put(trail('bA',26,25 if not 119<t<131 else 34,10,36),'F',.95*cold*(1-.5*chg),1.25,.32,HM)
    if 44<t<54: put(trail('foot',60,44,12,30,.6),'F',1.15*min(1,(t-44)/3)*min(1,(54-t)/2),1.0)                      # the burning kick draws an arc
    put(trail('bB',20,22,9,22,.7,6),'I',.80,1.,.12)
    if t<24 or 28<t<66: put(trail('nB',22,24 if t<24 else 18,9,20,.7,6),'I',.5 if t<24 else .6,1.,.12)
    if 147<=t<300: put([(I['ft'][1][0]+rnd.gauss(0,150)*sc,I['ft'][1][1]-rnd.uniform(-10,30)*sc,rnd.uniform(18,46)*sc) for _ in range(34)],'I',.55*min(1,(t-147)/3),1.2,.10)
    if chg:                                                                                                                    # all his power: a pillar of fire
        hx,hy,hz=I['hipA']; tx,ty,_=I['top']; P=[]; s_=4.6/hz
        for i in range(120): u=rnd.random(); w_=(62+150*u)*s_*(1.1-.2*chg); P.append((hx+(tx-hx)*u+rnd.gauss(0,.62)*w_,hy+150*s_+(ty-hy-150*s_)*u*chg+rnd.uniform(-20,20),rnd.uniform(34,80)*s_*(.6+.6*u)))
        body=cv2.GaussianBlur(((d>dF-.7)&(d<dF+.36)&(yy<I['ft'][0][1]-12*s_)).astype(np.float32),(0,0),4)[...,None]; gy_=I['ft'][0][1]; g9=min(1,max(0,(t-111)/2)); RG=[(hx+math.cos(q[0])*330*s_*(.35+.65*g9),gy_+math.sin(q[0])*66*s_*(.4+.6*g9)-q[1]*14*s_,(13+30*q[2])*s_,math.sin(q[0])) for q in SG[:120]]; put([q[:3] for q in RG if q[3]<0],'F',1.0*chg,1.5,.32,1-.92*body); put([(q[0],q[1],q[2]*.72) for q in RG if q[3]>=0],'F',.95*chg,1.2,.32,1-.55*body); put(P,'F',.95*chg,1.8,.45,1-.93*body,1.35); dd=np.hypot((xx-hx),(yy-hy-160*s_)*3.2); a+=(np.exp(-(dd/(260*s_))**2)*1.1*chg)[...,None]*np.array([1.,.36,.07],np.float32)
    if 121.4<t<131.8:                                                                                                          # the torrent and the wall
        p0,p1=I['bA'][0],I['wal'][0]; g=min(1,(t-121.4)/2.2); s_=4.6/p0[2]; ex,ey=p0[0]+(p1[0]-p0[0])*g,p0[1]+(p1[1]-p0[1])*g; q0=min(1,(131.8-t)/.8); P=[(p0[0]+(ex-p0[0])*u+(30 if u<.02 else 0),p0[1]+(ey-p0[1])*u+rnd.gauss(0,.36)*(40+112*u**1.1)*s_,rnd.uniform(.45,.9)*(38+92*u**1.1)*s_) for u in[.04+.96*rnd.random()**.85 for _ in range(190)]]; put(P,'F',1.35*q0,.8,.5,None,2.2)
        if g>=1: put([(p1[0]-rnd.uniform(-34,80)*s_,p1[1]-20*s_+rnd.gauss(0,165)*s_,rnd.uniform(30,84)*s_) for _ in range(105)],'F',1.05*q0,1.7,.4,None,1.6); dd=np.hypot(xx-p1[0],yy-p1[1]); a+=(np.exp(-(dd/(120*s_))**2)*(1.6+.5*math.sin(f*2.7))+np.exp(-dd/(330*s_))*.35)[...,None]*np.array([1.,.66,.40],np.float32)*q0
        if g>=1:
            r2=random.Random(f)
            for i in range(60): an=r2.uniform(-4.4,-1.9) if r2.random()<.8 else r2.uniform(0,6.28); q=r2.uniform(10,260)*s_; ln=r2.uniform(14,90)*s_; k2=r2.uniform(.3,1)*q0; line(L,p1[0]+math.cos(an)*q,p1[1]+math.sin(an)*q,p1[0]+math.cos(an)*(q+ln),p1[1]+math.sin(an)*(q+ln)+6,r2.choice([1,2,3]),[v*k2 for v in(COLS['F'] if r2.random()<.7 else COLS['I'])])
            n2=scr(T1,0,0,W,H,tm*30,tm*260); st=np.exp(-((xx-p1[0])/(120*s_))**2)*np.clip((p1[1]+60-yy)/80,0,1)*np.exp(-np.maximum(0,p1[1]-yy)/(520*s_))*np.clip(n2*2.6-.9,0,1)*.60*min(1,(t-123.6)/2); st=G(st.astype(np.float32),5)[...,None]; a=a*(1-st)+st*np.array([.70,.66,.68],np.float32)
    FM=cv2.GaussianBlur(((d>dF-.7)&(d<dF+.34)).astype(np.float32),(0,0),3)[...,None]; gk=min(1,max(.3,dF if dF>.4 else I['hB'][2])/3.0)**1.5 if not chg else 1; a+=gk*(G(glow,18)*.26+G(glow,60)*.18)*(1-(.66 if not chg else .86)*FM)+gk*G(glow,170)*.13
    if 66.4<t<82:   # frost breath off the caught arm
        x,y,z=I['nA'][0]; s_=4.6/z; e=min(1,(t-66.4)/4)*gk; dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/(58*s_))**2)*1.3+np.exp(-dd/(180*s_))*.34)[...,None]*np.array([.35,.75,1.2],np.float32)*e; mx_=(x+I['eA'][0])/2; q=np.exp(-((xx-mx_)/(230*s_))**2-((yy-y-90*s_)/(150*s_))**2)*np.clip(scr(T2,0,0,W,H,tm*20,-tm*70,.8)*2.6-1.0,0,1)*.5*e; q=G(q.astype(np.float32),5)[...,None]; a=a*(1-q)+q*np.array([.55,.76,.95],np.float32)
    if t<24:
        x,y,z=I['nB'][0]; s_=4.6/z; e=min(1,max(0,(t-6)/8)); dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/(70*s_))**2)*.42+np.exp(-dd/(220*s_))*.17)[...,None]*np.array([.35,.75,1.2],np.float32)*e
    if MS:
        put(trail('nB',16,16,9,18,.7,6),'I',.55,1.,.12)
        if I.get('ring') and t<343.5:                                                                                           # the ring of fire runs over the floor
            g=t-331; am=min(1,g/.8)*max(0,1-(g-5)/7.5); rp=I['ring']; B_,F_=[],[]
            for i in range(230):
                u=rnd.random()*40; j=int(u)%40; w=u-int(u); p,q=rp[j],rp[(j+1)%40]
                if min(p[2],q[2])<.5: continue
                x,y,z=[p[m_]+(q[m_]-p[m_])*w for m_ in(0,1,2)]; s_=4.6/z; e_=(x+rnd.gauss(0,9)*s_,y-rnd.uniform(-6,46)*s_,rnd.uniform(16,46)*s_*(.55+.45*am)); (B_ if z>dF+.35 else F_).append(e_)
            put(B_,'F',1.05*am,1.75,.4,BK,1.4); put(F_,'F',1.05*am,1.75,.4,None,1.4)
            qx,qy,qz=I['hits'][[h[1] for h in I['hits']].index('quake')][2] if 'quake' in [h[1] for h in I['hits']] else I['bA'][0]; s_=4.6/qz; put([(qx+rnd.gauss(0,60)*s_,qy-rnd.uniform(-10,60)*s_,rnd.uniform(18,50)*s_) for _ in range(40)],'F',.9*am,1.6,.35,None,1.3)
            dd=np.hypot((xx-qx),(yy-qy)*3); a+=(np.exp(-(dd/(300*s_*(1+g*.25)))**2)*(.8 if SH=='M2' else .12)*am)[...,None]*np.array([1.,.34,.06],np.float32)
        if I.get('swB'):                                                                                                       # the blade: cold light, and the arc it cuts
            q=I['swB']; e=min(1,(t-339.6)/4)
            put([(q[0][0]+(q[2][0]-q[0][0])*u+rnd.gauss(0,5),q[0][1]+(q[2][1]-q[0][1])*u-rnd.uniform(0,16),rnd.uniform(9,20)*4.6/q[1][2]) for u in[rnd.random() for _ in range(26)]],'I',.65*e,1.1,.06)
            gl=np.zeros((H,W,3),np.float32); cv2.line(gl,(int(q[0][0]),int(q[0][1])),(int(q[2][0]),int(q[2][1])),(.35,.75,1.2),int(max(3,16*4.6/q[1][2])),cv2.LINE_AA); a+=G(gl,14)*.35*e+G(gl,50)*.55*e
            sw=[]                                                                                                              # the arc, rebuilt in the world so it hangs in the air where the blade has been
            for j in range(0,7):
                if f-j<0: break
                q9=J(f-j); p9=q9.get('swB'); 
                if p9: sw.append((TT[f-j],[unp(v,q9['cam']) for v in(p9[0],p9[2])]))
            sw=sw[::-1]
            if len(sw)>2 and (346.5<t<353 or 353.5<t<359):
                from scipy.interpolate import PchipInterpolator as _P
                tt_=np.array([v[0] for v in sw]); h9,t9=[_P(tt_,np.array([v[1][m_] for v in sw])) for m_ in(0,1)]; t1_=min(t,356.0) if t>353.5 else t; ts=np.linspace(max(tt_[0],t1_-2.6),t1_,34); fd9=max(0,1-(t-t1_)/2.2); m9=np.zeros((H//2,W//2),np.float32)
                for i9 in range(33):
                    if ts[i9+1]-ts[i9]<1e-4: continue
                    sp9=np.linalg.norm(t9(ts[i9+1])-t9(ts[i9]))/(ts[i9+1]-ts[i9]); al=((i9+1)/33.)**1.6*min(1,max(0,(sp9-.16)/.30))*fd9
                    if al<.02: continue
                    for u0,u1,k9 in((.42,.62,.18),(.62,.80,.42),(.80,.93,.75),(.93,1.,1.)):
                        P4=[prj(h9(ts[a9])*(1-u9)+t9(ts[a9])*u9,I['cam']) for a9,u9 in((i9,u0),(i9,u1),(i9+1,u1),(i9+1,u0))]
                        if min(v[2] for v in P4)<.3: continue
                        q_=np.zeros_like(m9); cv2.fillPoly(q_,[np.array([[int(v[0]*8),int(v[1]*8)] for v in P4],np.int32)],float(al*k9),cv2.LINE_8,4); m9=np.maximum(m9,q_)
                m9=cv2.resize(cv2.GaussianBlur(m9,(0,0),3),(W,H)); st9=.65+.35*np.sin(yy*.05+xx*.02); a+=(m9*st9)[...,None]*np.array([.42,.80,1.25],np.float32)*1.05
        if 377.4<t<390: x0,x1=I['ft'][0],I['ft'][1]; s_=4.6/x1[2]; am=min(1,(t-377.4)/1.5)*max(0,1-(t-383)/7); put([(x1[0]+(x0[0]-x1[0])*u,x1[1]+(x0[1]-x1[1])*u-rnd.uniform(-10,60)*s_,rnd.uniform(20,54)*s_) for u in[rnd.random() for _ in range(60)]],'I',.65*am,1.4,.12)
        if 363.6<t<371:                                                                                                         # the blow goes through him
            x,y,z=I['hipB']; s_=4.6/z; am=max(0,1-(t-363.6)/6); put([(x+rnd.uniform(10,250)*s_*(1-am*.3),y-70*s_+rnd.gauss(0,34)*s_,rnd.uniform(16,50)*s_) for _ in range(60)],'F',1.05*am,.7,.35,None,1.8)
    if SH in('K2','K3','K5') and 186.5<t and I.get('sw') and t<216:
        q=I['sw']; e=min(1,(t-186.5)/7)*(1 if t<214.5 else .8); s_=4.6/max(.8,q[1][2]); gl=np.zeros((H,W,3),np.float32); cv2.line(gl,(int(q[0][0]),int(q[0][1])),(int(q[2][0]),int(q[2][1])),(.35,.75,1.2),int(max(4,90*s_)),cv2.LINE_AA); a+=G(gl,40)*.20*e+G(gl,150)*.55*e
        put([(q[0][0]+(q[2][0]-q[0][0])*u+rnd.choice((-1,1))*rnd.uniform(20,70)*s_,q[0][1]+(q[2][1]-q[0][1])*u,rnd.uniform(18,44)*s_) for u in[rnd.random() for _ in range(60)]],'I',.60*e,1.2 if t<211 else -2.2,.06)
        if 211.3<t<214.6:
            r2=random.Random(f)
            for i in range(26): x=q[1][0]+r2.gauss(0,150)*s_; y=r2.uniform(-100,q[0][1]); line(L,x,y,x,y+r2.uniform(80,420)*s_,r2.choice([1,2]),[v*r2.uniform(.2,.6) for v in COLS['I']])
    if 197.5<t<206 and SH=='K3':
        w0_,w1_=I['ft'][1],I['ft'][0]; s_=4.6/w1_[2]; g=min(1,(t-197.6)/4.6); put([(w0_[0]+(w1_[0]-w0_[0])*u,w0_[1]+(w1_[1]-w0_[1])*u-rnd.uniform(-10,70)*s_,rnd.uniform(20,56)*s_) for u in[max(0,g-rnd.random()**2*.5) for _ in range(70)]],'I',.75*max(0,1-(t-203)/3 if t>203 else 1),1.3,.12)
    if 201<t<214.5:                                                                                                             # cold vapour off the frozen man
        x,y,z=I['hipA']; s_=4.6/z; e=min(1,(t-201)/4)*.42; q=np.exp(-((xx-x)/(230*s_))**2-((yy-y+60*s_)/(270*s_))**2)*np.clip(scr(T2,0,0,W,H,tm*24,tm*60,.8)*2.6-1.0,0,1)*e; q=G(q.astype(np.float32),5)[...,None]; a=a*(1-q)+q*np.array([.55,.76,.95],np.float32)
    if t<300 and t>=214.5:                                                                                                                 # the shock wave of the last blow
        h=[h for h in I['hits'] if h[1]=='final']
        if h and h[0][2][2]>.4:
            x,y=h[0][2][:2]; s_=4.6/h[0][2][2]; g=t-214.5; rr=520*s_*(1-math.exp(-g/2.2)); am=max(0,1-g/5.5); dd=np.hypot(xx-x,(yy-y-40*s_)*3.4); a+=((np.exp(-((dd-rr)/(26*s_))**2)*1.6+np.exp(-((dd-rr)/(90*s_))**2)*.4)*am)[...,None]*np.array([.45,.80,1.2],np.float32); dd=np.hypot(xx-x,yy-y); a+=(np.exp(-(dd/(240*s_))**2)*2.4*math.exp(-g/1.6)+np.exp(-dd/(420*s_))*.5*math.exp(-g/4))[...,None]*np.array([.62,.85,1.15],np.float32)
    # blows
    for i,(fi,ty,pos) in enumerate(I['hits']):
        fi=int(round(fi)); ag=f-fi; tl_=TT[f]-TT[min(fi,NF-1)]
        if ag<0 or tl_>13 or pos[2]<.4: continue
        x,y=pos[:2]; s_=4.6/pos[2]; rt=ag/24.
        g_,nn,shd,rg,ss,fz=dict(ignite=(1.,300,0,.75,.70,.8),melt=(.7,240,26,.35,.55,.35),jab=(.6,170,8,0,.42,.35),cross=(.8,240,10,.45,.55,.45),kick=(1.,380,20,.95,.80,.8),catch=(.6,200,26,0,.5,.45),upper=(.8,280,40,.3,.62,.6),roar=(0,0,0,0,.9,.5),wall=(.6,160,10,0,.6,.5),miss=(0,0,0,0,0,0),melt2=(.8,280,34,.45,.65,.5),quake=(1.2,460,60,1.1,1.0,1.1),slash=(0,0,0,0,0,0),clang=(.75,260,56,.5,.75,.75),gut=(1.1,400,30,.95,.8,.95),erupt=(.35,160,40,.3,.6,.4),skid=(0,0,0,0,0,0),wave=(.3,150,34,0,.6,.35),final=(1.5,760,90,1.35,1.35,1.5),burst=(.8,300,30,.5,.8,.6),smash=(1.1,430,50,.9,.95,1.1),land=(.3,120,20,0,.6,.25),fall=(.2,90,0,0,.5,.15))[ty]
        one={'ignite':'F','quake':'F','roar':'F','erupt':'I','land':'I','wave':'I'}.get(ty); cs=dict(COLS); tn=globals()['tone']
        if one: COLS['F']=COLS['I']=cs[one]; globals()['tone']=lambda q,k,_o=one,_t=tn: _t(q,_o)
        a=burst(a,L,I,x,y,rt,tl_*.75,g_,None,f,nn,shd if s_<2 else 0,rg,ss*s_); COLS.update(cs); globals()['tone']=tn; e=math.exp(-ag/.8)*fz*.55; a=a*(1+e*1.1)+e*np.array([1.,.93,.84],np.float32)*.10
        if ty in('roar','land','fall','kick','wall','quake','erupt','skid','final'):
            r_=s_*(60+150*(1-math.exp(-tl_/5))); yb=I['ft'][0 if ty in('roar','fall','kick','quake','skid','erupt','final') else 1][1]; al=.55*math.exp(-tl_/7.)*min(1,(ag+1)/2); m=np.exp(-((xx-x)/(r_*1.5))**2-((yy-yb+r_*.12)/(r_*.34))**2)*np.clip(n*2.6-.75,0,1.1)*al; m=G(m.astype(np.float32),4)[...,None]; a=a*(1-m)+m*(np.array([.50,.42,.38],np.float32) if ty not in('land','erupt','final') else np.array([.62,.76,.90],np.float32))
    for e in EMB:
        k3=e['k']; x=(e['x']*1400-160+e['w']*math.sin(tm*1.3+e['p'])*2+(44*tm*e['z']))%1400-160; y=((e['y']*2100-e['v']*tm*(1 if k3=='F' else -.5)*1.6)%2100)-90; fl=e['f']*(.6+.4*math.sin(tm*9*e['z']+e['p']*3))
        if e['big']:
            R_=e['R']; X0,X1,Y0,Y1=max(0,int(x-R_*1.4)),min(W,int(x+R_*1.4)),max(0,int(y-R_*1.4)),min(H,int(y+R_*1.4))
            if X1>X0 and Y1>Y0: q=np.hypot(xx[Y0:Y1,X0:X1]-x,yy[Y0:Y1,X0:X1]-y); a[Y0:Y1,X0:X1]+=((np.clip((R_-q)/2,0,1)*(.6+.4*(q/R_)**3))*fl*.20)[...,None]*np.array(BIG[k3],np.float32)
            continue
        vy=-e['v']*1.6 if k3=='F' else e['v']*.8; line(L,x,y,x-44*e['z']*.04,y-vy*.04,e['s'],[v*fl*.75 for v in COLS[k3]])
    a+=L*.9+G(L,3)*.5+G(L,12)*.35; hi_=np.clip(a-1.1,0,8); a=a+G(hi_,6)*.11+G(hi_,26)*.12+G(hi_,90)*.10
    x=a*1.10; mx=x.max(-1,keepdims=True)+1e-5; ac=lambda v:np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14),0,1); x=.55*ac(x)+.45*(x/mx)*ac(mx); x=np.clip(x,0,1)**(1/2.2); l_=x.mean(-1,keepdims=True); x=l_+(x-l_)*1.14; x+=np.clip(1-l_*2,0,1)*np.array([-.012,.003,.020],np.float32); x=np.clip((x-.45)*1.18+.435,0,1); v=np.clip(np.hypot((xx-540)/800,(yy-960)/1200)-.45,0,1)[...,None]; x*=1-.55*v**1.3; x=x.astype(np.float32); x+=(x-cv2.GaussianBlur(x,(0,0),1.3))*.55; rs=np.random.RandomState(f*7+ord(SH[0])); g=cv2.resize(rs.normal(0,1,(H//2+1,W//2+1)).astype(np.float32),(W,H)); x+=g[...,None]*.008
    if SH=='I0': x*=min(1,(f+7)/9.)
    if SH=='K6' and f>NF-9: x*=max(0,1-(f-NF+9)/9.)
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    FR=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else None
    if FR:
        for f in FR: cv2.imwrite(f'/tmp/ref/x_{SH}{f:03d}.jpg',frame(f)[...,::-1],[1,90]); print(SH,f,flush=True)
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {OD}/{SH}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(NF): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); p.wait(); os.rename(f'{OD}/{SH}.tmp.mp4',f'{OD}/{SH}.mp4'); print('ok',SH,NF)
