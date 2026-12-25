from met6 import *
import met6
from scene7 import *
for n,c,ro,em in(('brz',(.96,.60,.20),.13,0),('brzd',(.62,.34,.12),.2,0),('skin',(.86,.50,.28),.22,.03),('crst',(.86,.05,.06),.42,.08),('cape',(.80,.035,.06),.85,.16),('ind',(.07,.10,.36),.16,.02),('lace',(.10,.28,.92),.24,.06),('lacq',(.035,.04,.075),.10,0),('ivo',(.94,.92,.86),.3,.08),('ash',(.72,.50,.27),.42,.05),('bow_',(.09,.07,.08),.18,0),('rat',(.88,.68,.34),.35,.05),('hrs',(.20,.105,.06),.26,.02),('mane',(.03,.025,.03),.5,0),('menp',(.40,.02,.05),.2,0),('fea',(.97,.96,.92),.5,.15)): mat(n,c,ro,em,.12 if n in('cape','mane') else 1)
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
def body7(p,who,face,arm=None,cape=None,look=0.,tw=0.):
    """arm: {'L':(x,y),'R':(x,y)} hand targets, two-bone arms.  who 'A' Spartan, 'B' samurai"""
    P_=[]; arm=arm or {}; z0=float(p[0,2]); q=lambda n:(float(p[J[n],0]),float(p[J[n],1]),float(p[J[n],2]-z0)*.8); AA=who=='A'
    BC,HC,BC2=('skin','skin','skin') if AA else ('ind','lacq','ind'); hp,ch,nk,hd=q('hip'),q('chest'),q('neck'),q('head'); ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; ux/=L; uy/=L; R_=55.
    if look: c_,s_=math.cos(look*face),math.sin(look*face); ux,uy=ux*c_-uy*s_,ux*s_+uy*c_
    hc=(nk[0]+ux*(R_+10),nk[1]+uy*(R_+10),0.); fx,fy=-uy,ux
    if fx*face<0: fx,fy=-fx,-fy
    # torso and armour
    P_+=[cap((*hp[:2],0),(*ch[:2],0),20,27,BC,8.),cap((*ch[:2],0),(*nk[:2],0),27,16,BC,10.),cap((*nk[:2],0),hc,13,13,BC,8.)]
    tx,ty=nk[0]-hp[0],nk[1]-hp[1]; TL=math.hypot(tx,ty) or 1; tx/=TL; ty/=TL; bx,by=(-ty,tx) if (-ty)*face>0 else (ty,-tx); tp=lambda u,v,z=0:(hp[0]+tx*u*TL+bx*v,hp[1]+ty*u*TL+by*v,z)
    if AA:
        P_+=[cap(tp(.34,2),tp(.92,3),33,36,'brz',12.),cap(tp(.70,16,16),tp(.70,17,16),24,24,'brz',14.),cap(tp(.24,0),tp(.25,0),32,32,'brzd',4.)]
        for i in range(6): v=-26+i*10.5; P_.append(cap(tp(.20,v,16-abs(i-2.5)*3),tp(-.17,v*1.35+2,20-abs(i-2.5)*3),7.5,8.5,'brzd' if i%2 else 'crst',1.))
    else:
        P_+=[cap(tp(.30,2),tp(.90,3),33,37,'lacq',10.)]+[cap(tp(.38+.16*i,-24,24),tp(.38+.16*i,31,22),6.2,6.2,'lace' if i%2==0 else 'gold',2.) for i in range(4)]
        for i in range(4): v=-24+i*17; [P_.append(sh(2,('lace','lacq','lace')[j],tp(.14-.16*j,v*(1+.13*j)+2,17-j),rz(math.atan2(by,bx)),(9.2+j,11,9,3))) for j in range(3)]
        P_.append(cap(tp(.23,-26,8),tp(.23,30,8),9,9,'gold',2.))
    for s in'LR':
        o_='R' if s=='L' else 'L'; sg=1 if q('el'+s)[2]+q('ha'+s)[2]>=q('el'+o_)[2]+q('ha'+o_)[2] else -1
        a=q('sh'+s); a=(lerp(nk[0],a[0],.75),lerp(nk[1],a[1],.75)+10,sg*19.); e,h=q('el'+s),q('ha'+s); e=(*e[:2],e[2]+sg*10); h=(*h[:2],h[2]+sg*8)
        if s in arm and arm[s] is not None:
            T_=arm[s]; zz=T_[2] if len(T_)>2 else 24.; e2,h2=ik(a,T_[:2],112.,112.,1,-face); e=(*e2,sg*16+4); h=(*h2,zz)
        P_+=[cap((*ch[:2],0),a,22,18.5,BC,12.),cap(a,e,18.5,15.5,BC,6.),cap(e,lp3(e,h,.55),15.5,14.5,BC,6.),cap(lp3(e,h,.30),lp3(e,h,.72),17.5,16.5,'brz' if AA else 'lacq',3.)]
        an=math.atan2(h[1]-e[1],h[0]-e[0]); P_.append(cap(lp3(e,h,.80),h,15,18,'skin' if AA else 'ivo',4.)); P_.append(cap(h,(h[0]+math.cos(an)*8,h[1]+math.sin(an)*8,h[2]+2),21,19.5,'skin' if AA else 'ivo',6.))
        if not AA:         # shoulder plates, laced
            d=math.atan2(e[1]-a[1],e[0]-a[0]); 
            for j in range(4): u=-4+j*17; P_.append(sh(2,'lace' if j%2==0 else 'lacq',(a[0]+math.cos(d)*u,a[1]+math.sin(d)*u,a[2]+(16 if sg>0 else 2)),rz(d),(9.5,31,8,4)))
        o_='R' if s=='L' else 'L'; sg=1 if q('kn'+s)[2]+q('ft'+s)[2]>=q('kn'+o_)[2]+q('ft'+o_)[2] else -1
        a=q('th'+s); a=(lerp(hp[0],a[0],.7),lerp(hp[1],a[1],.7),sg*15.); k,f,to=q('kn'+s),q('ft'+s),q('to'+s); k=(*k[:2],k[2]+sg*10); f=(*f[:2],f[2]+sg*10); d=math.hypot(to[0]-f[0],to[1]-f[1]) or 1; g=min(d,30)/d; to=(f[0]+(to[0]-f[0])*g,f[1]+(to[1]-f[1])*g,f[2]+4)
        P_+=[cap((*hp[:2],0),a,23,22,BC,10.),cap(a,k,23,19,BC,7.),cap(k,f,19,16,BC,6.),cap(lp3(k,f,.04),lp3(k,f,.86),22.5,19,'brz' if AA else 'lacq',3.),cap(k,lp3(k,f,.06),23.5,23,'brz' if AA else 'gold',5.),cap(f,to,18,14,'brzd' if AA else 'ivo',7.)]
    # head
    P_.append(cap(hc,(hc[0]+.5,hc[1],0),R_,R_,'skin' if AA else 'ind')); o=lambda a,b,k=1.,z=1.:(hc[0]+fx*a*R_*k+ux*b*R_*k,hc[1]+fy*a*R_*k+uy*b*R_*k,R_*k*z*math.sqrt(max(.02,1-a*a-b*b)))
    HR_=np.array([[-uy*face*-1 if 0 else 1,0,0],[0,1,0],[0,0,1.]])
    if AA:
        P_+=[cap(hc,(hc[0]+.5,hc[1],0),61,61,'brz'),cap(o(-.1,.0,1,.18),o(-.18,-.75,1.05,.25),46,44,'brz',14.),cap(o(.52,-.35,.95,.55),o(.50,-.98,1.10,.8),24,17,'brz',12.)]
        P_+=[cap(o(.22,.12,1.22),o(.90,.10,1.20),13,11,'lacq'),cap(o(.80,-.10,1.24),o(.74,-.86,1.40),8,9,'lacq'),cap(o(.60,.42,1.24),o(.66,-.20,1.34),7,6,'brz',2.)]
        P_+=[cap(o(.30,.15,1.42),o(.46,.08,1.42),7.5,6,'eyr'),cap(o(.80,.13,1.40),o(.92,.07,1.36),7,5.5,'eyr')]
        for i in range(15):       # crest
            an=-1.0+i*.215; dx,dy=math.sin(-an+.25),math.cos(-an+.25); b0=(hc[0]+(fx*dx+ux*dy)*62,hc[1]+(fy*dx+uy*dy)*62,0); l=108+14*math.sin(i*.45); b1=(hc[0]+(fx*dx+ux*dy)*l,hc[1]+(fy*dx+uy*dy)*l,0); P_.append(cap(b0,b1,11.5,12.5,'crst',6.))
        for i in range(14): an=-1.0+i*.23; dx,dy=math.sin(-an+.25),math.cos(-an+.25); an2=an+.23; ex,ey=math.sin(-an2+.25),math.cos(-an2+.25); P_.append(cap((hc[0]+(fx*dx+ux*dy)*66,hc[1]+(fy*dx+uy*dy)*66,0),(hc[0]+(fx*ex+ux*ey)*66,hc[1]+(fy*ex+uy*ey)*66,0),8.5,8.5,'brzd'))
    else:
        M_=np.array([[fx,fy,0],[-ux,-uy,0],[0,0,1.]]); P_+=[sh(8,'lacq',(hc[0]+ux*4,hc[1]+uy*4,0),M_,(63,-2,0,0))]
        for k_ in(-.75,-.25,.25,.75): P_+=[cap(o(k_,.10,1.17),o(k_*.45,.86,1.17),3.2,3.2,'gold')]
        P_+=[cap(o(-1.0,.06,1.10,.9),o(1.12,.06,1.14,.9),7.5,7.5,'gold',2.),cap(o(.85,.04,1.2),o(1.22,-.02,1.2),8,6,'lacq',4.)]
        for j in range(4): P_.append(cap(o(-.30,-.05-.22*j,1.16+.09*j),(hc[0]-fx*(66+11*j)-ux*(4+15*j),hc[1]-fy*(66+11*j)-uy*(4+15*j),4),8.5,8.5,'lace' if j%2==0 else 'lacq',2.))
        for sd in(1,-1):          # gold crest like a crescent
            b=[(hc[0]+fx*(62+v*sd*.9+5)+ux*(40+w),hc[1]+fy*(62+v*sd*.9+5)+uy*(40+w),26) for v,w in((0,-6),(17,12),(24,40),(17,72))]; P_+=[cap(b[i],b[i+1],8.5-2.2*i,8.5-2.2*(i+1),'gold',2.) for i in range(3)]
        P_+=[cap(o(.30,-.50,.98,.75),o(.80,-.46,.98,.8),21,14,'menp',10.),cap(o(.88,-.18,1.0,.8),o(1.0,-.24,1.06,.8),7,6,'menp',6.),cap(o(.42,-.50,1.10,1.25),o(.90,-.44,1.10,1.1),4.5,4,'lacq')]+[cap(o(c_,-.42,1.10,1.3),o(c_+.02,-.60,1.10,1.3),3.6,1.2,'ivo') for c_ in(.52,.68,.82)]
        for c0,w,r0 in((.72,.22,.085),(.26,.26,.095)): P_.append(cap(o(c0-w*.5,.03,1.06),o(c0+w*.5,-.09,1.06),r0*R_*1.3,r0*R_,'eyb'))
    if cape is not None:
        for (a,b,ra,rb_) in cape: P_.append(cap(a,b,ra,rb_,'cape',16.))
    return P_
def horse(x,y,k,face,ph,rear=0.,gal=1.,neck=0.):       # x,y: ground point under its middle ; ph gallop phase 0..1 ; rear 0..1
    P_=[]; S_=k; bob=(math.sin(ph*6.283)*22)*gal; pit=(.10*math.sin(ph*6.283+1.2))*gal+rear*.95; hq=(-118.,-352.); 
    def R2(u,v):          # rotate about the hind quarters when rearing
        c,s=math.cos(-pit),math.sin(-pit); a,b=u-hq[0],v-hq[1]; X=hq[0]+a*c-b*s; Y=hq[1]+a*s+b*c+bob*-.6; return (x+face*(X)*S_,y+Y*S_)
    pt=lambda u,v,z=0.:(*R2(u,v),z*S_)
    P_+=[cap(pt(-118,-352),pt(20,-346),84*S_,76*S_,'hrs',20.*S_),cap(pt(20,-346),pt(118,-362),76*S_,80*S_,'hrs',20.*S_),cap(pt(-150,-372),pt(-120,-350),74*S_,80*S_,'hrs',20.*S_)]
    n=-.25*neck; nk=pt(238,-548-40*neck); P_+=[cap(pt(130,-392),pt(196,-490-20*neck),64*S_,42*S_,'hrs',26.*S_),cap(pt(196,-490-20*neck),nk,42*S_,34*S_,'hrs',12.*S_)]
    hd=pt(330,-486-46*neck); P_+=[cap(nk,pt(286,-526-44*neck),35*S_,30*S_,'hrs',10.*S_),cap(pt(286,-526-44*neck),hd,30*S_,21*S_,'hrs',10.*S_),cap(pt(230,-582-40*neck,14),pt(226,-622-40*neck,16),11*S_,3*S_,'hrs',4.),cap(pt(250,-580-40*neck,-10),pt(250,-616-40*neck,-10),10*S_,3*S_,'hrs',4.)]
    P_+=[cap(pt(274,-548-44*neck,29),pt(282,-545-44*neck,29),5.5*S_,4.5*S_,'eyb'),cap(pt(322,-520-46*neck,12),pt(316,-468-46*neck,12),4.5*S_,4.5*S_,'gold'),cap(pt(316,-468-46*neck,16),pt(150,-420,40),3.6*S_,3.6*S_,'crst')]
    for i in range(9): u=i/8; w_=math.sin(ph*6.283-u*3)*10*gal; P_.append(cap(pt(232-104*u,-590-40*neck*(1-u)+150*u),pt(190-112*u-26,-548+158*u+w_+20),15*S_,7*S_,'mane',12.*S_))
    for i in range(5): a=i; P_.append(cap(pt(-196-34*i,-392+18*i*i*.55+math.sin(ph*6.283-i*.7)*12*gal),pt(-230-34*i,-374+18*(i+1)**2*.55+math.sin(ph*6.283-(i+1)*.7)*12*gal),(24-1.5*i)*S_,(22.5-2.6*i)*S_,'mane',10.*S_))
    P_+=[cap(pt(-20,-420,10),pt(44,-420,10),30*S_,30*S_,'crst',8.),cap(pt(-34,-452,6),pt(-30,-446,6),18*S_,18*S_,'lacq',8.),cap(pt(56,-454,6),pt(54,-446,6),17*S_,17*S_,'lacq',8.),cap(pt(12,-420,60),pt(12,-300,78),8*S_,8*S_,'gold')]
    for j,(ax,pz,of,fr) in enumerate(((-128,30,0.,0),(-140,-30,.10,0),(118,28,.52,1),(106,-28,.62,1))):
        q=(ph+of)%1; st=.42            # stance then swing
        if q<st: u=q/st; fx_,fy_=lerp(150,-170,u),0.
        else: u=(q-st)/(1-st); fx_,fy_=lerp(-170,150,u),-math.sin(math.pi*u)*(150 if fr else 120)
        gx,gy=ax+(fx_*.95)*gal+(1-gal)*(10 if fr else -14),fy_*gal
        if fr and rear>0: b=R2(ax,-330); tx_=ax+(130+34*math.sin(ph*30+j*2)); ty_=-330+140+26*math.cos(ph*30+j*2); c_=R2(tx_,ty_); g0=(x+face*gx*S_,y+gy*S_); f_=(lerp(g0[0],c_[0],smooth(0,.35,rear)),lerp(g0[1],c_[1],smooth(0,.35,rear)))
        else: f_=(x+face*gx*S_,y+gy*S_)
        h_=pt(ax,-322,pz); l1,l2=(164*S_,152*S_); e,f2=ik(h_[:2],(f_[0],f_[1]-22*S_),l1,l2,0,face if fr else -face); zf=pz*S_
        P_+=[cap(h_,(*e,zf),(50 if fr else 60)*S_,25*S_,'hrs',14.*S_),cap((*e,zf),(*f2,zf),24*S_,15*S_,'hrs',6.*S_),cap((*f2,zf),(f2[0]+face*10*S_,f2[1]+15*S_,zf),17*S_,20*S_,'mane',5.*S_)]
    return P_
if __name__=='__main__':
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.ColorWHITE); tr=(540,1100,0,1.05,0)
    def dr(P_,tr):
        r=render(P_,tr); print(len(P_)); c.drawImage(img(r[0]),r[1],r[2])
    a,b=A.at(4.5),B.at(2.0); a[:,0]+=-260-a[0,0]; b[:,0]+=280-b[0,0]; q=lambda p,n:(float(p[J[n],0]),float(p[J[n],1]))
    sc=(a[0,0]+118,q(a,'chest')[1]-6); S,f,dm=shield(sc,1); h=(a[0,0]+20,q(a,'chest')[1]+40); cp=[((q(a,'neck')[0]-20-i*14,q(a,'neck')[1]+20+i*62,-12),(q(a,'neck')[0]-20-(i+1)*14,q(a,'neck')[1]+20+(i+1)*62,-12),26+i*4,30+i*4) for i in range(5)]
    dr(body7(a,'A',1,{'L':sc,'R':h},cp)+S+pole(h,-6,480,350,1,1)[0],tr)
    g=((q(b,'haL')[0]+q(b,'haR')[0])/2,(q(b,'haL')[1]+q(b,'haR')[1])/2); dr(body7(b,'B',-1,{'L':(g[0]+8,g[1]-2),'R':(g[0]-8,g[1]+16)})+katana(g,-120,-1)[0],tr)
    dr(horse(0,0,.92,-1,.2),(330,1880,0,.95,0)); Yb,t1,t2=yumi((0,0),180,150,sl=-1); dr(Yb+arrow((-80,0),180),(880,1560,0,1,0))
    s.makeImageSnapshot().save('/tmp/ref/m.png',skia.kPNG)
