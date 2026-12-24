import ctypes, numpy as np, cv2, math, random, os, pickle, sys, time, skia, glob
fp=ctypes.POINTER(ctypes.c_float); LIB=ctypes.CDLL('/home/claude/studio/usb2/s2/duel2.so'); F=lambda a:a.ctypes.data_as(fp)
LIB.duel.argtypes=[fp,ctypes.c_int,fp,fp]+[ctypes.c_int]*7+[ctypes.c_float]*3+[fp,fp,ctypes.c_float,ctypes.c_int]
LIB.lava.argtypes=[fp,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*8+[fp,ctypes.c_int]; LIB.settime.argtypes=[ctypes.c_float]; LIB.sethot.argtypes=[ctypes.c_float]; LIB.setworldp.argtypes=[ctypes.c_int,ctypes.c_float]; LIB.setpano.argtypes=[fp]*6+[ctypes.c_float]*6
W,H=1080,1920; R=math.radians
# ---- studio environment for the metal
def pano():
    az=(np.arange(512)+.5)/512*2*np.pi-np.pi; el=np.pi/2-(np.arange(256)+.5)/256*np.pi; AZ,EL=np.meshgrid(az,el); p=np.zeros((256,512,3),np.float32)
    up=np.sin(EL); base=np.interp(up,[-1,-.25,-.04,.03,.25,1],[.62,.42,.10,.16,.62,1.05]); p[:]=base[...,None]; warm=np.clip(-up*2.2,0,1)[...,None]; p=p*(1-warm)+warm*np.array([.80,.82,.86])*base[...,None]*1.15
    d=lambda a0:np.abs(np.angle(np.exp(1j*(AZ-a0))))
    def box(a0,e0,wa,we,v,s=.05): global_=1/(1+np.exp((d(a0)-wa)/s))/(1+np.exp((np.abs(EL-e0)-we)/s)); return (global_*v)[...,None]
    p=p+box(np.pi-.75,.72,.42,.30,4.2)+box(-np.pi+.95,.45,.12,.55,3.4,.03)+box(.0,.55,.9,.22,1.6)+box(-1.75,.35,.16,.5,1.6,.04)+box(1.9,.3,.10,.5,1.4,.04); p=p*(1-.0)
    return p.astype(np.float32)
P0=pano(); MIPS=[np.ascontiguousarray(P0)]
for s in(3,8,18,38,70):
    q=np.concatenate([P0]*3,1); q=cv2.GaussianBlur(cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),(0,0),s/2,borderType=cv2.BORDER_REPLICATE); MIPS.append(np.ascontiguousarray(cv2.resize(q,(1536,256))[:,512:1024].astype(np.float32)))
L_=np.array([-.45,-.62,.64]); L_/=np.linalg.norm(L_); LIB.setpano(*[F(m) for m in MIPS],*[float(x) for x in L_],1.9,1.8,1.7)
ML=[];MI={}
def mat(n,c,rough,metal=1,emis=0,ao=1,pat=0,sc=1,wear=.2,clear=0): MI[n]=len(ML); ML.append([*c,rough,emis,metal,ao,pat,sc,1,wear,clear])
mat('fb',(.86,.075,.015),.17,.72,wear=.05,clear=1.); mat('fh',(.95,.22,.01),.22,.4,pat=6,sc=1.2,clear=.4); mat('fg',(1.,.50,.05),.16,.85,wear=.05,clear=1.)
mat('ib',(.16,.50,.95),.07,.70,pat=3,sc=.72,clear=1.,wear=0); mat('ig',(.55,.82,1.),.05,.5,pat=3,sc=1.,clear=1.,wear=0); mat('ic',(.27,.66,1.),.04,.35,pat=3,sc=1.3,wear=0,clear=1.)
mat('eb',(.58,.37,.21),.62,.12,pat=4,sc=1.5,wear=.1); mat('eg',(.20,.50,.08),.35,.35,wear=.2,clear=.5); mat('leaf',(.30,.70,.10),.4,.0,wear=0,clear=.4)
mat('wb',(.86,.95,.93),.12,.55,wear=.02,clear=1.); mat('wg',(.02,.62,.52),.14,.75,wear=.05,clear=1.); mat('sil',(.90,.92,.96),.08,1,wear=.1); mat('gold',(1.,.66,.18),.12,1,wear=.1,clear=.5)
mat('rock',(.36,.31,.285),.72,.05,pat=4,sc=.80,wear=.1); mat('rockr',(.42,.29,.24),.75,.05,pat=4,sc=.9,wear=.1); mat('floe',(.36,.70,1.),.05,.35,pat=3,sc=.42,wear=0,clear=1.); mat('blk',(.05,.045,.05),.45,.3,pat=4,sc=1.,wear=.1)
mat('ey',(2.2,1.7,.7),.3,0,emis=1,wear=0,ao=0); mat('eyi',(.6,1.6,2.4),.3,0,emis=1,wear=0,ao=0); mat('eyw',(.0,.16,.17),.3,0,emis=1,wear=0,ao=0); mat('lv',(1.,.4,.04),.2,.1,pat=6,sc=1.6,clear=.5)
MT=np.array(ML,np.float32)
def cap(a,b,ra,rb,m,k=0.): return [0,MI[m],k,*a,*b,ra,rb]+[0]*13
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return (np.array([[cz,sz,0],[-sz,cz,0],[0,0,1]])@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]])@np.array([[1,0,0],[0,cx,sx],[0,-sx,cx]])).ravel().tolist()
def sh(t,m,c,Q,dims,k=0.): d=list(dims)+[0]*(9-len(dims)); return [t,MI[m],k,*c,*Q,*d]
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy)+1e-6; m=(l1+l2)*.997
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); d=m
    d=max(d,abs(l1-l2)+1); c=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); an=math.atan2(b[1]-a[1],b[0]-a[0])+bend*math.acos(c); return (a[0]+math.cos(an)*l1,a[1]+math.sin(an)*l1),b
def toscr(P,c,W_=W,H_=H):
    Q=np.array([p[:24]+[0]*(24-len(p)) for p in P],np.float32); z=c[2]; m=Q[:,0]==0; Q[:,3]=(Q[:,3]-c[0])*z+W_/2; Q[:,4]=(Q[:,4]-c[1])*z+H_/2; Q[:,5]*=z; Q[:,2]*=z; Q[m,6]=(Q[m,6]-c[0])*z+W_/2; Q[m,7]=(Q[m,7]-c[1])*z+H_/2; Q[m,8]*=z; Q[m,9:11]*=z
    t=Q[:,0]; Q[np.isin(t,[4,5,6]),15:19]*=z; q=t==2; Q[q,15:19]*=z; q=t==3; Q[q,15:18]*=z; return np.ascontiguousarray(Q)
def draw(P,c,lights,out,wt=1.,jx=.5,jy=.5,zmax=110,shadow=1,W_=W,H_=H):
    Q=toscr(P,c,W_,H_); m=Q[:,0]==0; r=np.where(m,np.maximum(Q[:,9],Q[:,10]),np.abs(Q[:,15:19]).max(1)*1.6)+6; x0=np.minimum(Q[:,3],np.where(m,Q[:,6],1e9))-r; x1=np.maximum(Q[:,3],np.where(m,Q[:,6],-1e9))+r; y0=np.minimum(Q[:,4],np.where(m,Q[:,7],1e9))-r; y1=np.maximum(Q[:,4],np.where(m,Q[:,7],-1e9))+r
    L=np.array([[(l[0]-c[0])*c[2]+W_/2,(l[1]-c[1])*c[2]+H_/2,l[2]*c[2],*l[3:6],l[6]*c[2]] for l in lights]+[[0]*7],np.float32); zb=np.zeros((H_,W_),np.float32)
    LIB.duel(F(Q),len(Q),F(MT),F(L),len(lights),W_,H_,int(x0.min()),int(y0.min()),int(x1.max())+1,int(y1.max())+1,jx,jy,float(zmax*c[2]),F(out),F(zb),wt,shadow)
TH,SH_,TOR,UA,FA=88.,88.,96.,62.,62.
def solve(p):
    """p: x,y(ground), s, h,lean,hNx,hNy,hFx,hFy,fNx,fNh,fFx,fFh,head,rot,openN,openF,aimN,aimF"""
    x,y,s,h,le,nx,ny,fx,fy,fnx,fnh,ffx,ffh,hd,ro,oN,oF,aN,aF=p; hip=(x,y-h); ch=(x+s*math.sin(le)*TOR,y-h-math.cos(le)*TOR); q=le*.75+hd; head=(ch[0]+s*math.sin(q)*78,ch[1]-math.cos(q)*78); sN=(ch[0]+s*1,ch[1]+4); g=lambda a,b:(sN[0]+s*a,sN[1]-b)
    kN,fN=ik(hip,(x+s*fnx,y-fnh-15),TH,SH_,-s); kF,fF=ik(hip,(x+s*ffx,y-ffh-15),TH,SH_,-s); eN,wN=ik(sN,g(nx,ny),UA,FA,s); eF,wF=ik(sN,g(fx,fy),UA,FA,s)
    J=dict(hip=hip,ch=ch,hd=head,sh=sN,kN=kN,fN=fN,kF=kF,fF=fF,eN=eN,wN=wN,eF=eF,wF=wF)
    if abs(ro)>1e-4:
        c,z=math.cos(ro*s),math.sin(ro*s); o=(x,y-h)
        for k in J: a,b=J[k][0]-o[0],J[k][1]-o[1]; J[k]=(o[0]+a*c-b*z,o[1]+a*z+b*c)
    J.update(s=s,ro=ro*s,q=q*s+ro*s,oN=oN,oF=oF,aN=aN,aF=aF,le=le); return J
def rig(J,who,t,melt=0.):
    s=J['s']; B,G_=dict(F=('fb','fg'),I=('ib','ig'),E=('eb','eg'),W=('wb','wg'))[who]; BD={'F':'gold','I':'sil','E':'gold','W':'sil'}[who]; P=[]; f={'E':1.13,'W':.92}.get(who,1.); lp=lambda a,b,u:tuple(a[i]+(b[i]-a[i])*u for i in range(len(a)))
    def limb(a,b,c,r0,r1,r2,z,arm):
        a,b,c=(*a,z),(*b,z),(*c,z); r0*=f;r1*=f;r2*=f; g=lp(b,c,.50); P.extend([cap(a,b,r0,r1,B,7.),cap(b,g,r1,r1*.95,B,7.),cap(lp(b,c,.50),lp(b,c,.55),r1*1.26,r1*1.26,BD,1.5),cap(lp(b,c,.64),c,r1*1.10,r2,G_,3.)]); return c
    def hand(c,e,o,aim,z):
        c=(*c,z); r=20*f
        if o<.5: P.append(cap(c,(c[0]+1,c[1],z+2),r*1.08,r*1.08,G_,4.)); return
        a0=(math.atan2(c[1]-e[1],c[0]-e[0]) if aim is None or aim>90 else (aim if s>0 else math.pi-aim)+J['ro']); P.append(cap(c,(c[0]+math.cos(a0)*8,c[1]+math.sin(a0)*8,z+2),r*.92,r*.9,G_,4.))
        for da,l in((-1.10,34),(-.50,46),(-.05,49),(.42,45)): P.append(cap((c[0]+math.cos(a0+da)*8,c[1]+math.sin(a0+da)*8,z+3),(c[0]+math.cos(a0+da)*l*f,c[1]+math.sin(a0+da)*l*f,z+5),9.4*f,6.8*f,G_,3.))
    def foot(a,k,z): an=math.atan2(a[1]-k[1],a[0]-k[0]); ux,uy=math.cos(an),math.sin(an); vx,vy=(uy*s,-ux*s); vx,vy=(uy,-ux) if s>0 else (-uy,ux); tilt=.25; P.append(cap((*a,z),(a[0]+vx*32*f+ux*4,a[1]+vy*32*f+uy*4,z+4),17*f,12.5*f,G_,6.))
    limb(J['sh'],J['eF'],J['wF'],17,15,18,-34,1); hand(J['wF'],J['eF'],J['oF'],J['aF'],-34); limb(J['hip'],J['kF'],J['fF'],22,18.5,18,-24,0); foot(J['fF'],J['kF'],-24)
    hip,ch,hd=(*J['hip'],0),(*J['ch'],0),(*J['hd'],0); P+=[cap(hip,ch,22*f,29*f,B,12.),cap(ch,lp(ch,hd,.5),19*f,14*f,B,10.)]
    # chest emblem and belt
    m=lp(hip,ch,.80); P.append(cap((m[0]+s*8,m[1],27*f),(m[0]+s*8,m[1]+1,28*f),9,9,{'F':'gold','I':'ic','E':'leaf','W':'wg'}[who])); q0=lp(hip,ch,.06); P.append(cap((q0[0]-4,q0[1],2),(q0[0]+4,q0[1],3),24.5*f,24.5*f,BD,2.))
    limb(J['hip'],J['kN'],J['fN'],23,19.5,19,26,0); foot(J['fN'],J['kN'],26)
    hr=58.; P.append(cap(hd,(hd[0]+1,hd[1],0),hr,hr,B)); q=J['q']; c_,s_=math.cos(q),math.sin(q); T=lambda x,y,z:(hd[0]+x*c_-y*s_,hd[1]+x*s_+y*c_,z)
    if who=='I':
        for ax,hh,zz,tl in((-30,44,-6,-.55),(-12,64,8,-.20),(10,72,0,.10),(30,48,8,.48)): an=q+tl; c0=T(ax,-46,zz); P.append(sh(4,'ic',(c0[0]+math.sin(an)*hh*.42,c0[1]-math.cos(an)*hh*.42,zz),rot(0,.6+ax*.02,math.pi+an),(12,hh*.62,10,hh*.8)))
    if who=='E':
        for ax,ay,r in((-22,-44,24),(8,-52,22),(32,-38,18)): P.append(cap(T(ax,ay,6),T(ax+4,ay-2,8),r,r*.9,'eg',7.))
        w=math.sin(t*5)*.12; a=q+w; b0=T(2,-68,8); b1=(b0[0]+math.sin(a)*34,b0[1]-math.cos(a)*34,8); P+=[cap(b0,b1,4.5,3.5,'leaf',2.)]
        for d in(-1,1): P.append(cap(b1,(b1[0]+math.cos(a)*d*20,b1[1]+math.sin(a)*d*20-14,10),5,11,'leaf',4.))
        P.append(cap((J['sh'][0]-s*8,J['sh'][1]-8,26),(J['sh'][0]+s*6,J['sh'][1]-4,30),24,22,'rockr',5.))
    if who=='W':
        pts=[(s*14,-52,8,13),(-s*6,-74,6,12),(s*2,-98,4,10),(s*24,-100,4,7.5),(s*28,-84,4,4)]
        for a,b in zip(pts,pts[1:]): P.append(cap(T(*a[:3]),T(*b[:3]),a[3],b[3],'wg',5.))
    if who=='F':
        for ax,hh,w_,tl in((-26,30,15,-.5),(-4,46,17,-.08),(22,32,14,.42)): an=q+tl+math.sin(t*11+ax)*.10; c0=T(ax,-46,2); P.append(cap(c0,(c0[0]+math.sin(an)*hh,c0[1]-math.cos(an)*hh,2),w_,3.5,'fh',8.))
    e={'F':'ey','I':'eyi','E':'ey','W':'eyw'}[who]
    for x0,y0,x1,y1 in((s*51,3,s*28,-9),(s*12,-9,s*-1,-12)):
        zf=lambda x,y:math.sqrt(max(1,57.6**2-x*x-y*y)); P.append(cap(T(x0,y0,zf(x0,y0)-1),T(x1,y1,zf(x1,y1)-1),5.2,6.4,e))
    limb(J['sh'],J['eN'],J['wN'],18,16,19,42,1); hand(J['wN'],J['eN'],J['oN'],J['aN'],42)
    return P
# ---- sprites
class Spr: pass
KS=.50
def bake(P,x0,y0,x1,y1,res=1.5,lights=(),zmax=150,cut=None):
    w,h=int((x1-x0)*res),int((y1-y0)*res); o=np.zeros((h,w,4),np.float32); c=((x0+x1)/2,(y0+y1)/2,res)
    LIB.setworldp(1,res)
    for jx,jy in((.25,.25),(.75,.75),(.75,.25),(.25,.75)): draw(P,c,list(lights),o,.25,jx,jy,zmax,1,w,h)
    LIB.setworldp(0,1.)
    if cut is not None: yy,xx=np.mgrid[0:h,0:w].astype(np.float32); o*=cut(xx/res+x0,yy/res+y0)[...,None]
    o[...,:3]=np.minimum(o[...,:3],4)*KS; s=Spr(); s.im=ink(o,3.0*res/1.5); s.x0,s.y0,s.res,s.w,s.h=x0,y0,res,w,h; return s
def ink(L,w=3.,col=(.030,.028,.045)):
    k=int(round(w)); a=cv2.GaussianBlur(cv2.dilate((L[...,3]>.4).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1))),(0,0),.8); o=np.dstack([a*col[0],a*col[1],a*col[2],a]).astype(np.float32); return L+o*(1-L[...,3:])
def stamp(bg,s,c,dx=0.,dy=0.,ang=0.,sc=1.,piv=(0.,0.),al=1.,tint=None):
    """sprite in world coordinates, moved by dx,dy and turned by ang about piv"""
    z=c[2]; ca,sa=math.cos(ang)*sc,math.sin(ang)*sc; k=1/s.res
    # px -> world -> rotate about piv -> move -> screen
    A=np.array([[k,0,s.x0-piv[0]],[0,k,s.y0-piv[1]],[0,0,1]]); Rm=np.array([[ca,-sa,piv[0]+dx],[sa,ca,piv[1]+dy],[0,0,1]]); V=np.array([[z,0,W/2-c[0]*z],[0,z,H/2-c[1]*z],[0,0,1]]); M=V@Rm@A
    q=M@np.array([[0,s.w,0,s.w],[0,0,s.h,s.h],[1,1,1,1.]]); x0,x1,y0,y1=max(0,int(q[0].min())-1),min(W,int(q[0].max())+2),max(0,int(q[1].min())-1),min(H,int(q[1].max())+2)
    if x1<=x0 or y1<=y0: return
    M2=M.copy(); M2[0,2]-=x0; M2[1,2]-=y0; d=np.sqrt(abs(np.linalg.det(M[:2,:2]))); im=s.im
    o=cv2.warpAffine(im,M2[:2].astype(np.float32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if d>.55 else cv2.INTER_AREA,borderMode=cv2.BORDER_CONSTANT)
    if tint is not None: o=o.copy(); o[...,:3]*=np.array(tint,np.float32)
    r=bg[y0:y1,x0:x1]; r*=1-np.clip(o[...,3:],0,1)*al; r+=o[...,:3]*al
def rocks():
    f='rocks.pkl'
    if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime('rig.py'): return pickle.load(open(f,'rb'))
    r=random.Random(5); S={}; und=[[0,760,300,.55,.58,.66,420]]; top=lambda f_:(lambda x,y:np.clip((y-(4*np.sin(x*.045)+3*np.sin(x*.11+1)))/1.2+.5,0,1))
    def block(xs,seed,deep):
        r=random.Random(seed); P=[]; a,b=xs; w=b-a; D=(560,640)[deep>4]
        P.append(sh(2,'rock',((a+b)/2,46,0),rot(.1,.05,0),(w/2,62,96,26)))
        n=int(w/62)
        for i in range(n+1):
            x=a+20+(w-40)*i/n; e=abs(2*i/n-1); d=D*(1-.55*e**1.5)*r.uniform(.72,.95); hw=r.uniform(40,58)
            P.append(sh(2,'rock',(x*(.96)+(a+b)/2*.04,d/2+10,r.uniform(-30,26)),rot(r.uniform(-.25,.25),r.uniform(-.7,.7),r.uniform(-.10,.10)+(x-(a+b)/2)/w*.42),(hw,d/2,hw*.9,12),10.))
            for q in range(3): P.append(sh(2,'rock',(x+r.uniform(-26,26),r.uniform(70,d*.8),r.uniform(20,56)),rot(r.uniform(-.6,.6),r.uniform(-.8,.8),r.uniform(-.7,.7)),(r.uniform(22,44),r.uniform(26,60),r.uniform(18,34),7),6.))
        for i in range(n+2): P.append(sh(2,'rock',(a+w*i/(n+1)+r.uniform(-10,10),r.uniform(14,40),r.uniform(30,70)),rot(r.uniform(-.4,.4),r.uniform(-.7,.7),r.uniform(-.35,.35)),(r.uniform(30,46),r.uniform(18,30),r.uniform(18,30),7),5.))
        return P
    S['L']=bake(block((-440,-140),1,4),-520,-30,-60,560,1.5,und,130,top(0)); S['R']=bake(block((150,440),2,4),70,-30,520,560,1.5,und,130,top(0)); S['C']=bake(block((-205,205),3,5),-300,-30,300,640,1.5,und,130,top(0))
    P=[sh(2,'rock',(0,-330,0),rot(0,.6,0),(62,392,62,16))]
    for i in range(30): a=r.uniform(0,6.28); P.append(sh(2,'rock',(math.cos(a)*44,40-i*25,abs(math.sin(a))*50),rot(r.uniform(-.3,.3),a,r.uniform(-.22,.22)),(r.uniform(22,42),r.uniform(26,58),r.uniform(18,32),7),7.))
    P+=[sh(2,'rock',(0,-692,0),rot(.05,.3,.02),(98,40,84,18),10.),sh(2,'rock',(-6,40,0),rot(0,.4,0),(100,46,80,20),14.)]; S['P']=bake(P,-150,-760,150,60,1.4,[],130,lambda x,y:np.clip((y+728+4*np.sin(x*.06))/1.2+.5,0,1))
    for n in range(6):
        P=[sh(2,'rock',(r.uniform(-14,14),r.uniform(-14,14),r.uniform(-8,8)),rot(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1.5,1.5)),(r.uniform(24,42),r.uniform(22,36),r.uniform(20,34),6),5.) for _ in range(4)]; S[f'k{n}']=bake(P,-90,-90,90,90,1.4,[],90)
    P=[sh(2,'rock',(r.uniform(-20,20),-10+r.uniform(-20,20),r.uniform(-10,10)),rot(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1.5,1.5)),(r.uniform(58,82),r.uniform(54,72),r.uniform(50,70),16),10.) for _ in range(6)]; S['B']=bake(P,-140,-140,140,120,1.5,[],120)
    for n in range(5):   # ice floor pieces
        w=74; P=[sh(2,'floe',(0,26,0),rot(.25,.0,0),(w+26,24,46,5))]+[sh(2,'floe',(r.uniform(-w,w),r.uniform(22,40),20),rot(r.uniform(-.4,.4),r.uniform(-.7,.7),r.uniform(-.5,.5)),(r.uniform(18,34),r.uniform(16,30),22,4)) for _ in range(5)]
        for i in range(3): x=r.uniform(-w,w); hh=r.uniform(16,44); P.append(sh(4,'floe',(x,4-hh*.2,r.uniform(-10,20)),rot(0,r.uniform(0,1),math.pi+r.uniform(-.5,.5)),(13,hh*.62,10,hh*.7)))
        S[f'f{n}']=bake(P,-130,-70,130,80,1.6,[],70)
    for n in range(5): hh=70+n*22; S[f's{n}']=bake([sh(4,'floe',(dx,-hh*q*.5+20,z_),rot(0,.5+n+dx*.1,math.pi+tl),(20*q+3,hh*q*.62,15,hh*q*.75)) for dx,q,tl,z_ in((0,1.,0.,0),(-20,.62,-.32,8),(21,.70,.30,6),(-34,.36,-.6,14),(36,.38,.55,14))],-80,-190,80,14,1.6,[],60)
    P=[]
    for ax,y0,hh,w_,tl,z_ in((0,0,300,34,.02,10),(-34,6,230,28,-.22,24),(36,4,240,30,.20,20),(-62,10,160,24,-.50,34),(64,8,170,25,.46,30),(-84,24,120,20,-.95,40),(86,20,120,20,.92,38),(-18,14,150,22,-.10,50),(22,16,140,22,.14,52),(-70,48,90,18,-1.7,30),(72,46,90,18,1.7,30),(-20,54,80,18,-2.7,30),(26,54,86,18,2.7,30)):
        P.append(sh(4,'ic',(ax+math.sin(tl)*hh*.42,y0-math.cos(tl)*hh*.42,z_),rot(0,r.uniform(.2,.9),math.pi+tl),(w_,hh*.60,w_*.75,hh*.80)))
    S['ff']=bake(P,-210,-330,210,170,1.6,[],110)
    P=[sh(2,'floe',(0,-215,0),rot(.06,.32,0),(128,232,96,16))]
    for i in range(16): a=r.uniform(-1,1); P.append(sh(2,'floe',(a*112,r.uniform(-430,-10),r.uniform(20,70)),rot(r.uniform(-.5,.5),r.uniform(-.8,.8),r.uniform(-.8,.8)),(r.uniform(22,46),r.uniform(28,70),r.uniform(16,34),4)))
    S['cube']=bake(P,-190,-500,190,40,1.6,[],150)
    P=[cap((0,0,0),(1,0,0),13,13,'lv'),cap((0,0,0),(-26,0,0),12,3,'lv',6.)]; S['lv']=bake(P,-50,-26,26,26,2.,[],40)
    P=[cap((-70,10,0),(70,10,0),17,15,'ib',8.),cap((-30,4,0),(36,4,0),22,20,'ib',10.),cap((-105,16,0),(-60,14,0),7,11,'ib',6.),cap((70,14,0),(112,17,0),11,6,'ib',6.)]; S['puddle']=bake(P,-140,-40,140,50,1.6,[],60)
    pickle.dump(S,open(f,'wb')); return S
def tone(x):
    x=np.maximum(x,0); m=x.max(-1,keepdims=True)+1e-6; y=np.where(m<.60,m,.60+.40*(1-np.exp(-(m-.60)/.40))); d=np.clip((m-1.15)/3.2,0,.6); o=((x/m*(1-d)+d)*y)**(1/2.2); l=o.mean(-1,keepdims=True); o=l+(o-l)*1.16; return np.clip((o-.5)*1.13+.515,0,1)
if __name__=='__main__':
    LIB.setworldp(0,1.); LIB.sethot(.45); S=rocks(); bg=np.full((H,W,3),.88,np.float32); c=(0,-40,1.0)
    stamp(bg,S['P'],c,-260,0,0)
    LIB.lava(F(bg),W,H,*c,250.,1.0,0.,0.,0.,F(np.zeros(4,np.float32)),0)
    for k in'LRC': stamp(bg,S[k],c)
    for i,k in enumerate(['k0','k1','k2','k3','B','f0','f1','s1','s3','s4','lv','puddle']): stamp(bg,S[k],c,-430+(i%6)*165,-740+(i//6)*190+(0 if i<6 else -30))
    for w,(x,y,s) in dict(F=(-60,0,-1),I=(-330,0,1),E=(150,0,1),W=(330,-120,-1)).items():
        J=solve([x,y,s,160,.12,70,10,40,-30,48,0,-52,0,.0,0,1,0,99,99]); o=np.zeros((H,W,4),np.float32)
        for jx,jy in((.25,.25),(.75,.75)): draw(rig(J,w,0),c,[[0,300,200,1.6,.6,.12,360]],o,.5,jx,jy)
        o[...,:3]*=.70; o=ink(o,3); bg=bg*(1-np.clip(o[...,3:],0,1))+o[...,:3]
    cv2.imwrite('/tmp/ref/r.jpg',(tone(bg)*255)[...,::-1].astype(np.uint8))
