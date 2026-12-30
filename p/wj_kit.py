import sys,os,math,random; import numpy as np,cv2
from cast import *
import bmesh
OUT,SP,PC=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); NM='wojtek'; T=1.0
reset(1080,1920); cam=camera((0,-6,1.6),(0,0,1.5),40); r=random.Random(11)
fur=mat((152,92,46),.11,9,rough=.95); tan=mat((236,196,140),.08,9,rough=.9); dk=mat((40,27,26),0,rough=.3); W=mat((255,255,255),0,rough=.2,emit=.2); K=mat((14,12,16),0,rough=.12); inner=mat((222,140,110),.05,8)
parts=[]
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
BL=float(os.environ.get('BL','0'))
if BL and not getattr(Person,'_bl',0):
    _of=Person.face
    def _f(s,*a,**k): k['blink']=1.; return _of(s,*a,**k)
    Person.face=_f; Person._bl=1
exec(open('wj_fix.py').read())
def head(bx=-.12,hz=2.04,smile=True,brow=0.,lid=0.,pup=1.,look=0.):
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
    if smile is not True: tube([(bx,-.672,hz-.11),(bx,-.668,hz-.185)],.009,dk)
    mz=hz-.195
    if smile=='frown':
        tube([(bx+u*.11,-.668+.02*u*u,mz-.01-.045*u*u) for u in np.linspace(-1,1,13)],.012,dk)
    elif smile: mouth_(bx,hz,tube)
    else:                                  # gritted teeth, mouth corners down
        box((bx,-.66,mz-.02),(.21,.035,.085),W,bev=.022)
        tube([(bx-.10,-.682,mz-.02),(bx+.10,-.682,mz-.02)],.006,dk)
        for u in(-.05,0,.05): tube([(bx+u,-.682,mz-.058),(bx+u,-.682,mz+.018)],.005,dk)
        tube([(bx+u*.125,-.672,mz+.028-.02*u*u) for u in np.linspace(-1,1,11)],.011,dk); tube([(bx+u*.125,-.668,mz-.068+.0*u) for u in np.linspace(-1,1,5)],.011,dk)
        for e in(-1,1): tube([(bx+e*.125,-.672,mz+.008),(bx+e*.125,-.668,mz-.068)],.011,dk)
    # eyes: white, black pupil, lids, arched brows
    for s in((-1,1) if BL else ()):
        ex=bx+s*.18; tube([(ex+u*.10,-.50-.02*(1-u*u),hz+.085+.045*(1-u*u)) for u in np.linspace(-1,1,11)],.016,dk)
        tube([(ex+u*.09,-.49,hz+.250+.040*(1-u*u)+brow*u*s) for u in np.linspace(-1,1,9)],.024,mat((78,44,26),0)); ball((bx+s*.33,-.47,hz-.06),.06,mat((232,120,86),.05,8),None,(1.2,.25,.7),sub=3)
    for s in(() if BL else (-1,1)):
        ex=bx+s*.18; ball((ex,-.445,hz+.10),.112,W,None,(1,.55,1.16),sub=5); ball((ex-s*.012+look,-.508,hz+.095),.064*pup,K,None,(1,.45,1.14),sub=4); ball((ex+.022+look,-.540,hz+.125),.020,W,None,sub=3); ball((ex-.022+look,-.540,hz+.068),.009,W,None,sub=2)
        brow_([(ex+u*.092,-.50,hz+.252+.040*(1-u*u)+brow*u*s) for u in np.linspace(-1,1,9)])
        if lid:                              # relaxed upper lid, pupil still showing
            ball((ex,-.50,hz+.10+.125*(1.45-lid)),.118,fur,None,(1.05,.55,.72),sub=5)
            tube([(ex+u*.11,-.572+.03*u*u,hz+.10+.125*(1.45-lid)-.075+.012*(1-u*u)) for u in np.linspace(-1,1,9)],.010,dk)
        ball((bx+s*.33,-.47,hz-.06),.06,mat((232,120,86),.05,8),None,(1.2,.25,.7),sub=3)

def rigged(before,pos=(0,0,0),s=1.,yaw=0):
    bpy.context.view_layer.update(); root=Rig()
    for o in set(bpy.context.scene.collection.objects)-before-{root.o}:
        if not o.parent: o.parent=root.o
    root.at(pos,(0,0,yaw),s); return root
def objs(): return set(bpy.context.scene.collection.objects)
def soldier(pos,yaw,look,armsL,armsR,hair=(92,56,34),skin=(236,180,136),mood='happy',mo='wow',tilt=10,hip=None,feet=((-.14,0,0),(.14,0,0)),lean=-3,kp=((-.2,-1,0),(.2,-1,0))):
    p=Person(style='boy',shirt=(126,138,74),pants=(96,102,60),hair=hair,skin=skin,capc=(132,136,72),capb=(112,116,62),band=(),R=.33)
    stand(p,pos,1.0,yaw,arms=((armsL,),(armsR,)),feet=feet,lean=lean,hip=hip,kp=kp)
    p.head((-4,0,tilt),(0,0,.01)); p.face(mood,mo,look=look,t=T)
    for h in p.shoes:
        for o in h.o.children: o.data.materials.clear(); o.data.materials.append(mat((84,54,36),0,rough=.5))
    return p
def finish(CAP):
    global BG
    CAP=os.environ.get('CAP',CAP)
    if os.environ.get('AIM'):
        v_=[float(x) for x in os.environ['AIM'].split(',')]; aim(cam,tuple(v_[:3]),tuple(v_[3:6]),v_[6])
    bpy.context.view_layer.update(); d_=cam.matrix_world.to_quaternion()@Vector((0,0,-1)); cam.location=cam.location+d_*float(os.environ.get('DOL','0'))*float(os.environ.get('U','0'))
    exec(open('wj_cine.py').read(),globals())
    exec(open('finish_lake.py').read())
    g_=cv2.imread(OUT).astype(np.float32)/255
    g_=np.clip((g_-.5)*1.05+.5,0,1)**1.08
    hsv=cv2.cvtColor(g_,cv2.COLOR_BGR2HSV); hsv[...,1]=np.clip(hsv[...,1]*.80,0,1); yy_,xx_=np.mgrid[0:hsv.shape[0],0:hsv.shape[1]].astype(np.float32); hsv[...,2]=hsv[...,2]*(1-.22*np.clip(((xx_/hsv.shape[1]-.5)**2*2+(yy_/hsv.shape[0]-.52)**2*1.6)-.12,0,1)); hsv[...,2]=np.where(hsv[...,2]>.78,.78+(hsv[...,2]-.78)*.62,hsv[...,2]); g_=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    bl_=cv2.GaussianBlur(g_,(0,0),1.6); g_=np.clip(g_+(g_-bl_)*.2,0,1); cv2.imwrite(OUT,(g_*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96])
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    im_=Image.open(OUT).convert('RGBA'); W_,H_=im_.size; words=CAP; z_=int(W_*.080); xy=(W_/2,H_*.724); f_=ImageFont.truetype(FONT,z_)
    while ImageDraw.Draw(im_).multiline_textbbox(xy,words,font=f_,anchor='mm',align='center',stroke_width=int(W_*.014))[2]-ImageDraw.Draw(im_).multiline_textbbox(xy,words,font=f_,anchor='mm',align='center',stroke_width=int(W_*.014))[0]>W_*.90: z_-=2; f_=ImageFont.truetype(FONT,z_)
    sh_=Image.new('RGBA',im_.size,(0,0,0,0)); ImageDraw.Draw(sh_).multiline_text((xy[0],xy[1]+W_*.008),words,font=f_,anchor='mm',align='center',fill=(20,12,24,190),stroke_width=int(W_*.017),stroke_fill=(20,12,24,190)); im_.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(W_*.006)))
    ImageDraw.Draw(im_).multiline_text(xy,words,font=f_,anchor='mm',align='center',fill=(255,255,255),stroke_width=max(2,int(W_*.014)),stroke_fill=(28,18,34)); im_.convert('RGB').save(OUT,quality=95)
