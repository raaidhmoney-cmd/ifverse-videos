import json
"""Wojtek Short, hook test.  wojtek.py OUT.jpg SAMPLES SCALE"""
import sys,os,math,random; import numpy as np,cv2
from cast import *
import bmesh
OUT,SP,PC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); NM='wojtek'; T=1.0
reset(1080,1920); cam=camera((0,-6,1.6),(0,0,1.5),40); r=random.Random(11)
sun((48,0,-32),2.45,(255,232,200),.04); world((150,180,245),.56)
BG=sky(((28,74,184),(72,142,232),(160,204,246),(236,206,168)),hor=.55,cl=((220,330,100),(880,250,120)),lo=(164,160,214),hi=(246,240,236))
box((0,60,-.1),(400,200,.2),mat((182,140,96),.14,.9,rough=.95))
exec(open('wj_fix.py').read())
def tent(x,y,s,col):
    V=[(-1.5,0,0),(1.5,0,0),(0,0,1.7),(-1.5,2.4,0),(1.5,2.4,0),(0,2.4,1.7)]; F=[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)]
    me=bpy.data.meshes.new('t'); me.from_pydata([(a*s,b*s,c*s) for a,b,c in V],[],F); me.update(); add(me,mat(col,.08,2),None,(x,y,0))
    box((x,y-.02*s,.5*s),(.55*s,.04,1.0*s),mat((70,62,50),0),bev=.02)
tent(-2.7,6.5,1.4,(104,146,84)); tent(3.0,8,1.35,(122,158,90)); tent(.6,17,1.5,(96,134,80))
for i in range(11): tree(-20+i*4+r.uniform(-1,1),26+r.uniform(0,6),0,r.uniform(3,5),((64,140,74),(92,160,70),(48,120,86))[i%3])
# ---- camp dressing: hills, flag, crates, truck
for x,y,h,w,c in((-30,110,13,22,(132,158,206)),(-6,130,17,26,(150,174,218)),(20,115,12,20,(136,162,208)),(42,125,15,22,(146,170,214))):
    cyl((x,y,-1),(x,y,h),w,mat(c,0,rough=1),r2=1.2,seg=9)
cyl((1.68,3.2,0),(1.68,3.2,3.7),.04,mat((96,64,40),0)); ball((1.68,3.2,3.74),.08,mat((250,200,80),0,metal=.4,rough=.3))
def flag(z0,c):
    V=[(1.66-u*1.15,3.2+.09*math.sin(u*7),z0+dz+.04*math.sin(u*5)) for u in np.linspace(0,1,40) for dz in(-.19,.19)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(39)]; me=bpy.data.meshes.new('fl'); me.from_pydata(V,[],F); me.update(); add(me,mat(c,0,rough=.7,emit=.1),7702,smooth=True)
if not os.environ.get('AIM','').startswith('.55'): flag(3.44,(250,248,244)); flag(3.06,(214,44,56))
wd=mat((176,122,70),.2,6); wd2=mat((130,86,50),.15,6)
def crate(x,y,z,s,yaw):
    c=box((x,y,z),(s,s,s),wd,rot=(0,0,yaw),bev=.03*s)
    for dz in(-.43,.43): box((x,y,z+dz*s),(s*1.05,s*1.05,s*.10),wd2,rot=(0,0,yaw),bev=.008)
crate(-1.55,1.9,.34,.68,.25); crate(-2.25,2.3,.34,.68,-.15); crate(-1.8,2.05,.98,.56,-.3)
F=int(os.environ.get('F','0')); tt=F/12.; BL=float(os.environ.get('BL','0'))
before_=set(bpy.context.scene.collection.objects)
# ---- bear
fur=mat((152,92,46),.11,9,rough=.95); tan=mat((236,196,140),.08,9,rough=.9); dk=mat((40,27,26),0,rough=.3); W=mat((255,255,255),0,rough=.2,emit=.2); K=mat((14,12,16),0,rough=.12); inner=mat((222,140,110),.05,8)
bx=-.12; hz=2.04; parts=[]
def B(*a,**k): o=ball(*a,**k); parts.append(o); return o
def limb(a,b,ra,rb): parts.append(cyl(a,b,ra,fur,r2=rb,seg=40)); B(a,ra,fur,sub=4); B(b,rb,fur,sub=4)
def merge(vox=.017,sm=6,mt=None):
    bpy.context.view_layer.update(); bm=bmesh.new()
    for o in parts:
        me=o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me)
    for o in parts: bpy.data.objects.remove(o)
    me=bpy.data.meshes.new('body'); bm.to_mesh(me); bm.free(); o=add(me,mt or fur,None)
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox; m.use_smooth_shade=True
    q=o.modifiers.new('s','SMOOTH'); q.iterations=sm; q.factor=.6; parts.clear(); return o
# torso, legs, arms
B((bx,0,.98),.54,fur,sc=(1,.82,1.05),sub=6); B((bx,0,1.34),.42,fur,sc=(1.08,.85,.9),sub=5)
for s in(-1,1):
    limb((bx+s*.27,0,.66),(bx+s*.34,-.02,.16),.24,.18); B((bx+s*.36,-.12,.12),.19,fur,sc=(1,1.35,.68),sub=4)
limb((bx-.36,-.02,1.44),(bx-.86,-.14,1.50),.22,.15); limb((bx-.86,-.14,1.50),(bx-.56,-.44,2.06),.15,.11)
limb((bx+.36,-.02,1.42),(bx+.72,-.24,1.06),.22,.15); limb((bx+.72,-.24,1.06),(bx+.40,-.66,1.14),.15,.12)
merge()
paw_((bx-.585,-.45,2.015),(bx-.36,-.53,2.22),.135,palm=(0,-.6,-1),sx=-1)
# head, one piece with cheek tufts
R=.47
B((bx,-.06,hz),R,fur,sc=(1.05,.95,.95),sub=6); B((bx,-.10,hz-.14),.40,fur,sc=(1.22,.82,.72),sub=5)
for s in(-1,1):
    B((bx+s*.39,.02,hz+.34),.18,fur,sc=(1,.6,1),sub=5)
    for k,(dx,dz) in enumerate(((.55,-.10),(.54,-.22),(.46,-.33))): parts.append(cyl((bx+s*.34,-.10,hz-.10-.07*k),(bx+s*dx,-.14,hz+dz),.09,fur,r2=.006,seg=16))
for dx,dz in((-.06,.56),(.03,.59),(.11,.54)): parts.append(cyl((bx,-.10,hz+.34),(bx+dx,-.28,hz+dz),.07,fur,r2=.005,seg=16))
merge(.012,3)
for s in(-1,1): ball((bx+s*.39,-.085,hz+.34),.10,inner,None,(1,.35,1),sub=4)
ball((bx,-.45,hz-.14),.235,tan,None,(1.18,.9,.82),sub=5); ball((bx,-.665,hz-.055),.092,dk,None,(1.4,.8,.85),sub=4); ball((bx-.035,-.735,hz-.03),.02,W,None,(1.5,.6,.8),sub=3)
# open happy mouth, white top teeth, no tongue
def tube(P_,rad,m,g=None):
    g=g or grp()
    for a,b in zip(P_,P_[1:]): cyl(a,b,rad,m,g); ball(b,rad,m,g,sub=2)
    ball(P_[0],rad,m,g,sub=2)
mouth_(bx,hz,tube)
# eyes: white, black pupil, lids, arched brows
for s in(-1,1):
    ex=bx+s*.18
    if BL:
        tube([(ex+u*.10,-.50-.02*(1-u*u),hz+.085+.045*(1-u*u)) for u in np.linspace(-1,1,11)],.016,dk); tube([(ex+u*.09,-.49,hz+.250+.040*(1-u*u)) for u in np.linspace(-1,1,9)],.024,mat((78,44,26),0)); continue
    ball((ex,-.445,hz+.10),.112,W,None,(1,.55,1.16),sub=5); ball((ex-s*.012,-.508,hz+.095),.064,K,None,(1,.45,1.14),sub=4); ball((ex+.022,-.540,hz+.125),.020,W,None,sub=3); ball((ex-.022,-.540,hz+.068),.009,W,None,sub=2)
    brow_([(ex+u*.092,-.50,hz+.252+.040*(1-u*u)) for u in np.linspace(-1,1,9)])
    ball((bx+s*.33,-.47,hz-.06),.06,mat((232,120,86),.05,8),None,(1.2,.25,.7),sub=3)
ball((bx-.02,-.405,.90),.30,tan,None,(1,.34,1.12),sub=5)
for s in(-1,1): ball((bx+s*.36,-.375,.11),.09,tan,None,(1,.3,.75),sub=4)
# corporal's cap, belt strap, two chevrons
kh=mat((128,134,70),.08,8,rough=.9); gd=mat((252,202,72),0,rough=.3,metal=.35); lt=mat((112,70,38),.1,8,rough=.6)
ball((bx+.02,-.06,hz+.49),.31,kh,None,(1.18,1.02,.40),sub=5); ball((bx+.02,-.14,hz+.41),.31,lt if False else kh,None,(1.16,1.05,.17),sub=5); ball((bx+.02,-.43,hz+.47),.052,gd,None,(1,.4,1),sub=3)
[B((bx+.27-u*.60,-.44-.05*(1-(2*u-1)**2),1.50-u*.62),.058,lt,sc=(1,.4,1),sub=2) for u in np.linspace(0,1,70)]; merge(.012,2,lt); ball((bx+.02,-.53,1.20),.06,gd,None,(1,.4,1),sub=3)
for i in range(2):
    z=1.27-i*.085; c=(bx+.66,-.45,z)
    tube([(c[0]-.09,c[1],z+.05),(c[0],c[1]-.02,z-.005),(c[0]+.09,c[1],z+.05)],.022,gd)
# paybook with the bear's photo, held in front
px,py,pz=bx+.33,-.84,1.25; tilt=math.radians(9)
box((px,py,pz),(.36,.055,.47),mat((170,52,40),.05,12,rough=.5),rot=(0,tilt,0),bev=.022)
box((px+.01,py-.031,pz+.02),(.27,.012,.33),mat((252,242,214),0,emit=.06),rot=(0,tilt,0),bev=.006)
qx,qz=px+.015,pz+.075
ball((qx,py-.042,qz),.062,fur,None,(1,.2,.95),sub=4); [ball((qx+s*.048,py-.04,qz+.052),.026,fur,None,(1,.2,1),sub=3) for s in(-1,1)]; ball((qx,py-.056,qz-.018),.030,tan,None,(1.2,.2,.85),sub=3); [ball((qx+s*.022,py-.058,qz+.012),.008,K,None,sub=2) for s in(-1,1)]; ball((qx,py-.066,qz-.008),.010,K,None,sub=2)
for i in range(3): box((px+.0-i*.008,py-.04,pz-.035-i*.040),(.19-i*.03,.006,.012),dk,rot=(0,tilt,0))
for i in range(3):
    a=(px-.03+i*.072,py-.05,pz-.20); ball(a,.043,fur,None,(1,.8,1.45),sub=4)
bpy.context.view_layer.update(); root=Rig()
for o_ in set(bpy.context.scene.collection.objects)-before_-{root.o}:
    if not o_.parent: o_.parent=root.o
root.at((0,0,.020*abs(math.sin(tt*3.1))),(0,0,2.2*math.sin(tt*2.3)),1.0)
# ---- soldier
def soldier(pos,yaw,look,armsL,armsR,hair,skin,mood='happy',mo='wow',tilt=10):
    p=Person(style='boy',shirt=(126,138,74),pants=(96,102,60),hair=hair,skin=skin,capc=(132,136,72),capb=(112,116,62),band=(),R=.33)
    stand(p,pos,1.0,yaw,arms=((armsL,),(armsR,)),feet=((-.14,0,0),(.14,0,0)),lean=-3)
    p.head((-4,0,tilt),(0,0,.01)); p.face(mood,mo,look=look,t=T,blink=BL)
    for h in p.shoes:
        for o in h.o.children: o.data.materials.clear(); o.data.materials.append(mat((84,54,36),0,rough=.5))
    return p
cl_=.11*max(0,math.sin(tt*7))
if not os.environ.get('AIM','').startswith('.55'): soldier((1.14,1.15,0),-20,(-.8,.2),(-.08-cl_,-.42,.40),(.08+cl_,-.42,.40),(92,56,34),(236,180,136))
area((-2.2,-4,3.6),(0,0,1.6),110,2.0); area((2.6,1.0,3.2),(0,0,1.8),75,1.0,(255,206,150))
aim(cam,(.14,-6.5,1.30),(.10,0,1.60),47)

def finish(CAP):
    global BG
    CAP=os.environ.get('CAP',CAP)
    if os.environ.get('AIM'):
        v_=[float(x) for x in os.environ['AIM'].split(',')]; aim(cam,tuple(v_[:3]),tuple(v_[3:6]),v_[6])
    bpy.context.view_layer.update(); d_=cam.matrix_world.to_quaternion()@Vector((0,0,-1)); cam.location=cam.location+d_*float(os.environ.get('DOL','0'))*float(os.environ.get('U','0'))
    exec(open('finish_lake.py').read())
    g_=cv2.imread(OUT).astype(np.float32)/255
    g_=np.clip((g_-.5)*1.03+.5,0,1)
    hsv=cv2.cvtColor(g_,cv2.COLOR_BGR2HSV); hsv[...,1]=np.clip(hsv[...,1]*.95,0,1); hsv[...,2]=np.where(hsv[...,2]>.78,.78+(hsv[...,2]-.78)*.62,hsv[...,2]); g_=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    bl_=cv2.GaussianBlur(g_,(0,0),1.6); g_=np.clip(g_+(g_-bl_)*.45,0,1); cv2.imwrite(OUT,(g_*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96])
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    im_=Image.open(OUT).convert('RGBA'); W_,H_=im_.size; words=CAP; z_=int(W_*.080); xy=(W_/2,H_*.724); f_=ImageFont.truetype(FONT,z_)
    while ImageDraw.Draw(im_).multiline_textbbox(xy,words,font=f_,anchor='mm',align='center',stroke_width=int(W_*.014))[2]-ImageDraw.Draw(im_).multiline_textbbox(xy,words,font=f_,anchor='mm',align='center',stroke_width=int(W_*.014))[0]>W_*.90: z_-=2; f_=ImageFont.truetype(FONT,z_)
    sh_=Image.new('RGBA',im_.size,(0,0,0,0)); ImageDraw.Draw(sh_).multiline_text((xy[0],xy[1]+W_*.008),words,font=f_,anchor='mm',align='center',fill=(20,12,24,190),stroke_width=int(W_*.017),stroke_fill=(20,12,24,190)); im_.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(W_*.006)))
    ImageDraw.Draw(im_).multiline_text(xy,words,font=f_,anchor='mm',align='center',fill=(255,255,255),stroke_width=max(2,int(W_*.014)),stroke_fill=(28,18,34)); im_.convert('RGB').save(OUT,quality=95)

finish('x')
