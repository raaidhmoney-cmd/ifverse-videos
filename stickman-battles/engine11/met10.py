from met6 import *
import met6
from scene10 import *
for n,c,ro,em in(('brz',(.96,.60,.20),.13,0),('brzd',(.62,.34,.12),.2,0),('skin',(.86,.50,.28),.22,.03),('crst',(.86,.05,.06),.42,.08),('cape',(.80,.035,.06),.85,.16),('ind',(.07,.10,.36),.16,.02),('lace',(.10,.28,.92),.24,.06),('lacq',(.035,.04,.075),.10,0),('ivo',(.94,.92,.86),.3,.08),('ash',(.72,.50,.27),.42,.05),('bow_',(.09,.07,.08),.18,0),('rat',(.88,.68,.34),.35,.05),('hrs',(.20,.105,.06),.26,.02),('mane',(.03,.025,.03),.5,0),('menp',(.40,.02,.05),.2,0),('fea',(.97,.96,.92),.5,.15),('pco',(.03,.25,.36),.30,.05),('pcd',(.02,.13,.20),.34,.03),('psk',(.95,.63,.44),.26,.035),('psh',(.95,.93,.88),.45,.12),('pht',(.075,.06,.085),.30,.03),('pbd',(.88,.08,.09),.40,.08),('pbr',(.60,.21,.05),.5,.05),('hsk',(.58,.33,.16),.24,.03),('hwh',(.97,.95,.90),.42,.12),('hbl',(.05,.17,.78),.18,.08),('htq',(.05,.78,.74),.16,.12),('gem',(.35,1.,.80),.1,1),('irn',(.20,.20,.24),.22,0),('brz',(.80,.46,.20),.14,0),('eyg',(1.,.93,.45),.2,1),('nsu',(.105,.075,.20),.24,.015),('nsd',(.055,.04,.105),.34,.01),('nvi',(.56,.14,.98),.24,.14),('nst',(.42,.42,.56),.10,0),('eyv',(.93,.70,1.),.2,1),('gsk',(.86,.50,.29),.24,.035),('gbz',(1.,.66,.22),.11,0),('gbd',(.62,.36,.12),.20,0),('gle',(.33,.15,.07),.4,0),('grd',(.90,.09,.05),.5,.09),('hai',(.09,.05,.03),.5,0),('eyw',(1.,1.,.97),.2,.8),('eyf',(1.,.72,.22),.2,1),('bark',(.42,.25,.13),.7,.03),('vsk',(.93,.66,.46),.26,.04),('fur',(.34,.20,.11),.85,.03),('fur2',(.55,.37,.22),.85,.05),('beard',(.92,.44,.10),.6,.06),('vir',(.40,.46,.54),.16,0),('hornm',(.93,.88,.74),.25,.06),('trs',(.12,.30,.42),.6,.05),('lea',(.36,.18,.08),.4,0),('kst',(.80,.84,.92),.07,0),('ksd',(.40,.44,.54),.14,0),('tab',(.90,.03,.09),.5,.08),('plm',(.98,.06,.12),.6,.14),('axh',(.70,.80,.90),.06,0),('icb',(.62,.93,1.),.05,.22),('vis',(.02,.015,.03),.4,0),('eyc',(1.,.30,.34),.2,1),('eyi',(.70,1.,1.),.2,1)): mat(n,c,ro,em,.12 if n in('cape','mane','fur','fur2','bark') else 1)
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
def body9(p,who,face,cape=None,mouth=0.,vis=0,arm=1,pal=None,drawn=False):
    """who 'N' ninja / 'G' gladiator ; vis: 0 helmet whole, 1 visor gone, 2 helmet gone ; arm: shoulder plate still on"""
    P_=[]; q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2])); NJ=who=='N'; hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head'); ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; k=.94 if NJ else 1.10; R_=55.*k
    hc=(nk[0]+ux*(R_+9),nk[1]+uy*(R_+9),0.); fx,fy=-uy*face,ux*face
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; TL=math.hypot(tx,ty) or 1; tx/=TL; ty/=TL; bx,by=-ty*face,tx*face; tp=lambda u,v,z=0:(hp[0]+tx*u*TL+bx*v,hp[1]+ty*u*TL+by*v,z)
    BC='nsu' if NJ else 'gsk'; w=.92 if NJ else 1.28; LG='nsu' if NJ else 'gsk'
    P_+=([] if NJ else [cap(tp(-.04,0),tp(.10,0),36,34,'grd',8.)])+[cap((*hp[:2],0),(*ch[:2],0),25*w,30*w,BC,8.),cap((*ch[:2],0),(*nk[:2],0),32*w,21*w,BC,10.),cap((*nk[:2],0),hc,15*w,14*w,BC,8.)]
    if NJ:
        P_+=[cap(tp(.30,2),tp(.86,2),29,33,'nsd',10.),cap(tp(.20,0),tp(.21,0),30,30,'nvi',3.),cap(tp(.34,30,14),tp(.92,-18,22),5.5,5.5,'nvi',2.),cap(tp(.34,-24,18),tp(.92,24,22),5.5,5.5,'nvi',2.),cap(tp(.62,3,33),tp(.63,3,33),9,9,'nst',1.)]
        P_+=[cap(tp(.05,-46,-22),tp(.98,-34,-22),10,11,'nsd'),cap(tp(.94,-35,-22),tp(1.0,-34,-22),13,13,'nst')]+([] if drawn else [cap(tp(1.02,-34,-22),tp(1.46,-28,-22),8.5,8.5,'nvi'),cap(tp(1.0,-34,-22),tp(1.02,-34,-22),17,17,'nst')])
        for i in range(3): v=-20+i*20; P_.append(cap(tp(.16,v,10),tp(-.16,v*1.5,16),10,9,'nsd',3.))
    else:
        P_+=[cap(tp(.74,15,20),tp(.76,16,20),23,23,'gsk',12.),cap(tp(.74,-14,20),tp(.76,-14,20),21,21,'gsk',12.)]+[cap(tp(.52-.15*i,sd*10+2,28),tp(.52-.15*i,sd*12+2,28),10.5,10.5,'gsk',5.) for i in range(3) for sd in(-1,1)]
        P_+=[cap(tp(.12,0),tp(.13,0),39,39,'gle',4.),cap(tp(.13,34,10),tp(.13,35,10),15,15,'gbz',2.),cap(tp(.30,-30,28),tp(.96,24,30),6.5,6.5,'gle',2.)]
        for i in range(6): v=-32+i*13; P_.append(cap(tp(.04,v,15),tp(-.30-.05*(i%2),v*1.45,20),9,9.5,'grd' if i%2 else 'gle',2.)); P_.append(cap(tp(-.30-.05*(i%2),v*1.45,22),tp(-.31-.05*(i%2),v*1.45,22),9.8,9.8,'gbz',1.)) if i%2==0 else None
    for s in'LR':
        sg=1. if s=='L' else -1.; a=q('sh'+s); a=(a[0],a[1],sg*(22. if NJ else 32.)); e,h=q('el'+s),q('ha'+s); e=(*e[:2],sg*(28. if NJ else 36.)); h=(*h[:2],30+sg*12)
        P_+=[cap((*ch[:2],0),a,24*w,22*w,BC,12.),cap(a,e,21*w,16.5*w,BC,6.),cap(lp3(a,e,.35),lp3(a,e,.62),(20 if NJ else 26),(19 if NJ else 24),BC,8.),cap(e,lp3(e,h,.7),17*w,14.5*w,BC,6.)]
        dx,dy=h[0]-e[0],h[1]-e[1]; dl=math.hypot(dx,dy) or 1; dx/=dl; dy/=dl
        if NJ: P_+=[cap(lp3(e,h,.25),lp3(e,h,.80),18,17,'nst',3.)]+[cap(lp3(e,h,u),lp3(e,h,u+.02),19.2,19.2,'nvi',1.) for u in(.30,.52,.74)]; P_+=fist((h[0]+dx*8,h[1]+dy*8),(dx,dy),21,h[2],'nsd')
        else:
            P_+=[cap(lp3(e,h,.28),lp3(e,h,.86),23,22,'gle',3.)]+[cap(lp3(e,h,u),lp3(e,h,u+.03),24.4,24.4,'gbz',1.) for u in(.32,.56,.80)]; P_+=fist((h[0]+dx*10,h[1]+dy*10),(dx,dy),26,h[2],'gsk')
            d=math.atan2(e[1]-a[1],e[0]-a[0])
            if s=='L' and arm: P_+=[cap((a[0]+math.cos(d)*u,a[1]+math.sin(d)*u,a[2]+4),(a[0]+math.cos(d)*(u+1),a[1]+math.sin(d)*(u+1),a[2]+4),r_,r_,m_,2.) for u,r_,m_ in((-8,41,'gbz'),(16,37,'gbd'),(36,33,'gbz'),(56,29,'gbd'))]
            else: P_+=[cap(a,(a[0]+math.cos(d)*20,a[1]+math.sin(d)*20,a[2]),31,27,'gsk',8.)]
        a=q('th'+s); a=(*a[:2],sg*16.); k_,f,to=q('kn'+s),q('ft'+s),q('to'+s); k_=(*k_[:2],sg*28.); f=(*f[:2],sg*28.); to=(to[0],to[1],sg*28.+4)
        P_+=[cap((*hp[:2],0),a,25*w,25*w,LG if NJ else 'grd',10.),cap(a,k_,26*w,19*w,LG,7.)]+([] if NJ else [cap(a,lp3(a,k_,.46),28.5*w,26.5*w,'grd',5.),cap(lp3(a,k_,.46),lp3(a,k_,.49),27.5*w,27.5*w,'gbz',1.)])+[cap(k_,k_,1,1,LG),cap(k_,f,19*w,15*w,LG,6.),cap(lp3(k_,f,.12),lp3(k_,f,.42),21*w,20*w,LG,8.)]
        if NJ: P_+=[cap(lp3(k_,f,.34),lp3(k_,f,.94),19.5,17,'nst',3.),cap(lp3(k_,f,.36),lp3(k_,f,.38),21,21,'nvi',1.),cap(lp3(k_,f,.86),lp3(k_,f,.88),19,19,'nvi',1.),cap(f,to,18,13.5,'nsd',7.)]
        else: P_+=[cap(lp3(k_,f,.14),lp3(k_,f,.92),25,20.5,'gbz',3.),cap(k_,lp3(k_,f,.05),27,26,'gbd',4.),cap(lp3(k_,f,.52),lp3(k_,f,.54),24.8,24.8,'grd',1.),cap(f,to,21,16,'gle',7.)]
    o=lambda a,b,q_=1.,z=1.:(hc[0]+fx*a*R_*q_+ux*b*R_*q_,hc[1]+fy*a*R_*q_+uy*b*R_*q_,R_*q_*z*math.sqrt(max(.02,1-a*a-b*b))); M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]])
    if NJ:
        P_+=[cap(hc,(hc[0]+.5,hc[1],0),R_,R_,'nsu'),cap(o(.10,.06,.98),o(.80,.02,1.0,.9),13,11,'gsk',3.)]
        for c0,w_,r0 in((.72,.24,.085),(.26,.30,.10)): P_.append(cap(o(c0-w_*.5,.12,1.12),o(c0+w_*.5,-.02,1.12),r0*R_*1.45,r0*R_*.95,'eyv'))
        P_+=[cap(o(-.95,.42,1.05,.9),o(.10,.42,1.06),8.,8.5,'nvi',2.),cap(o(.10,.42,1.06),o(.92,.34,1.06,.9),8.5,8.,'nvi',2.),cap(o(.22,.42,1.12),o(.62,.40,1.14),9.5,9.5,'nst',1.)]     # headband with a plate
        P_+=[cap(o(.05,-.42,1.02),o(.90,-.40,1.02,.9),16,12,'nsd',9.),cap(o(-.2,-.70,1.02),o(.5,-.72,1.02),13,13,'nvi',6.)]
        for i in range(3): P_.append(cap(o(-.98,.42-.05*i,1.06,.2),(hc[0]-fx*(R_+30+22*i)-ux*(-14+13*i),hc[1]-fy*(R_+30+22*i)-uy*(-14+13*i),6-i*4),7,4,'nvi',3.))
        P_+=[cap(o(-.30,.98,.98,.3),(hc[0]-fx*34+ux*(R_+26),hc[1]-fy*34+uy*(R_+26),0),14,8,'nsd',6.)]
    else:
        P_.append(cap(hc,(hc[0]+.5,hc[1],0),R_,R_,'gsk'))
        if vis>=1:       # his face: eyes, brows, nose, teeth
            for c0,w_ in((.70,.26),(.20,.30)): P_+=[cap(o(c0-w_*.5,.08,1.04),o(c0+w_*.5,.0,1.04),8,7,'eyw'),cap(o(c0+.05,.03,1.14),o(c0+.06,.03,1.14),4.6,4.6,'vis'),cap(o(c0-w_*.62,.30,1.06),o(c0+w_*.62,.12,1.08),6,5.4,'hai',2.)]
            P_+=[cap(o(.52,.02,1.10),o(.60,-.20,1.18),6.5,8.5,'gsk',4.)]; mo=max(.25,mouth); P_+=[cap(o(.30,-.44-.06*mo,1.04),o(.76,-.44-.06*mo,1.04),6+9*mo,5+8*mo,'vis',3.),cap(o(.32,-.40+.02*mo,1.14),o(.74,-.40+.02*mo,1.14),4.2,4.2,'ivo')]
            P_+=[cap(o(-.1,-.62,1.0),o(.62,-.74,1.0),13,11,'hai',8.)]
        if vis<2:
            P_+=[sh(8,'gbz',(hc[0]+ux*6,hc[1]+uy*6,0),M_,(R_+9,-2,0,0)),cap(o(-1.18,.12,1.06,.7),o(1.28,.06,1.08,.7),8.5,8.5,'gbz',3.),cap(o(-1.0,-.02,1.1,.9),o(-.72,-.72,1.06,.8),17,13,'gbz',8.)]
            for i in range(10): an=-1.0+i*.26; dx_,dy_=math.sin(-an+.2),math.cos(-an+.2); b0=(hc[0]+(fx*dx_+ux*dy_)*(R_+9),hc[1]+(fy*dx_+uy*dy_)*(R_+9),0); l=R_+50+10*math.sin(i*.5); P_.append(cap(b0,(hc[0]+(fx*dx_+ux*dy_)*l,hc[1]+(fy*dx_+uy*dy_)*l,0),13,14,'grd',6.))
            for i in range(9): an=-1.0+i*.27; an2=an+.27; e_=lambda A_:(hc[0]+(fx*math.sin(-A_+.2)+ux*math.cos(-A_+.2))*(R_+13),hc[1]+(fy*math.sin(-A_+.2)+uy*math.cos(-A_+.2))*(R_+13),0); P_.append(cap(e_(an),e_(an2),9,9,'gbd'))
            if vis==0:
                for b_ in(.02,-.20,-.42,-.64): P_.append(cap(o(-.08,b_,1.16),o(.55,b_,1.24),4.6,4.6,'gbd')); P_.append(cap(o(.55,b_,1.24),o(.98,b_*.9,1.16,.8),4.6,4.4,'gbd'))
                for a_ in(-.08,.22,.52,.80): P_.append(cap(o(a_,.06,1.2),o(a_,-.68,1.2),4.6,4.6,'gbz'))
                P_+=[cap(o(.12,-.04,1.10),o(.36,-.06,1.10),6,5,'eyf'),cap(o(.66,-.05,1.10),o(.82,-.07,1.08),6,5,'eyf')]
        else: P_+=[cap(o(-.35,.66,.94,.5),o(.25,.80,.94,.5),26,20,'hai',10.),cap(o(-.72,.25,.98,.6),o(-.55,.55,.96,.6),18,20,'hai',10.)]
    if cape is not None:
        for (a,b,ra,rb_,m_) in cape: P_.append(cap(a,b,ra,rb_,m_,9.))
    return P_
def frame_o(hc,fx,fy,ux,uy,R_): return lambda a,b,q_=1.,z=1.:(hc[0]+fx*a*R_*q_+ux*b*R_*q_,hc[1]+fy*a*R_*q_+uy*b*R_*q_,R_*q_*z*math.sqrt(max(.02,1-a*a-b*b)))
def nemes(hc,fx,fy,ux,uy,R_):         # the striped cloth and the cobra of a king
    P_=[]; o=frame_o(hc,fx,fy,ux,uy,R_); M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]]); P_.append(sh(8,'gbz',(hc[0]+ux*5-fx*3,hc[1]+uy*5-fy*3,0),M_,(R_+8,1,0,0)))
    f=lambda a,b,z=0:(hc[0]+(fx*a+ux*b)*R_,hc[1]+(fy*a+uy*b)*R_,z*R_)
    for i in range(6): t=i/5; P_.append(cap(f(-.35-.62*t,.98-.55*t,.10),f(-1.02-.52*math.sin(t*2.2),.35-1.55*t,.05),12.5,15,'hbl' if i%2 else 'gbz',3.))
    for i in range(5): P_.append(cap(f(-1.02-.12*(i%2),-.15-.30*i,.1),f(-.72,-.22-.30*i,.45),12,11.5,'hbl' if i%2 else 'gbz',2.))
    for i in range(6): P_.append(cap(f(-.30+.02*i,-.30-.24*i,.92),f(.02+.02*i,-.32-.24*i,.92),9.5,9.5,'gbz' if i%2 else 'hbl',2.))          # lappet over the shoulder
    P_+=[cap(o(-.95,.30,1.09,.8),o(.98,.24,1.10,.8),8.5,8.5,'gbz',2.),cap(o(-.55,.32,1.12),o(-.25,.31,1.12),7,7,'htq'),cap(o(.15,.30,1.14),o(.45,.29,1.14),7,7,'htq')]
    P_+=[cap(f(1.02,.32,.1),f(1.16,.66,.1),6,7,'gbz',4.),cap(f(1.16,.66,.1),f(1.20,.98,.1),12,9,'gbz',4.),cap(f(1.20,.98,.1),f(1.42,1.02,.1),7.5,5,'gbz',4.),cap(f(1.22,.80,.32),f(1.22,.82,.32),4.5,4.5,'pbd')]
    return P_
def tricorn(hc,fx,fy,ux,uy,R_):
    o=frame_o(hc,fx,fy,ux,uy,R_); M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]]); f=lambda a,b,z=0:(hc[0]+(fx*a+ux*b)*R_,hc[1]+(fy*a+uy*b)*R_,z*R_)
    P_=[cap(f(-.45,.78),f(.40,.80),32,30,'pht',10.),cap(f(-.30,1.12),f(.25,1.14),26,24,'pht',10.)]
    pts=[(-1.62,.98),(-1.10,.64),(-.25,.62),(.55,.60),(1.18,.56),(1.62,.80)]
    P_+=[cap(f(*a,.30),f(*b,.30),13,13,'pht',5.) for a,b in zip(pts,pts[1:])]+[cap(f(a[0],a[1]+.17,.34),f(b[0],b[1]+.17,.34),4.6,4.6,'gbz') for a,b in zip(pts,pts[1:])]
    up=[(-1.35,.98),(-.55,1.42),(.35,1.50),(1.25,.92)]; P_+=[cap(f(*a,.12),f(*b,.12),17,17,'pht',8.) for a,b in zip(up,up[1:])]+[cap(f(a[0],a[1]+.22,.16),f(b[0],b[1]+.22,.16),5,5,'gbz') for a,b in zip(up,up[1:])]
    P_+=[cap(f(.20,1.02,.62),f(.21,1.02,.62),11,11,'ivo'),cap(f(.20,.84,.62),f(.26,.84,.62),6,6,'ivo'),cap(f(.10,1.03,.80),f(.11,1.03,.80),3.2,3.2,'vis'),cap(f(.30,1.03,.80),f(.31,1.03,.80),3.2,3.2,'vis')]
    P_+=[cap(f(-1.05,1.00,.2),f(-1.75,1.55,.1),7,9,'pbd',6.),cap(f(-1.75,1.55,.1),f(-2.25,1.45,.1),9,4,'pbd',6.)]          # a feather
    return P_
def body10(p,who,face,cape=None,mouth=0.,hat=True,gun=0.,shock=0.,eyeg=0.):
    """who 'P' pirate / 'H' pharaoh"""
    P_=[]; q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2])); PI_=who=='P'; hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head'); ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; k=1.0 if PI_ else 1.07; R_=55.*k
    hc=(nk[0]+ux*(R_+9),nk[1]+uy*(R_+9),0.); fx,fy=-uy*face,ux*face
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; TL=math.hypot(tx,ty) or 1; tx/=TL; ty/=TL; bx,by=-ty*face,tx*face; tp=lambda u,v,z=0:(hp[0]+tx*u*TL+bx*v,hp[1]+ty*u*TL+by*v,z)
    SK='psk' if PI_ else 'hsk'; w=1.05 if PI_ else 1.18; BC='psh' if PI_ else SK
    P_+=[cap((*hp[:2],0),(*ch[:2],0),25*w,30*w,BC,8.),cap((*ch[:2],0),(*nk[:2],0),32*w,21*w,BC,10.),cap((*nk[:2],0),hc,16*w,14*w,SK,8.)]
    if PI_:
        P_+=[cap(tp(.16,-14,4),tp(.92,-15,4),33,31,'pco',8.),cap(tp(.10,20,20),tp(.86,26,18),11,12,'pco',5.),cap(tp(.12,30,24),tp(.88,34,20),4.2,4.2,'gbz')]+[cap(tp(.24+.2*i,22,32),tp(.25+.2*i,22,32),5,5,'gbz') for i in range(4)]
        P_+=[cap(tp(.10,0),tp(.11,0),36,36,'gle',3.),cap(tp(.11,32,12),tp(.12,33,12),13,13,'gbz',2.),cap(tp(.02,-30,26),tp(.96,28,30),6.5,6.5,'gle',2.),cap(tp(-.02,0),tp(.06,0),33,33,'pbd',4.)]
        for sg in(-1,1):          # coat tails
            a=tp(.06,-22,sg*14); b=(a[0]-bx*26-tx*70,a[1]-by*26-ty*70,sg*18); P_+=[cap(a,b,22,26,'pco',6.),cap(b,(b[0]-bx*10-tx*36,b[1]-by*10-ty*36,sg*20),26,24,'pco',6.),cap((b[0]-bx*8-tx*22,b[1]-by*8-ty*22,sg*20),(b[0]-bx*8-tx*26,b[1]-by*8-ty*26,sg*20),26.5,26.2,'gbz',1.)]
    else:
        P_+=[cap(tp(.74,15,20),tp(.76,16,20),23,23,SK,12.),cap(tp(.74,-14,20),tp(.76,-14,20),21,21,SK,12.)]+[cap(tp(.52-.15*i,sd*10+2,28),tp(.52-.15*i,sd*12+2,28),10.5,10.5,SK,5.) for i in range(3) for sd in(-1,1)]
        for i,(v0,r_,m_) in enumerate(((.98,8,'hbl'),(.91,7.5,'gbz'),(.85,7.5,'htq'),(.79,7.5,'gbz'),(.73,7,'hbl'))): W_=18+i*8.5; P_+=[cap(tp(v0+.05,-W_,20-i*2),tp(v0-.04,0,34+i),r_,r_,m_,2.),cap(tp(v0-.04,0,34+i),tp(v0+.05,W_,20-i*2),r_,r_,m_,2.)]
        P_+=[cap(tp(.12,0),tp(.13,0),38,38,'gbz',4.),cap(tp(.13,30,14),tp(.14,31,14),14,14,'htq',2.),cap(tp(-.04,0),tp(.08,0),35,34,'hwh',8.)]
        P_+=[cap(tp(.06,28,26),tp(-.40,34,30),13,16,'gbz',4.),cap(tp(-.02,30,38),tp(-.36,34,42),7,9,'hbl',2.)]
    for s in'LR':
        sg=1. if s=='L' else -1.; a=q('sh'+s); a=(a[0],a[1],sg*27.*w); e,h=q('el'+s),q('ha'+s); e=(*e[:2],sg*32.); h=(*h[:2],30+sg*12); dx,dy=h[0]-e[0],h[1]-e[1]; dl=math.hypot(dx,dy) or 1; dx/=dl; dy/=dl
        if PI_:
            P_+=[cap((*ch[:2],0),a,24*w,24*w,'pco',12.),cap(a,e,25*w,21*w,'pco',6.),cap(e,lp3(e,h,.55),20*w,21*w,'pco',6.),cap(lp3(e,h,.50),lp3(e,h,.62),27,27,'pcd',4.),cap(lp3(e,h,.49),lp3(e,h,.50),27.5,27.5,'gbz',1.),cap(lp3(e,h,.66),lp3(e,h,.76),18,19,'psh',4.),cap(a,(a[0]+dx*2,a[1]-6,a[2]+6),24,22,'gbz',5.)]
            if s=='R': P_+=fist((h[0]+dx*9,h[1]+dy*9),(dx,dy),24,h[2],SK)
            elif gun>.5:          # the hand is a cannon
                f=lambda u,v=0,z=0:(h[0]+dx*u-dy*v,h[1]+dy*u+dx*v,h[2]+z); P_+=[cap(f(-14),f(62),21,24,'brz',3.),cap(f(62),f(66),29,29,'gbz',2.),cap(f(-6),f(-2),26,26,'gbz',2.),cap(f(28),f(31),25,25,'gbz',1.),cap(f(70,0,16),f(71,0,16),19,19,'vis')]
            else:
                f=lambda u,v=0,z=0:(h[0]+dx*u-dy*v*face,h[1]+dy*u+dx*v*face,h[2]+z); P_+=[cap(f(-16),f(4),22,19,'brz',3.),cap(f(2),f(6),20,20,'gbz',1.)]; H_=[f(8)]+[f(30+22*math.cos(a_),22*math.sin(a_)-22) for a_ in(1.57,.8,0.,-.8,-1.57,-2.4)]; P_+=[cap(u_,v_,7.5-i*.75,6.9-i*.75,'blade',3.) for i,(u_,v_) in enumerate(zip(H_,H_[1:]))]
        else:
            P_+=[cap((*ch[:2],0),a,24*w,22*w,BC,12.),cap(a,e,21*w,16.5*w,BC,6.),cap(lp3(a,e,.35),lp3(a,e,.62),25,23,BC,8.),cap(e,lp3(e,h,.7),17*w,14.5*w,BC,6.),cap(lp3(a,e,.50),lp3(a,e,.62),25.5,24.5,'gbz',2.),cap(lp3(a,e,.55),lp3(a,e,.57),26.5,26.5,'htq',1.)]
            P_+=[cap(lp3(e,h,.38),lp3(e,h,.88),21,20,'gbz',3.),cap(lp3(e,h,.50),lp3(e,h,.54),22.5,22.5,'hbl',1.),cap(lp3(e,h,.70),lp3(e,h,.74),22,22,'htq',1.)]; P_+=fist((h[0]+dx*10,h[1]+dy*10),(dx,dy),25,h[2],SK)
        a=q('th'+s); a=(*a[:2],sg*16.); k_,f,to=q('kn'+s),q('ft'+s),q('to'+s); k_=(*k_[:2],sg*28.); f=(*f[:2],sg*28.); to=(to[0],to[1],sg*28.+4); LG='pbd' if PI_ else SK
        if PI_:
            P_+=[cap((*hp[:2],0),a,25*w,25*w,'pcd',10.),cap(a,k_,26*w,22*w,'pcd',7.),cap(k_,lp3(k_,f,.3),21*w,20*w,'pcd',6.),cap(lp3(k_,f,.22),f,20,16,'gle',5.),cap(lp3(k_,f,.20),lp3(k_,f,.32),27,26,'gle',4.),cap(lp3(k_,f,.20),lp3(k_,f,.21),27.5,27.5,'gbz',1.),cap(f,to,20.5,15.5,'gle',7.),cap(lp3(f,to,.45),lp3(f,to,.5),20,20,'gbz',1.)]
        else:
            P_+=[cap((*hp[:2],0),a,26*w,26*w,'hwh',10.),cap(a,k_,24*w,18*w,SK,7.),cap(k_,f,18*w,14.5*w,SK,6.),cap(lp3(k_,f,.12),lp3(k_,f,.42),20*w,19*w,SK,8.),cap(a,lp3(a,k_,.62),30*w,31*w,'hwh',6.),cap(lp3(a,k_,.50),lp3(a,k_,.56),31.6*w,31.8*w,'gbz',1.),cap(lp3(k_,f,.70),lp3(k_,f,.90),20,19,'gbz',2.),cap(lp3(k_,f,.78),lp3(k_,f,.81),21,21,'hbl',1.),cap(f,to,17,13,SK,7.),cap((f[0],f[1]+8,f[2]),(to[0],to[1]+7,to[2]),15,13,'gbz',2.)]
    o=frame_o(hc,fx,fy,ux,uy,R_); mo=max(.16,mouth); P_.append(cap(hc,(hc[0]+.5,hc[1],0),R_,R_,SK))
    for j,(c0,w_) in enumerate(((.72,.25),(.22,.30))):
        if PI_ and j==0: P_+=[cap(o(c0-.17,.05,1.05),o(c0+.10,.03,1.03),15,14,'pht',4.),cap(o(-.98,.42,1.03,.7),o(c0,.10,1.08),4.2,4.2,'pht'),cap(o(c0,.10,1.08),o(.98,.02,1.03,.6),4.2,4.2,'pht')]; continue          # the patch
        ey=.03; r1=(8.6 if shock<.5 else 11.5); P_+=[cap(o(c0-w_*.5,ey+.04,1.04),o(c0+w_*.5,ey-.01,1.04),r1,r1-1,'eyg' if eyeg>.5 else 'eyw')]
        if eyeg<=.5: P_.append(cap(o(c0+.06,ey,1.14 if shock<.5 else 1.24),o(c0+.07,ey,1.14 if shock<.5 else 1.24),4.8 if shock<.5 else 4.4,4.8 if shock<.5 else 4.4,'vis'))
        if not PI_: P_+=[cap(o(c0-w_*.75,ey-.13,1.05),o(c0+w_*.6,ey-.14,1.06),3.2,3.2,'vis'),cap(o(c0-w_*.75,ey-.10,1.05),o(c0-w_*1.25,ey-.02,1.03),3.4,2.4,'vis')]
        by_=(.27,.12) if shock<.5 else (.34,.36); P_.append(cap(o(c0-w_*.62,ey+by_[0],1.06),o(c0+w_*.62,ey+by_[1],1.08),6 if PI_ else 4.4,5.4 if PI_ else 4.,'pbr' if PI_ else 'vis',2.))
    P_+=[cap(o(.52,.02,1.10),o(.62,-.20,1.20),6.5,9 if PI_ else 8,SK,4.)]
    if PI_: P_+=[cap(o(.18,-.34,1.10),o(.52,-.28,1.16),7,10,'pbr',4.),cap(o(.52,-.28,1.16),o(.95,-.36,1.08,.8),10,6,'pbr',4.)]+[cap(o(-.35+.26*i,-.52-.06*(i%2),1.03),o(-.30+.27*i,-.98-.10*math.sin(i*2.),1.12 if i%2 else 1.2,.5),15,8,'pbr',7.) for i in range(5)]+[cap(o(-.92,.20,1.02,.5),o(-.78,-.55,1.02,.7),13,14,'pbr',7.),cap(o(-.55,.0,1.05),o(-.55,.0,1.06),9,9,SK,3.),cap(o(-.55,-.22,1.10),o(-.54,-.24,1.10),6,6,'gbz')]
    else: P_+=[cap(o(-.40,-.02,1.03),o(-.40,-.06,1.04),9,9,SK,3.)]+[cap((hc[0]+(fx*.50-ux*(.98+.18*i))*R_,hc[1]+(fy*.50-uy*(.98+.18*i))*R_,16),(hc[0]+(fx*.52-ux*(1.06+.18*i))*R_,hc[1]+(fy*.52-uy*(1.06+.18*i))*R_,16),8.5-i*.4,8.5-i*.4,'gbz' if i%2 else 'hbl',1.) for i in range(4)]
    P_+=[cap(o(.28,-.48-.07*mo,1.06),o(.74,-.48-.07*mo,1.06),5+10*mo,4+9*mo,'vis',3.),cap(o(.30,-.42+.03*mo,1.16),o(.72,-.42+.03*mo,1.16),4.,4.,'ivo')]
    if mo>.55: P_.append(cap(o(.42,-.60-.10*mo,1.12),o(.60,-.60-.10*mo,1.12),6,6,'pbd',2.))
    if hat: P_+=tricorn(hc,fx,fy,ux,uy,R_) if PI_ else nemes(hc,fx,fy,ux,uy,R_)
    elif PI_: P_+=[cap(o(-.5,.75,1.,.4),o(.4,.80,1.,.4),24,20,'pbd',8.)]
    if cape is not None:
        for (a,b,ra,rb_,m_) in cape: P_.append(cap(a,b,ra,rb_,m_,9.))
    return P_
def cutlass(g,an,z=40.,s=1.):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u,v=0.,dz=0.:(g[0]+(c*u-sn*v)*s,g[1]+(sn*u+c*v)*s,z+dz); R_=rz(a-math.pi/2); r2=rz(a-math.pi/2-.10)
    P_=[cap(f(-36),f(24),7.6*s,7.6*s,'gle'),cap(f(-42),f(-38),11*s,11*s,'gbz'),sh(4,'blade',f(104,0),R_,(15*s,74*s,5*s,30*s)),sh(4,'blade',f(172,-6),r2,(15.2*s,58*s,5*s,48*s))]
    H_=[(-40,0),(-34,24),(-8,34),(20,28),(34,8)]; return P_+[cap(f(*u),f(*v),6.5*s,6.5*s,'gbz',3.) for u,v in zip(H_,H_[1:])]+[cap(f(32,-20),f(34,20),7*s,7*s,'gbz',2.)]
def staff(g,an,z=40.,s=1.):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u,v=0,dz=0:(g[0]+(c*u-sn*v)*s,g[1]+(sn*u+c*v)*s,z+dz)
    P_=[cap(f(-240),f(236),8.6*s,8.6*s,'gbz')]+[cap(f(u),f(u+18),10.6*s,10.6*s,m_) for u,m_ in((-200,'hbl'),(-150,'htq'),(-40,'hbl'),(20,'hbl'),(120,'htq'),(180,'hbl'))]+[cap(f(-240),f(-262,-16),7*s,5*s,'gbz',3.),cap(f(-240),f(-262,16),7*s,5*s,'gbz',3.)]
    H_=[(236,0),(262,-14),(292,-10),(306,12),(296,34)]; P_+=[cap(f(*u),f(*v),(10+i*2.5)*s,(12+i*2.)*s,'gbz',4.) for i,(u,v) in enumerate(zip(H_,H_[1:]))]+[cap(f(270,-24),f(292,-24),13*s,13*s,'hbl',5.),cap(f(270,2),f(290,0),13*s,12*s,'hbl',5.),cap(f(304,24,15),f(305,25,15),5*s,5*s,'pbd'),cap(f(248,-4,8),f(249,-4,8),14*s,14*s,'gem',2.)]
    return P_
def ball(c,r=30.): return [cap((c[0],c[1],20.),(c[0]+.5,c[1],20.),r,r,'irn')]
def trident(g,an,z=40.,s=1.,cutn=0):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u,v=0,dz=0:(g[0]+(c*u-sn*v)*s,g[1]+(sn*u+c*v)*s,z+dz); R_=rz(a-math.pi/2)
    P_=[cap(f(-230),f(218),8.4*s,8.*s,'ash'),cap(f(-246),f(-228),11*s,11*s,'gbz')]+[cap(f(u),f(u+16),10.4*s,10.4*s,'gle') for u in(-16,-110)]+[cap(f(206),f(232),13*s,12*s,'gbz'),cap(f(232,-34),f(232,34),8.5*s,8.5*s,'gbz',3.)]
    for v,l in((0,122),(-36,92),(36,92)): P_+=[cap(f(232,v),f(232+l*.6,v),6.5*s,6.*s,'blade',2.),sh(4,'blade',f(232+l*.78,v),R_,(12*s,l*.30*s,6*s,l*.34*s))]
    return P_
def ninjato(g,an,z=40.,s=1.):
    a=math.radians(an); c,sn=math.cos(a),math.sin(a); f=lambda u:(g[0]+c*u*s,g[1]+sn*u*s,z); R_=rz(a-math.pi/2)
    return [cap(f(-34),f(30),7.6*s,7.6*s,'nsd'),sh(2,'nst',f(34),rz(a),(4.5*s,18*s,16*s,4*s)),sh(4,'blade',f(128),R_,(10*s,96*s,5*s,30*s))]+[cap(f(u),f(u+2),8.8*s,8.8*s,'nvi') for u in(-22,-8,6)]
def star(c,an,s=1.,z=30):
    P_=[]
    for i in range(4): a=an+i*math.pi/2; P_.append(sh(4,'blade',(c[0]+math.cos(a)*24*s,c[1]+math.sin(a)*24*s,z),rz(a-math.pi/2),(11*s,24*s,4.5*s,26*s)))
    return P_+[cap((*c,z),(c[0]+.5,c[1],z),11*s,11*s,'nst')]
def logp(c,an,z=0):
    a=math.radians(an); d=(math.cos(a),math.sin(a)); f=lambda u:(c[0]+d[0]*u,c[1]+d[1]*u,z); return [cap(f(-140),f(140),44,44,'bark',4.),cap(f(140),f(143),38,38,'wood'),cap(f(-143),f(-140),38,38,'wood'),cap(f(60),f(76),46.5,46.5,'nvi'),cap((f(20)[0]-d[1]*40,f(20)[1]+d[0]*40,10),(f(50)[0]-d[1]*84,f(50)[1]+d[0]*84,14),13,8,'bark',8.)]
def floor_clip(P_):
    for p in P_:
        r_=p[9] if p[0]==0 else 14; p[4]=min(p[4],-r_*.9)
        if p[0]==0: p[7]=min(p[7],-p[10]*.9)
    return P_
def helm(c,an,k=1.10,vis=True):       # the helmet by itself, knocked off
    a=math.radians(an); fx,fy=math.cos(a),math.sin(a); ux,uy=fy,-fx; R_=55.*k; M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]]); o=lambda a_,b_,z_:(c[0]+fx*a_*R_+ux*b_*R_,c[1]+fy*a_*R_+uy*b_*R_,z_*R_)
    P_=[sh(8,'gbz',(c[0],c[1],0),M_,(R_+9,-2,0,0)),cap(o(-1.18,.1,.3),o(1.28,.06,.3),12,12,'gbz',3.)]
    for i in range(10): an2=-1.0+i*.26; dx_,dy_=math.sin(-an2+.2),math.cos(-an2+.2); P_.append(cap(o(dx_*1.15,dy_*1.15,0),o(dx_*1.95,dy_*1.95,0),13,14,'grd',6.))
    return P_
def grille(c,an,k=1.10):       # the broken visor
    a=math.radians(an); f=lambda u,v:(c[0]+(math.cos(a)*u-math.sin(a)*v)*k,c[1]+(math.sin(a)*u+math.cos(a)*v)*k,20.); return [cap(f(-32,v),f(32,v),6,6,'gbd') for v in(-24,-8,8,24)]+[cap(f(u,-28),f(u,28),6,6,'gbz') for u in(-30,-10,10,30)]
def plate(c,an,r=1.): a=math.radians(an); d=(math.cos(a),math.sin(a)); return [cap((c[0]+d[0]*u,c[1]+d[1]*u,10),(c[0]+d[0]*(u+1),c[1]+d[1]*(u+1),10),q*r,q*r,m_,2.) for u,q,m_ in((-24,34,'gbz'),(0,30,'gbd'),(22,25,'gbz'))]
def tripart(c,an,i,s=1.):       # the trident in three pieces
    a=math.radians(an); f=lambda u,v=0:(c[0]+(math.cos(a)*u-math.sin(a)*v)*s,c[1]+(math.sin(a)*u+math.cos(a)*v)*s,40.); R_=rz(a-math.pi/2)
    if i<2: return [cap(f(-72),f(72),8.4*s,8.4*s,'ash')]+([cap(f(-88),f(-72),11*s,11*s,'gbz')] if i==0 else [cap(f(-20),f(0),10.4*s,10.4*s,'gle')])
    P_=[cap(f(-110),f(-30),8.4*s,8*s,'ash'),cap(f(-44),f(-18),13*s,12*s,'gbz'),cap(f(-18,-34),f(-18,34),8.5*s,8.5*s,'gbz',3.)]
    for v,l in((0,122),(-36,92),(36,92)): P_+=[cap(f(-18,v),f(-18+l*.6,v),6.5*s,6.*s,'blade',2.),sh(4,'blade',f(-18+l*.78,v),R_,(12*s,l*.30*s,6*s,l*.34*s))]
    return P_
def anubis(p,face,mouth=.3):
    P_=body10(p,'H',face,None,0.,hat=False); n_=[]; ch,nk,hd=p[J['chest']],p[J['neck']],p[J['head']]; ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; R_=55*1.07; hc=(nk[0]+ux*(R_+9),nk[1]+uy*(R_+9)); fx,fy=-uy*face,ux*face
    MB={i for i,q in enumerate(P_) if int(q[0])==0 and math.hypot((q[2] if 0 else q[3])-hc[0],q[4]-hc[1])<R_*1.25}
    P_=[q for i,q in enumerate(P_) if i not in MB]; f=lambda a,b,z=0:(hc[0]+(fx*a+ux*b)*R_,hc[1]+(fy*a+uy*b)*R_,z*R_)
    P_+=[cap(f(-.1,.0),f(.05,.05),50,48,'pht',12.),cap(f(.5,-.05),f(1.75,-.42),30,17,'pht',14.),cap(f(.5,-.45),f(1.45,-.78-.3*mouth),17,10,'pht',8.),cap(f(1.80,-.36,.1),f(1.86,-.38,.1),10,9,'vis',3.),cap((nk[0],nk[1],0),f(0,-.3),26,38,'pht',14.)]
    for z in(-.35,.35): P_+=[cap(f(-.25,.60,z),f(-.42,1.95,z),21,6,'pht',8.),cap(f(-.20,.75,z+.3),f(-.38,1.60,z+.3),9,3,'gbz',3.)]
    P_+=[cap(f(.42,.22,.86),f(.72,.12,.80),9,7,'gem'),cap(f(.25,.16,.84),f(-.25,.02,.84),4,3,'gbz')]+[cap(f(.75+.28*i,-.42,.42),f(.78+.28*i,-.62,.42),5,1.5,'ivo') for i in range(4)]
    for i in range(6): P_+=[cap(f(-.55-.1*i,.55-.30*i,.1),f(-1.0-.08*i,.35-.34*i,.1),13,15,'gbz' if i%2 else 'hbl',3.)]
    return P_
if __name__=='__main__':
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorWHITE)
    def dr(P_,tr): r=render(P_,tr); c.drawImage(img(r[0]),r[1],r[2])
    for i,(M_,w_,t_,cx,cy,kw) in enumerate(((PR,'P',2.50,250,640,{}),(PH,'H',2.50,800,640,{}),(PR,'P',9.22,250,1240,dict(mouth=.9)),(PH,'H',4.6,800,1240,dict(mouth=.9)),(PR,'P',28.7,300,1860,dict(gun=1)),(PH,'H',29.4,800,1860,dict(hat=False,shock=1.,mouth=1.)))):
        p,g_,an,r=M_.rig(t_); x=r['x']; f=r['f']; dr(body10(p,w_,f,None,**kw)+(cutlass(g_,an) if w_=='P' else staff(g_,an,40,1.08)),(cx,cy,0,.98,x))
    dr(anubis(PH.at(4.6),-1),(560,420,0,.7,PH.st(4.6)['x']*1.08)); s.makeImageSnapshot().save('/tmp/ref/m.png',skia.kPNG)
