"""shot 3: over the pilots' dead instruments, out of the windscreen: kids on bikes, coming up fast"""
import sys; from world import *; import face2d
OUT,SP,PC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); FR=[int(x) for a in sys.argv[4:] for x in (range(*map(int,a.split(':'))) if ':' in a else (a,))]
reset(1080,1920); sc=bpy.context.scene; sun((56,0,150),4.2,(255,218,166),.03); world((168,174,236),.8)
A=airbase(-300,40); C=Rig(); dk=mat((58,54,72),.06,2,rough=.6); pn=mat((86,82,104),.05,2,rough=.6); bz=mat((214,196,166),.05,2,rough=.7); blk=mat((20,20,30),0,rough=.10); wh=mat((250,248,240),0,rough=.5); rd=mat((236,60,48),0,rough=.4); sil=mat((200,206,218),0,rough=.3)
C.add(box((0,-1.02,-.50),(3.2,.75,.10),dk,bev=.05)); C.add(box((0,-.70,-1.25),(3.2,.12,1.5),pn,bev=.03))        # glareshield and panel
for x in(.98,.50,.0):
    for z in(-.76,-1.14): C.add(box((x-.02,-.63,z),(.40,.04,.33),dk,bev=.03),box((x-.02,-.61,z),(.34,.03,.27),blk,bev=.02))
g=Rig(C).at((.93,-.98,-.10),(36,0,-8),.84); C.add(box((.93,-1.16,-.36),(.26,.14,.26),dk,bev=.05)); g.add(cyl((0,-.06,0),(0,.0,0),.30,sil,seg=48),cyl((0,-.02,0),(0,.012,0),.265,wh,g=7800,seg=48)); 
for i in range(9): a=math.radians(210-i*30); g.add(beam((math.cos(a)*.18,.016,math.sin(a)*.18),(math.cos(a)*.235,.016,math.sin(a)*.235),.022 if i%4==0 else .012,(rd if i<2 else blk),g=7800,h=.012))
nd=Rig(g); nd.add(beam((0,.03,0),(.19,.03,0),.022,rd,h=.014)); g.add(cyl((0,.015,0),(0,.045,0),.035,blk))
def text(s,loc,size,m,par):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.0015; c.font=bpy.data.fonts.load('/home/claude/ott3d/MPLUSRounded1c-ExtraBold.ttf'); c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(math.radians(90),0,math.radians(180)); o.pass_index=7800; par.add(o); return o
text('FUEL',(0,.016,-.125),.125,blk,g); text('E',(.115 if False else .13,.02,-.045),.075,rd,g); text('F',(-.15,.016,-.05),.085,blk,g)
lampm=bpy.data.materials.new('lamp'); lampm.use_nodes=True; lb=next(x for x in lampm.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); lb.inputs['Base Color'].default_value=(*lin((255,50,36)),1); lb.inputs['Emission Color'].default_value=(*lin((255,60,40)),1)
for x in(.42,.22): C.add(cyl((x,-.98,-.45),(x,-.98,-.415),.085,sil,seg=32)); C.add(ball((x,-.98,-.41),.066,lampm,None,(1,1,.7)))
C.add(beam((0,-1.55,-.55),(0,-1.05,1.35),.10,bz,h=.10)); [C.add(beam((s*1.52,-1.5,-.6),(s*1.30,-.95,1.4),.16,bz,h=.16)) for s in(-1,1)]; C.add(box((0,-.95,1.46),(3.4,.7,.30),bz,bev=.06)); C.add(box((0,-1.4,-.46),(3.3,.10,.10),bz,bev=.03))
for o_ in C.o.children:
    if o_.type=='MESH': o_.visible_shadow=False
kids=[(Person(style='boy',shirt=(255,146,44),stripe=(255,244,224),pants=(44,66,132),shoe=(226,62,54),hair=(206,96,40),capc=(48,120,226),capb=(250,248,240),band=(3,),fx=dict(freckles=True)),Bike((236,64,60))),(Person(style='curly',shirt=(70,186,120),pants=(208,150,62),shoe=(70,90,170),hair=(44,32,38),skin=(206,146,102),fx=dict(glasses=(226,64,60))),Bike((250,206,70)))]
from world import Strand
LV=[]; rl=random.Random(8)
for q in range(26):
    c=rl.choice(((236,150,54),(206,84,52),(150,176,70),(250,204,90))); o=slab([(-.07,0,0),(0,-.035,.012),(.07,0,0),(0,.035,.012)],(.004,)*4,mat(c,0,rough=.7),7650,bev=0); LV.append((o,rl.uniform(-4.5,4.5),rl.uniform(0,30),rl.uniform(.08,1.7),rl.uniform(0,6),rl.uniform(.8,1.5)))
def leaves(t,y0,x0=0):
    for o,x,y,z,p,k in LV: o.location=(x0+x+.25*math.sin(t*5+p),y0+(y+t*26.0*k)%30,z+.12*math.sin(t*9+p)); o.rotation_euler=(t*9+p,t*13*k+p,p)
def flutter(i,p,b,t,s=1.):
    for sx,o in getattr(p,'tails',[]): o.rotation_euler=(math.radians(16+12*math.sin(t*17+sx)),math.radians(sx*(8+7*math.sin(t*13))),0)

al=bpy.data.lights.new('w','POINT'); al.color=lin((255,70,50)); al.shadow_soft_size=.15; ao=bpy.data.objects.new('w',al); sc.collection.objects.link(ao); ao.parent=C.o; ao.location=(.5,-.7,-.05)
fl=bpy.data.lights.new('f','AREA'); fl.energy=16; fl.size=1.5; fl.color=lin((255,236,214)); fo=bpy.data.objects.new('f',fl); sc.collection.objects.link(fo); fo.parent=C.o; fo.location=(0,1.2,.5); fo.rotation_euler=(math.radians(68),0,math.radians(180))
cam=camera((0,0,0),(0,-1,0),26); N=int(os.environ.get('N3',40))
for f in FR:
    t=f/30; u=f/N; sh=.010*(1+u); X=.02+sh*math.sin(t*43); Z=4.6-1.5*u*u*.8+sh*math.sin(t*57+1); C.at((X,0,Z),(0,1.6*math.sin(t*3),0)); A.at((0,(t*30)%12,0))
    d=19-14.1*u**.85
    for i,(p,b) in enumerate(kids):
        ph=t*2*math.pi*2.9+i*1.7; b.root.at(((1.04,-.52)[i]+.08*math.sin(t*5+i),-d-(0,1.3)[i],0),(0,3.5*math.sin(ph),4*math.sin(t*4+i)),1.45); rider(p,b,ph,lean=20,steer=6*math.sin(t*6+i))
        lk=min(1,max(0,(t-.12-.08*i)/.20)); lk=lk*lk*(3-2*lk); s=(1,-1)[i]; p.head((-6*lk,0,s*(20+128*lk)),(0,.02*lk,.012*math.cos(2*ph))); w=min(1,max(0,(t-.75)/.12)); p.face('shock',('grit','wavy')[i] if (w<.5 or i==0) else 'o',look=(-s*.35*lk+face2d.gaze(t,6+i,.08)[0],-.35*lk+face2d.gaze(t,6+i,.08)[1]),t=t+i*.3,sweat=1,big=1+.12*w,pup=1-.2*w,up=20*w,jaw=5*math.sin(t*41+i),blink=face2d.blinkat(t,.62+.13*i,1.28-.2*i))
    [flutter(i,p,b,t,1.45) for i,(p,b) in enumerate(kids)]
    leaves(t,-31,.6)
    nd.at(rot=(0,-14+2.2*math.sin(t*33),0)); on=1 if (t*3.2)%1<.55 else 0; lb.inputs['Emission Strength'].default_value=.3+7*on; al.energy=1.0+8*on
    pu=u*u*(3-2*u); ly=.30-1.12*pu; L=Vector((.62+X+.04*pu,ly,Z+.50-.12*pu)); T=Vector((.62+X*.6+.0*pu,ly-2.5,Z-.30-.62*pu)); cam.location=L; cam.rotation_quaternion=(T-L).to_track_quat('-Z','Y'); cam.data.lens=24+5*pu
    shoot(f'{OUT}{f:03d}',SP,PC); print('F',f,flush=True)
