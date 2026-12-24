import ctypes, numpy as np, cv2, math, random, json, os, sys, time
fp=ctypes.POINTER(ctypes.c_float); ip=ctypes.POINTER(ctypes.c_int); LIB=ctypes.CDLL('/home/claude/studio/usb2/duel.so')
LIB.duel.argtypes=[fp,ctypes.c_int,fp,fp]+[ctypes.c_int]*7+[ctypes.c_float]*3+[fp,fp,ctypes.c_float,ctypes.c_int]
LIB.cloth.argtypes=[fp,fp,fp,ip]+[ctypes.c_int]*3+[ctypes.c_float]*2+[fp,fp,fp,ctypes.c_int,fp,ctypes.c_float,fp]
LIB.settime.argtypes=[ctypes.c_float]; LIB.setpano.argtypes=[fp]*6+[ctypes.c_float]*6
F=lambda a:a.ctypes.data_as(fp)
W,H=1920,804; FPS=24; N=240; GY=898.; OY=138   # output rows 138..942 of a 1080 frame
PJ=json.load(open('proj2.json')); SX,SY=PJ['sun'][0],PJ['sun'][1]
pano=np.load('pano.npy').astype(np.float32); pano=np.minimum(pano,14); 
pano*=np.array([1.06,.98,.92],np.float32); MIPS=[np.ascontiguousarray(pano)]
for s in(3,8,18,38,70):
    q=np.concatenate([pano]*3,1); q=cv2.GaussianBlur(cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),s/2,borderType=cv2.BORDER_REPLICATE); q=cv2.resize(q,(1536,256))[:,512:1024]; MIPS.append(np.ascontiguousarray(q.astype(np.float32)))
AZ,EL=math.radians(7),math.radians(11); SUNV=(math.sin(AZ)*math.cos(EL),-math.sin(EL),-math.cos(AZ)*math.cos(EL)); SUNC=(7.5,4.3,2.0)
LIB.setpano(*[F(m) for m in MIPS],*SUNV,*SUNC)
ML=[];MI={}
def mat(n,c,rough,metal=1,emis=0,ao=1,pat=0,sc=1,wear=.7,clear=0): MI[n]=len(ML); ML.append([*c,rough,emis,metal,ao,pat,sc,1,wear,clear])
mat('fb',(.075,.058,.055),.36,.85,pat=2,sc=1.05,wear=.6); mat('fa',(.55,.045,.02),.22,1,wear=.7,clear=.5); mat('fd',(.09,.075,.07),.32,1,wear=.9); mat('fh',(.13,.10,.09),.30,.9,pat=2,sc=.9,wear=.4); mat('ib',(.30,.58,.90),.10,.75,pat=3,sc=.62,clear=1.,wear=.1); mat('ia',(.86,.91,.97),.13,1,wear=.45); mat('id',(.10,.22,.46),.18,.9,wear=.5,clear=.6); mat('ic',(.62,.86,1.0),.04,.35,pat=3,sc=.8,wear=0,clear=1.)
mat('bl',(.86,.87,.90),.09,1,wear=.35); mat('fbl',(3.4,1.15,.22),.3,0,emis=1.,wear=0,ao=0); mat('ibl',(.42,.72,1.0),.06,.55,pat=3,sc=1.2,wear=0,clear=1.); mat('eyef',(9,4.6,1.0),.3,0,emis=1,wear=0,ao=0); mat('eyei',(1.6,5.5,9),.3,0,emis=1,wear=0,ao=0); mat('gem',(.02,.6,.45),.05,.2,clear=1.,wear=0); mat('gemr',(.7,.02,.05),.05,.2,clear=1.,wear=0)
mat('sr',(.26,.025,.018),.36,.8,wear=.9); mat('sb',(.03,.08,.26),.36,.8,wear=.9); mat('sh',(.17,.165,.17),.38,1,wear=1.); mat('stone',(.42,.31,.22),.9,0,wear=.4)
MT=np.array(ML,np.float32)
def cap(a,b,ra,rb,m,k=0.): return [0,MI[m],k,*a,*b,ra,rb]+[0]*13
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return (np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])@np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]])).ravel().tolist()
def sh(t,m,c,R,dims,k=0.): d=list(dims)+[0]*(9-len(dims)); return [t,MI[m],k,*c,*R,*d]
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy)+1e-6; m=(l1+l2)*.998
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); dx,dy=b[0]-a[0],b[1]-a[1]; d=m
    c=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); an=math.atan2(dy,dx)+bend*math.acos(c); return (a[0]+math.cos(an)*l1,a[1]+math.sin(an)*l1),b
# ---------------------------------------------------------------- choreography
CH=['x','h','lean','hNx','hNy','hFx','hFy','fNx','fNh','fFx','fFh','sw','hd','pw']
def interp(keys,f):
    ks=keys
    if f<=ks[0][0]: return list(ks[0][1])
    if f>=ks[-1][0]: return list(ks[-1][1])
    for i in range(len(ks)-1):
        if ks[i][0]<=f<=ks[i+1][0]: break
    t0,p0,e=ks[i][0],ks[i][1],ks[i+1][2]; t1,p1=ks[i+1][0],ks[i+1][1]; u=(f-t0)/(t1-t0)
    if e=='in': u=u*u*(1.6*u-.6) if u>.38 else u*u*.02
    elif e=='in2': u=u**2.4
    elif e=='out': u=1-(1-u)**2.6
    elif e=='lin': pass
    else: u=u*u*(3-2*u)
    return [a+(b-a)*u for a,b in zip(p0,p1)]
def K(t,e,*a): return (t,a,e)
def runpose(x,f,ph,sw,s0=1.,lean=.34,arm=0):
    a,b=ph,ph+math.pi; st=104*s0
    foot=lambda q:(x+f*(math.cos(q)*st+10),max(0,math.sin(q))*88*s0+(1-max(0,math.sin(q)))*0)
    h=216+12*abs(math.sin(ph)); n,m=foot(a),foot(b); w=math.cos(b)
    return [x,h,lean,-36+arm,34,58*w+16,-28+18*abs(w),n[0],n[1],m[0],m[1],sw,.05,0]
R=math.radians
#            x    h   lean  hN(fwd,up) hF       fN(x,h)   fF(x,h)  sword   head pw
FB=[K(0,'',560,300,-.05, -38,92, 76,40, 640,120, 470,170, R(128),.1,.15),
    K(5,'lin',700,352,.05, -30,104, 84,30, 800,190, 600,120, R(126),.1,.3),
    K(9,'in2',800,290,.42, 96,34, 82,10, 880,40, 660,60, R(38),.12,.8),
    K(12,'lin',802,284,.42, 95,33, 82,10, 884,30, 662,48, R(38),.12,.8),
    K(17,'out',806,214,.40, 98,44, 86,22, 888,0, 668,0, R(41),.10,.6),
    K(34,'',822,206,.47, 104,38, 92,18, 892,0, 668,0, R(45),.05,.75),
    K(51,'',838,204,.52, 106,36, 94,16, 896,0, 676,0, R(48),.02,.95),
    K(56,'in2',836,208,.44, 98,48, 88,26, 896,0, 676,0, R(66),.0,.6),
    K(63,'out',760,222,-.22, 62,96, -20,70, 806,14, 640,0, R(112),-.15,.3)]
IB=[K(0,'',1150,214,.26, 30,60, 40,20, 1060,20, 1262,0, R(104),.05,.1),K(4,'out',1146,200,.06, 74,46, 66,20, 1078,0, 1268,0, R(74),.14,.2),
    K(8,'',1150,196,-.02, 84,56, 74,30, 1080,0, 1272,0, R(58),.2,.3),
    K(9,'lin',1152,186,-.05, 80,54, 72,28, 1080,0, 1272,0, R(56),.2,.8),
    K(12,'lin',1156,176,-.10, 74,54, 68,26, 1080,0, 1274,0, R(56),.2,.8),
    K(17,'out',1160,178,-.04, 78,52, 70,26, 1082,0, 1278,0, R(56),.18,.6),
    K(34,'',1166,184,.12, 86,46, 76,22, 1088,0, 1292,0, R(52),.12,.75),
    K(51,'',1172,192,.26, 92,42, 82,20, 1094,0, 1302,0, R(48),.05,.95),
    K(57,'in2',1128,206,.50, 116,40, 104,18, 1046,0, 1290,0, R(40),.0,.9),
    K(63,'out',1118,212,.36, 108,34, 92,8, 1040,0, 1282,0, R(24),.05,.4)]
FC=[K(0,'',770,218,-.26, 58,92, -30,66, 830,0, 640,0, R(108),-.1,.2),
    K(4,'',764,186,.05, 30,30, 40,-10, 850,0, 640,0, R(60),.1,.2),
    K(8,'out',772,128,.62, 6,-30, 60,-50, 872,0, 640,0, R(-24),-.15,.3),
    K(12,'',800,132,.60, -30,-52, 66,-40, 892,0, 660,0, R(-62),-.2,.6),
    K(19,'in2',872,236,-.02, 92,86, -44,20, 930,0, 760,0, R(76),.1,1.),
    K(21,'lin',876,240,-.06, 90,92, -46,22, 932,0, 762,0, R(84),.1,1.),
    K(30,'out',884,238,-.14, 34,112, -56,26, 936,0, 772,0, R(128),.08,.6),
    K(44,'',892,228,.06, 40,40, -40,-20, 940,0, 786,0, R(20),.02,.4),
    K(55,'',894,232,.02, 36,-10, -36,-40, 940,0, 788,0, R(-28),.0,.4)]
IC=[K(0,'',1090,214,.20, -30,70, 60,40, 1020,0, 1220,0, R(150),.0,.4),
    K(7,'in2',1030,204,.40, 104,-6, -30,30, 946,0, 1180,0, R(-6),.05,.9),
    K(12,'out',1022,210,.24, 60,-48, -46,40, 946,0, 1174,0, R(-60),.05,.5),
    K(18,'',1040,208,.02, 82,28, 60,10, 962,0, 1186,0, R(52),.15,.4),
    K(20,'lin',1046,222,-.12, 74,44, 52,20, 962,20, 1186,0, R(66),.2,1.),
    K(27,'out',1230,330,-.78, 60,84, -70,64, 1130,250, 1190,180, R(96),-.2,.6),
    K(34,'in',1370,150,-.05, 66,8, -70,20, 1300,0, 1450,20, R(-40),.0,.4),
    K(37,'lin',1412,112,.40, 74,-30, -64,-20, 1340,0, 1520,0, R(-52),-.05,.4),
    K(48,'out',1498,112,.46, 72,-34, -60,-50, 1424,0, 1606,0, R(-56),-.15,.4),
    K(55,'',1500,116,.42, 72,-32, -58,-46, 1424,0, 1608,0, R(-55),.1,.4)]
FD=[K(0,'',900,230,.04, 40,-6, -40,-34, 950,0, 806,0, R(-20),-.1,.3),
    K(9,'',900,222,.02, 60,70, 30,40, 950,0, 806,0, R(60),.0,.5),
    K(16,'out',900,238,-.08, 34,142, 20,118, 950,0, 806,0, R(88),.18,1.5),
    K(26,'',900,240,-.09, 34,144, 20,120, 950,0, 806,0, R(90),.2,2.)]
ID=[K(26,'',1500,120,.40, 70,-28, -56,-44, 1424,0, 1608,0, R(-52),.05,.5),
    K(34,'',1500,190,.10, 60,20, -70,-10, 1420,0, 1608,0, R(10),.1,1.),
    K(40,'out',1500,214,-.02, 96,52, -92,50, 1420,0, 1610,0, R(30),.05,1.8),
    K(46,'',1498,214,-.02, 98,54, -94,52, 1420,0, 1610,0, R(32),.05,2.)]
SHOT=[(0,45,'A'),(45,109,'B'),(109,165,'C'),(165,191,'D1'),(191,211,'D2'),(211,240,'D3')]
def shot(f):
    for a,b,n in SHOT:
        if f<b: return n,f-a,a,b
    return SHOT[-1][2],f-SHOT[-1][0],SHOT[-1][0],SHOT[-1][1]
def d3(l,fire):
    f=1 if fire else -1
    if l<13: x=(860 if fire else 1540)+f*13*13.5-f*(13-l)*43; return runpose(x,f,-l*.62+(0 if fire else 1.4),R(152),1.08,.42)
    x0=(860 if fire else 1540)+f*13*13.5; u=min(1,(l-13)/8.6); x=x0+f*u*14; h=216+math.sin(min(1,u*.86)*math.pi*.62)*190; k=max(0,(u-.42)/.58)**2.2
    return [x,h,.10+.34*k,-46+150*k,104-46*k,70-20*k,30,x+f*(70-10*k),h-150+40*k,x-f*(110+20*k),h-150-20*k,R(140)+(R(24)-R(140))*k,.12,1.6+k]
def state(f,fire):
    n,l,a,b=shot(f)
    if n=='A':
        s=1 if fire else -1; x=(560-(45-l)*41) if fire else (1150+(45-l)*41); p=runpose(x,s,-l*.60+(0 if fire else 1.9),R(150) if fire else R(120),1.05,.36)
        if fire and l>40: u=(l-40)/5.; p[1]+=84*u*u*(3-2*u); p[8]+=60*u; p[10]+=90*u
        return p
    if n=='B':
        p=interp(FB if fire else IB,l)
        if 12<l<56: j=1.7*(.4+.6*l/56); p[0]+=math.sin(f*2.9+(0 if fire else 1))*j; p[3]+=math.sin(f*3.7)*j; p[4]+=math.cos(f*3.1)*j; p[11]+=math.sin(f*3.3)*.010
        return p
    if n=='C':
        p=interp(FC if fire else IC,l)
        if not fire: o=float(np.interp(l,[0,7,21,34],[60,95,112,0])); p[0]+=o; p[7]+=o; p[9]+=o
        return p
    if n=='D3': return d3(l,fire)
    if n=='D1': 
        if fire: p=interp(FD,l); br=math.sin(f*.5)*2; p[1]+=br; return p
        return list(ID[0][1])
    if fire: return list(FD[-1][1])
    p=interp(ID,l+26); p[1]+=math.sin(f*.5)*2; return p
def cam(f):
    n,l,a,b=shot(f); u=l/max(1,b-a); e=u*u*(3-2*u); hs=lambda k,s:s*(math.sin(f*.21*k+k)*.6+math.sin(f*.37*k)*.4)
    if n=='A': c=(960+hs(1,3),640-18*e,.99+.15*e)
    if n=='B':
        k=min(1,l/9); push=max(0,(l-12)/50); c=(930+55*k+hs(1.3,2.5),560+10*k-14*push,1.26+.22*k**2+.30*push**.9)
        if l>52: q=(l-52)/12; c=(c[0]-30*q,c[1]+30*q,c[2]-.36*q)
    if n=='C': q=np.interp(l,[0,14,20,36,56],[930,930,965,1180,1250]); c=(q+hs(1.2,3),640,float(np.interp(l,[0,18,36,56],[1.30,1.36,1.16,1.20])))
    if n=='D1': c=(932+hs(1,2),float(np.interp(l,[0,8,20],[560,540,455])),1.92+.16*e)
    if n=='D2': c=(1462+hs(1,2),float(np.interp(l,[0,9,20],[690,600,585])),1.86+.20*e)
    if n=='D3': c=(1200+hs(1.4,4),590-105*min(1,l/19),1.10+.22*min(1,l/24)**2)
    # impact shakes
    for t,m in((54,16),(128,18),(143,9),(180,9),(202,8),(235,22)):
        if 0<=f-t<12: d=m*math.exp(-(f-t)/3.4); c=(c[0]+d*math.sin((f-t)*2.6+1),c[1]+d*math.cos((f-t)*3.1),c[2]*(1+d*.0016))
    return c
TH,SHN,TOR,UA,FA=130.,132.,120.,94.,92.; BLADE=226.
def solve(p,fire):
    s=1 if fire else -1; x,h,le,nx,ny,fx,fy,fnx,fnh,ffx,ffh,sw,hd,pw=p; hip=(x,GY-h); ch=(x+s*math.sin(le)*TOR,GY-h-math.cos(le)*TOR); sh_=(ch[0]+s*2,ch[1]+6)
    q=le+hd*.6; head=(ch[0]+s*(math.sin(q)*80+8),ch[1]-math.cos(q)*80); g=lambda a,b:(sh_[0]+s*a,sh_[1]-b)
    kN,aN=ik(hip,(fnx,GY-fnh-14),TH,SHN,-s); kF,aF=ik(hip,(ffx,GY-ffh-14),TH,SHN,-s); eN,wN=ik(sh_,g(nx,ny),UA,FA,s); eF,wF=ik(sh_,g(fx,fy),UA,FA,s)
    d=(s*math.cos(sw),-math.sin(sw)); base=(wN[0]+d[0]*20,wN[1]+d[1]*20); tip=(wN[0]+d[0]*(20+BLADE),wN[1]+d[1]*(20+BLADE))
    return dict(s=s,hip=hip,ch=ch,sh=sh_,hd=head,kN=kN,aN=aN,kF=kF,aF=aF,eN=eN,wN=wN,eF=eF,wF=wF,d=d,base=base,tip=tip,le=le,pw=pw,hq=q)
def rig(J,fire):
    s=J['s']; B,A,D=('fb','fa','fd') if fire else ('ib','ia','id'); P=[]; lp=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(len(a)))
    def limb(a,b,c,r0,r1,r2,z0,z1,z2,leg):
        a,b,c=(*a,z0),(*b,z1),(*c,z2); P.extend([cap(a,b,r0,r1,B,5.),cap(b,c,r1,r2,B,5.)])
        u0,u1=(.20,.86); P.extend([cap(lp(b,c,u0),lp(b,c,u1),r1*1.22,r2*1.20,A if not leg else D,3.),cap(lp(b,c,u0-.02),lp(b,c,u0+.02),r1*1.32,r1*1.32,A),cap(lp(b,c,u1),lp(b,c,u1+.03),r2*1.32,r2*1.32,A)])
        P.append(cap((b[0],b[1],b[2]+3),(b[0]+s*2,b[1],b[2]+6),r1*1.08,r1*1.0,A,2.))
    def foot(a,k,z): 
        an=math.atan2(a[1]-k[1],a[0]-k[0]); tx=a[0]+s*30; ty=a[1]+4+max(0,(math.cos(an)*s*-1))*18; P.append(cap((*a,z),(tx,ty,z+3),13.5,10,D,6.)); P.append(cap((a[0]+s*14,a[1]-2,z+4),(tx-s*2,ty-3,z+5),11,8,A))
    limb(J['hip'],J['kF'],J['aF'],14.5,12.5,10.5,-14,-20,-22,1); foot(J['aF'],J['kF'],-24); limb(J['sh'],J['eF'],J['wF'],11.5,10.5,9,-26,-36,-18,0)
    wf=(*J['wF'],-18); P.append(cap(wf,(wf[0]+(wf[0]-J['eF'][0])*.12,wf[1]+(wf[1]-J['eF'][1])*.12,-14),13.5,12,D,4.))
    hip,ch=(*J['hip'],0),(*J['ch'],0); P+=[cap(hip,ch,14.5,19,B,10.),cap(ch,lp(ch,(*J['hd'],0),.5),12,9.5,B,8.)]
    a=J['le']*s; m=lp(hip,ch,.80); P+=[sh(2,D,(m[0],m[1],4),rot(0,.15*s,a),(22,28,19,12),9.),sh(2,A,(m[0]+s*3,m[1]-2,17),rot(0,.28*s,a),(16,21,9,8),5.),cap((m[0]+s*6,m[1]-4,29),(m[0]+s*6,m[1]-3,30),6,6,'gem' if fire else 'gemr')]
    q=lp(hip,ch,.07); P+=[cap((q[0]-6,q[1],3),(q[0]+6,q[1],4),17.5,17.5,D,2.),sh(3,A,(q[0]+s*6,q[1],18),rot(0,.3*s,a),(9.5,5,0))]
    limb(J['hip'],J['kN'],J['aN'],15.5,13,11,14,24,22,1); foot(J['aN'],J['kN'],24)
    # head: a plain sphere, that is what makes him a stickman
    hx,hy=J['hd']; P.append(cap((hx,hy,0),(hx+1,hy,0),47,47,B)); q=J['hq']*s*.8; c_,s_=math.cos(q),math.sin(q); T=lambda x,y,z:(hx+x*c_-y*s_,hy+x*s_+y*c_,z)
    n=11
    for i in range(18):
        a0,a1=math.pi*2*i/18,math.pi*2*(i+1)/18; g=lambda a:T(math.cos(a)*36,-31+math.sin(a)*3.0,math.sin(a)*36); P.append(cap(g(a0),g(a1),6.5 if fire else 5,6.5 if fire else 5,'fa' if fire else 'ia',2.))
    if fire:
        for i in range(9): a0=2*math.pi*i/9+.2; P.append(cap(T(math.cos(a0)*35,-35,math.sin(a0)*35),T(math.cos(a0)*41,-55,math.sin(a0)*41),7,1.4,'fd',3.))
        for sx,zz in((s,16),(-s,-10)):   # swept horns: his silhouette
            pts=[(sx*27,-34,zz,11.5),(sx*49,-47,zz*1.3,10),(sx*62,-70,zz*1.4,7.6),(sx*61,-97,zz*1.3,4.6),(sx*48,-119,zz*1.1,1.4)]
            for q0,q1 in zip(pts,pts[1:]): P.append(cap(T(*q0[:3]),T(*q1[:3]),q0[3],q1[3],'fh',4.))
    else:
        for i,(ax,hh,zz,w_,tl) in enumerate(((-33,34,8,6.5,-.42),(-22,52,-20,7.5,-.24),(-12,64,24,8.5,-.12),(0,86,30,10,0),(12,64,24,8.5,.12),(22,52,-20,7.5,.24),(33,34,8,6.5,.42),(0,60,-28,8,0))):   # crown of ice shards
            an=q+tl; c0=T(ax,-36,zz); c1=(c0[0]+math.sin(an)*hh*.5,c0[1]-math.cos(an)*hh*.5,c0[2]); P.append(sh(4,'ic',c1,rot(0,.5+.3*i,math.pi+an),(w_,hh*.60,w_*.8,hh*.75)))
    e='eyef' if fire else 'eyei'
    for x0,y0,x1,y1 in((s*41,2,s*22,-6),(s*8,-3,s*1,-7)):
        z=lambda x,y:math.sqrt(max(1,46.6**2-x*x-y*y)); P.append(cap(T(x0,y0,z(x0,y0)-1.2),T(x1,y1,z(x1,y1)-1.2),4.2,5.2,e))
    limb(J['sh'],J['eN'],J['wN'],12.5,11,9.5,26,38,36,0)
    P+=[cap((J['sh'][0]-s*4,J['sh'][1]-4,30),(J['sh'][0]+s*12,J['sh'][1]+4,40),18,14,A,6.),cap((J['sh'][0]+s*2,J['sh'][1]+4,36),(J['sh'][0]+s*14,J['sh'][1]+15,42),16,12.5,D,3.),cap((J['sh'][0]-s*4,J['sh'][1]-4,-30),(J['sh'][0]+s*10,J['sh'][1]+3,-36),17,14,A,6.)]
    if not fire:
        for dx,dy,ln,an,zz in((-6,-12,58,-.62,44),(4,-14,44,-.18,50),(-14,-6,44,-1.05,36),(-6,-12,46,-.7,-34)):
            c0=(J['sh'][0]+s*dx,J['sh'][1]+dy); P.append(sh(4,'ic',(c0[0]+s*math.sin(an)*ln*.42,c0[1]-math.cos(an)*ln*.42,zz),rot(0,.6,math.pi+s*an),(7.5,ln*.58,6,ln*.7)))
    else:
        for k,(dx,dy,r0) in enumerate(((-3,-9,19),(3,2,17),(8,13,14))): P.append(cap((J['sh'][0]+s*(dx-7),J['sh'][1]+dy-3,40+k*2),(J['sh'][0]+s*(dx+11),J['sh'][1]+dy+4,44+k*2),r0,r0*.82,'fd' if k%2 else 'fa',2.))
        for an in(-.95,-.45): c0=(J['sh'][0]-s*6,J['sh'][1]-14); P.append(cap((*c0,42),(c0[0]+s*math.sin(an)*36,c0[1]-math.cos(an)*36,46),7,1.2,'fh',3.))
    w=J['wN']; d=J['d']; z=40; a=math.atan2(d[1],d[0])-math.pi/2; at=lambda k:(w[0]+d[0]*k,w[1]+d[1]*k,z)
    P+=[cap(at(-4),at(6),14.5,13.5,D,4.),cap(at(-24),at(16),5.5,5.5,D),cap(at(-30),at(-31),9,9,A),sh(2,A,at(20),rot(0,0,a),(31,5.5,8,4)),cap(at(20),at(21),9,9,A,3.),sh(4,'fbl' if fire else 'ibl',at(20+BLADE*.5),rot(0,.32,a),((15,BLADE*.5,6.5,46) if fire else (9.5,BLADE*.5,5.5,70)))]
    return P
# ---------------------------------------------------------------- cloth
CW,CL=13,18
def sim():
    if os.path.exists('capes_duel2.npy') and os.path.getmtime('capes_duel2.npy')>os.path.getmtime('scene_duel2.py'): return np.load('capes_duel2.npy')
    out=np.zeros((2,N+1,CL,CW,3),np.float32); rng=np.random.RandomState(2)
    for w,fire in enumerate((True,False)):
        for a,b,n in SHOT:
            sg=1 if fire else -1; pos=None
            for f in np.arange(a-22,b+(1 if b==N else 0)):
                for sub in range(8):
                    ff=max(a,f+sub/8) if f>=a else a; ff=min(ff,b-1e-3); J=solve(state(ff,fire),fire); sx,sy=J['sh']; back=-sg
                    u=np.linspace(-1,1,CW); hx_,hy_=J['hip']; q_=(u+1)*.5; an=np.stack([sx+(hx_-sx)*q_*.62+back*(13+5*np.sin(q_*3.1)),sy-12+(hy_-sy)*q_*.62,-8+10*np.sin(u*2.2)],-1)
                    if pos is None: v=np.arange(CL)[:,None]; pos=np.stack([an[None,:,0]+back*v*14.0,an[None,:,1]+v*4.5+u[None]*v*4.6,np.repeat(an[None,:,2],CL,0)+6*np.sin(v*.6+u[None]*4)],-1); prev=pos.copy(); rest_v=15.5; rest_u=np.linalg.norm(np.diff(pos,axis=1),axis=-1)
                    dt=1/8; t=f+sub/8; vel=(pos-prev)*.985; prev=pos.copy(); gu=1+.5*math.sin(t*.23+w)+.4*math.sin(t*.61); vv=np.arange(CL)[:,None]/CL; wind=np.zeros_like(pos); boost=1+1.5*max(0,J['pw']-1)
                    wind[...,0]=back*(1.7+.8*gu)*boost+.8*np.sin(t*.55+vv*5+np.arange(CW)*.35); wind[...,1]=1.05-1.0*max(0,J['pw']-1)*1.3+.6*np.sin(t*.8+vv*7); wind[...,2]=1.9*np.sin(t*.42+vv*6+np.arange(CW)*.7)
                    pos=pos+vel+wind*dt*dt*3.0; pos[0]=an
                    for it in range(14):
                        for ax,rest in((0,rest_v),(1,rest_u)):
                            for par in(0,1):
                                if ax==0: A_=pos[par:-1:2]; B_=pos[par+1::2]; m=min(len(A_),len(B_)); A_,B_=pos[par:par+2*m:2],pos[par+1:par+1+2*m:2]; r_=rest; wa=np.ones((m,1,1)); wa=np.where((np.arange(m)*2+par)[:,None,None]==0,0.,.5); wb=1-wa
                                else: m=(CW-par)//2; A_,B_=pos[:,par:par+2*m:2],pos[:,par+1:par+1+2*m:2]; r_=rest[:,par:par+2*m:2] ; wa=.5; wb=.5
                                d=B_-A_; L=np.linalg.norm(d,axis=-1,keepdims=True)+1e-6; c=d*(1-(r_ if np.isscalar(r_) else r_[...,None])/L); A_+=c*wa; B_-=c*wb
                        pos[0]=an
                    # body collisions + ground
                    for (p,q,r) in((J['hip'],J['ch'],34),(J['hip'],J['kF'],24),(J['hip'],J['kN'],24)):
                        pa=pos[1:,:,:2]-np.array(p); ba=np.array(q)-np.array(p); h=np.clip((pa@ba)/(ba@ba),0,1); c=pa-h[...,None]*ba; z=pos[1:,:,2]*.8; L=np.sqrt((c**2).sum(-1)+z**2)+1e-6; k=np.clip(r/L-1,0,None); pos[1:,:,0]+=c[...,0]*k; pos[1:,:,1]+=c[...,1]*k; pos[1:,:,2]+=pos[1:,:,2]*k
                        s_=(pos[1:,:,0]-(p[0]+h*ba[0]))*back; m_=(s_<16)&(L<r*1.6); pos[1:,:,0]+=np.where(m_,back*(16-s_)*.35,0)
                    pos[...,1]=np.minimum(pos[...,1],GY-3)
                if f>=a: out[w,int(f)]=pos
        out[w,N]=out[w,N-1]
    np.save('capes_duel2.npy',out); return out
def upcloth(g,k=4):
    H_,W_=(CL-1)*k+1,(CW-1)*k+1; my,mx=np.mgrid[0:H_,0:W_].astype(np.float32)/k; q=cv2.copyMakeBorder(g.astype(np.float32),2,2,2,2,cv2.BORDER_REFLECT_101); 
    # linear extrapolated border for a clean hem
    q[2:-2,1]=2*g[:,0]-g[:,1]; q[2:-2,0]=3*g[:,0]-2*g[:,1]; q[2:-2,-2]=2*g[:,-1]-g[:,-2]; q[2:-2,-1]=3*g[:,-1]-2*g[:,-2]; q[1]=2*q[2]-q[3]; q[0]=3*q[2]-2*q[3]; q[-2]=2*q[-3]-q[-4]; q[-1]=3*q[-3]-2*q[-4]
    return cv2.remap(q,mx+2,my+2,cv2.INTER_CUBIC)
UPK=4; UH,UW=(CL-1)*UPK+1,(CW-1)*UPK+1; UVG=np.stack(np.meshgrid(np.linspace(0,1,UW),np.linspace(0,1,UH)),-1).astype(np.float32).reshape(-1,2).copy(); ii=np.arange((UH-1)*UW).reshape(UH-1,UW)[:,:-1].ravel(); TRI=np.stack([ii,ii+1,ii+UW,ii+1,ii+UW+1,ii+UW],-1).reshape(-1,3).astype(np.int32).copy()
