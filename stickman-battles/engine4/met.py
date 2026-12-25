import ctypes,cv2
from scene2 import *
lib=ctypes.CDLL('/home/claude/studio/usb3/metal3.so'); fp=ctypes.POINTER(ctypes.c_float); lib.render.argtypes=[fp,ctypes.c_int,fp,fp,ctypes.c_int]+[ctypes.c_int]*5+[ctypes.c_float,fp,fp,ctypes.c_int]; lib.setenv3.argtypes=[fp]
FP=lambda a:a.ctypes.data_as(fp)
MI={};ML=[]
def mat(n,c,rough,emis=0,coat=1,ao=1): MI[n]=len(ML); ML.append([*c,rough,emis,coat,ao,0,1,1,0,0])
mat('red',(.90,.035,.05),.10); mat('gun',(.47,.57,.72),.12,0,.9); mat('sil',(.92,.94,.98),.07,0,.8); mat('dg',(.13,.155,.22),.17,0,.9); mat('gold',(1.,.69,.20),.13,0,.8); mat('iron',(.52,.53,.56),.24,0,.6); mat('blade',(.82,.87,.94),.05); mat('cop',(.90,.44,.24),.2,0,.7)
mat('gunB',(.47,.57,.72),.12,0,.9); mat('dgB',(.13,.155,.22),.17,0,.9); mat('goldB',(1.,.69,.20),.13,0,.8); mat('hot',(1.,.66,.20),.2,.55,.6,.5); mat('eyr',(1.,.86,.36),.2,1,0,0); mat('eyb',(.38,.90,1.),.2,1,0,0)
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
def body(p,who,face,opn=0.):
    """glossy figure on the measured skeleton"""
    P_=[]; q=lambda n:tuple(float(v) for v in p[J[n]]); z0=float(p[0,2]); 
    q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2]-z0)*.8)
    B_,T_,BD=('red','sil','dg') if who=='M' else ('gunB','dgB','goldB'); hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head')
    ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; R_=55.; hc=(nk[0]+ux*(R_+10),nk[1]+uy*(R_+10),0.)
    P_+=[cap((*hp[:2],0),(*ch[:2],0),20,27,B_,8.),cap((*ch[:2],0),(*nk[:2],0),27,16,B_,10.),cap((*nk[:2],0),hc,13,13,B_,8.)]
    for s in'LR':
        sg=1 if q('el'+s)[2]+q('ha'+s)[2]>=q('el'+('R' if s=='L' else 'L'))[2]+q('ha'+('R' if s=='L' else 'L'))[2] else -1
        a=q('sh'+s); a=(lerp(nk[0],a[0],.75),lerp(nk[1],a[1],.75)+10,sg*19.); e,h=q('el'+s),q('ha'+s); e=(*e[:2],e[2]+sg*10); h=(*h[:2],h[2]+sg*8)
        P_+=[cap((*ch[:2],0),a,22,18.5,B_,12.),cap(a,e,18.5,15.5,B_,6.),cap(e,lp3(e,h,.55),15.5,14.5,B_,6.),cap(lp3(e,h,.52),lp3(e,h,.60),19.5,19.5,BD,1.),cap(lp3(e,h,.68),h,16.5,20,T_,4.)]
        if opn>0 and s=='L':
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
        P_.append(cap(o(c0-w*.5,.21),o(c0+w*.5,.10),r0*R_*1.15,r0*R_*.95,E))
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; aa=math.atan2(ty,tx); m_=lp3((*hp[:2],0),(*nk[:2],0),.62)
    if who=='M': P_.append(sh(6,'sil',(m_[0],m_[1],29),rz(aa),(12,5.2,6,16)))
    else: P_+=[cap((m_[0]+math.cos(aa)*o_,m_[1]+math.sin(aa)*o_,25),(m_[0]+math.cos(aa)*o_,m_[1]+math.sin(aa)*o_,27),4.2,4.2,'goldB') for o_ in(-24,-4,16)]
    return P_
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
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); dj=cv2.dilate(zb,k)-zb; e=((dj>13*z)&(zb>-399)).astype(np.float32); e=cv2.dilate(e,k)
    a=(zb>-399).astype(np.float32); w2=max(3,int(round(3.6*z)))*2+1; sil=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w2,w2)))
    out[...,:3]*=(1-.80*e)[...,None]; o=np.empty_like(out); al=np.maximum(sil,out[...,3]); o[...,3]=al; bg=(1-out[...,3])*sil
    for j,c in enumerate((.055,.055,.085)): o[...,j]=out[...,j]+bg*c
    o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA); return np.clip(o*255+.5,0,255).astype(np.uint8),X0,Y0
def img(a): return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType) if 0 else skia.Image.MakeRasterData(skia.ImageInfo.Make(a.shape[1],a.shape[0],skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType),skia.Data.MakeWithCopy(np.ascontiguousarray(a).tobytes()),a.shape[1]*4)
def spike(x,h,w,lean,m='blade',z=0): a=math.radians(-90+lean); d=(math.cos(a),math.sin(a)); return sh(4,m,(x+d[0]*h/2,d[1]*h/2,z),rz(a-math.pi/2),(w,h/2,w*.6,h*.55))
if __name__=='__main__':
    import time
    s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(skia.ColorWHITE); t=2.8; tr=(540,1345,0,1.5,float(A.at(t)[0,0])+200)
    P_=body(A.at(t),'M',1,1.)+body(B.at(t),'S',-1)+sword((600,-400),20)+scrap('nut',(400,-500),1,(.5,.6,.2),'iron')+scrap('gear',(480,-600),1.2,(.4,.3,0),'gold')+scrap('bolt',(250,-600),1.2,(1.3,.6,.4),'cop')
    a=time.time(); r=render(P_,tr); print(len(P_),time.time()-a,r[0].shape); cv.drawImage(img(r[0]),r[1],r[2]); s.makeImageSnapshot().save('/tmp/ref/m.png',skia.kPNG)
