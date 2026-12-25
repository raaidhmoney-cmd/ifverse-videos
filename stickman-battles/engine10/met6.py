import ctypes,cv2
from scene9 import *
lib=ctypes.CDLL('/home/claude/studio/usb9/metal3.so'); fp=ctypes.POINTER(ctypes.c_float); lib.render.argtypes=[fp,ctypes.c_int,fp,fp,ctypes.c_int]+[ctypes.c_int]*5+[ctypes.c_float,fp,fp,ctypes.c_int]; lib.setenv3.argtypes=[fp]
FP=lambda a:a.ctypes.data_as(fp)
MI={};ML=[]
def mat(n,c,rough,emis=0,coat=1,ao=1): MI[n]=len(ML); ML.append([*c,rough,emis,coat,ao,0,1,1,0,0])
mat('red',(.90,.035,.05),.10); mat('gun',(.47,.57,.72),.12,0,.9); mat('sil',(.92,.94,.98),.07,0,.8); mat('dg',(.13,.155,.22),.17,0,.9); mat('gold',(1.,.69,.20),.13,0,.8); mat('iron',(.52,.53,.56),.24,0,.6); mat('blade',(.82,.87,.94),.05); mat('cop',(.90,.44,.24),.2,0,.7)
mat('gunB',(.47,.57,.72),.12,0,.9); mat('dgB',(.13,.155,.22),.17,0,.9); mat('goldB',(1.,.69,.20),.13,0,.8); mat('hot',(1.,.66,.20),.2,.55,.6,.5); mat('ye2',(1.,.70,.03),.14); mat('pnk',(1.,.36,.52),.30,.05,.9); mat('blu',(.10,.36,.92),.22,0,.9); mat('glo',(.95,.05,.06),.18); mat('orr',(.95,.25,.04),.2); mat('wood',(.93,.72,.44),.5,.05,.3); mat('las',(.98,.03,.34),.10); mat('mir',(.93,.95,1.),.015,0,1.); mat('cya',(.06,.66,.95),.12); mat('pan',(.86,.95,1.),.03,.10,1.); mat('vio',(.36,.09,.86),.10); mat('rub',(.10,.80,.20),.26,.05,1.,1); mat('yel',(1.,.80,.08),.24,.05,1.,1); mat('blk',(.05,.09,.07),.25,0,.8,1); mat('stone',(.50,.49,.54),.75,.04,.12,1); mat('eyr',(1.,1.,.96),.2,1,0,0); mat('eyb',(1.,1.,.96),.2,1,0,0)
MT=np.array(ML,np.float32)
MT0=MT.copy()
def heat(h):          # steel body glows when red hot
    for n,c,e in(('gunB',(1.,.27,.03),.36),('dgB',(1.,.74,.26),.52),('goldB',(1.,.95,.70),.62)):
        i=MI[n]; MT[i]=MT0[i]; MT[i,:3]=MT0[i,:3]*(1-h)+np.array(c)*h; MT[i,4]=e*h
cap=lambda a,b,ra,rb,m,k=0.:[0,MI[m],k,*a,*b,ra,rb]+[0]*13
def sh(t,m,c,R_,dims,k=0.): d=list(dims)+[0]*(9-len(dims)); return [t,MI[m],k,*c,*np.asarray(R_).ravel().tolist(),*d]
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,s,0],[-s,c,0],[0,0,1.]])
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,s],[0,-s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,-s],[0,1,0],[s,0,c]])
def toscr(P_,tr):          # world -> screen; tr=(ox,oy,ro,z,x)
    ox,oy,ro,z,x=tr; c,s=math.cos(ro),math.sin(ro); Q=np.array(P_,np.float32); m=Q[:,0]==0
    def pt(i,sel): X=(Q[sel,i]-x)*z; Y=Q[sel,i+1]*z; Q[sel,i],Q[sel,i+1],Q[sel,i+2]=ox+X*c-Y*s,oy+X*s+Y*c,Q[sel,i+2]*z
    pt(3,np.ones(len(Q),bool)); pt(6,m); Q[:,2]*=z; Q[m,9:11]*=z
    for i in np.where(~m)[0]:
        R_=Q[i,6:15].reshape(3,3)@np.array([[c,s,0],[-s,c,0],[0,0,1]]); Q[i,6:15]=R_.ravel(); t=int(Q[i,0]); d=[15,16,17,18]; 
        if t==1: d=[15,16,18,19]
        if t==3: d=[15,16,17]
        Q[i,d]*=z
    return np.ascontiguousarray(Q)
def lp3(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(3))
def fist(c,d,r,z=20.,T_='yel'):
    px,py=-d[1],d[0]; P_=[cap((c[0]-d[0]*r*.55,c[1]-d[1]*r*.55,z),(c[0],c[1],z),r*.80,r*.92,T_,r*.2)]
    for k in(-.60,-.20,.20,.60): x,y=c[0]+px*k*r+d[0]*r*.62,c[1]+py*k*r+d[1]*r*.62; P_.append(cap((x,y,z+r*.55),(x+d[0]*r*.06,y+d[1]*r*.06,z-r*.45),r*.33,r*.33,T_,r*.08))
    P_.append(cap((c[0]-px*r*.1-d[0]*r*.35,c[1]-py*r*.1-d[1]*r*.35,z+r*.92),(c[0]+px*r*.45+d[0]*r*.35,c[1]+py*r*.45+d[1]*r*.35,z+r*.98),r*.27,r*.24,T_,r*.06)); return P_
def body(p,who,face,opn=0.,am=None,gone='',tool=None):
    """glossy figure on the measured skeleton"""
    P_=[]; q=lambda n:tuple(float(v) for v in p[J[n]]); z0=float(p[0,2]); 
    q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2]-z0)*.8)
    B_,T_,BD=('ye2','dg','sil') if who=='M' else ('pnk','blu','sil'); hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head')
    ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; R_=55.; hc=(nk[0]+ux*(R_+10),nk[1]+uy*(R_+10),0.)
    P_+=[cap((*hp[:2],0),(*ch[:2],0),20,27,B_,8.),cap((*ch[:2],0),(*nk[:2],0),27,16,B_,10.),cap((*nk[:2],0),hc,13,13,B_,8.)]
    for s in'LR':
        sg=1 if q('el'+s)[2]+q('ha'+s)[2]>=q('el'+('R' if s=='L' else 'L'))[2]+q('ha'+('R' if s=='L' else 'L'))[2] else -1
        a=q('sh'+s); a=(lerp(nk[0],a[0],.75),lerp(nk[1],a[1],.75)+10,sg*19.); e,h=q('el'+s),q('ha'+s); e=(*e[:2],e[2]+sg*10); h=(*h[:2],h[2]+sg*8)
        if s in gone: P_.append(cap((*ch[:2],0),a,22,18.5,B_,12.))
        elif am and am[0]=='ha'+s:
            u,fs=am[3],am[4]; tx,ty=lerp(h[0],am[1],u),lerp(h[1],am[2],u); L_=math.hypot(tx-a[0],ty-a[1]) or 1; d=((tx-a[0])/L_,(ty-a[1])/L_); th=clamp(230/L_,.62,1)*(1+(fs-1)*.42); wv=math.sin(u*9)*14*(1-u)
            Q=[a]+[(a[0]+(tx-a[0])*k-d[1]*wv*math.sin(k*6.28),a[1]+(ty-a[1])*k+d[0]*wv*math.sin(k*6.28),24.) for k in(.25,.5,.75,.93)]
            P_.append(cap((*ch[:2],0),a,22,18.5,B_,12.)); P_+=[cap(Q[i_],Q[i_+1],16.5*(1+(th-1)*i_/4),16.5*(1+(th-1)*(i_+1)/4),B_,5.) for i_ in range(4)]
            P_.append(cap((tx-d[0]*26*fs,ty-d[1]*26*fs,26),(tx-d[0]*20*fs,ty-d[1]*20*fs,26),20*fs**.9,20*fs**.9,BD,1.)); P_+=fist((tx,ty),d,23*fs,26.+(fs-1)*10,am[5] if len(am)>5 else T_)
            if tool: P_+=held(tool,(tx,ty,26.),d)
        else: P_+=[cap((*ch[:2],0),a,22,18.5,B_,12.),cap(a,e,18.5,15.5,B_,6.),cap(e,lp3(e,h,.55),15.5,14.5,B_,6.),cap(lp3(e,h,.52),lp3(e,h,.60),19.5,19.5,BD,1.),cap(lp3(e,h,.68),h,16.5,20,T_,4.)]
        if (am and am[0]=='ha'+s) or s in gone: pass
        elif opn>0 and s=='L':
            an=math.atan2(h[1]-e[1],h[0]-e[0]); P_.append(cap(h,(h[0]+math.cos(an)*10,h[1]+math.sin(an)*10,h[2]),21,21,T_,5.))
            for da,l in((-1.15,40),(-.52,52),(-.05,55),(.40,49),(1.05,38)): l*=.45+.55*opn; w=an+da*opn; P_.append(cap(h,(h[0]+math.cos(w)*l*1.1,h[1]+math.sin(w)*l*1.1,h[2]+4),10.5,7.4,T_,5.))
        else: an=math.atan2(h[1]-e[1],h[0]-e[0]); P_.append(cap(h,(h[0]+math.cos(an)*9,h[1]+math.sin(an)*9,h[2]+2),23,21,T_,6.))
        sg=1 if q('kn'+s)[2]+q('ft'+s)[2]>=q('kn'+('R' if s=='L' else 'L'))[2]+q('ft'+('R' if s=='L' else 'L'))[2] else -1
        a=q('th'+s); a=(lerp(hp[0],a[0],.7),lerp(hp[1],a[1],.7),sg*15.); k,f,to=q('kn'+s),q('ft'+s),q('to'+s); k=(*k[:2],k[2]+sg*10); f=(*f[:2],f[2]+sg*10); d=math.hypot(to[0]-f[0],to[1]-f[1]) or 1; g=min(d,30)/d; to=(f[0]+(to[0]-f[0])*g,f[1]+(to[1]-f[1])*g,f[2]+4)
        P_+=[cap((*hp[:2],0),a,23,22,B_,10.),cap(a,k,23,19,B_,7.),cap(k,lp3(k,f,.52),19,17,B_,6.),cap(lp3(k,f,.50),lp3(k,f,.58),22.5,22.5,BD,1.),cap(lp3(k,f,.66),f,19,19,T_,3.),cap(f,to,19,14.5,T_,7.)]
    P_.append(cap(hc,(hc[0]+.5,hc[1],0),R_,R_,B_))
    fx,fy=-uy,ux
    if fx*face<0: fx,fy=-fx,-fy
    E='eyr' if who=='M' else 'eyb'      # eyes: slanted, angry
    for c0,w,r0 in((.74,.20,.075),(.24,.24,.085)):
        o=lambda a,b:(hc[0]+fx*a*R_+ux*b*R_,hc[1]+fy*a*R_+uy*b*R_,R_*math.sqrt(max(.02,1-a*a-b*b))*1.0)
        P_.append(cap(o(c0-w*.5,.21),o(c0+w*.5,.10),r0*R_*(1.15 if who=='M' else 1.5),r0*R_*(.95 if who=='M' else 1.25),E))
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; aa=math.atan2(ty,tx); m_=lp3((*hp[:2],0),(*nk[:2],0),.62)
    if who=='M': q_=lambda u:(m_[0]+u*.8,m_[1]-u*.8,30); P_+=[cap(q_(-12),q_(6),5,5,'orr'),cap(q_(6),q_(16),5,1.5,'dg')]
    else: P_+=[sh(2,'blu',(m_[0]-6,m_[1],29),rz(.3),(7,8,5,2)),sh(2,'sil',(m_[0]+7,m_[1]+4,29),rz(.3),(7,8,5,2))]
    return P_
def ballform(c,R,sp,squeeze=0.):
    P_=[cap((*c,0),(c[0]+.5,c[1],0),R,R,'rub')]; o=lambda a,b,k=1.:(c[0]+(math.cos(sp)*a-math.sin(sp)*b)*R,c[1]+(math.sin(sp)*a+math.cos(sp)*b)*R,R*math.sqrt(max(.02,1-a*a-b*b))*k)
    for s in(-1,1): P_.append(cap(o(-.34+s*.22,-.16-.05*s*(1-squeeze)),o(-.34+s*.22+.14,-.10-.05*s),R*.075,R*.075,'eyb'))
    for a in(.9,2.2,4.3,5.5): P_.append(cap((c[0]+math.cos(sp+a)*R*.93,c[1]+math.sin(sp+a)*R*.93,R*.12),(c[0]+math.cos(sp+a)*R*1.02,c[1]+math.sin(sp+a)*R*1.02,R*.12),R*.25,R*.25,'yel',R*.10))
    return P_
def rock(c,s,ang,z=30):
    R_=rx(ang[0])@ry(ang[1])@rz(ang[2]); f=lambda a,b,d:tuple(np.array([c[0],c[1],z])+(R_.T@np.array([a,b,d]))*s)
    return [sh(2,'stone',f(0,0,0),R_,(30*s,24*s,24*s,5*s)),sh(2,'stone',f(17,-9,5),R_@rz(.6)@rx(.5),(19*s,17*s,18*s,4*s),4*s),sh(2,'stone',f(-16,10,-4),R_@rz(-.5)@ry(.6),(18*s,16*s,17*s,4*s),4*s)]
def sword(p,an,s=1.,ro=0.,z=30,bm='blade'):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); R_=rx(0)@(ry(ro)@rz(a-math.pi/2)); f=lambda u:(p[0]+c*u*s,p[1]+sn*u*s,z)
    return [sh(4,bm,f(20),R_,(17*s,78*s,7.5*s,30*s)),sh(2,'gold',f(-62),R_,(33*s,6.5*s,10*s,4*s)),cap(f(-66),f(-98),7*s,7*s,'dg'),cap(f(-103),f(-104),10.5*s,10.5*s,'gold')]
def scrap(kind,p,s,ang,m,z=20):
    c=(p[0],p[1],z); R_=rx(ang[0])@ry(ang[1])@rz(ang[2])
    if kind=='nut': return [sh(3,m,c,R_,(17*s,9*s,8.5*s))]
    if kind=='gear': return [sh(1,m,c,R_,(25*s,6*s,12,6*s,7*s))]
    d=R_[2]; f=lambda u:(c[0]+d[0]*u*s,c[1]+d[1]*u*s,c[2]+d[2]*u*s)
    return [sh(3,m,f(-24),R_,(15*s,7*s,0)),cap(f(-20),f(24),7.5*s,7.5*s,m)]+[cap(f(u),f(u+1),8.8*s,8.8*s,m) for u in(2,9,16,23)]
def render(P_,tr,lights=(),S=2):
    Q=toscr(P_,tr); m=Q[:,0]==0; r=np.where(m,np.maximum(Q[:,9],Q[:,10]),np.abs(Q[:,15:19]).max(1)*1.6)+10
    x0,y0=np.minimum(Q[:,3],np.where(m,Q[:,6],1e9))-r,np.minimum(Q[:,4],np.where(m,Q[:,7],1e9))-r; x1,y1=np.maximum(Q[:,3],np.where(m,Q[:,6],-1e9))+r,np.maximum(Q[:,4],np.where(m,Q[:,7],-1e9))+r
    ok=(x1>0)&(y1>0)&(x0<W)&(y0<H); Q=Q[ok]
    if not len(Q): return None
    X0,Y0,X1,Y1=max(0,int(x0[ok].min())),max(0,int(y0[ok].min())),min(W,int(x1[ok].max())+1),min(H,int(y1[ok].max())+1); w,h=X1-X0,Y1-Y0; Q=Q.copy(); Q[:,3]-=X0; Q[:,4]-=Y0; m=Q[:,0]==0; Q[m,6]-=X0; Q[m,7]-=Y0
    ox,oy,ro,z,x=tr; L=np.array([[ox+(l[0]-x)*z-X0,oy+l[1]*z-Y0,l[2]*z,*l[3:6],l[6]*z] for l in lights] or [[0]*7],np.float32); zz=float(max(Q[:,5].max(),Q[m,8].max() if m.any() else 0))+75*z
    out=np.zeros((h*S,w*S,4),np.float32); zb=np.full((h*S,w*S),-400.,np.float32); Q=np.ascontiguousarray(Q); lib.render(FP(Q),len(Q),FP(MT),FP(L),len(lights),0,0,w,h,S,zz,FP(out),FP(zb),w*S)
    # ink: silhouette and inner contours from depth jumps
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); dj=cv2.dilate(zb,k)-zb; e=((dj>13*z)&(zb>-399)).astype(np.float32); e=cv2.dilate(e,k) if S>1 else e
    a=(zb>-399).astype(np.float32); w2=(max(3,int(round(3.6*z)))*2+1) if S>1 else max(1,int(round(1.8*z)))*2+1; sil=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w2,w2)))
    k_=1-.80*e; c4=list(cv2.split(out)); bg=cv2.multiply(1-c4[3],sil)
    for j,c in enumerate((.055,.055,.085)): c4[j]=cv2.addWeighted(cv2.multiply(c4[j],k_),1.,bg,c,0)
    c4[3]=cv2.max(sil,c4[3]); o=cv2.merge(c4)
    if S>1: o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
    return cv2.convertScaleAbs(o,alpha=255.),X0,Y0
def img(a): return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType) if 0 else skia.Image.MakeRasterData(skia.ImageInfo.Make(a.shape[1],a.shape[0],skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),skia.Data.MakeWithCopy(np.ascontiguousarray(a).tobytes()),a.shape[1]*4)
def spike(x,h,w,lean,m='blade',z=0): a=math.radians(-90+lean); d=(math.cos(a),math.sin(a)); return sh(4,m,(x+d[0]*h/2,d[1]*h/2,z),rz(a-math.pi/2),(w,h/2,w*.6,h*.55))

def panel(c,ph,s=1.,z=10,tw=.85):      # a free mirror: ph = direction its face looks (radians), turned a little to the viewer
    R_=ry(-tw)@rz(ph); n=R_[0]; q=lambda k:(c[0]+n[0]*k*s,c[1]+n[1]*k*s,z+n[2]*k*s)
    return [sh(2,'cya',q(-6),R_,(5*s,94*s,64*s,8*s)),sh(2,'dg',q(-1.5),R_,(4*s,87*s,57*s,5*s)),sh(2,'pan',q(2),R_,(4*s,81*s,51*s,4*s))]

def held(k,h,d):
    f=lambda u,v=0.:(h[0]+d[0]*u-d[1]*v,h[1]+d[1]*u+d[0]*v,h[2]+18)
    if k=='pencil': return [cap(f(-58),f(46),9,9,'orr'),cap(f(-70),f(-60),9.5,9.5,'pnk'),cap(f(48),f(66),8.5,3.4,'wood'),cap(f(66),f(75),3.4,1.,'dg')]
    a=math.atan2(d[1],d[0]); c=f(26); return [sh(2,'pnk',f(34),rz(a),(20,31,24,7)),sh(2,'blu',f(14),rz(a),(15,32.5,25.5,5))]
def scaleprims(P_,x0,k):
    for p in P_:
        p[3]=x0+(p[3]-x0)*k; p[4]*=k; p[5]*=k; p[2]*=k
        if p[0]==0: p[6]=x0+(p[6]-x0)*k; p[7]*=k; p[8]*=k; p[9]*=k; p[10]*=k
        else: p[15:19]=[v*k for v in p[15:19]]
    return P_
