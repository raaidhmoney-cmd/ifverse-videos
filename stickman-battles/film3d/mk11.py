s=open('comp10.py').read()
def R(a,b):
    global s
    assert a in s,a[:80]; s=s.replace(a,b)
R("TT=pickle.load(open('duel9.pkl','rb'))[SH]['T']","LEN=[(k,len(v['T'])) for p in('duel9i.pkl','duel9.pkl','duel9m.pkl','duel9k.pkl') for k,v in pickle.load(open(p,'rb')).items() if k not in('hits','lands')]; LEN=dict(LEN); ORD=['I0','I1','I2','S1','S2','S3','S4','B1','M1','M2','M3','M4','M5','C1','C2','S5','S6','K1','K2','K3','K4','K5','K6']; TT=pickle.load(open({'K':'duel9k.pkl','M':'duel9m.pkl'}.get(SH[0],'duel9i.pkl' if SH=='I0' else 'duel9.pkl'),'rb'))[SH]['T']")
a=s.index("S0=dict("); b=s.index("\n",a); s=s[:a]+"S0=sum(LEN[k] for k in ORD[:ORD.index(SH)])"+s[b:]
R("cold=1 if t<150 else max(.12,1-(t-150)/12.)","cold=1 if t<150 or t>=300 else (max(.12,1-(t-150)/12.) if t<174 else float(np.interp(t,[174,186,198,205.5],[.12,.55,.55,0]))); MS=t>=300")
R("58*sc*(1 if t<148 else .3)","58*sc*(1 if t<148 or t>180 else .3)")
R("if t>=147: put([(I['ft']","if 147<=t<300: put([(I['ft']")
R("wall=(.6,160,10,0,.6,.5),","wall=(.6,160,10,0,.6,.5),miss=(0,0,0,0,0,0),melt2=(.8,280,34,.45,.65,.5),quake=(1.2,460,60,1.1,1.0,1.1),slash=(0,0,0,0,0,0),clang=(.75,260,56,.5,.75,.75),gut=(1.1,400,30,.95,.8,.95),erupt=(.35,160,40,.3,.6,.4),skid=(0,0,0,0,0,0),wave=(.3,150,34,0,.6,.35),final=(1.5,760,90,1.35,1.35,1.5),")
R("if ty in('roar','land','fall','kick','wall'):","if ty in('roar','land','fall','kick','wall','quake','erupt','skid','final'):"); R("0 if ty in('roar','fall','kick') else 1","0 if ty in('roar','fall','kick','quake','skid','erupt','final') else 1"); R("if ty!='land' else","if ty not in('land','erupt','final') else")
R("    # blows\n","""    if MS:
        put(trail('nB',16,16,9,18,.7,6),'I',.55,1.,.12)
        if I.get('ring') and t<343.5:                                                                                           # the ring of fire runs over the floor
            g=t-331; am=min(1,g/.8)*max(0,1-(g-5)/7.5); rp=I['ring']; B_,F_=[],[]
            for i in range(230):
                u=rnd.random()*40; j=int(u)%40; w=u-int(u); p,q=rp[j],rp[(j+1)%40]
                if min(p[2],q[2])<.5: continue
                x,y,z=[p[m_]+(q[m_]-p[m_])*w for m_ in(0,1,2)]; s_=4.6/z; e_=(x+rnd.gauss(0,9)*s_,y-rnd.uniform(-6,46)*s_,rnd.uniform(16,46)*s_*(.55+.45*am)); (B_ if z>dF+.35 else F_).append(e_)
            put(B_,'F',1.05*am,1.75,.4,BK,1.4); put(F_,'F',1.05*am,1.75,.4,None,1.4)
            qx,qy,qz=I['hits'][[h[1] for h in I['hits']].index('quake')][2] if 'quake' in [h[1] for h in I['hits']] else I['bA'][0]; s_=4.6/qz; put([(qx+rnd.gauss(0,60)*s_,qy-rnd.uniform(-10,60)*s_,rnd.uniform(18,50)*s_) for _ in range(40)],'F',.9*am,1.6,.35,None,1.3)
            dd=np.hypot((xx-qx),(yy-qy)*3); a+=(np.exp(-(dd/(300*s_*(1+g*.25)))**2)*.8*am)[...,None]*np.array([1.,.34,.06],np.float32)
        if I.get('swB'):                                                                                                       # the blade: cold light, and the arc it cuts
            q=I['swB']; e=min(1,(t-339.6)/4)
            put([(q[0][0]+(q[2][0]-q[0][0])*u+rnd.gauss(0,5),q[0][1]+(q[2][1]-q[0][1])*u-rnd.uniform(0,16),rnd.uniform(9,20)*4.6/q[1][2]) for u in[rnd.random() for _ in range(26)]],'I',.65*e,1.1,.06)
            gl=np.zeros((H,W,3),np.float32); cv2.line(gl,(int(q[0][0]),int(q[0][1])),(int(q[2][0]),int(q[2][1])),(.35,.75,1.2),int(max(3,16*4.6/q[1][2])),cv2.LINE_AA); a+=G(gl,14)*.35*e+G(gl,50)*.55*e
            for j in range(1,5):
                if f-j<0: break
                p=J(f-j).get('swB'); r=J(f-j+1).get('swB')
                if not p or not r or abs(TT[f-j]-TT[f-j+1])<.01: continue
                if math.hypot(p[2][0]-r[2][0],p[2][1]-r[2][1])<26: continue
                m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.array([[int(v[0]),int(v[1])] for v in(p[1],p[2],r[2],r[1])],np.int32)],1.,cv2.LINE_AA); a+=G(m,5)[...,None]*np.array([.30,.62,1.0],np.float32)*.55*(1-j/5.)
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
""")
R("if SH=='I1': x*=min(1,(f+2)/5.)","if SH=='I0': x*=min(1,(f+4)/7.)"); R("if SH=='S6' and f>34: x*=1-(f-34)/7.","if SH=='K6' and f>NF-9: x*=max(0,1-(f-NF+9)/9.)")
open('comp11.py','w').write(s)
