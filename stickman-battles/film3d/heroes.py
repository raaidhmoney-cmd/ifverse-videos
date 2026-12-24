# two fighters for the arena: plain round heads, rock and crystal bodies, wrapped waist, no crowns
import os,sys,math,pickle,numpy as np; os.chdir('/home/claude/studio/usb2'); sys.path.insert(0,'/home/claude/studio/usb2')
import scene_duel2 as D
cap,sh,rot,MI=D.cap,D.sh,D.rot,D.MI; lp=lambda a,b,t:tuple(a[i]+(b[i]-a[i])*t for i in range(len(a)))
def rig(J,fire):
    s=J['s']; B,A,G=('fb','fa','fd') if fire else ('ib','ia','id'); P=[]; V=lambda p,z:(*p,z)
    def leg(a,b,c,z0,z1,z2):
        a,b,c=V(a,z0),V(b,z1),V(c,z2); m=lp(a,b,.35); P.extend([cap(a,m,19,20,B,6.),cap(m,b,20,13,B,6.)]); q=lp(b,c,.28); P.extend([cap(b,q,13,15,B,5.),cap(q,c,15,9.5,B,5.)])
        P.extend([cap(lp(b,c,.24),lp(b,c,.80),17.5,12.5,G,3.),cap((*lp(b,c,.22)[:2],b[2]+7),(*lp(b,c,.62)[:2],b[2]+6),11,7,A,3.),cap((b[0]+s*3,b[1],b[2]+5),(b[0]+s*6,b[1]+3,b[2]+7),14.5,12,A,3.)])
        for u in(.30,.50,.70): P.append(cap(lp(b,c,u),lp(b,c,u+.02),18.5-u*7,18.5-u*7,A))
        dx,dy=c[0]-b[0],c[1]-b[1]; Ld=math.hypot(dx,dy); gr=max(0,min(1,(898-c[1]-14)/40.)); fl=(s*32*1.,898-11.-c[1] if gr<.02 else 4.); pp=(dy/Ld*s*32,-dx/Ld*s*32); an=(c[0]+fl[0]*(1-gr)+pp[0]*gr,c[1]+fl[1]*(1-gr)+pp[1]*gr,c[2]+4); P.extend([cap(c,an,12.5,10,G,6.),cap((c[0]-s*8,c[1]+4,c[2]),(c[0]+s*10,c[1]-3,c[2]+3),12,12,G,3.)])
    def arm(a,b,c,z0,z1,z2):
        a,b,c=V(a,z0),V(b,z1),V(c,z2); m=lp(a,b,.4); P.extend([cap(a,m,15.5,16,B,6.),cap(m,b,16,11.5,B,6.)]); q=lp(b,c,.3); P.extend([cap(b,q,11.5,13.5,B,5.),cap(q,c,13.5,9,B,5.)])
        P.extend([cap(lp(b,c,.30),lp(b,c,.88),15.5,12,G,3.)]+[cap(lp(b,c,u),lp(b,c,u+.02),17.2-u*4,17.2-u*4,A) for u in(.30,.58,.86)])
        d=(c[0]-b[0],c[1]-b[1]); L=math.hypot(*d); d=(d[0]/L,d[1]/L); k=(c[0]+d[0]*13,c[1]+d[1]*13,c[2]); P.append(cap((c[0]+d[0]*4,c[1]+d[1]*4,c[2]),k,14.5,14,B,3.))
        for i in(-1,0,1): P.append(cap((k[0]+d[0]*7,k[1]+d[1]*7+i*1.5,c[2]+i*8),(k[0]+d[0]*9,k[1]+d[1]*9,c[2]+i*8),6.5,6,B,2.))
        return k
    leg(J['hip'],J['kF'],J['aF'],-15,-24,-28); kF=arm(J['sh'],J['eF'],J['wF'],-30,-40,-22)
    hip,ch=V(J['hip'],0),V(J['ch'],0); a=J['le']*s; m=lp(hip,ch,.45); P+=[cap(hip,m,20,17.5,B,8.),cap(m,ch,17.5,23,B,10.),cap(ch,lp(ch,V(J['hd'],0),.5),13,11,B,8.)]
    u=lp(hip,ch,.80); P+=[sh(2,B,(u[0]+s*3,u[1],6),rot(0,.2*s,a),(24,22,27,14),12.)]                                    # chest
    P+=[cap((J['sh'][0]-s*2,J['sh'][1]-3,-30),(J['sh'][0]+s*2,J['sh'][1]+2,-34),21,18,B,8.),cap((J['sh'][0]-s*2,J['sh'][1]-3,30),(J['sh'][0]+s*2,J['sh'][1]+2,34),21,18,B,8.)]
    # strap across the chest, one shoulder guard
    P+=[cap((u[0]-s*18,u[1]-30,24),(hip[0]+s*16,hip[1]-22,24),5.5,5.5,'fd' if fire else 'id'),sh(3,A,(u[0]+s*5,u[1]-2,35),rot(0,.3*s,a),(10,4,0))]
    for k,(dx,dy,r0) in enumerate(((-6,-10,23),(4,0,21),(11,12,17))): P.append(cap((J['sh'][0]+s*(dx-8),J['sh'][1]+dy-3,42+k*2),(J['sh'][0]+s*(dx+12),J['sh'][1]+dy+5,46+k*2),r0,r0*.8,G if k%2 else A,2.))
    # waist wrap and buckle
    for y in(-4,6,15): P.append(cap((hip[0]-4,hip[1]-y,0),(hip[0]+4,hip[1]-y,1),23.5-abs(y-6)*.12,23.5-abs(y-6)*.12,'fa' if fire else 'id',2.))
    P.append(sh(3,A,(hip[0]+s*8,hip[1]-6,24),rot(0,.3*s,a),(12,6,0)))
    leg(J['hip'],J['kN'],J['aN'],15,26,28); hx,hy=J['hd']; P.append(cap((hx,hy,0),(hx+1,hy,0),45,45,B)); q=J['hq']*s*.8; c_,s_=math.cos(q),math.sin(q); T=lambda x,y,z:(hx+x*c_-y*s_,hy+x*s_+y*c_,z)
    n=22                                                                                                                  # head band
    for yb in(-25,-20,-15,-10):
        rb=math.sqrt(45.6**2-yb*yb)-2.4
        for i in range(n): g=lambda w:T(math.cos(w)*rb,yb,math.sin(w)*rb); P.append(cap(g(6.2832*i/n),g(6.2832*(i+1)/n),4.3,4.3,'fa' if fire else 'id',2.))
    P.append(cap(T(-s*43,-17,8),T(-s*46,-16,9),9,8,'fa' if fire else 'id',2.))
    if not fire:
        for ax,ay,ln,an,zz,w_ in((-30,-30,46,-1.15,10,8),(-20,-38,58,-.85,-12,9),(-8,-42,50,-.5,14,8),(4,-43,36,-.2,-4,7),(-36,-14,40,-1.45,-14,7)): P.append(sh(4,'ic',(T(s*ax,ay,zz)[0]+s*math.sin(an)*ln*.4,T(s*ax,ay,zz)[1]-math.cos(an)*ln*.4,zz),rot(0,.5,math.pi+s*an),(w_,ln*.6,w_*.8,ln*.8)))
        for dx,dy,ln,an,zz in((-10,-12,66,-.75,46),(2,-16,48,-.25,52),(-16,-4,50,-1.2,38),(-8,-12,54,-.8,-36)): c0=(J['sh'][0]+s*dx,J['sh'][1]+dy); P.append(sh(4,'ic',(c0[0]+s*math.sin(an)*ln*.42,c0[1]-math.cos(an)*ln*.42,zz),rot(0,.6,math.pi+s*an),(8.5,ln*.58,7,ln*.7)))
    e='eyef' if fire else 'eyei'
    for x0,y0,x1,y1 in((s*40,3,s*21,-5),(s*9,-2,s*2,-6)): z=lambda x,y:math.sqrt(max(1,44.6**2-x*x-y*y)); P.append(cap(T(x0,y0,z(x0,y0)-1.),T(x1,y1,z(x1,y1)-1.),4.,5.4,e))
    kN=arm(J['sh'],J['eN'],J['wN'],30,42,34)
    if not fire:                                                                                                           # his forearm grows blades
        b,c=J['eN'],J['wN']; an=math.atan2(c[1]-b[1],c[0]-b[0])
        for u_,ln,off in((.35,52,.55),(.6,64,.45),(.85,50,.35)): p=lp(b,c,u_); g=an+math.pi+off*s*1.; g=an-s*(math.pi/2+.55); P.append(sh(4,'ic',(p[0]+math.cos(g)*ln*.45,p[1]+math.sin(g)*ln*.45,40),rot(0,.4,g-math.pi/2+math.pi*0),(7,ln*.55,5,ln*.7)))
    return P,kN,kF
def cloth(a,dx,dy,L,w,ph,n=16,m=5,amp=14):   # a strip of cloth streaming back
    g=np.zeros((n,m,3),np.float32)
    for j in range(n):
        t=j/(n-1)
        for i in range(m): v=(i/(m-1)-.5)*w*(1-.35*t); g[j,i]=(a[0]+dx*L*t+math.sin(t*7+ph)*amp*t*.5,a[1]+dy*L*t+v+math.sin(t*8+ph+1)*amp*t,a[2]+math.sin(t*6+ph*2)*amp*1.6*t+v*.3)
    return g
def pose(x,s,h,le,hN,hF,fN,fF,hd): return [x,h,le,*hN,*hF,x+s*fN,0,x+s*fF,0,.5,hd,.5]
def make(fire,p=None,wind=(1,0),frz=0):
    s=1 if fire else -1; p=p or (pose(960,s,204,.20,(182,22),(34,40),112,-140,-.05) if fire else pose(960,s,192,.24,(182,26),(-84,64),116,-132,-.03))
    J=D.solve(p,fire); J['k']='h'; P,kN,kF=rig(J,fire); inv={v:k for k,v in MI.items()}; pr=[(int(q[0]),inv[int(q[1])],[float(v) for v in q[2:24]]+[0]*(24-len(q))) for q in P]; hx,hy=J['hd']; hp=J['hip']; X0=p[0]; wx,wy=wind
    st=[cloth((hx-s*46,hy-16,10),-s*.98*wx,-.10+wy,150,17,0),cloth((hx-s*46,hy-13,4),-s*.95*wx,.16+wy,118,15,2),cloth((hp[0]-s*20,hp[1]-4,14),-s*.86*wx,.42+wy,170,30,1,amp=18),cloth((hp[0]-s*20,hp[1]-2,-8),-s*.92*wx,.26+wy,140,26,3.,amp=16)]
    return dict(k='h',s=s,prims=pr,cape=None,x=float(X0),J={k:tuple(map(float,J[k])) for k in('hip','ch','sh','eN','wN','eF','wF','kN','aN','kF','aF')},strips=st,hand=(kN[0],kN[1]),back=(kF[0],kF[1]),head=(hx,hy),hip=hp)
if __name__=='__main__': pickle.dump((make(True),make(False)),open('f3/heroes.pkl','wb')); print('ok')
