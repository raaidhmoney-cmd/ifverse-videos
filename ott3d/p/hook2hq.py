"""shot 2: inside the cockpit, the captain right in our face, talking"""
import sys; from world import *
OUT,SP,PC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); FR=[int(x) for a in sys.argv[4:] for x in (range(*map(int,a.split(':'))) if ':' in a else (a,))]
import json,face2d; reset(1080,1920); sc=bpy.context.scene; world((196,196,236),.95); sun((52,0,24),2.6,(255,222,176),.12)
wall=mat((214,196,166),.06,1.5,rough=.7); wl2=mat((236,222,196),.05,1.5,rough=.7); dk=mat((46,46,66),.05,2,rough=.6); knob=mat((226,230,238),0,rough=.35); sk=mat((150,200,250),0,emit=1.5)
box((0,3.3,1.2),(5,.1,4.4),wall); box((0,3.22,1.05),(1.05,.08,2.5),wl2,bev=.05); box((.38,3.15,1.0),(.10,.07,.10),mat((250,200,80),0,rough=.3,metal=.4),bev=.02)
box((0,1.5,-.95),(5,6,.1),mat((120,96,92),.08,3,rough=.9)); box((.66,-.35,-.35),(.42,1.5,1.0),dk,bev=.05); [cyl((.60+.12*i,-.3-.02*i,.12),(.58+.12*i,-.42,.40),.02,mat((206,212,224),0,rough=.3)) and ball((.58+.12*i,-.43,.42),.055,mat(((240,240,246),(236,74,60))[i],0,rough=.3)) for i in(0,1)]
rn=random.Random(2)
for sx in(-1,1):
    box((sx*1.35,3.2,1.35),(1.15,.08,2.6),dk,bev=.04)
    for i in range(5):
        for j in range(12): x,z=sx*1.35-.42+i*.21,.35+j*.18; c=rn.random(); cyl((x,3.16,z),(x,3.09,z),.045,knob if c<.72 else mat(((236,74,60),(250,196,70),(90,200,130))[int(c*50)%3],0,rough=.35),seg=14)
    box((sx*2.1,1.4,1.0),(.10,4.2,5),wall); w=box((sx*2.03,.75,1.55),(.06,1.25,.95),sk,bev=.12); box((sx*2.06,.75,1.55),(.08,1.45,1.15),wl2,bev=.12)
box((0,1.5,2.75),(4.4,3.8,.12),wall)
for i in range(7):
    for j in range(5): x,y=-.55+i*.18,.7+j*.2; box((x,y,2.67),(.05,.09,.06),knob if (i+j)%4 else mat((236,74,60),0),bev=.01)
box((0,1.3,2.70),(1.5,1.4,.05),dk,bev=.02)
for x,y,q in((-.0,.0,1.),(1.28,.62,.95)):                                         # seats
    st=mat((176,96,70),.05,3,rough=.85); box((x,y+.52,.55),(1.12,.26,1.7),st,bev=.12); box((x,y+.50,1.62),(.72,.22,.5),st,bev=.10)
cap=Person(style='cap',shirt=(44,60,116),hair=(214,214,222),R=.50,bodyh=.70,bodyw=.44,limb=.105); cap.fk.update(mous=(234,234,240),brow=(206,206,216)); cap.root.at((0,.05,-.10))
cop=Person(style='cap',shirt=(44,60,116),hair=(96,56,36),skin=(226,168,124),R=.47,bodyh=.68,bodyw=.42,limb=.10); cop.root.at((1.26,.72,-.10))
gd=mat((250,200,80),0,rough=.3,metal=.4); wh=mat((250,250,250),0,rough=.7); tie=mat((206,44,52),0,rough=.6)
for p in(cap,cop):                                                               # shirt front, tie, gold stripes on the shoulders
    b=p.bw; p.root.add(ball((0,-b*.66,p.bh*.66),b*.56,wh,None,(.60,.5,1.0),sub=5)); t=p.root.add(box((0,-b*.99,p.bh*.62),(.12,.05,.46),tie,bev=.015)); t.rotation_euler=(math.radians(-4),0,0); [p.root.add(box((sx*b*.20,-b*.86,p.bh*.90),(b*.30,.035,b*.20),wh,rot=(math.radians(-38),math.radians(sx*24),math.radians(-sx*14)),bev=.012)) for sx in(-1,1)]; [p.root.add(ball((sx*b*.52,-b*.88,p.bh*(.34-.0*sx)),.030,gd,None,(1,.6,1))) for sx in(-1,1)]; p.root.add(ball((b*.56,-b*.80,p.bh*.62),.030,gd,None,(1,.6,1)),ball((b*.40,-b*.90,p.bh*.62),.05,gd,None,(1.5,.3,.45)),ball((b*.68,-b*.70,p.bh*.62),.05,gd,None,(1.5,.3,.45))) if False else 0; 0
[setattr(h.o,'scale',(.80,)*3) for p in(cap,cop) for h in p.hands]
yo=Rig(); blk=mat((36,34,48),0,rough=.45); pp=mat((252,248,234),0,rough=.7); lk_=mat((120,130,160),0); yo.add(box((0,-.085,.06),(.25,.012,.20),pp,rot=(math.radians(-14),0,0),bev=.006)); [yo.add(box((-.02+.02*(q%2),-.098+.010*(q-1.5)*-.9+.0,.115-.036*q),(.17-.04*(q%2),.006,.011),lk_,rot=(math.radians(-14),0,0),g=7801)) for q in range(4)]; yo.add(cyl((0,.02,-.85),(0,0,-.02),.055,blk),box((0,-.02,0),(.42,.10,.15),blk,bev=.04)); [yo.add(cyl((sx*.20,-.02,-.02),(sx*.36,-.02,.02),.05,blk)) and yo.add(cyl((sx*.36,-.02,-.10),(sx*.38,-.02,.24),.052,blk)) for sx in(-1,1)]
al=bpy.data.lights.new('w','POINT'); al.color=lin((255,70,50)); al.shadow_soft_size=.3; ao=bpy.data.objects.new('w',al); sc.collection.objects.link(ao); ao.location=(-.9,-1.0,2.2)
fl=bpy.data.lights.new('f','AREA'); fl.energy=92; fl.size=2.4; fl.color=lin((255,236,210)); fo=bpy.data.objects.new('f',fl); sc.collection.objects.link(fo); fo.location=(-.8,-2.6,1.9); fo.rotation_euler=(Vector((0,0,.9))-fo.location).to_track_quat('-Z','Y').to_euler()
cam=camera((0,-3,1),(0,0,1),30)
import json,face2d; HV=json.load(open('hookvis.json')) if os.path.exists('hookvis.json') else []; T0=float(os.environ.get('T0',0))
def mo(t):
    for v,a,b in HV:
        if a<=t<b: return v
    return 'grit'
N=46
for f in FR:
    t=f/30; u=f/N; q=.018*math.sin(t*37)+.010*math.sin(t*61+1)
    al.energy=60*max(0,math.sin(t*2*math.pi*2.2))
    yo.at((0,-.52+.03*math.sin(t*5),.30+q*.6),(0,5*math.sin(t*4.4),0)); bpy.context.view_layer.update(); YM=yo.o.matrix_world
    cap.root.at((q*.5,.05,-.10+q)); cap.head((4+2.5*math.sin(t*9),3*math.sin(t*4.4),5*math.sin(t*3.1)),(q*.4,-.05-.05*u,.01*math.sin(t*11)),1+.018*math.sin(t*22)); m=mo(T0+t); bl=0
    cap.face('shock',m,look=(face2d.gaze(t,5,.10)[0],face2d.gaze(t,5,.10)[1]),t=t,sweat=1,blink=face2d.blinkat(t,.47),big=1.0+.14*min(1,max(0,(t-.18)/.09))+.05*math.sin(t*15),pup=1-.24*min(1,max(0,(t-.18)/.09)),up=(11*max(0,math.sin((t-.18)*13)) if t>.18 else -5),tw=6*math.sin(t*10)); cap.limbs([YM@Vector((-.37,-.06,.08)),YM@Vector((.37,-.06,.08))],None,la=(.42,.42),pole=((-1,.1,-.5),(1,.1,-.5)))
    cop.root.at((1.26+q*.4,.72,-.10+q*.8)); cop.head((2,-3*math.sin(t*5),-14+3*math.sin(t*7)),(0,-.05,0)); cop.face('scared','grit',look=(-.35+.75*min(1,max(0,(t-.35)/.1)),.25),t=t+.6,sweat=1,blink=face2d.blinkat(t,.31),up=8*math.sin(t*12),jaw=5*math.sin(t*43)); cop.limbs([Vector((.86,.28,.62+q)),Vector((1.62,.30,.66-q))],None,la=(.36,.36))
    L=Vector((-.10+.10*u,-2.55+.50*u,.92+.04*u)); T=Vector((.12,0,.90)); T+=Vector((.7*q,0,q)); k=min(1,f/16); k=1-k*k*(3-2*k); m=max(0,min(1,(f-16)/11)); m=m*m*(3-2*m); L+=Vector((.85*k,.10*k+.28*m,.30*k-.05*m)); cam.location=L; cam.rotation_quaternion=(T-L).to_track_quat('-Z','Y'); cam.data.lens=29+5*m
    shoot(f'{OUT}{f:03d}',SP,PC); print('F',f,flush=True)
