import pickle, ctypes, numpy as np, cv2, math, random, json, os, sys, time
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
D_=math.radians
def P(x,h,le,hN,hF,fN,fF,sw,hd=.05,pw=.2,s=1): return [x,h,le,hN[0],hN[1],hF[0],hF[1],x+s*fN[0],fN[1],x+s*fF[0],fF[1],D_(sw),hd,pw]
def runw(x,s,ph,sw,lean=.36,hn=(-6,46)):
    p=runpose(x,s,-ph,D_(sw),1.08,lean); p[3]=hn[0]+10*math.sin(-ph); p[4]=hn[1]+8*math.sin(ph*2); p[13]=.35; return p
SHOT=[(0,38,'W'),(38,66,'K1'),(66,92,'K2'),(92,124,'R'),(124,166,'V1'),(166,208,'V2'),(208,244,'V3')]; N=244
SEG=[(0,38,1.0),(38,66,1.0),(66,92,1.0),(92,124,1.1),(124,138,1.15),(138,143,.23),(143,166,1.2),(166,191,1.15),(191,196,.23),(196,208,1.15),(208,222,1.1),(222,227,.20),(227,244,1.15)]
def A(k,s,cape=0,sc=1.,dy=0,x0=960): return dict(k=k,s=s,cape=cape,sc=sc,dy=dy,x0=x0)
ACT={'W':[A('axe',1,1,.84,-26,120),A('archer',-1,1,.84,-26,1800),A('spear',1,0,.88,-18,262),A('twin',-1,0,.88,-18,1665),A('hammer',1,0,.93,-9,400),A('shield',-1,0,.93,-9,1520),A('fk',1,1),A('ik',-1,1)],
 'K1':[A('fk',1,1)],'K2':[A('ik',-1,1)],
 'R':[A('axe',1,1,.86,-26,500),A('archer',-1,1,.86,-26,1400),A('spear',1,0,.92,-12,600),A('twin',-1,0,.92,-12,1300),A('hammer',1),A('shield',-1)],
 'V1':[A('hammer',1),A('shield',-1)],'V2':[A('spear',1),A('twin',-1)],'V3':[A('archer',-1,1),A('axe',1,1)]}
def shot(f):
    for a,b,n in SHOT:
        if f<b: return n,f-a,a,b
    return SHOT[-1][2],f-SHOT[-1][0],SHOT[-1][0],SHOT[-1][1]
IDLE={'hammer':lambda x,s:P(x,262,-.02,(46,-104),(20,-40),(40,0),(-46,0),-82,.05,.1,s),'spear':lambda x,s:P(x,264,.0,(60,-10),(20,-60),(34,0),(-42,0),90,.05,.1,s),'axe':lambda x,s:P(x,260,.02,(66,-66),(24,-30),(42,0),(-46,0),84,.0,.1,s),
 'shield':lambda x,s:P(x,258,.03,(62,-36),(-30,-60),(44,0),(-50,0),80,.05,.1,s),'twin':lambda x,s:P(x,250,.08,(40,-66),(-34,-66),(48,0),(-56,0),-44,.0,.1,s),'archer':lambda x,s:P(x,262,-.02,(74,-30),(30,-34),(36,0),(-46,0),-8,.05,.1,s)}
KF=lambda x:P(x,262,-.05,(64,-44),(-26,-82),(42,0),(-50,0),-70,.12,.35,1)
KI=lambda x:P(x,264,-.05,(64,-44),(-26,-82),(40,0),(-48,0),-70,.16,.35,-1)
def kk(L): return [K(t,e,*p) for t,e,p in L]
V1H=kk([(0,'',P(210,206,-.10,(-24,70),(0,40),(60,0),(-74,0),140,.05,.3)),(5,'',P(230,176,.10,(-34,84),(0,40),(80,0),(-70,0),150,.05,.4)),(10,'out',P(284,300,-.16,(-10,118),(0,60),(60,120),(-70,150),128,.05,.8)),(14,'in2',P(318,208,.46,(92,34),(40,10),(70,0),(-104,0),-2,.0,1.)),(19,'lin',P(330,200,.50,(94,30),(40,10),(66,0),(-112,0),1,.0,1.)),
 (22,'',P(324,214,.30,(70,60),(30,20),(66,0),(-100,0),40,.0,.4)),(29,'out',P(150,284,-.62,(30,120),(-30,70),(120,190),(40,150),122,-.3,.3)),(35,'in',P(38,150,-.22,(50,40),(-20,-30),(90,0),(-70,0),60,-.1,.2)),(42,'out',P(-4,132,.16,(60,10),(-10,-30),(80,0),(-90,0),26,.1,.2))])
V1S=kk([(0,'',P(800,206,.10,(66,-6),(-40,-20),(60,0),(-84,0),60,.05,.2,-1)),(9,'',P(800,188,.12,(74,18),(-46,-10),(64,0),(-100,0),70,.1,.2,-1)),(14,'in',P(806,178,.20,(76,22),(-46,0),(64,0),(-116,0),76,.1,.6,-1)),(19,'lin',P(822,170,.24,(70,20),(-46,4),(50,0),(-124,0),78,.1,.8,-1)),
 (22,'in2',P(770,196,.44,(108,12),(-60,20),(96,0),(-110,0),96,.05,1.,-1)),(29,'out',P(690,212,.34,(110,8),(-60,30),(84,0),(-104,0),110,.05,.5,-1)),(42,'',P(676,230,.0,(70,-10),(-30,96),(56,0),(-70,0),100,.12,.4,-1))])
V2S=kk([(0,'',P(1010,200,.02,(-6,10),(0,0),(76,0),(-90,0),4,.0,.3)),(3,'',P(1000,190,-.06,(-30,14),(0,0),(76,0),(-96,0),4,.0,.3)),(8,'in2',P(1090,196,.42,(104,6),(0,0),(104,0),(-110,0),2,.0,.8)),(12,'',P(1096,200,.36,(96,2),(0,0),(104,0),(-108,0),6,.0,.5)),(17,'',P(1090,214,.06,(40,50),(0,0),(86,0),(-90,0),118,-.1,.6)),(21,'',P(1090,206,-.05,(56,60),(0,0),(82,0),(-92,0),58,-.2,.7)),
 (25,'in',P(1086,192,-.06,(62,96),(0,0),(82,0),(-96,0),22,-.25,1.)),(30,'lin',P(1080,176,-.10,(60,92),(0,0),(82,0),(-104,0),20,-.25,1.)),(35,'out',P(1064,214,.08,(80,90),(0,0),(70,0),(-104,0),60,-.1,.5)),(42,'',P(1050,206,.12,(60,20),(0,0),(70,0),(-104,0),24,.0,.3))])
V2T=kk([(0,'',P(1470,196,.24,(40,-40),(-40,-40),(76,0),(-90,0),-20,.0,.3,-1)),(4,'',P(1440,140,.42,(-20,-50),(-60,-30),(70,0),(-80,0),-40,.0,.3,-1)),(11,'out',P(1380,410,.52,(20,30),(-40,50),(30,330),(-70,300),20,.1,.5,-1)),(18,'',P(1366,450,.16,(-20,104),(-40,90),(40,320),(-70,350),118,.2,.7,-1)),(25,'in2',P(1330,330,.48,(72,42),(60,64),(10,210),(-120,270),-50,.1,1.,-1)),
 (30,'lin',P(1324,320,.52,(72,38),(60,60),(6,200),(-122,262),-52,.1,1.,-1)),(37,'out',P(1420,380,-.30,(60,60),(-50,60),(70,300),(-10,250),60,.0,.5,-1)),(42,'in',P(1486,190,.20,(50,-20),(-50,-10),(76,0),(-90,0),10,.0,.3,-1))])
V3A=kk([(0,'',P(1470,214,-.04,(88,8),(50,10),(64,0),(-80,0),2,.0,.4,-1)),(9,'',P(1474,208,-.10,(94,14),(-34,14),(66,0),(-88,0),2,.0,.9,-1)),(12,'lin',P(1474,208,-.11,(95,14),(-40,14),(66,0),(-88,0),2,.0,1.,-1)),(14,'out',P(1482,212,-.14,(92,18),(-70,40),(64,0),(-90,0),6,.0,.4,-1)),(36,'',P(1500,206,-.10,(80,10),(-40,0),(60,0),(-92,0),0,.0,.2,-1))])
V3X=kk([(0,'',P(520,212,.36,(-10,20),(0,0),(80,30),(-90,0),118,.0,.3)),(4,'lin',P(590,214,.36,(-10,20),(0,0),(-60,0),(90,20),120,.0,.3)),(8,'lin',P(660,214,.38,(-14,10),(0,0),(100,40),(-70,0),150,.0,.4)),(12,'lin',P(730,206,.20,(-40,-20),(0,0),(84,0),(-96,0),200,.0,.6)),(16,'in2',P(772,214,.10,(96,40),(0,0),(90,0),(-110,0),36,.0,1.)),(20,'lin',P(782,220,.02,(84,72),(0,0),(90,0),(-110,0),62,.0,1.)),
 (26,'out',P(880,330,-.10,(-6,120),(0,0),(90,180),(-60,130),124,.0,.8)),(31,'',P(1010,430,-.04,(-20,124),(0,0),(100,280),(-70,250),140,.1,1.2)),(36,'in',P(1130,400,.30,(50,110),(0,0),(100,250),(-80,250),80,.1,1.5))])
def state(f,a):
    n,l,t0,t1=shot(f); A0=ACT[n][a]; k,s=A0['k'],A0['s']; br=math.sin(f*.16+a*1.3)*2
    if n=='W':
        if k=='fk': p=KF(586)
        elif k=='ik': p=KI(1334)
        else: p=IDLE[k](A0['x0'],s)
        p[1]+=br; p[4]+=br; return p
    if n=='K1': p=interp(kk([(0,'',KF(586)),(13,'',KF(586)),(21,'out',P(586,264,-.08,(100,34),(-20,-60),(50,0),(-66,0),80,.10,.7)),(28,'',P(586,266,-.09,(102,40),(-20,-60),(50,0),(-66,0),82,.10,.9))]),l); p[1]+=br; return p
    if n=='K2': p=interp(kk([(0,'',KI(1334)),(11,'',KI(1334)),(18,'out',P(1334,262,.05,(98,20),(-40,-50),(56,0),(-70,0),14,.12,1.2,-1)),(26,'',P(1334,260,.09,(100,16),(-40,-50),(56,0),(-70,0),9,.10,1.6,-1))]),l); p[1]+=br; return p
    if n=='R':
        i={'hammer':0,'shield':0,'spear':1,'twin':1,'axe':2,'archer':2}[k]; x=(452-i*215+l*13.2) if s>0 else (1468+i*215-l*13.2); sw={'hammer':128,'shield':70,'spear':14,'twin':150,'axe':112,'archer':20}[k]
        return runw(x,s,l*.63+a*1.1,sw,.36,{'hammer':(-20,40),'shield':(70,6),'spear':(20,20),'twin':(-30,40),'axe':(0,36),'archer':(50,20)}[k])
    KY={'V1':(V1H,V1S),'V2':(V2S,V2T),'V3':(V3A,V3X)}[n][a]; p=interp(KY,l)
    hold={'V1':(14,19),'V2':(25,30),'V3':(16,19)}[n]
    if hold[0]<=l<=hold[1]: p[3]+=math.sin(f*7.9)*1.6; p[4]+=math.cos(f*9.1)*1.4
    return p
IMP=((138,20),(146,16),(191,20),(224,14),(45,2.5),(72,2.5),(159,8))
def cam(f):
    n,l,a,b=shot(f); u=l/max(1,b-a); e=u*u*(3-2*u); hs=lambda k,s:s*(math.sin(f*.21*k+k)*.6+math.sin(f*.37*k)*.4); L=lambda x,xs,ys:float(np.interp(x,xs,ys))
    if n=='W': c=(960+hs(1,2),612+10*e,1.0+.13*e)
    if n=='K1': c=(608+hs(1,1.2),L(l,[0,12,28],[444,440,424]),3.05-.95*(max(0,l-10)/18)**.8)
    if n=='K2': c=(1302+hs(1,1.2),L(l,[0,10,26],[430,430,446]),3.0-.95*(max(0,l-9)/17)**.8)
    if n=='R': c=(960+hs(1.6,6),620-14*e+hs(2.2,4),1.10+.30*e**1.5)
    if n=='V1': c=(L(l,[0,10,14,19,30,42],[500,500,545,556,430,390])+hs(1.3,3),L(l,[0,10,14,19,42],[620,560,590,585,640]),L(l,[0,8,14,19,28,42],[1.22,1.26,1.50,1.66,1.28,1.34]))
    if n=='V2': c=(L(l,[0,8,18,25,30,42],[1220,1250,1240,1215,1205,1270])+hs(1.3,3),L(l,[0,8,18,25,30,42],[630,600,480,500,498,590]),L(l,[0,8,18,25,30,42],[1.20,1.30,1.22,1.46,1.62,1.20]))
    if n=='V3': c=(L(l,[0,9,12,16,20,28,36],[1330,1300,1240,870,880,960,1080])+hs(1.3,3),L(l,[0,12,16,20,28,36],[590,585,585,580,480,450]),L(l,[0,9,12,16,20,28,36],[1.55,1.72,1.40,1.55,1.72,1.18,1.30]))
    for t,m in IMP:
        if 0<=f-t<12: d=m*math.exp(-(f-t)/3.2)*min(1,(f-t)/.45); c=(c[0]+d*math.sin((f-t)*2.6+1),c[1]+d*math.cos((f-t)*3.1),c[2]*(1+d*.0016))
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
mat('rw',(.50,.035,.02),.20,.9,wear=.6,clear=.7); mat('bw',(.03,.13,.50),.18,.9,wear=.5,clear=.8); mat('rb',(.13,.075,.065),.34,.9,wear=.8); mat('bb',(.09,.13,.24),.30,.9,wear=.7); mat('gold',(.85,.50,.14),.20,1,wear=.6); mat('plume',(.62,.03,.02),.75,0,wear=.2); mat('leath',(.10,.05,.03),.6,.1,wear=.7); mat('edge',(.9,.9,.94),.08,1,wear=.2)
MT=np.array(ML,np.float32); MT0=MT.copy()
BK={'hammer':1.42,'shield':1.34,'axe':1.18,'spear':.98,'twin':.92,'archer':.95}
def JJ(f,a):
    n,l,t0,t1=shot(f); A0=ACT[n][a]; k,s=A0['k'],A0['s']; J=solve(state(f,a),s>0); J['k']=k; J['f']=f; J['n']=n; J['l']=l
    if k in('fk','ik'): return J
    w,d=J['wN'],J['d']; at=lambda q:(w[0]+d[0]*q,w[1]+d[1]*q)
    if k in('hammer','spear','axe'): g=at({'hammer':-62,'spear':-84,'axe':-56}[k]); J['eF'],J['wF']=ik(J['sh'],g,UA,FA,s)
    r={'hammer':(128,186),'spear':(168,250),'axe':(80,150),'twin':(20,175),'shield':(-40,40),'archer':(0,10)}[k]; J['base'],J['tip']=at(r[0]),at(r[1])
    if k=='archer':
        J['nock']=n!='V3' or l<12
        if n=='V3' and 12<=l<16.2: u=(l-12)/4.2; J['arrow']=(1330-u*(1330-905),J['wN'][1]+4+u*6)
        if 'arrow' in J: q=J['arrow']; J['base'],J['tip']=(q[0]+80,q[1]),(q[0]-10,q[1])
    return J
def rig2(J):
    k=J['k']; s=J['s']; red=s>0
    if k=='fk' or k=='ik': return rig(J,red)
    f=BK[k]; B,A,D,T_=('rb','rw','fd','gold') if red else ('bb','bw','id','ia'); P=[]; lp=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(len(a)))
    def limb(a,b,c,r0,r1,r2,z0,z1,z2,leg):
        r0,r1,r2=r0*f,r1*f,r2*f; a,b,c=(*a,z0),(*b,z1),(*c,z2); P.extend([cap(a,b,r0,r1,B,5.),cap(b,c,r1,r2,B,5.),cap(lp(b,c,.22),lp(b,c,.84),r1*1.24,r2*1.24,A,3.),cap(lp(b,c,.84),lp(b,c,.88),r2*1.36,r2*1.36,T_),cap((b[0],b[1],b[2]+3),(b[0]+s*2,b[1],b[2]+6),r1*1.12,r1*1.02,T_,2.)])
    def foot(a,q,z):
        an=math.atan2(a[1]-q[1],a[0]-q[0]); P.append(cap((*a,z),(a[0]+s*30,a[1]+4+max(0,-math.cos(an)*s)*18,z+3),13*f,10*f,D,6.))
    limb(J['hip'],J['kF'],J['aF'],14,12,10,-14,-20,-22,1); foot(J['aF'],J['kF'],-24); limb(J['sh'],J['eF'],J['wF'],11,10,8.6,-26,-36,-14 if k!='shield' else -30,0); wf=(*J['wF'],-14); P.append(cap(wf,(wf[0]+2,wf[1],wf[2]+2),13*f**.5,12*f**.5,D,3.))
    hip,ch=(*J['hip'],0),(*J['ch'],0); P+=[cap(hip,ch,14*f,19*f,B,10.),cap(ch,lp(ch,(*J['hd'],0),.5),12,9.5,B,8.)]; a=J['le']*s; m=lp(hip,ch,.78)
    P+=[sh(2,A,(m[0],m[1],5),rot(0,.18*s,a),(23*f,30,19*f,12),8.),sh(2,T_,(m[0]+s*3,m[1]-2,5+17*f),rot(0,.28*s,a),(4,24,6,3),2.),sh(2,T_,(m[0]+s*3,m[1]-10,5+17*f),rot(0,.28*s,a),(17*f,4,6,3),2.)]
    q=lp(hip,ch,.07); P+=[cap((q[0]-6,q[1],3),(q[0]+6,q[1],4),17.5*f,17.5*f,'leath',2.),sh(3,T_,(q[0]+s*6,q[1],18*f),rot(0,.3*s,a),(10,5,0))]
    limb(J['hip'],J['kN'],J['aN'],15,12.5,10.5,14,24,22,1); foot(J['aN'],J['kN'],24)
    hx,hy=J['hd']; q=J['hq']*s*.8; c_,s_=math.cos(q),math.sin(q); T=lambda x,y,z:(hx+x*c_-y*s_,hy+x*s_+y*c_,z); t=J['f']; P.append(cap((hx,hy,0),(hx+1,hy,0),46,46,B))
    ch_=lambda pts,m,k_=4.:[P.append(cap(T(*p[:3]),T(*r[:3]),p[3],r[3],m,k_)) for p,r in zip(pts,pts[1:])]
    if k not in('twin','archer'): P.append(cap(T(-s*6,-12,0),T(-s*5,-13,0),46.5,46.5,A)); 
    if k=='hammer':
        for sx,zz in((s,18),(-s,-6)): ch_([(sx*30,-30,zz,13),(sx*58,-34,zz,12),(sx*76,-56,zz,9),(sx*74,-84,zz,3)],'gold')
        P.append(sh(2,'gold',T(s*4,-24,30),rot(0,.2*s,q),(6,34,22,4)))
    if k=='spear':
        w=math.sin(t*.5)*6; ch_([(s*8,-52,0,10),(-s*10,-74,0,15),(-s*40,-84,0,17),(-s*74,-72+w,0,15),(-s*104,-46+w*2,0,8),(-s*122,-18+w*3,0,3)],'plume',10.); P.append(cap(T(s*20,-46,10),T(-s*30,-48,10),6,6,'gold'))
    if k=='axe':
        for i,(ax,hh) in enumerate(((26,30),(8,44),(-14,48),(-34,38),(-48,24))): an=q+(-s*0+(ax*-.016)*-1)*1.; c0=T(s*ax,-46+abs(ax-0)*.42,6); an=q+s*ax*.020; P.append(sh(4,'edge',(c0[0]+math.sin(an)*hh*.5,c0[1]-math.cos(an)*hh*.5,6),rot(0,.4,math.pi+an),(9,hh*.7,7,hh)))
        for dx in(-16,14): c0=(J['sh'][0]+s*dx,J['sh'][1]-10); P.append(cap((*c0,34),(c0[0]-s*10+dx*.4,c0[1]-34,38),10,1.5,'edge',3.))
    if k=='shield':
        for ax,hh,tl in((-20,44,-.3),(0,66,-.05),(20,40,.25)): an=q+tl; c0=T(ax,-46,8); P.append(sh(4,'ic',(c0[0]+math.sin(an)*hh*.45,c0[1]-math.cos(an)*hh*.45,8),rot(0,.5,math.pi+an),(10,hh*.6,8,hh*.8)))
        P.append(cap(T(s*40,-18,16),T(-s*40,-20,16),7,7,'ia'))
    if k=='twin':
        n=14
        for i in range(n): a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; g=lambda z:T(math.cos(z)*44,-17,math.sin(z)*44); P.append(cap(g(a0),g(a1),8,8,'bw',2.))
        for o in(0,1): w=math.sin(t*.55+o)*9; ch_([(-s*42,-16+o*5,-4-o*8,7),(-s*72,-22+w*.5+o*8,-6,7),(-s*104,-14+w+o*14,-6,6),(-s*138,-18+w*1.7+o*18,-6,3)],'bw')
    if k=='archer':
        P.append(cap(T(-s*8,-8,-2),T(-s*22,-24,-4),50,34,'bw',8.)); P.append(cap(T(-s*22,-24,-4),T(-s*60,14,-6),34,7,'bw',10.)); P.append(cap((J['ch'][0]-s*8,J['ch'][1]+6,-20),(J['ch'][0]-s*34,J['ch'][1]-54,-26),13,14,'leath'))
        for i in(-1,0,1): b0=(J['ch'][0]-s*36+i*7,J['ch'][1]-58); P.append(cap((*b0,-26),(b0[0]-s*8,b0[1]-24,-26),2.6,2.6,'ic'))
    e='eyef' if red else 'eyei'
    for x0,y0,x1,y1 in((s*41,2,s*22,-4),(s*8,-1,s*1,-5)): z=lambda x,y:math.sqrt(max(1,45.6**2-x*x-y*y)); P.append(cap(T(x0,y0,z(x0,y0)-.6),T(x1,y1,z(x1,y1)-.6),4.4,5.0,e))
    limb(J['sh'],J['eN'],J['wN'],12,10.5,9,26,38,36,0); P+=[cap((J['sh'][0]-s*4,J['sh'][1]-4,30),(J['sh'][0]+s*12,J['sh'][1]+4,40),18*f,14*f,A,6.),cap((J['sh'][0]+s*2,J['sh'][1]-10*f,40),(J['sh'][0]+s*13,J['sh'][1]-1,48),7,7,T_,2.)]
    w=J['wN']; d=J['d']; z=40; a=math.atan2(d[1],d[0])-math.pi/2; at=lambda q,zz=40:(w[0]+d[0]*q,w[1]+d[1]*q,zz); pp=lambda q,r,zz=40:(w[0]+d[0]*q-d[1]*r,w[1]+d[1]*q+d[0]*r,zz); P.append(cap(at(-4),at(6),14*f**.5,13*f**.5,D,4.))
    if k=='hammer': P+=[cap(at(-84),at(150),6.5,6.5,'leath'),cap(at(-88),at(-90),11,11,'gold'),sh(2,'fh',at(158),rot(0,.25,a),(62,31,30,8)),cap(pp(158,-60),pp(158,-66),25,25,'fbl'),cap(pp(158,60),pp(158,66),25,25,'fbl'),sh(2,'gold',at(158),rot(0,.25,a),(20,34,33,5)),cap(at(120),at(128),12,12,'gold')]
    if k=='spear': P+=[cap(at(-120),at(172),5,5,'leath'),cap(at(-122),at(-124),8,8,'gold'),cap(at(160),at(172),10,8,'gold'),sh(4,'fbl',at(212),rot(0,.3,a),(17,46,7,62)),cap(at(150),(at(130)[0]-s*14,at(130)[1]+18,40),9,4,'plume')]
    if k=='axe':
        P+=[cap(at(-74),at(140),6,6,'leath'),cap(at(-76),at(-78),10,10,'gold'),sh(2,'gold',at(112),rot(0,.2,a),(16,17,12,4)),cap(at(140),at(168),7,1.5,'edge')]
        for q in(-1,1): P+=[sh(4,'edge',pp(112,q*34),rot(0,0,a+q*math.pi/2*-1),(44,30,8,300)),cap(pp(150,q*56),pp(74,q*56),4.2,4.2,'fbl'),cap(pp(112,q*62),pp(112,q*63),7,7,'fbl')]
    if k=='shield':
        c0=(w[0]+s*20,w[1]+6,58); Q=rot(0,-.80*s,J['le']*s*.35); P+=[sh(2,'ia',c0,Q,(62,112,9,7)),sh(2,'ibl',(c0[0]+s*4,c0[1],c0[2]+6),Q,(51,100,9,6)),sh(4,'bw',(c0[0]+s*9,c0[1],c0[2]+12),Q,(24,60,8,44)),sh(3,'ia',(c0[0]+s*10,c0[1]-14,c0[2]+16),Q,(17,8,0))]
        d2=d; w2=J['wF']; g=lambda q:(w2[0]+d2[0]*q,w2[1]+d2[1]*q,-14); P+=[cap(g(-22),g(96),5.5,5.5,'leath'),cap(g(108),g(109),23,23,'ia')]+[cap(g(108),(g(108)[0]+math.cos(i)*36,g(108)[1]+math.sin(i)*36,-14),9,1.5,'ic') for i in np.arange(0,6.2,.785)]
    if k=='twin':
        for w2,zz,o in((J['wN'],40,0),(J['wF'],-14,.35)): a2=math.atan2(-d[1],d[0]*s)+o; dd=(s*math.cos(a2),-math.sin(a2)); r_=math.atan2(dd[1],dd[0])-math.pi/2; g=lambda q:(w2[0]+dd[0]*q,w2[1]+dd[1]*q,zz); P+=[cap(g(-26),g(16),5,5,'leath'),sh(3,'ia',g(18),[1,0,0,0,0,1,0,-1,0] if 0 else rot(0,0,r_),(13,6,0)),sh(4,'ibl',g(18+80),rot(0,.32,r_),(11,82,5.5,60))]
    if k=='archer':
        pt=lambda t_:pp(8-t_*t_*52,t_*118); ts=np.linspace(-1,1,13)
        for t0,t1 in zip(ts,ts[1:]): P.append(cap(pt(t0),pt(t1),4+5*(1-abs(t0)),4+5*(1-abs(t1)),'ia' if abs(t0+t1)>.35 else 'bw',2.))
        for t0 in(-1,1): P.append(cap(pt(t0),(pt(t0)[0]-d[0]*6,pt(t0)[1]-t0*0-d[1]*6,40),8,2,'ic'))
        n_=(*J['wF'],34) if J['nock'] else pp(-44,0); P+=[cap(pt(-1),n_,1.3,1.3,'edge'),cap(n_,pt(1),1.3,1.3,'edge')]
        if J['nock']: P+=[cap(n_,(n_[0]+d[0]*150,n_[1]+d[1]*150,40),2.6,2.6,'edge'),sh(4,'ibl',(n_[0]+d[0]*166,n_[1]+d[1]*166,40),rot(0,.3,a),(10,22,6,32))]
        if 'arrow' in J: x,y=J['arrow']; P+=[cap((x+130,y,40),(x,y,40),3,3,'edge'),sh(4,'ibl',(x-16,y,40),rot(0,.3,math.pi/2),(13,28,7,40)),cap((x+130,y,40),(x+112,y,40),8,2,'ic')]
    return P
def acam(c,A0):
    if A0['sc']==1 and not A0['dy']: return c
    q=A0['sc']; return (A0['x0']-(A0['x0']-c[0])/q,GY-(GY+A0['dy']-c[1])/q,c[2]*q)
def sim():
    if os.path.exists('capes_pre2.pkl') and os.path.getmtime('capes_pre2.pkl')>os.path.getmtime('scene_pre2.py'): return pickle.load(open('capes_pre2.pkl','rb'))
    out={}; rng=np.random.RandomState(2)
    for (a,b,n) in SHOT:
        for w,A0 in enumerate(ACT[n]):
            if not A0['cape']: continue
            sg=A0['s']; pos=None; out[(n,w)]=np.zeros((b-a+2,CL,CW,3),np.float32)
            for f in np.arange(a-22,b+(1 if b==N else 0)):
                for sub in range(8):
                    ff=max(a,f+sub/8) if f>=a else a; ff=min(ff,b-1e-3); J=JJ(ff,w); sx,sy=J['sh']; back=-sg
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
                if f>=a: out[(n,w)][int(f)-a]=pos; out[(n,w)][int(f)-a+1]=pos
    pickle.dump(out,open('capes_pre2.pkl','wb')); return out
def upcloth(g,k=4):
    H_,W_=(CL-1)*k+1,(CW-1)*k+1; my,mx=np.mgrid[0:H_,0:W_].astype(np.float32)/k; q=cv2.copyMakeBorder(g.astype(np.float32),2,2,2,2,cv2.BORDER_REFLECT_101); 
    # linear extrapolated border for a clean hem
    q[2:-2,1]=2*g[:,0]-g[:,1]; q[2:-2,0]=3*g[:,0]-2*g[:,1]; q[2:-2,-2]=2*g[:,-1]-g[:,-2]; q[2:-2,-1]=3*g[:,-1]-2*g[:,-2]; q[1]=2*q[2]-q[3]; q[0]=3*q[2]-2*q[3]; q[-2]=2*q[-3]-q[-4]; q[-1]=3*q[-3]-2*q[-4]
    return cv2.remap(q,mx+2,my+2,cv2.INTER_CUBIC)
UPK=4; UH,UW=(CL-1)*UPK+1,(CW-1)*UPK+1; UVG=np.stack(np.meshgrid(np.linspace(0,1,UW),np.linspace(0,1,UH)),-1).astype(np.float32).reshape(-1,2).copy(); ii=np.arange((UH-1)*UW).reshape(UH-1,UW)[:,:-1].ravel(); TRI=np.stack([ii,ii+1,ii+UW,ii+1,ii+UW+1,ii+UW],-1).reshape(-1,3).astype(np.int32).copy()
