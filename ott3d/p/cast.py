"""people, rooms and vehicles shared by every shot of Short 5"""
from world import *; import face2d,json
FONT='/home/claude/ott3d/MPLUSRounded1c-ExtraBold.ttf'
def ez(a,b=None,c=None):
    """ease 0..1; ez(u) or ez(t,start,length)"""
    u=a if b is None else (a-b)/c; u=min(1,max(0,u)); return u*u*(3-2*u)
def out3(t,a,d): u=min(1,max(0,(t-a)/d)); return 1-(1-u)**3
def back(t,a,d,s=1.6): u=min(1,max(0,(t-a)/d)); return 1+(s+1)*(u-1)**3+s*(u-1)**2
def text(s,loc,size,m,par=None,rot=(90,0,0),g=7800,align='CENTER',ext=.002):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=ext; c.font=bpy.data.fonts.load(FONT,check_existing=True); c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; o.pass_index=g
    if par: par.add(o)
    return o
def glow(c,e=1.):
    """a material whose light can be changed every frame; returns (material, setter)"""
    m=bpy.data.materials.new('glow'); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Emission Color'].default_value=(*lin(c),1); b.inputs['Emission Strength'].default_value=e; b.inputs['Roughness'].default_value=.4
    def set_(e,c2=None):
        b.inputs['Emission Strength'].default_value=e
        if c2: b.inputs['Base Color'].default_value=(*lin(c2),1); b.inputs['Emission Color'].default_value=(*lin(c2),1)
    return m,set_
def area(loc,to,e,size=2.4,c=(255,236,210),parent=None,shadow=True):
    l=bpy.data.lights.new('f','AREA'); l.energy=e; l.size=size; l.color=lin(c); l.use_shadow=shadow; o=bpy.data.objects.new('f',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if parent: o.parent=parent.o
    return l,o
def lamp(loc,c=(255,70,50),r=.3,parent=None):
    l=bpy.data.lights.new('w','POINT'); l.color=lin(c); l.shadow_soft_size=r; o=bpy.data.objects.new('w',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    if parent: o.parent=parent.o
    return l,o
def aim(cam,L,T,lens): L,T=Vector(L),Vector(T); cam.location=L; cam.rotation_quaternion=(T-L).to_track_quat('-Z','Y'); cam.data.lens=lens
def shake(t,a=.02): return Vector((a*math.sin(t*37)+a*.6*math.sin(t*61+1),0,a*math.sin(t*43+2)+a*.6*math.sin(t*71)))
# ------------------------------------------------------------- people
def kid(i,parent=None): return Person(style='boy',shirt=(255,146,44),stripe=(255,244,224),pants=(44,66,132),hair=(206,96,40),capc=(48,120,226),capb=(250,248,240),band=(3,),fx=dict(freckles=True),parent=parent) if i==0 else Person(style='curly',shirt=(70,186,120),pants=(208,150,62),hair=(44,32,38),skin=(206,146,102),fx=dict(glasses=(226,64,60)),parent=parent)
def dress(p):
    gd=mat((250,200,80),0,rough=.3,metal=.4); wh=mat((250,250,250),0,rough=.7); tie=mat((206,44,52),0,rough=.6); b=p.bw; k=b/.44
    p.root.add(ball((0,-b*.66,p.bh*.66),b*.56,wh,None,(.60,.5,1.0),sub=5)); p.root.add(box((0,-b*.99,p.bh*.62),(.12*k,.05*k,p.bh*.60),tie,rot=(math.radians(-4),0,0),bev=.015*k)); [p.root.add(box((sx*b*.20,-b*.86,p.bh*.90),(b*.30,.035*k,b*.20),wh,rot=(math.radians(-38),math.radians(sx*24),math.radians(-sx*14)),bev=.012*k)) for sx in(-1,1)]; [p.root.add(ball((sx*b*.52,-b*.88,p.bh*.34),.030*k,gd,None,(1,.6,1))) for sx in(-1,1)]
def captain(parent=None,R=.50,bh=.70,bw=.44,limb=.105,dressed=True):
    p=Person(style='cap',shirt=(44,60,116),hair=(214,214,222),R=R,bodyh=bh,bodyw=bw,limb=limb,parent=parent); p.fk.update(mous=(234,234,240),brow=(206,206,216)); dressed and dress(p); [setattr(h.o,'scale',(.80,)*3) for h in p.hands]; return p
def copilot(parent=None,R=.47,bh=.68,bw=.42,limb=.10,dressed=True):
    p=Person(style='cap',shirt=(44,60,116),hair=(96,56,36),skin=(226,168,124),R=R,bodyh=bh,bodyw=bw,limb=limb,parent=parent); dressed and dress(p); [setattr(h.o,'scale',(.80,)*3) for h in p.hands]; return p
def worker(shirt=(250,196,48),capc=(236,74,60),skin=(232,176,132),hair=(70,46,36),pants=(56,74,120),**k): return Person(style='boy',shirt=shirt,stripe=(250,250,240),pants=pants,hair=hair,skin=skin,capc=capc,capb=(250,248,240),band=(2,),**k)
def stand(p,pos,s=1.,yaw=0,arms=(((-.34,-.06,-.05),),((.34,-.06,-.05),)),feet=((-.13,0,0),(.13,0,0)),lean=0,hip=None,hrot=((0,0,0),(0,0,0)),pole=((-1,.2,-.5),(1,.2,-.5)),kp=((-.2,-1,0),(.2,-1,0)),roll=0):
    """standing or walking person. arms/feet are given in the person's own space (metres before scaling, hands from the hips, feet from the ground)"""
    leg=p.bh*1.18; hip=leg*1.10 if hip is None else hip; p.root.at((pos[0],pos[1],pos[2]+hip*s),(lean,roll,yaw),s); bpy.context.view_layer.update(); M=p.root.o.matrix_world; Y=Matrix.Translation(Vector(pos))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(s,4); R3=Matrix.Rotation(math.radians(yaw),3,'Z')
    if not hasattr(p,'r0'): p.r0=[(t.r,t.r2) for t in p.armL+p.legs]; p.h0=p.hands[0].o.scale[0]
    for t,(a,b) in zip(p.armL+p.legs,p.r0): t.r,t.r2=a*s,b*s
    H=[M@Vector(a[0]) for a in arms]; F_=[Y@Vector((x,y,z+.095)) for x,y,z in feet] if feet else None; la=p.bh*.47*s*1.06; ll=leg*.545*s
    p.limbs(H,F_,pole=[R3@Vector(q) for q in pole],kpole=[R3@Vector(q) for q in kp],hrot=[(a,b,c+yaw) for a,b,c in hrot],srot=((0,0,yaw),(0,0,yaw)),la=(la,la),ll=(ll,ll)); [setattr(h.o,'scale',(p.h0*s,)*3) for h in p.hands]; feet and [setattr(q.o,'scale',(s*p.bh/.55,)*3) for q in p.shoes]
def walk(ph,st=.20,up=.10): return [((-1 if i==0 else 1)*.12,-st*math.sin(ph+i*math.pi),max(0,math.cos(ph+i*math.pi))*up) for i in(0,1)]
# ------------------------------------------------------------- cockpit seen from the front
class Cockpit:
    def __init__(s,warm=True):
        wall=mat((214,196,166),.06,1.5,rough=.7); wl2=mat((236,222,196),.05,1.5,rough=.7); dk=mat((46,46,66),.05,2,rough=.6); knob=mat((226,230,238),0,rough=.35); sk,s.sky=glow((150,200,250),1.5)
        box((0,3.3,1.2),(5,.1,4.4),wall); box((0,3.22,1.05),(1.05,.08,2.5),wl2,bev=.05); box((.38,3.15,1.0),(.10,.07,.10),mat((250,200,80),0,rough=.3,metal=.4),bev=.02)
        box((0,1.5,-.95),(5,6,.1),mat((120,96,92),.08,3,rough=.9)); box((.66,-.35,-.35),(.42,1.5,1.0),dk,bev=.05); [cyl((.60+.12*i,-.3-.02*i,.12),(.58+.12*i,-.42,.40),.02,mat((206,212,224),0,rough=.3)) and ball((.58+.12*i,-.43,.42),.055,mat(((240,240,246),(236,74,60))[i],0,rough=.3)) for i in(0,1)]
        rn=random.Random(2)
        for sx in(-1,1):
            box((sx*1.35,3.2,1.35),(1.15,.08,2.6),dk,bev=.04)
            for i in range(5):
                for j in range(12): x,z=sx*1.35-.42+i*.21,.35+j*.18; c=rn.random(); cyl((x,3.16,z),(x,3.09,z),.045,knob if c<.72 else mat(((236,74,60),(250,196,70),(90,200,130))[int(c*50)%3],0,rough=.35),seg=14)
            box((sx*2.1,1.4,1.0),(.10,4.2,5),wall); box((sx*2.03,.75,1.55),(.06,1.25,.95),sk,bev=.12); box((sx*2.06,.75,1.55),(.08,1.45,1.15),wl2,bev=.12)
        box((0,1.5,2.75),(4.4,3.8,.12),wall)
        for i in range(7):
            for j in range(5): x,y=-.55+i*.18,.7+j*.2; box((x,y,2.67),(.05,.09,.06),knob if (i+j)%4 else mat((236,74,60),0),bev=.01)
        box((0,1.3,2.70),(1.5,1.4,.05),dk,bev=.02); st=mat((176,96,70),.05,3,rough=.85)
        for x,y in((0,0),(1.28,.62)): box((x,y+.52,.55),(1.12,.26,1.7),st,bev=.12); box((x,y+.50,1.62),(.72,.22,.5),st,bev=.10)
        s.cap=captain(); s.cap.root.at((0,.05,-.10)); s.cop=copilot(); s.cop.root.at((1.26,.72,-.10))
        yo=s.yo=Rig(); blk=mat((36,34,48),0,rough=.45); pp=mat((252,248,234),0,rough=.7); lk_=mat((120,130,160),0); yo.add(box((0,-.085,.06),(.25,.012,.20),pp,rot=(math.radians(-14),0,0),bev=.006)); [yo.add(box((-.02+.02*(q%2),-.098-.009*(q-1.5),.115-.036*q),(.17-.04*(q%2),.006,.011),lk_,rot=(math.radians(-14),0,0),g=7801)) for q in range(4)]
        yo.add(cyl((0,.02,-.85),(0,0,-.02),.055,blk),box((0,-.02,0),(.42,.10,.15),blk,bev=.04)); [yo.add(cyl((sx*.20,-.02,-.02),(sx*.36,-.02,.02),.05,blk)) and yo.add(cyl((sx*.36,-.02,-.10),(sx*.38,-.02,.24),.052,blk)) for sx in(-1,1)]
        s.al,_=lamp((-.9,-1.0,2.2)); s.fl,_=area((-.8,-2.6,1.9),(0,0,.9),92)
    def pose(s,t,q=0,steer=0,wheel=True,capr=(4,0,0),copr=(2,0,-14),cape=(0,0,0)):
        s.yo.at((0,-.52+.02*math.sin(t*5),.30+q*.6),(0,steer,0)); bpy.context.view_layer.update(); Y=s.yo.o.matrix_world; s.cap.root.at((q*.5,.05,-.10+q)); s.cap.head(capr,(cape[0]+q*.4,-.05+cape[1],cape[2]+.008*math.sin(t*11)),1+.012*math.sin(t*9))
        if wheel: s.cap.limbs([Y@Vector((-.37,-.06,.08)),Y@Vector((.37,-.06,.08))],None,la=(.42,.42),pole=((-1,.1,-.5),(1,.1,-.5)))
        s.cop.root.at((1.26+q*.4,.72,-.10+q*.8)); s.cop.head(copr,(0,-.05,0))
# ------------------------------------------------------------- instrument panel seen from the pilots' seat (looks toward -Y)
class Dash:
    def __init__(s,frame=True):
        C=s.C=Rig(); dk=mat((58,54,72),.06,2,rough=.6); pn=mat((86,82,104),.05,2,rough=.6); bz=mat((214,196,166),.05,2,rough=.7); blk=mat((20,20,30),0,rough=.10); wh=mat((250,248,240),0,rough=.5); rd=mat((236,60,48),0,rough=.4); sil=mat((200,206,218),0,rough=.3); s.scr=[]
        C.add(box((0,-1.02,-.50),(3.2,.75,.10),dk,bev=.05)); C.add(box((0,-.70,-2.3),(3.6,.12,3.6),pn,bev=.03))
        for x in(.98,.50,.0,-.5):
            for z in(-.76,-1.14): m,f=glow((20,20,30),0); C.add(box((x-.02,-.63,z),(.40,.04,.33),dk,bev=.03),box((x-.02,-.61,z),(.34,.03,.27),m,bev=.02)); s.scr.append((f,(x-.02,-.592,z)))
        g=s.g=Rig(C).at((.93,-.98,-.10),(36,0,-8),.84); C.add(box((.93,-1.16,-.36),(.26,.14,.26),dk,bev=.05)); g.add(cyl((0,-.06,0),(0,.0,0),.30,sil,seg=48),cyl((0,-.02,0),(0,.012,0),.265,wh,g=7800,seg=48))
        for i in range(9): a=math.radians(210-i*30); g.add(beam((math.cos(a)*.18,.016,math.sin(a)*.18),(math.cos(a)*.235,.016,math.sin(a)*.235),.022 if i%4==0 else .012,(rd if i>6 else blk),g=7800,h=.012))
        s.nd=Rig(g); s.nd.add(beam((0,.03,0),(.19,.03,0),.022,rd,h=.014)); g.add(cyl((0,.015,0),(0,.045,0),.035,blk)); text('FUEL',(0,.016,-.125),.125,blk,g,(90,0,180)); text('E',(.15,.016,-.05),.085,rd,g,(90,0,180)); text('F',(-.15,.016,-.05),.085,blk,g,(90,0,180))
        lm,s.lmp=glow((255,60,40),.3)
        for x in(.42,.22): C.add(cyl((x,-.98,-.45),(x,-.98,-.415),.085,sil,seg=32)); C.add(ball((x,-.98,-.41),.066,lm,None,(1,1,.7)))
        if frame: C.add(beam((0,-1.55,-.55),(0,-1.05,1.35),.10,bz,h=.10)); [C.add(beam((q*1.52,-1.5,-.6),(q*1.30,-.95,1.4),.16,bz,h=.16)) for q in(-1,1)]; C.add(box((0,-.95,1.46),(3.4,.7,.30),bz,bev=.06)); C.add(box((0,-1.4,-.46),(3.3,.10,.10),bz,bev=.03))
        s.al,_=lamp((.5,-.7,-.05),r=.15,parent=C); s.fl,_=area((0,1.2,.5),(0,-.6,-.4),16,1.5,parent=C)
    def alarm(s,t,on=1.,rate=3.2): k=1 if (t*rate)%1<.55 and on else 0; s.lmp(.3+7*k); s.al.energy=1+9*k
# ------------------------------------------------------------- clouds, engine, truck, van, kart
def puff(c,s,n=6,seed=1,par=None,sq=.62):
    r=random.Random(seed); m,_=glow((250,250,255),.06); L=[(0,0,0,.62)]+[(r.uniform(-1,1),r.uniform(-.6,.6),r.uniform(-.12,.34),r.uniform(.30,.52)) for _ in range(n)]; O=[ball((c[0]+a*s,c[1]+b*s,c[2]+z*s*sq),q*s,m,7601,(1,1,.86),bump=.16,sub=4) for a,b,z,q in L]; par and par.add(*O); return O
class Engine:
    """one big jet engine, opening faces -Y"""
    def __init__(s,parent=None):
        s.r=Rig(parent); nv=mat((38,56,120),0,rough=.3); ch=mat((206,212,224),0,rough=.2,metal=.6); dk_=mat((44,42,60),0,rough=.5); gy=mat((176,186,206),.05,1,rough=.35); s.r.add(lathe([(0,1.22,0),(.10,1.36,0),(.5,1.46,0),(2.2,1.45,0),(4.2,1.05,0)],nv,64)); s.r.add(lathe([(.02,1.24,0),(.9,1.10,0)],dk_,64)); s.r.add(cyl((0,.95,0),(0,1.0,0),1.12,dk_,seg=64)); s.r.add(lathe([(-.02,1.20,0),(-.08,1.28,0),(.06,1.37,0)],ch,64)); s.r.add(box((0,3.2,1.65),(.24,4.2,1.1),gy,bev=.05)); s.r.add(lathe([(4.0,.80,0),(5.4,.35,0)],ch,48)); s.fan=Rig(s.r).at((0,.72,0)); wm=mat((250,250,250),0,rough=.4)
        for k in range(18): a=2*math.pi*k/18; o=s.fan.add(box((math.cos(a)*.64,0,math.sin(a)*.64),(.96,.05,.21),ch,g=7990)); o.rotation_euler=(math.radians(28),-a,0)
        s.fan.add(ball((0,-.17,0),.30,mat((60,62,84),0,rough=.3),None,(1,1.3,1))); s.fan.add(beam((0,-.545,.02),(.17,-.44,.12),.045,wm,h=.02)); s.fan.add(beam((.17,-.44,.12),(.20,-.34,-.08),.045,wm,h=.02))
def wheel(par,c,r,w,m=None,hub=(210,214,224),ax='X'):
    q=Rig(par).at(c); d=Vector((w/2,0,0)) if ax=='X' else Vector((0,w/2,0)); q.add(cyl(-d,d,r,m or mat((44,40,50),0,rough=.8),seg=36)); q.add(cyl(-d*1.06,d*1.06,r*.52,mat(hub,0,rough=.3),seg=24)); [q.add(box(d*1.1*s_+Vector((0,r*.28*math.cos(a),r*.28*math.sin(a))),(.02,.07*r/.4,.07*r/.4),mat((90,92,110),0))) for s_ in(-1,1) for a in(0,2.1,4.2)] if ax=='X' else 0; return q
def truck(par=None):
    """fuel truck, faces -Y"""
    T=Rig(par); rd=mat((236,66,52),0,rough=.35); wt=mat((250,248,240),0,rough=.4); gl=mat((90,150,200),0,rough=.1); ch=mat((206,212,224),0,rough=.25,metal=.5); dk=mat((50,48,64),0,rough=.6); T.add(box((0,0,1.35),(2.1,1.7,1.7),rd,bev=.18),box((0,-.83,1.62),(1.75,.08,.75),gl,bev=.06),box((0,-.92,.72),(2.2,.22,.32),ch,bev=.06)); [T.add(ball((s*.75,-.90,1.05),.16,mat((255,248,210),0,emit=1.2),None,(1,.5,1))) for s in(-1,1)]; T.add(box((0,2.6,.68),(1.9,5.6,.22),dk,bev=.04)); t=T.add(cyl((0,1.1,1.75),(0,5.3,1.75),1.05,wt,seg=48)); [T.add(cyl((0,y,1.75),(0,y+.10,1.75),1.08,rd,seg=48)) for y in(1.3,3.1,4.9)]; text('FUEL',(1.075,3.2+.0,1.75),.95,rd,T,(90,0,90)); text('FUEL',(-1.075,3.2,1.75),.95,rd,T,(90,0,-90)); [wheel(T,(s*.95,y,.48),.48,.34) for s in(-1,1) for y in(-.1,3.6,4.7)]; return T
def van(par=None,col=(250,250,246)):
    """service van, faces -Y"""
    V=Rig(par); b=mat(col,0,rough=.35); rd=mat((236,66,52),0,rough=.35); gl=mat((80,130,180),0,rough=.08); dk=mat((50,48,64),0,rough=.6); ch=mat((206,212,224),0,rough=.25,metal=.5); V.add(box((0,2.18,1.35),(2.1,2.66,1.9),b,bev=.20),box((0,.10,.88),(2.08,1.7,.98),b,bev=.10),box((0,.12,2.24),(2.04,1.75,.14),b,bev=.06),box((0,.72,1.7),(1.9,.08,1.1),mat((70,74,104),0,rough=.8)),*[beam((s*.97,-.86,1.36),(s*.93,-.62,2.24),.09,b) for s in(-1,1)],box((0,-.95,.98),(2.0,1.1,1.05),b,bev=.22)); w=V.add(box((0,-.70,1.80),(1.80,.10,.80),gl,rot=(math.radians(-24),0,0),bev=.05)); V.add(box((0,1.2,1.02),(2.16,4.7,.24),rd,bev=.03)); V.add(box((0,-1.55,.58),(2.1,.20,.28),ch,bev=.06)); [V.add(ball((s*.72,-1.50,1.02),.17,mat((255,248,210),0,emit=.7),None,(1,.45,1))) for s in(-1,1)]; [V.add(box((s*1.055,.15,1.78),(.04,1.15,.62),gl,bev=.06)) for s in(-1,1)]; V.add(box((0,-1.53,.92),(.95,.06,.24),dk,bev=.03)); V.wh=[wheel(V,(s*.98,y,.44),.44,.30) for s in(-1,1) for y in(-.75,2.7)]; [text('PLANE REPAIR',(s*1.075,1.75,1.62),.34,mat((44,60,116),0),V,(90,0,90*s)) for s in(-1,1)]; return V
def kart(col,par=None):
    K_=Rig(par); m=mat(col,0,rough=.3); dk=mat((50,48,64),0,rough=.6); K_.add(box((0,0,.20),(.75,1.7,.12),dk,bev=.03),box((0,-.95,.30),(.95,.34,.26),m,bev=.10),box((0,-.45,.34),(.42,.8,.24),m,bev=.08),box((0,.45,.52),(.62,.16,.62),dk,bev=.05),box((.48,.15,.30),(.24,.9,.24),m,bev=.07),box((-.48,.15,.30),(.24,.9,.24),m,bev=.07)); K_.w=[wheel(K_,(s*.58,y,.21),.21,.24) for s in(-1,1) for y in(-.62,.62)]; s_=torus(.15,.025,dk); s_.rotation_euler=(0,0,math.radians(90)); s_.location=(0,-.18,.68); s_.rotation_euler=(math.radians(28),0,math.radians(90)); K_.add(s_); return K_
def crowdperson(x,y,s=1.,seed=0,face=0,par=None):
    r=random.Random(seed); return dict(x=x,y=y,s=s,seed=seed)
