"""shot 1: kid pedalling at the camera, the silent jet filling the sky right behind him, captain screaming in the windscreen
usage: hook1.py out samples pc frame..."""
import sys; from world import *; import face2d
OUT,SP,PC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); FR=[int(x) for a in sys.argv[4:] for x in (range(*map(int,a.split(':'))) if ':' in a else (a,))]
reset(1080,1920); sc=bpy.context.scene
sun((58,0,-38),4.4,(255,214,160),.03); world((168,170,236),.75)
A=airbase(-30,300); J=jet()
cap=Person(style='cap',shirt=(44,60,116),hair=(214,214,222),R=.56,bodyh=.55,bodyw=.52,limb=.13,parent=J); cap.root.at((-.66,1.90,.30)); mo=mat((214,214,222),0,rough=.8)
cap.fk.update(mous=(234,234,240),brow=(206,206,216))
cop=Person(style='cap',shirt=(44,60,116),hair=(96,56,36),skin=(226,168,124),R=.53,bodyh=.55,bodyw=.5,limb=.13,parent=J); cop.root.at((.68,1.94,.30))
lg=bpy.data.lights.new('ck','AREA'); lg.energy=190; lg.size=2.2; lg.color=lin((255,236,214)); lo=bpy.data.objects.new('ck',lg); bpy.context.scene.collection.objects.link(lo); lo.parent=J.o; lo.location=(0,-.6,2.2); lo.rotation_euler=(math.radians(62),0,0); lg.use_shadow=False
kids=[(Person(style='boy',shirt=(255,146,44),stripe=(255,244,224),pants=(44,66,132),shoe=(226,62,54),hair=(206,96,40),capc=(48,120,226),capb=(250,248,240),band=(3,),fx=dict(freckles=True)),Bike((236,64,60))),(Person(style='curly',shirt=(70,186,120),pants=(208,150,62),shoe=(70,90,170),hair=(44,32,38),skin=(206,146,102),fx=dict(glasses=(226,64,60))),Bike((250,206,70)))]
from world import Strand
LV=[]; rl=random.Random(8)
for q in range(26):
    c=rl.choice(((236,150,54),(206,84,52),(150,176,70),(250,204,90))); o=slab([(-.07,0,0),(0,-.035,.012),(.07,0,0),(0,.035,.012)],(.004,)*4,mat(c,0,rough=.7),7650,bev=0); LV.append((o,rl.uniform(-4.5,4.5),rl.uniform(0,30),rl.uniform(.08,1.7),rl.uniform(0,6),rl.uniform(.8,1.5)))
def leaves(t,y0,x0=0):
    for o,x,y,z,p,k in LV: o.location=(x0+x+.25*math.sin(t*5+p),y0+(y+t*17.0*k)%30,z+.12*math.sin(t*9+p)); o.rotation_euler=(t*9+p,t*13*k+p,p)
def flutter(i,p,b,t,s=1.):
    for sx,o in getattr(p,'tails',[]): o.rotation_euler=(math.radians(16+12*math.sin(t*17+sx)),math.radians(sx*(8+7*math.sin(t*13))),0)

fill=bpy.data.lights.new('f','AREA'); fill.energy=130; fill.size=3; fill.color=lin((255,232,206)); fo=bpy.data.objects.new('f',fill); sc.collection.objects.link(fo)
cam=camera((0,-3,1),(0,0,1),24);
def ez(u): return u*u*(3-2*u)
N=46
for f in FR:
    t=f/30; u=f/N; V=15.0                                   # everything runs down the strip at 15 m/s (cheated), jet gains on them
    A.at((0,(t*V*1.0)%12-12,0))
    # kids stay near the origin, the world slides under them (+Y = back)
    sw_=math.exp(-t*7.5); jy=5.6-1.9*u-.8*u*u+2.6*sw_; jz=5.0-.72*u+1.15*sw_-.10*math.exp(-t*5)*math.sin(t*16)+.05*math.sin(t*9); J.at((.62-.12*u,jy,jz),(15.5-3*u+3*sw_,1.4*math.sin(t*2.2+.4),0))
    for i,(p,b) in enumerate(kids):
        ph=t*2*math.pi*2.7+i*1.9; x,y=((-.50,.0),(.95,1.5))[i]; x+=.05*math.sin(t*5+i); b.root.at((x,y,.0),(0,2.5*math.sin(ph),3*math.sin(t*3+i))); rider(p,b,ph,lean=20,steer=5*math.sin(t*6+i))
        lk=ez(min(1,max(0,(t-.50)/.20)))                      # looks back over his shoulder, then at us
        if i==0: p.head((-14,3*math.sin(ph),(30*(1-lk)+6*lk)),(0,-.03,.012*math.cos(2*ph)),1+.03*math.cos(2*ph)); 
        if i==0:
            w=ez(min(1,max(0,(t-.72)/.12))); w0=ez(min(1,t/.12)); g_=face2d.gaze(t,3,.09); bl=face2d.blinkat(t,.55); po=1+.10*math.sin(min(1,max(0,(t-.72)/.25))*math.pi)
            p.face('scared','grit',look=(.85*(1-lk)+g_[0],-.5*(1-lk)-.05+g_[1]),t=t,sweat=1,blink=min(1,bl),big=(1.06+.16*w)*po,pup=1-.26*w,up=6*math.sin(t*9)*(1-w)+26*w,tw=3*math.sin(t*23),jaw=5*math.sin(t*41)*(.5+w))
        else: p.head((-13,3*math.sin(ph),-22+5*math.sin(t*5)),(0,-.03,.01*math.cos(2*ph))); p.face('scared','wavy',look=(-.7+face2d.gaze(t,8,.12)[0],-.4+face2d.gaze(t,8,.12)[1]),blink=face2d.blinkat(t,.62),big=1.05+.12*ez(min(1,max(0,(t-1.0)/.12))),pup=1-.2*ez(min(1,max(0,(t-1.0)/.12))),up=8+6*math.sin(t*7),jaw=3*math.sin(t*37),t=t+.3,sweat=1)
    [flutter(i,p,b,t) for i,(p,b) in enumerate(kids)]
    leaves(t,-2.0)
    ct=t*14; bpy.context.view_layer.update(); JM=J.o.matrix_world
    cap.head((14,2*math.sin(ct),4*math.sin(ct*.7)),(0,-.10,.0+.02*math.sin(ct))); cap.face('shock','a',look=(.05+face2d.gaze(t,1,.2)[0],.5),t=t,sweat=1,blink=face2d.blinkat(t,.8)); cap.limbs([JM@Vector((-1.12,1.33,.76+.05*math.sin(ct))),JM@Vector((-.22,1.33,.74+.05*math.cos(ct)))],None,la=(.6,.6))
    cop.head((14,-3*math.sin(ct),-5),(0,-.10,.0)); cop.face('scared','grit',look=(-.2+face2d.gaze(t,2,.2)[0],.5),t=t+.6,sweat=1,blink=face2d.blinkat(t,.42,1.2)); cop.limbs([JM@Vector((.30,1.50,.94)),JM@Vector((1.10,1.50,.94))],None,la=(.6,.6))
    cx=.05-.10*u; cz=.62+.10*u; L=Vector((cx,-2.75+.15*u,cz)); T=Vector((.05,1.0,1.98+.12*u)); sh=.012*(1+2*u); T+=Vector((sh*math.sin(t*41),0,sh*math.sin(t*53+1))); sw=1-ez(min(1,f/30)); pu=ez(max(0,(f-22)/19)); L+=Vector((.75*sw,.10*sw+.42*pu,-.26*sw+.16*pu)); T+=Vector((.05*sw,0,-.06*sw+.10*pu)); cam.location=L; cam.rotation_quaternion=(T-L).to_track_quat('-Z','Y'); cam.data.lens=25.5-1.5*sw+2.5*pu
    fo.location=(-1.4,-3.2,2.2); fo.rotation_euler=((Vector((0,0,1.2))-fo.location).to_track_quat('-Z','Y')).to_euler()
    shoot(f'{OUT}{f:03d}',SP,PC); print('F',f,flush=True)
