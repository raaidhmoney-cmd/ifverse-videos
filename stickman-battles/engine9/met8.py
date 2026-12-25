from met6 import *
import met6
from scene8 import *
for n,c,ro,em in(('brz',(.96,.60,.20),.13,0),('brzd',(.62,.34,.12),.2,0),('skin',(.86,.50,.28),.22,.03),('crst',(.86,.05,.06),.42,.08),('cape',(.80,.035,.06),.85,.16),('ind',(.07,.10,.36),.16,.02),('lace',(.10,.28,.92),.24,.06),('lacq',(.035,.04,.075),.10,0),('ivo',(.94,.92,.86),.3,.08),('ash',(.72,.50,.27),.42,.05),('bow_',(.09,.07,.08),.18,0),('rat',(.88,.68,.34),.35,.05),('hrs',(.20,.105,.06),.26,.02),('mane',(.03,.025,.03),.5,0),('menp',(.40,.02,.05),.2,0),('fea',(.97,.96,.92),.5,.15),('vsk',(.93,.66,.46),.26,.04),('fur',(.34,.20,.11),.85,.03),('fur2',(.55,.37,.22),.85,.05),('beard',(.92,.44,.10),.6,.06),('vir',(.40,.46,.54),.16,0),('hornm',(.93,.88,.74),.25,.06),('trs',(.12,.30,.42),.6,.05),('lea',(.36,.18,.08),.4,0),('kst',(.80,.84,.92),.07,0),('ksd',(.40,.44,.54),.14,0),('tab',(.90,.03,.09),.5,.08),('plm',(.98,.06,.12),.6,.14),('axh',(.70,.80,.90),.06,0),('icb',(.62,.93,1.),.05,.22),('vis',(.02,.015,.03),.4,0),('eyc',(1.,.30,.34),.2,1),('eyi',(.70,1.,1.),.2,1)): mat(n,c,ro,em,.12 if n in('cape','mane','fur','fur2') else 1)
MT=np.array(ML,np.float32); met6.MT=MT
def ik(a,h,l1,l2,down=1,fwd=1):
    dx,dy=h[0]-a[0],h[1]-a[1]; d=math.hypot(dx,dy) or 1; m=(l1+l2)*.985
    if d>m: h=(a[0]+dx/d*m,a[1]+dy/d*m); dx,dy=h[0]-a[0],h[1]-a[1]; d=m
    if d<abs(l1-l2)+6: d=abs(l1-l2)+6
    c=clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1); b=math.atan2(dy,dx); q=math.acos(c); e=[(a[0]+math.cos(b+s*q)*l1,a[1]+math.sin(b+s*q)*l1) for s in(1,-1)]; e=max(e,key=lambda v:v[1]*down-v[0]*fwd*.35); return e,h
def torus(m,c,R_,R,r): return sh(5,m,c,R_,(0,R,r,0))
def facing(nx,nz,roll=0.):      # local z axis = normal (nx,0,nz)
    a=math.atan2(nx,nz); return rz(roll)@ry(-a) if 0 else (lambda n,u,v:np.array([u*math.cos(roll)+v*math.sin(roll),v*math.cos(roll)-u*math.sin(roll),n]))(np.array([nx,0,nz])/math.hypot(nx,nz),np.array([nz,0,-nx])/math.hypot(nx,nz),np.array([0,1.,0]))
def shield(c,face,tw=.72,tilt=0.,z=46,R=150.,k=1.):
    R_=facing(face*math.cos(tw),math.sin(tw)); q=rx(0); ct,st=math.cos(tilt),math.sin(tilt); R_=R_@np.array([[ct,-st,0],[st,ct,0],[0,0,1.]]).T
    f=lambda a,b,n:tuple(np.array([c[0],c[1],z])+R_[0]*a+R_[1]*b+R_[2]*n); dome=lambda a,b:34-((a*a+b*b)/(R*R))*34+7
    P_=[sh(7,'brz',f(0,0,0),R_,(R,36,5)),torus('brz',f(0,0,2),R_,R-3,9.5),torus('brzd',f(0,0,9),R_,R-22,3.4)]
    for s in(-1,1):
        L=[(0,-86),(s*20,-34),(s*40,20),(s*58,72)]
        P_+=[cap(f(*a,dome(*a)),f(*b,dome(*b)),11.5,11.5,'crst') for a,b in zip(L,L[1:])]
    return P_,f,dome
def pole(g,an,fr,re,tip,spike,z=30.):      # g grip, an degrees, fr/re wood in front of / behind the hand
    a=math.radians(an); c,s=math.cos(a),math.sin(a); f=lambda u,v=0:(g[0]+c*u-s*v,g[1]+s*u+c*v,z); P_=[cap(f(-re),f(fr),8.5,8.,'ash')]
    P_.append(cap(f(-22),f(24),10.5,10.5,'brzd'))
    if tip: R_=rz(a-math.pi/2); P_+=[cap(f(fr-4),f(fr+20),12,9,'brzd'),sh(4,'blade',f(fr+66),R_,(21,56,7,66))]
    if spike: P_+=[cap(f(-re+2),f(-re-16),12.5,11,'brzd'),cap(f(-re-14),f(-re-84),10.5,1.6,'brz')]
    return P_,f
def katana(g,an,cs=1,z=34.,glow=0.):     # an: direction of the blade; cs: which side the edge curves
    a=math.radians(an); c,s=math.cos(a),math.sin(a); L=250.; b=lambda u:-cs*17*(u/L)**2*1.35 if u>0 else 0; f=lambda u,dz=0:(g[0]+c*u-s*b(u),g[1]+s*u+c*b(u),z+dz)
    P_=[cap(f(-52),f(34),8.6,8.2,'lacq')]+[cap(f(u-3),f(u+3),9.8,9.8,'ivo') for u in(-40,-22,-4,14)]
    P_.append(sh(2,'gold',f(42),rz(a),(4.5,21,17,4)))
    n=9; U=[48+(L)*i/n for i in range(n+1)]
    for i in range(n): u0,u1=U[i],U[i+1]; m=f((u0+u1)/2); q0,q1=f(u0),f(u1); aa=math.atan2(q1[1]-q0[1],q1[0]-q0[0]); w=9.5 if i<n-1 else 8.; P_.append(sh(2,'blade',m,rz(aa),((u1-u0)/2+2,w,3.4,2.4)) if i<n-1 else sh(4,'blade',f((u0+u1)/2),rz(aa-math.pi/2),(9.5,(u1-u0)/2+4,4,30)))
    return P_,f
def xiphos(g,an,z=30.):
    a=math.radians(an); c,s=math.cos(a),math.sin(a); f=lambda u:(g[0]+c*u,g[1]+s*u,z); R_=rz(a-math.pi/2)
    return [cap(f(-26),f(16),7.5,7.5,'brzd'),cap(f(-34),f(-33),11,11,'brz'),sh(2,'brz',f(24),rz(a),(6,25,9,4)),sh(4,'blade',f(112),R_,(18,90,7,70))],f
def yumi(g,an,draw,z=26.,sl=1):          # tall bow, gripped below the middle; an: arrow direction ; draw px
    a=math.radians(an); c,s=math.cos(a),math.sin(a); up,dn=430.,232.; bend=1+draw/420.; w=lambda u:(math.sin(max(0,u)*math.pi*.5)**1.5)
    f=lambda x,y:(g[0]+c*x-s*y,g[1]+s*x+c*y,z)      # x toward the enemy, y down
    shp=lambda k,L:f(-(26+46*bend)*k**1.75+ (24*(k-.80)/.2 if k>.80 else 0),L*k*(1-.10*(bend-1)))
    T_=[shp(k/8,-up*(1 if sl>0 else 1)) for k in range(9)]; B_=[shp(k/6,dn) for k in range(7)]; P_=[cap(p,q,9-3.5*i/8,9-3.5*(i+1)/8,'bow_') for i,(p,q) in enumerate(zip(T_,T_[1:]))]+[cap(p,q,9-3*i/6,9-3*(i+1)/6,'bow_') for i,(p,q) in enumerate(zip(B_,B_[1:]))]
    for Q_ in(T_,B_): P_+=[cap(Q_[i],lp3(Q_[i],Q_[i+1],.18),10.5,10.5,'rat') for i in range(1,len(Q_)-1)]
    P_.append(cap(f(0,-24),f(0,26),11.5,11.5,'crst')); return P_,T_[-1],B_[-1]
def arrow(p,an,z=30.,L=300.,cutn=0.):
    a=math.radians(an); c,s=math.cos(a),math.sin(a); f=lambda u,v=0,dz=0:(p[0]+c*u-s*v,p[1]+s*u+c*v,z+dz)      # p = the point of the head
    P_=[cap(f(-L),f(-26),4.2,4.2,'rat'),sh(4,'blade',f(-14),rz(a-math.pi/2),(9,16,4,20))]
    P_+=[sh(2,'fea',f(-L+34),rz(a),(30,15,1.8,1.6)),sh(2,'crst',f(-L+34),rz(a),(8,15.6,2.4,1.6))]; return P_

def axe(g,an,z=34.,s=1.,m='axh'):        # Dane axe: long haft, two crescent blades
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u,v=0,dz=0:(g[0]+(c*u-sn*v)*s,g[1]+(sn*u+c*v)*s,z+dz)
    P_=[cap(f(-150),f(206),8.6*s,8.2*s,'lea'),cap(f(-156),f(-148),12*s,12*s,'vir')]+[cap(f(u),f(u+10),10.6*s,10.6*s,'gold') for u in(-104,-30,60,120)]
    P_+=[cap(f(150),f(214),13.5*s,14.5*s,'vir'),cap(f(214),f(262),10*s,1.5*s,m)]
    for sg in(1,-1):
        k=1. if sg>0 else .80; N_=11
        for i in range(N_):       # the blade: thin plates side by side, wide at the edge
            q=(i-(N_-1)/2)/((N_-1)/2); r_=(92-13*q*q)*k; r0=13+10*q*q; f0,f1=f(182+q*(17+r0*.25),sg*r0),f(182+q*70*k,sg*r_); d_=math.dist(f0[:2],f1[:2]); mid=((f0[0]+f1[0])/2,(f0[1]+f1[1])/2,z); aa=math.atan2(f1[1]-f0[1],f1[0]-f0[0]); P_.append(sh(2,m,mid,rz(aa),(d_/2+2,(15+1.*k)*s,3.8*s,1.5*s),5.))
        for i in range(12): q0,q1=(i-6)/6.,(i-5)/6.; P_.append(cap(f(182+q0*76*k,sg*(94-13*q0*q0)*k),f(182+q1*76*k,sg*(94-13*q1*q1)*k),4.4*s,4.4*s,'blade',2.*s))
    return P_
def lsword(g,an,z=34.,s=1.):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u:(g[0]+c*u*s,g[1]+sn*u*s,z); R_=rz(a-math.pi/2)
    return [cap(f(-46),f(26),8*s,8.4*s,'lacq'),cap(f(-56),f(-55),14*s,14*s,'gold')]+[cap(f(u),f(u+3),9.6*s,9.6*s,'gold') for u in(-30,-10,10)]+[sh(2,'gold',f(33),rz(a),(6.5*s,40*s,9*s,5*s)),sh(4,'blade',f(160),R_,(15*s,128*s,7*s,54*s)),sh(2,'vir',f(104),R_,(3.4*s,74*s,8.2*s,2*s))]
def body8(p,who,face,cape=None,mouth=0.):
    P_=[]; q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2])); VK=who=='V'; hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head'); ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; R_=55.
    hc=(nk[0]+ux*(R_+10),nk[1]+uy*(R_+10),0.); fx,fy=-uy*face,ux*face
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; TL=math.hypot(tx,ty) or 1; tx/=TL; ty/=TL; bx,by=-ty*face,tx*face; tp=lambda u,v,z=0:(hp[0]+tx*u*TL+bx*v,hp[1]+ty*u*TL+by*v,z)
    BC='vsk' if VK else 'ksd'; w=1.18 if VK else 1.
    P_+=[cap((*hp[:2],0),(*ch[:2],0),25*w,30*w,'trs' if VK else 'ksd',8.),cap((*ch[:2],0),(*nk[:2],0),31*w,20*w,BC,10.),cap((*nk[:2],0),hc,16,15,BC,8.)]
    if VK:
        P_+=[cap(tp(.36,2),tp(.84,3),36,42,'lea',12.),cap(tp(.20,0),tp(.21,0),37,37,'gold',3.),cap(tp(.22,30,14),tp(.22,31,14),13,13,'vir',2.)]
        P_+=[cap(tp(.36,-26,26),tp(.86,34,24),5.5,5.5,'gold',2.),cap(tp(.36,34,26),tp(.86,-26,24),5.5,5.5,'gold',2.)]
        for i in range(5): v=-28+i*14; P_.append(cap(tp(.18,v,14),tp(-.20-.05*(i%2),v*1.4,18),9.5,8,'fur' if i%2 else 'fur2',2.))
    else:
        P_+=[cap(tp(.34,2),tp(.90,3),35,41,'tab',12.),cap(tp(.60,-2,10),tp(.88,2,10),34,35,'kst',10.),cap(tp(.22,0),tp(.23,0),34,34,'gold',3.),cap(tp(.50,14,33),tp(.86,14,37),4.6,4.6,'gold',1.),cap(tp(.71,-2,38),tp(.71,29,36),4.6,4.6,'gold',1.)]
        for i in range(4): v=-24+i*16; P_.append(sh(2,'tab',tp(-.06,v*1.12,17),rz(math.atan2(by,bx)),(10,34,8,4),4.))
        P_+=[cap(tp(-.24,-30,18),tp(-.24,32,18),4,4,'gold',2.)]
    for s in'LR':
        sg=1. if s=='L' else -1.; a=q('sh'+s); a=(a[0],a[1],sg*24.); e,h=q('el'+s),q('ha'+s); e=(*e[:2],sg*30.); h=(*h[:2],26+sg*10)
        P_+=[cap((*ch[:2],0),a,24*w,22*w,BC,12.),cap(a,e,22*w,17*w,BC,6.),cap(e,lp3(e,h,.6),17*w,15*w,BC,6.),cap(lp3(e,h,.30),lp3(e,h,.78),18.5*w,17.5*w,'lea' if VK else 'kst',3.),cap(lp3(e,h,.80),h,16,19,'vsk' if VK else 'kst',4.)]
        an=math.atan2(h[1]-e[1],h[0]-e[0]); P_.append(cap(h,(h[0]+math.cos(an)*9,h[1]+math.sin(an)*9,h[2]+2),23 if VK else 22,21,'vsk' if VK else 'ksd',6.)); d=math.atan2(e[1]-a[1],e[0]-a[0])
        if VK: P_+=[cap(lp3(e,h,.34),lp3(e,h,.36),20.5*w,20.5*w,'gold',1.),cap(lp3(e,h,.72),lp3(e,h,.74),19.5*w,19.5*w,'gold',1.)]
        else: P_+=[cap(e,(e[0]+.5,e[1],e[2]),23,23,'kst',4.)]+[cap((a[0]+math.cos(d)*u-math.sin(d)*0,a[1]+math.sin(d)*u,a[2]+sg*4),(a[0]+math.cos(d)*(u+1),a[1]+math.sin(d)*(u+1),a[2]+sg*4),r_,r_,m_,2.) for u,r_,m_ in((-6,35,'kst'),(18,31,'ksd'),(36,27,'kst'))]
        a=q('th'+s); a=(*a[:2],sg*16.); k,f,to=q('kn'+s),q('ft'+s),q('to'+s); k=(*k[:2],sg*28.); f=(*f[:2],sg*28.); to=(to[0],to[1],sg*28.+4)
        P_+=[cap((*hp[:2],0),a,25*w,25*w,'trs' if VK else 'ksd',10.),cap(a,k,26*w,20*w,'trs' if VK else 'ksd',7.),cap(k,f,20*w,17*w,'trs' if VK else 'ksd',6.)]
        if VK: P_+=[cap(lp3(k,f,.40),lp3(k,f,.96),24,20,'fur',4.),cap(lp3(k,f,.40),lp3(k,f,.42),27,27,'fur2',4.)]+[cap(lp3(k,f,u),lp3(k,f,u+.02),24.5,24.5,'gold',1.) for u in(.60,.80)]+[cap(f,to,21,16,'lea',7.)]
        else: P_+=[cap(lp3(a,k,.25),lp3(a,k,.85),27,23,'kst',4.),cap(lp3(k,f,.08),lp3(k,f,.90),23,19.5,'kst',3.),cap(k,lp3(k,f,.04),26,25,'gold',4.),cap(f,to,20,14,'kst',7.)]
    o=lambda a,b,k=1.,z=1.:(hc[0]+fx*a*R_*k+ux*b*R_*k,hc[1]+fy*a*R_*k+uy*b*R_*k,R_*k*z*math.sqrt(max(.02,1-a*a-b*b))); M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]])
    if VK:
        for i in range(9): q_=-.9+i*.24; P_.append(cap((nk[0]+bx*q_*34+tx*4,nk[1]+by*q_*34+ty*4,10*(1-q_*q_)),(nk[0]+bx*q_*62-tx*26,nk[1]+by*q_*62-ty*26,16*(1-q_*q_)+4),21,13,'fur' if i%2 else 'fur2',5.))     # fur collar
        P_.append(cap(hc,(hc[0]+.5,hc[1],0),R_,R_,'vsk')); P_+=[sh(8,'vir',(hc[0]+ux*5,hc[1]+uy*5,0),M_,(63,-4,0,0)),cap(o(-1.02,.10,1.10,.9),o(1.10,.10,1.12,.9),8.5,8.5,'gold',2.),cap(o(-.02,.12,1.16),o(.02,.98,1.16),6,5,'gold',2.),cap(o(.70,.12,1.2),o(.82,-.22,1.2),7.5,5,'gold',2.)]
        for zz,k_ in((38,1.),(-38,.94)):         # horns
            b=[(hc[0]+fx*v*k_+ux*w_*k_,hc[1]+fy*v*k_+uy*w_*k_,zz) for v,w_ in((-14,40),(-44,66),(-52,100),(-34,134),(-6,156))]; P_+=[cap(b[i],b[i+1],17-3.6*i,17-3.6*(i+1),'hornm',3.) for i in range(4)]+[cap(b[0],lp3(b[0],b[1],.3),19,18.5,'gold',2.)]
        for c0,w_,r0 in((.68,.24,.085),(.20,.28,.10)): P_+=[cap(o(c0-w_*.5,-.02,1.05),o(c0+w_*.5,-.13,1.05),r0*R_*1.4,r0*R_,'eyi')]
        sw=[(-.35,60),(-.10,92),(.18,112),(.46,120),(.72,104),(.95,74)]        # beard, in plaits
        for i,(c_,l) in enumerate(sw): b0=o(c_*.9,-.45,1.04,.8); b1=(hc[0]+fx*c_*50-ux*l,hc[1]+fy*c_*50-uy*l,14-4*abs(i-3)); P_.append(cap(b0,b1,20,8,'beard',7.)); P_.append(cap(lp3(b0,b1,.80),lp3(b0,b1,.83),11,10.5,'gold',1.)) if i in(2,3,4) else None
        P_+=[cap(o(.40,-.34,1.10),o(.98,-.38,1.10,.9),9,7,'beard',5.)]
        if mouth>0: P_.append(cap(o(.62,-.52,1.32),o(.84,-.52,1.32),4+9*mouth,3+7*mouth,'vis',2.))
    else:
        P_+=[cap(hc,(hc[0]+.5,hc[1],0),58,58,'kst'),cap((hc[0]+ux*16,hc[1]+uy*16,0),(hc[0]-ux*50,hc[1]-uy*50,0),58,52,'kst',10.),cap((hc[0]-ux*56,hc[1]-uy*56,0),(hc[0]-ux*62,hc[1]-uy*62,0),50,46,'ksd',4.)]
        oh=lambda a,b,e=3.:(hc[0]+fx*a*(58+e)+ux*b*55,hc[1]+fy*a*(58+e)+uy*b*55,(58+e-6*max(0,-b))*math.sqrt(max(.02,1-a*a)))
        for a0,a1 in((-.10,.18),(.18,.44),(.44,.68),(.68,.86),(.86,.97)): P_+=[cap(oh(a0,.09,1),oh(a1,.09,1),8.6,8.6,'vis'),cap(oh(a0,.31,2),oh(a1,.31,2),4.4,4.4,'gold',1.),cap(oh(a0,-.12,2),oh(a1,-.12,2),4.4,4.4,'gold',1.)]
        P_+=[cap(oh(.52,.80,-4),oh(.56,.2,3),6,6,'gold',2.),cap(oh(.56,.2,3),oh(.54,-1.0,1),6,6,'gold',2.)]
        P_+=[cap(oh(.18,.10,6),oh(.38,.07,6),7.4,5.6,'eyc'),cap(oh(.70,.09,6),oh(.84,.07,6),7,5.2,'eyc')]+[cap(oh(a_,b_,1),oh(a_+.01,b_,1),3.6,3.6,'vis') for b_ in(-.36,-.56,-.76) for a_ in(.20,.36,.72,.84)]
        for i in range(9): q_=i/8.; an_=-.2+q_*2.0; b0=(hc[0]+(ux*math.cos(an_)-fx*math.sin(an_))*(60+34*math.sin(q_*2.6)),hc[1]+(uy*math.cos(an_)-fy*math.sin(an_))*(60+34*math.sin(q_*2.6)),0); P_.append(cap(b0,(b0[0]-fx*16-ux*6,b0[1]-fy*16-uy*6,0),21-9*abs(q_-.35),19-9*abs(q_-.35),'plm',6.))      # plume
        P_.append(cap(o(0,1.,1.),o(0,1.18,1.),12,10,'gold',2.))
    if cape is not None:
        for (a,b,ra,rb_,m_) in cape: P_.append(cap(a,b,ra,rb_,m_,14.))
    return P_
def floor_clip(P_):
    for p in P_:
        r_=p[9] if p[0]==0 else 14; p[4]=min(p[4],-r_*.9)
        if p[0]==0: p[7]=min(p[7],-p[10]*.9)
    return P_
if __name__=='__main__':
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorWHITE)
    def dr(P_,tr): r=render(P_,tr); c.drawImage(img(r[0]),r[1],r[2])
    for i,(M_,w_,t_,cx,cy) in enumerate(((V,'V',6.3,280,600),(K_,'K',5.6,800,600),(V,'V',2.45,300,1150),(K_,'K',4.62,760,1250),(V,'V',24.4,280,1850),(K_,'K',23.5,800,1850))):
        p,g,an,r=M_.rig(t_); x=r['x']; tr=(cx,cy+(r['y']-262 if i in(2,) else 0)*0+0,0,.98,x); 
        if i==2: p[:,1]+=r['y']-280; g=(g[0],g[1]+r['y']-280)
        nk=p[J['neck']]; f=r['f']; cp=[((nk[0]-f*(14+j*(16+c_*7)),nk[1]+14+j*44,-26.-c_*4),(nk[0]-f*(14+(j+1)*(16+c_*7)),nk[1]+14+(j+1)*44,-28.-c_*4),17+j*1.2,18+j*1.2,'fur' if w_=='V' else 'tab') for c_ in range(3) for j in range(6)]
        dr(body8(p,w_,f,cp,1. if i==4 else 0)+(axe(g,an) if w_=='V' else lsword(g,an)),tr)
    s.makeImageSnapshot().save('/tmp/ref/m.png',skia.kPNG)
