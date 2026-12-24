import ctypes, numpy as np, cv2, math, random, time, sys, skia
W,H=1080,1920; S=2; FY=1500
lib=ctypes.CDLL('./metal.so'); fp=ctypes.POINTER(ctypes.c_float)
lib.render.argtypes=[fp,ctypes.c_int,fp,fp,ctypes.c_int]+[ctypes.c_int]*5+[ctypes.c_float,fp,fp,ctypes.c_int]
RED,SIL,GUN,DGUN,BRASS,IRON,EYE_R,EYE_B,BLADE,RDARK,COPPER=range(11)
#        r    g    b   rough emis coat ao
M=np.array([[.86,.035,.06,.10,0,1,1],[.90,.92,.96,.06,0,.8,1],[.47,.55,.67,.13,0,.9,1],[.17,.20,.27,.18,0,.9,1],
 [.95,.66,.22,.16,0,.7,1],[.50,.51,.54,.26,0,.6,1],[1.0,.85,.35,.2,1,0,0],[.35,.85,1.0,.2,1,0,0],[.80,.85,.92,.05,0,1,1],
 [.42,.02,.04,.16,0,.9,1],[.88,.42,.24,.2,0,.7,1]],np.float32)
def cap(a,b,ra,rb,m,k=0.): return [0,m,k,*a,*b,ra,rb]+[0]*13
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return (np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])@np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]])).ravel().tolist()
def sh(t,m,c,R,dims,k=0.): d=list(dims)+[0]*(9-len(dims)); return [t,m,k,*c,*R,*d]
HAND=(512,800,40)
LIGHTS=np.array([[HAND[0]+30,HAND[1]-10,230,.62,.05,.12,170],[925,1490,120,1.5,.75,.2,130]],np.float32)
def layer(prims,bbox,zmax=170,ss_=S,lights=LIGHTS):
    P=np.array([p[:24]+[0]*(24-len(p)) for p in prims],np.float32)
    x0,y0,x1,y1=max(0,int(bbox[0])),max(0,int(bbox[1])),min(W,int(bbox[2])),min(H,int(bbox[3]))
    out=np.zeros((H*ss_,W*ss_,4),np.float32); zb=np.zeros((H*ss_,W*ss_),np.float32)
    if x1<=x0 or y1<=y0: return cv2.resize(out,(W,H))
    lib.render(P.ctypes.data_as(fp),len(P),M.ctypes.data_as(fp),lights.ctypes.data_as(fp),len(lights),x0,y0,x1,y1,ss_,zmax,out.ctypes.data_as(fp),zb.ctypes.data_as(fp),W*ss_)
    return cv2.resize(out,(W,H),interpolation=cv2.INTER_AREA)  # premultiplied (bg 0)
def limb(a,b,c,r0,r1,r2,m,tip,z,glove=.52,gr=1.22):
    a,b,c=[(*p,z) if len(p)==2 else p for p in (a,b,c)]
    lp=lambda p,q,t:tuple(p[i]+(q[i]-p[i])*t for i in range(3))
    g=lp(b,c,glove)
    out=[cap(a,b,r0,r1,m,7.),cap(b,g,r1,r1*.93,m,7.)]
    out+=[cap(lp(b,c,glove+.01),lp(b,c,glove+.03),r1*1.13,r1*1.13,DGUN if m!=GUN else BRASS)]
    out+=[cap(lp(b,c,glove+.12),c,r1*1.02,r2*gr,tip,5.)]
    return out
SL=.74
def slim(P,keep=60):
    for p in P:
        if p[0]==0 and p[9]<keep: p[9]*=SL; p[10]*=SL
    return P
def magnet_fighter():
    zf,zn=-46,42
    hip=(214,1120,0); ch=(158,905,0); hd=(146,742,0)
    P=[]
    P+=limb((150,893),(36,1010),(8,868),34,31,37,RED,SIL,zf)
    P+=limb((206,1126),(92,1290),(14,1450),42,37,38,RED,SIL,zf)
    P+=[cap((16,1466,zf),(74,1472,zf),31,25,SIL,8.)]
    P+=[cap(hip,ch,44,60,RED,16.),cap(ch,(150,818,0),40,30,RED,16.)]
    P+=[cap((130,898,-6),(196,884,10),42,42,RED,22.)]
    P+=[cap(hd,(hd[0]+1,hd[1],0),94,94,RED,0.)]
    P+=[cap((210,1120,18),(360,1226,zn),44,39,RED,14.)]
    P+=limb((352,1220),(362,1230),(398,1450),39,38,39,RED,SIL,zn,glove=.45)
    P+=[cap((400,1467,zn),(462,1472,zn),31,25,SIL,8.)]
    P+=limb((180,892),(326,886),(430,810),36,32,36,RED,SIL,zn+12)
    h=(446,798,zn+14)
    P+=[cap(h,(h[0]+8,h[1],h[2]),38,36,SIL,8.)]
    for a,l in((-1.15,58),(-.55,74),(-.10,78),(.36,70),(1.05,54)):
        e=(h[0]+math.cos(a)*l*1.05,h[1]+math.sin(a)*l*1.05,h[2]+6); P.append(cap(h,e,19,12.5,SIL,7.))
    ex,ey=hd[0]+50,hd[1]+2
    P+=[cap((ex-40,ey-19,76),(ex+26,ey+6,68),11,7,EYE_R)]
    # horseshoe emblem on chest
    P+=[sh(6,SIL,(182,1000,44),rot(0,.0,-math.pi/2),(20,8,9,26))]
    for p in P:
        if p[0]==0 and p[1] in(EYE_R,): p[9]/=SL;p[10]/=SL
    P=slim(P)
    for p in P:
        if p[0]==0: p[3]+=58;p[6]+=58
        else: p[3]+=58
    return P,(0,600,640,1520)
def steel_fighter():
    zf,zn=-46,40; P=[]
    hp=(712,905,0); ch=(850,985,0); hd=(884,858,0)
    P+=limb((704,890),(610,800),(640,655),40,36,37,GUN,DGUN,zf,glove=.5)     # far leg up
    P+=limb((846,985),(806,1115),(905,1212),33,30,33,GUN,DGUN,zf+6)
    P+=[cap(hp,ch,42,56,GUN,16.),cap(ch,(866,925,0),38,29,GUN,16.)]
    P+=[cap(hd,(hd[0]+1,hd[1],0),88,88,GUN,0.)]
    P+=limb((712,918),(640,1010),(572,905),42,37,38,GUN,DGUN,zn,glove=.48)
    P+=limb((850,1000),(962,1085),(934,1205),35,32,35,GUN,DGUN,zn+4)
    # fists on hilt
    P+=[cap((908,1216,-8),(950,1210,34),31,33,DGUN,10.)]
    ex,ey=hd[0]-48,hd[1]+2
    P+=[cap((ex-26,ey+8,66),(ex+36,ey-20,76),6,9,EYE_B)]
    # chest plate rivets
    for x,y in((782,934),(820,955)): P.append(cap((x,y,50),(x,y,56),6,6,BRASS))
    # sword: grip, guard, pommel, blade
    a=.045
    P+=[cap((922,1130,12),(927,1262,12),15,15,DGUN),cap((921,1118,12),(921,1119,12),23,23,BRASS)]
    P+=[sh(2,BRASS,(928,1268,12),rot(0,0,a*-1),(74,13,20,9))]
    P+=[sh(4,BLADE,(934,1420,12),rot(0,0,-a),(33,150,13,60))]
    for p in P:
        if p[0]==0 and p[1]==EYE_B: p[9]/=SL;p[10]/=SL
    return slim(P),(430,560,1080,1500)
