"""Gavle Goat stills.  goat.py NAME OUT.png SAMPLES SCALE   NAME = hook | santa | guard"""
import sys,os,math,random; import numpy as np,cv2
from cast import *
NM,OUT,SP,PC=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4])
T=float(os.environ.get('T','2.4')); SEQ='SEQ' in os.environ
reset(1080,1920); cam=camera((0,-3,1),(0,0,1),28); r=random.Random(7)
def tube(pts,r0,r1,m,g=None,seg=18):
    pts=[Vector(p) for p in pts]; n=len(pts)-1
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        ra=r0+(r1-r0)*i/n; rb=r0+(r1-r0)*(i+1)/n; cyl(a,b,ra,m,g,r2=rb,seg=seg); ball(b,rb,m,g,sub=3)
    ball(pts[0],r0,m,g,sub=3)
def bez(a,b,c,d,n=14):
    a,b,c,d=map(Vector,(a,b,c,d)); return [a*(1-u)**3+b*3*u*(1-u)**2+c*3*u*u*(1-u)+d*u**3 for u in [i/n for i in range(n+1)]]
# ------------------------------------------------------------- the goat (faces -X, origin on the ground)
def goat(pos,s=1.,yaw=0,burnt=False):
    before=set(bpy.context.scene.collection.objects)
    cols=((236,178,66),(250,204,92),(214,150,48),(255,222,120)) if not burnt else ((52,40,38),(74,58,50),(36,28,30),(120,74,44)); st=[mat(c,.22,7,rough=.9) for c in cols]; base=st[0]; red=mat((214,40,44) if not burnt else (70,40,42),.06,3,rough=.6); dk=mat((60,34,26),0,rough=.5); wh=mat((250,250,248),0,rough=.4)
    def straw(a,b,rad,n,L=.55,th=.022):
        a,b=Vector(a),Vector(b); u=(b-a).normalized(); p=u.orthogonal().normalized(); q=u.cross(p)
        for i in range(n):
            t=r.random(); an=r.uniform(0,6.2832); o=a.lerp(b,t)+(p*math.cos(an)+q*math.sin(an))*(rad*r.uniform(.99,1.035)); d=(u+Vector((r.uniform(-.12,.12),r.uniform(-.12,.12),r.uniform(-.12,.12)))).normalized()*L*r.uniform(.6,1.2)
            cyl(o-d/2,o+d/2,th,st[r.randrange(4)],7700,seg=5)
    def limb(a,b,rad,n,bands=()):
        a,b=Vector(a),Vector(b); cyl(a,b,rad,base,7700,seg=32); straw(a,b,rad,n); u=(b-a).normalized()
        for t in bands:
            c=a.lerp(b,t); cyl(c-u*.13,c+u*.13,rad*1.09,red,7810,seg=40)
    limb((-2.2,0,4.3),(2.3,0,4.3),1.35,1100,(.22,.78)); ball((-2.2,0,4.3),1.33,base,7700,(.55,1,1),sub=5); ball((2.3,0,4.3),1.33,base,7700,(.55,1,1),sub=5)
    for x in(-1.75,1.85):
        for y in(-.78,.78): limb((x*1.12,y*1.12,.0),(x,y,3.7),.46,230,(.16,))
    limb((-2.0,0,4.6),(-3.15,0,6.5),.78,330,(.55,))
    h0=Vector((-3.05,0,6.85)); h1=Vector((-4.45,0,6.15)); limb(h0,h1,.66,200,(.45,)); ball(h0,.68,base,7700,sub=4); ball(h1,.62,base,7700,sub=4)
    for y in(-.52,.52):
        ball((-3.75,y*1.18,6.82),.21,wh,7811,(1,.55,1),sub=4); ball((-3.79,y*1.33,6.80),.105,dk,7812,(1,.55,1),sub=4)
        tube(bez((-3.05,y*.8,7.25),(-2.9,y,9.0),(-1.55,y*1.5,9.3),(-.9,y*1.7,8.1)),.27,.05,red,7813)
        tube([(-3.0,y*1.15,6.95),(-2.55,y*2.0,6.75)],.22,.04,base,7814)
    for i in range(34): y=r.uniform(-.34,.34); x=r.uniform(-4.45,-3.9); cyl((x,y,5.75),(x+r.uniform(-.15,.25),y*1.2,4.75+r.uniform(0,.5)),.03,st[r.randrange(4)],7700,seg=5)
    tube(bez((2.8,0,4.7),(3.6,0,5.0),(3.9,0,5.6),(3.7,0,6.2)),.34,.1,base,7700); straw((2.9,0,4.8),(3.7,0,6.0),.3,80)
    root=Rig()
    for o in set(bpy.context.scene.collection.objects)-before-{root.o}:
        if not o.parent: o.parent=root.o
    root.at(pos,(0,0,yaw),s); return root
# ------------------------------------------------------------- winter town square
def ground():
    box((0,40,-.1),(160,160,.2),mat((212,221,244),.05,.25,rough=.8),g=7600)
    for i in range(70): ball((r.uniform(-16,16),r.uniform(1,40),-.05),r.uniform(.25,.8),mat((220,228,248),0,rough=.8),7600,(1.6,1.2,.25),sub=3)
def house(x,y,w,h,col):
    wl=mat(col,.05,.6,rough=.8); roof=mat((86,66,96),.05,1,rough=.7); sn=mat((246,250,255),0,rough=.8); wd=mat((250,244,232),0,rough=.6); lit=mat((255,206,104),0,emit=2.2)
    box((x,y,h/2),(w,3,h),wl,bev=.05)
    for s in(-1,1): box((x+s*w*.25,y,h+w*.17),(w*.62,3.3,.28),roof,rot=(0,math.radians(s*34),0),bev=.04); box((x+s*w*.25,y,h+w*.17+.19),(w*.60,3.36,.13),sn,rot=(0,math.radians(s*34),0),bev=.05)
    box((x,y,h+w*.08),(w*.55,2.9,w*.18),wl)
    for i in range(int(w//1.3)):
        for j in range(int(h//1.8)):
            wx=x-w/2+.8+i*1.3; wz=1.2+j*1.8; box((wx,y-1.52,wz),(.78,.08,1.02),wd,bev=.02); box((wx,y-1.57,wz),(.62,.06,.86),lit,bev=.01); box((wx,y-1.61,wz),(.05,.03,.86),wd); box((wx,y-1.61,wz),(.62,.03,.05),wd); box((wx,y-1.62,wz-.54),(.92,.22,.1),sn,bev=.04)
def fir(x,y,h,lights=True):
    gr=mat((36,128,92),.12,3,rough=.9); sn=mat((240,246,255),0,rough=.8)
    cyl((x,y,0),(x,y,h*.2),h*.05,mat((110,72,50),0))
    for k in range(4):
        z=h*(.14+.2*k); rd=h*(.30-.055*k); cyl((x,y,z),(x,y,z+h*.34),rd,gr,r2=.02,seg=28); cyl((x,y,z-.02),(x,y,z+.07),rd*1.02,sn,r2=rd*.9,seg=28)
        if lights:
            for q in range(9): a=q*.7+k; zz=z+h*.11; rr=rd*.68; ball((x+rr*math.cos(a),y+rr*math.sin(a),zz),h*.016,mat(((255,90,80),(255,214,90),(110,200,255))[q%3],0,emit=3.0),None,sub=2)
def lamps(x,y):
    dk=mat((44,44,66),0,rough=.5); cyl((x,y,0),(x,y,3.3),.07,dk); ball((x,y,3.55),.24,mat((255,220,130),0,emit=4),None); cyl((x,y,3.75),(x,y,4.0),.30,dk,r2=.04); lamp((x,y-.35,3.5),(255,200,110),.25)[0].energy=60
def town(y=26):
    ground()
    for x,w,h,c in((-15,6,6.2,(226,92,80)),(-8.4,5.4,7.6,(250,200,98)),(-2.4,5.2,5.6,(96,176,188)),(3.4,5.2,7.0,(236,130,150)),(9.4,5.6,6.0,(128,160,226)),(15.8,6,7.4,(240,160,86))): house(x,y+r.uniform(-.5,.8),w,h,c)
    for x,yy,h in((-9.5,17,5.0),(9.8,18,5.6),(-13,12,4.2),(13,11,4.6)): fir(x,yy,h)
def flakes(n=170,y0=-1.5,y1=14):
    m=mat((255,255,255),0,emit=.9)
    for i in range(n):
        y=r.uniform(y0,y1); ball((r.uniform(-.45,.45)*(y+5),y,r.uniform(.2,7.5)),r.uniform(.008,.017),m,7600,sub=1)
def flame(c,s,d=(0,0,1),power=90):
    c=Vector(c); d=Vector(d).normalized(); p=d.orthogonal().normalized(); q=d.cross(p)
    for col,e,rad,L in(((255,86,20),2.6,.17,.62),((255,160,30),3.2,.12,.50),((255,236,120),4.0,.07,.30)):
        m=mat(col,0,emit=e); ball(c,rad*s,m,7650,sub=4); cyl(c,c+d*L*s,rad*s*.96,m,7650,r2=.004,seg=20)
        for k in range(5 if col[1]<100 else 3):
            a=k*2.4+col[1]; o=c+(p*math.cos(a)+q*math.sin(a))*rad*s*.6; cyl(o,o+d*L*s*r.uniform(.5,1.05)+(p*math.cos(a)+q*math.sin(a))*.07*s,rad*s*.42,m,7650,r2=.003,seg=10)
    lamp(tuple(c+Vector((0,-.3,0))),(255,150,50),.2)[0].energy=power
    for i in range(26): t=r.uniform(.2,2.0); ball(c+d*t*s+(p*r.uniform(-.25,.25)+q*r.uniform(-.25,.25))*s,r.uniform(.008,.022)*s,mat((255,190,60),0,emit=5),7650,sub=1)
FIRE=[]; SIGNS=[]
def onto(pos,s,yaw,loc): return Vector(pos)+Matrix.Rotation(math.radians(yaw),3,'Z')@(Vector(loc)*s)
def grip(c,axis,side,rad,col,gid):
    """closed fist round a bar or lighter: palm on the `side` face, four fingers curled round it, thumb from the other way"""
    c=Vector(c); a=Vector(axis).normalized(); sd=Vector(side); sd=(sd-a*sd.dot(a)).normalized(); w=a.cross(sd).normalized(); m=mat(col,0,rough=.55); R_=rad+.022
    ball(c+sd*(rad+.045),.082,m,gid,(1,1,1.2),sub=4)
    pt=lambda th,off:c+a*off+(sd*math.cos(th)+w*math.sin(th))*R_
    for k in range(4): tube([pt(math.radians(d),-.060+k*.040) for d in range(0,211,30)],.029,.025,m,gid,seg=10)
    tube([pt(math.radians(-d),.085) for d in range(0,121,30)],.031,.025,m,gid,seg=10)
def scr0(p):
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); c=wv(bpy.context.scene,cam,Vector(p)); return Vector((c.x*1080,(1-c.y)*1920))
def mid(pos,s,yaw): return Vector(pos)+Matrix.Rotation(math.radians(yaw),3,'Z')@Vector((0,0,4.3*s))   # middle of the goat's body
def at(u,v,y):
    """world point that lands on pixel (u,v) of a 1080x1920 frame, at world depth y"""
    bpy.context.view_layer.update(); c=cam.matrix_world.translation
    fr=[cam.matrix_world@p for p in cam.data.view_frame(scene=bpy.context.scene)]
    xs=sorted(fr,key=lambda p:(cam.matrix_world.inverted()@p).x); ys=sorted(fr,key=lambda p:(cam.matrix_world.inverted()@p).y)
    loc=[cam.matrix_world.inverted()@p for p in fr]; mx=max(p.x for p in loc); my=max(p.y for p in loc); z=loc[0].z
    q=cam.matrix_world@Vector(((u/1080*2-1)*mx,(1-v/1920*2)*my,z)); d=q-c; return c+d*((y-c.y)/d.y)
def arrow(tip,tail,s=1.,fire=True,power=90,fl=(.55,.115)):
    tip,tail=Vector(tip),Vector(tail); u=(tip-tail).normalized(); wood=mat((150,96,54),0,rough=.6); red=mat((220,50,50),0,rough=.6)
    cyl(tail,tip,.036*s,wood,7820); cyl(tip-u*.04*s,tip+u*.22*s,.075*s,mat((200,208,220),0,rough=.3,metal=.5),7821,r2=.002)
    p=u.orthogonal().normalized(); q=u.cross(p)
    for v in(p,q,-p,-q): beam(tail+v*.05*s,tail+u*.22*s+v*.03*s,.012*s,red,g=7822,h=.06*s)
    if fire:
        FIRE.append((tip+u*.06*s,tip+u*.06*s-u*fl[0]*s,fl[1]*s)); lamp(tuple(tip+Vector((0,-.3,0))),(255,150,50),.2)[0].energy=power
# ------------------------------------------------------------- people
def guard(skin=(232,176,132),hair=(70,46,36),**k):
    p=Person(style='boy',shirt=(38,62,132),stripe=(255,224,46),pants=(34,40,70),hair=hair,skin=skin,capc=(34,52,112),capb=(255,224,46),band=(2,3),R=.36,**k); return p
def santa():
    p=Person(style='bald',skin=(228,162,122),shirt=(216,36,46),stripe=(34,30,40),pants=(196,30,40),hair=(240,240,244),R=.36,bodyh=.60,bodyw=.31,band=(2,),fx=dict(mous=(250,250,252),brow=(236,236,242))); R=p.R; H=p.neck; wh=mat((250,250,252),.04,9,rough=.9); red=mat((216,36,46),0,rough=.8)
    g=grp()
    for i in range(70):
        a=r.uniform(-1.35,1.35); z=r.uniform(-1.02,-.68); rr=math.sqrt(max(.05,1-z*z*.8))
        H.add(ball((math.sin(a)*R*rr*1.02,-math.cos(a)*R*rr*.98-.0,R*z-.03*abs(math.cos(a))),R*r.uniform(.10,.16),wh,g,bump=.1,sub=3))
    H.add(torus(R*.86,R*.17,wh)).rotation_euler=(0,math.radians(90),0); c=H.o.children[-1]; c.location=(0,.02,R*.62)
    tube_=[(0,.02,R*.66),(0,.05,R*1.25),(R*.45,.08,R*1.55),(R*1.05,.1,R*1.30)]
    for i,(a,b) in enumerate(zip(tube_,tube_[1:])): H.add(cyl(a,b,R*(.80-.27*i),red,7830,r2=R*(.53-.22*i),seg=32)); H.add(ball(b,R*(.53-.22*i),red,7830))
    H.add(ball(tube_[-1],R*.22,wh,None,bump=.15,sub=4)); return p
def ginger():
    br=(184,104,48); p=Person(style='bald',shirt=br,pants=br,skin=br,shoe=br,hair=(120,70,30),R=.33,bodyh=.48,bodyw=.25,limb=.08,fx=dict(brow=(92,44,20))); ice=mat((255,252,244),0,rough=.5); R=p.R; H=p.neck
    for k in range(17):
        a0=-1.25+2.5*k/17; a1=-1.25+2.5*(k+1)/17; pt=lambda a,j:Vector((math.sin(a)*R*.80,-math.cos(a)*R*.66,R*(.73+(.07 if j%2 else -.05)-.10*abs(a))))
        H.add(cyl(pt(a0,k),pt(a1,k+1),.016,ice,7840))
    for i,(z,c) in enumerate(((.36,(226,50,56)),(.22,(60,170,90)),(.08,(226,50,56)))): p.root.add(ball((0,-p.bw*.80,z),.040,mat(c,0,rough=.3),7841+i,(1,.6,1)))
    p.root.add(torus(p.bw*.52,.022,ice)).location=(0,0,p.bh*.93); c=p.root.o.children[-1]; c.rotation_euler=(0,math.radians(90),0)
    return p
def cuffs(p,col):
    m=mat(col,0,rough=.7)
    for h in p.hands: h.add(torus(p.limb*1.25,p.limb*.38,m)).rotation_euler=(0,math.radians(90),0)
def day():
    sun((52,0,-28),2.6,(255,224,188),.05); world((150,176,246),.66)
    BG=sky((( 62,88,196),(126,160,240),(255,196,196),(255,214,170)),hor=.62,cl=((230,330,110),(880,230,130)),lo=(196,170,226),hi=(255,240,236)); return BG
BG=day()
HIT=None
if NM=='hook':
    town(); goat((1.0,12.5,0),1.05,16); lamps(-4.6,9); lamps(5.4,9)
    lerp=lambda x,y,k:tuple(np.array(x,float)*(1-k)+np.array(y,float)*k)
    sm=lambda a_,b_:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1,max(0,(T-a_)/(b_-a_))))
    react=sm(.20,.80); push=(lambda u:u*u*(3-2*u))(min(1,T/2.6)); fly=(lambda u:u*(.55+.45*u))(min(1,T/2.4))
    br=.012*math.sin(T*5.2)
    turn=sm(.75,1.75); yw=-(26+54*turn)
    th=sm(.75,1.20)
    lunge=sm(1.5,2.35); hop=.16*math.sin(math.pi*sm(1.27,1.80))
    p=guard(); stand(p,(.82-.09*lunge,.35+.22*lunge,hop),1.18,yw,arms=((lerp((-.36,-.12,.04),lerp((-.58,-.30,.36),(-.32,-.64,.36+.20*lunge),turn),react),),(lerp((.40,-.10,.04),lerp((.64,-.24,.38),(.36,-.62,.34+.16*lunge),turn),react),)),lean=1-8*react-9*lunge+br*40,hrot=((75*react*th,90*react*(1-th),0),(75*react*th+20*react*(1-th),-60*react*(1-th),0)))
    bpy.context.view_layer.update()                                   # raised "stop" palms: fingers up, thumbs toward each other, at every moment
    hp=[h.o.matrix_world.translation.copy() for h in p.hands]; up_=Vector((0,0,1))
    for i,h in enumerate(p.hands):
        sx=-1 if i==0 else 1; sh_=p.root.o.matrix_world@Vector((sx*p.bw*.70,0,p.bh*.79)); u_=(hp[i]-sh_).normalized()
        f=(u_*.40+up_*.92).normalized(); t_=hp[1-i]-hp[i]; t_=(t_-f*t_.dot(f)).normalized(); xa=t_*sx; ya=f.cross(xa).normalized()
        q_=Matrix((xa,ya,f)).transposed().to_quaternion(); q0=h.o.rotation_euler.to_quaternion(); h.o.rotation_euler=q0.slerp(q_,sm(.20,.65)).to_euler('XYZ')
    p.head(lerp((2,0,-4),lerp((-6,-4,-6),(-12,0,48),turn),react),(0,-.02,.02+br),1+.06*react)
    lk=lerp((-.85,.0),(-.60,.40),turn)
    if T<.30: p.face('calm','m',look=lerp((0,0),(-.85,.0),sm(0,.22)),t=.3,blink=max(0,1-abs(T-.17)/.085))
    else: p.face('shock','o',look=lk,sweat=sm(.7,1.3),t=.3,up=6+12*react,pup=1-.18*react,big=1+.04*react,blink=max(0,1-abs(T-1.75)/.085))
    area((-2.6,-3.6,3.6),(-.4,.4,1.8),90,2.0)
    aim(cam,(0,-4.75+.75*push,1.55+.10*push),(0,.6,2.45+.10*push),28)
    T_HIT=1.25
    cam_at=lambda t_: aim(cam,(0,-4.75+.75*(lambda u:u*u*(3-2*u))(min(1,t_/2.6)),1.55+.10*(lambda u:u*u*(3-2*u))(min(1,t_/2.6))),(0,.6,2.45+.10*(lambda u:u*u*(3-2*u))(min(1,t_/2.6))),28)
    cam_at(T_HIT); bpy.context.view_layer.update(); W_=at(500,925,11.4)          # the spot on the goat's flank
    cam_at(T); bpy.context.view_layer.update()
    hit=scr0(W_); S0=Vector((165,1185)); u=min(1,T/T_HIT); u=u*(.72+.28*u); tp=S0+(hit-S0)*u
    q=max(0,T-T_HIT); wob=math.radians(5)*math.exp(-6*q)*math.sin(38*q)
    bk=(S0-hit).normalized(); bk=Vector((bk.x*math.cos(wob)-bk.y*math.sin(wob),bk.x*math.sin(wob)+bk.y*math.cos(wob)))
    sz=1.3-.45*u; ln=350-150*u
    arrow(at(*tp,1.45),at(*(tp+bk*ln),1.0),sz,power=40 if q==0 else 26)
    HIT=(tuple(hit),q)
    print('AIM tip',[round(v) for v in tp],'hit',[round(v) for v in hit])
elif NM=='santa':
    town(); goat((1.75,8.0,0),.86,20); lamps(-4.2,8)
    S_=santa(); bw=mat((140,86,44),0,rough=.5)
    aim(cam,(-.02,-4.45,1.35),(-.02,.3,2.18),29)
    KW=dict(lean=-5,pole=((-1,.4,.15),(.3,.2,-1))); PL=((-.58,.10,0),1.12,62)
    stand(S_,*PL,arms=(((-.06,-.45,.66),),((.34,-.60,.70),)),**KW); bpy.context.view_layer.update(); M=S_.root.o.matrix_world.copy()
    D=M@Vector((-.14,-.50,.53)); C=mid((1.75,8.0,0),.86,20); pd,pc=scr0(D),scr0(C)
    for i in range(1,400):                      # bow hand: on the screen line draw-hand -> goat, one arm's length away
        B=at(*(pd+(pc-pd)*(i/1000)),D.y+.0006*i)
        if (B-D).length>=.56: break
    d=(B-D).normalized(); stand(S_,*PL,arms=((tuple(M.inverted()@D),),(tuple(M.inverted()@(B-d*.02)),)),**KW); cuffs(S_,(250,250,252))
    bpy.context.view_layer.update(); up=Vector((0,0,1)); up=(up-d*up.dot(d)).normalized(); c=B+d*.05
    lim=[c+up*(z*.60)-d*(.24*z*z) for z in [i/8 for i in range(-8,9)]]
    for a_,b_ in zip(lim,lim[1:]): cyl(a_,b_,.032,bw,7850); ball(b_,.032,bw,7850,sub=2)
    stg=mat((90,70,60),0); cyl(lim[0],D,.008,stg,7851); cyl(lim[-1],D,.008,stg,7851)
    arrow(B+d*.95,D-d*.06,1.0,power=26,fl=(.24,.09))
    S_.head((-6,8,-26),(0,-.02,.01)); S_.face('angry','smile',look=(.65,.45),t=.2)
    print('AIM draw',[round(v) for v in pd],'bow',[round(v) for v in scr0(B)],'tip',[round(v) for v in scr0(B+d*.95)],'goat',[round(v) for v in pc])
    g=ginger(); stand(g,(1.02,.30,0),.90,-98,arms=(((-.30,-.52,.82),),((.36,-.20,.20),))); cuffs(g,(255,252,244))
    g.head((-12,-4,34),(0,-.02,.02),1.04); g.face('happy','e',look=(-.6,.4),t=.6,up=12)
    area((-1.6,-4,3.2),(0,0,1.4),85,2.0)
elif NM[0]=='s': exec(open('shots2.py').read())
else:
    town(); goat((.3,10.5,0),.98,14); wd=mat((150,156,176),0,rough=.35,metal=.5)
    for x in np.arange(-6,6.3,.42): cyl((x,4.6,0),(x,4.6,1.05),.028,wd,7860); ball((x,4.6,1.08),.045,wd,7860,sub=2)
    for z in(.32,.92): cyl((-6.2,4.6,z),(6.4,4.6,z),.032,wd,7860)
    dk=mat((44,44,66),0,rough=.5); wh=mat((240,242,248),0,rough=.4); cyl((2.05,2.6,0),(2.05,2.6,3.9),.07,dk,7861); C=Rig().at((1.90,2.45,3.95),(10,0,-38)); C.add(box((0,0,0),(.34,.62,.30),wh,bev=.07),cyl((0,-.30,0),(0,-.42,0),.11,dk,7862),ball((0,-.425,0),.07,mat((70,120,190),0,rough=.05),7863,(1,.5,1)),ball((.11,-.32,.10),.028,mat((255,40,30),0,emit=5),7864))
    a=guard(); stand(a,(-.60,.20,0),1.16,-38,arms=(((-.36,-.08,.02),),((.30,-.46,.50),)),hrot=((0,0,0),(0,0,0)))
    b=guard(skin=(190,128,90),hair=(34,26,30)); stand(b,(.66,.55,0),1.08,42,arms=(((-.34,-.06,0),),((.34,-.06,0),)))
    fl=mat((60,64,84),0,rough=.3); bpy.context.view_layer.update(); h=a.hands[1].o.matrix_world.translation; V_=Vector; cyl(h+V_((.08,.02,-.02)),h+V_((-.26,-.05,.03)),.052,fl,7865); cyl(h+V_((-.26,-.05,.03)),h+V_((-.36,-.072,.044)),.085,fl,7865,r2=.095); ball(h+V_((-.365,-.073,.045)),.075,mat((255,240,170),0,emit=4),7866,(.4,1,1))
    a.head((2,3,-10),(0,-.02,0)); a.face('angry','a',look=(-.6,.05),t=.2,up=4)
    b.head((0,-5,10),(0,-.02,0)); b.face('scared','o',look=(.65,0),t=.5,sweat=1,up=12)
    area((-2,-4,3.2),(0,0,1.4),100,2.2)
    aim(cam,(0,-4.3,1.75),(0,.6,2.45),28)
pre=f'tmp_r/goat_{NM}{os.getpid()}'; os.makedirs('tmp_r',exist_ok=True); shoot(pre,SP,PC)
from grade import post
import qpass
def snow2d(im,n=150,seed=3,t=0.):
    H,W=im.shape[:2]; g=random.Random(seed); lay=np.zeros((H,W),np.uint8)
    for i in range(n):
        x0=g.randrange(W); y0=g.randrange(H); rd=g.uniform(2,6.5)*W/1080; v=int(g.uniform(130,235))
        x=x0+math.sin(t*1.6+i)*7*W/1080; y=(y0+t*rd*42)%H
        cv2.circle(lay,(int(x*16),int(y*16)),int(max(1,rd)*16),v,-1,cv2.LINE_AA,4)
    a=cv2.GaussianBlur(lay,(0,0),1.3*W/1080).astype(np.float32)[...,None]/255
    return (im*(1-a)+255*a+.5).astype(np.uint8)
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update()
def scr(p): c=wv(bpy.context.scene,cam,Vector(p)); return (c.x*1080,(1-c.y)*1920)
fires=[]
for head,back_,rad in FIRE:
    a_=np.array(scr(head)); b_=np.array(scr(back_)); r_=abs(np.array(scr(head+Vector((0,0,rad))))[1]-a_[1]); fires.append((a_.tolist(),(b_-a_).tolist(),float(np.linalg.norm(b_-a_)*1.5),float(r_*1.25)))
im=ink(pre,BG,None,rk=.55)[0]; clean=qpass.q(post(im)[...,::-1].copy()); base=clean if NM=='sjail' else snow2d(clean,t=T)
for cs in SIGNS:                                       # no snowflakes over the lettering
    P_=np.array([scr(c_) for c_ in cs]); x0,y0=np.maximum(P_.min(0),0).astype(int); x1,y1=P_.max(0).astype(int)
    k_=base.shape[1]/1080; x0,x1,y0,y1=[int(v*k_) for v in(x0,x1,y0,y1)]; base=base.copy(); base[y0:y1,x0:x1]=clean[y0:y1,x0:x1]
import flame as FL
_x=np.arange(256,dtype=np.float32); _y=np.where(_x<150,_x*.97,145.5+(_x-150)*.80)          # soft ceiling: no blown-out snow, sky or faces
base=cv2.LUT(base,np.clip(_y+.5,0,255).astype(np.uint8))
if HIT and HIT[1]>0:                                   # the straw catches: flash, then flames spreading along the flank
    (hx,hy),q=HIT; ease=lambda a_,b_:(lambda u:u*u*(3-2*u))(min(1,max(0,(q-a_)/(b_-a_))))
    YY,XX=np.mgrid[0:base.shape[0],0:base.shape[1]].astype(np.float32)        # the straw chars around the arrow and glows at the edge
    bf=base.astype(np.float32); straw_=np.clip((bf[...,2]-bf[...,0]-70)/60,0,1)*np.clip((bf[...,1]-60)/60,0,1)
    FK=globals().get('FK',1.); g_=ease(0.0,1.1); d_=np.sqrt(((XX-hx)/1.25)**2+((YY-hy-6)/1.0)**2)/FK+9*np.sin(XX*.11+YY*.07)+7*np.sin(YY*.19-XX*.05)
    ch=(np.clip((20+95*g_-d_)/26,0,1)*straw_*.78*g_)[...,None]; emb=(np.exp(-((d_-(24+95*g_))/9)**2)*straw_*g_*(.75+.25*math.sin(T*23)))[...,None]
    base=np.clip(bf*(1-ch)+np.array((10,24,62),np.float32)*ch+np.array((0,90,190),np.float32)*emb,0,255).astype(np.uint8)
    fl_=[]
    for dx,dy,d0,Lm,Rm,ph in((-95,12,.22,190,40,1.9),(82,-8,.34,180,38,4.2),(-10,2,0.0,330,62,0.0),(-48,26,.12,220,46,2.7),(40,22,.18,240,44,5.3),(14,-6,.08,250,36,3.4)):
        g_=ease(d0,d0+.75)
        if g_>0: fl_.append(((hx+FK*dx*(.4+.6*g_),hy+FK*dy),(.14*math.sin(ph)+.05*math.sin(T*3+ph),-1.),FK*1.25*Lm*(.25+.75*g_),FK*1.15*Rm*(.3+.7*g_),T+ph))
    if fl_: base=FL.draw_many(base,fl_,.55)
    fires=[(p_,d_,L_*(1-ease(0,.35)),R_*(1-ease(0,.35))) for p_,d_,L_,R_ in fires if q<.35]     # the arrow's own flame melts into the fire
for f_ in fires: base=FL.draw(base,f_[0],f_[1],f_[2],f_[3],T)
if globals().get('F2'):
    import flame as FL
    fl_=[]
    for c_,s_,ph in F2:
        x_,y_=scr(c_); px=abs(scr(c_+Vector((0,0,1)))[1]-y_); R_=.30*s_*px; L_=1.55*s_*px
        rn=random.Random(int(ph*100)+11); parts=[(0,0,1.,1.)]+[(rn.uniform(-1.3,1.3),rn.uniform(-.3,1.0),rn.uniform(.32,1.05),rn.uniform(.38,.85)) for _ in range(rn.randint(2,5))]
        for k_,(dx,dy,a_,b_) in enumerate(parts):
            pl=1+.22*math.sin(T*(6+k_)+ph*3+k_*2.3)
            fl_.append(((x_+dx*R_,y_+dy*R_),(.16*math.sin(ph+k_*1.9)+.09*math.sin(T*3+ph+k_),-1.),L_*a_*pl,R_*b_,T+ph+k_*2.1))
    base=FL.draw_many(base,fl_,.55)
for kind,val in globals().get('OVER',[]):                     # big counting number
    import skia
    H_,W_=base.shape[:2]; rgba=np.dstack([base,np.full((H_,W_),255,np.uint8)]); sf=skia.Surface(rgba,colorType=skia.kBGRA_8888_ColorType); cv=sf.getCanvas()
    ft=skia.Font(skia.Typeface.MakeFromFile(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/MPLUSRounded1c-ExtraBold.ttf'),360*W_/1080); w_=ft.measureText(val); x_=(W_-w_)/2; y_=H_*.30
    cv.drawString(val,x_,y_,ft,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=34*W_/1080,StrokeJoin=skia.Paint.kRound_Join,Color=skia.Color(24,18,40))); cv.drawString(val,x_,y_,ft,skia.Paint(AntiAlias=True,Color=skia.Color(255,214,64))); sf.flushAndSubmit(); base=rgba[...,:3].copy()
if HIT and 0<HIT[1]<.30:
    (hx,hy),q=HIT; k_=(1-q/.30)**2; YY,XX=np.ogrid[0:base.shape[0],0:base.shape[1]]; gl=(np.exp(-((XX-hx)**2+(YY-hy)**2)/(2*(70+500*q)**2))*k_).astype(np.float32)[...,None]
    base=np.clip(base+(255-base.astype(np.float32))*gl*np.array((.55,.85,1.0),np.float32),0,255).astype(np.uint8)
    sh=(int(round(14*k_*math.sin(q*95))),int(round(10*k_*math.cos(q*80))))
    base=cv2.warpAffine(base,np.float32([[1.02,0,sh[0]-10.8],[0,1.02,sh[1]-19.2]]),(base.shape[1],base.shape[0]),borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(OUT,base,[cv2.IMWRITE_JPEG_QUALITY,95])
for f in(pre+'.exr',pre+'_l.exr'): os.remove(f)
