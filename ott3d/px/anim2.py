from char import *
import time,json,os; T=time.time()
prev=len(sys.argv)>1 and sys.argv[1]=='p'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; rn=random.Random(4)
A=json.loads(os.environ['POSE']); H=captain_head(rn,blink=A['blink'],mo=tuple(A['mo']),brow=A['brow'],look=A['look']); H.location=(0,0,-.13); H.rotation_euler=(math.radians(2+A['nod']),math.radians(-3+A['tilt']),math.radians(-4+A['turn']))
B=body(rn); gold=M((255,190,60),rough=.24,metal=1.)
leather=M((30,30,40),rough=.42,coat=.25,bump=('leather',60,.08)); dark=M((44,48,60),rough=.5,bump=('noise',20,.1))
def shape(lo,hi,h,fn,m,name='s',par=None):
    g=D.G(lo,hi,h); v,f=g.mesh(fn(g)); return obj(name,v,f,m,None,par)
# yoke and hands
GZ=-2.88; GY=-1.18
for s in(-1,1):
    G0=(s*.74,GY,GZ); arm_and_hand(B,s,G0,rn,A['grip'])
    shape((s*.74-.3,GY-.3,GZ-.75),(s*.74+.3,GY+.3,GZ+.55),.01,lambda g:U(D.cap(g,(s*.74,GY,GZ-.45),(s*.74,GY,GZ+.27),.115,.115),D.cap(g,(s*.74,GY,GZ+.27),(s*.70,GY,GZ+.40),.11,.085),.05),leather,'grip')
    shape((s*.70-.15,GY-.15,GZ+.35),(s*.70+.15,GY+.15,GZ+.6),.006,lambda g:D.ell(g,(s*.70,GY,GZ+.475),(.07,.07,.045)),M((216,52,44),rough=.25,coat=1),'btn')
shape((-1.05,-1.5,-4.4),(1.05,-.9,-3.0),.016,lambda g:U(U(D.chain(g,[(-.74,GY,GZ-.42),(-.55,GY,GZ-.72),(0,GY-.02,GZ-.78),(.55,GY,GZ-.72),(.74,GY,GZ-.42)],[.115,.10,.12,.10,.115],.05),D.rbox(g,(0,GY-.03,GZ-.76),(.30,.14,.19),.10),.12),D.cap(g,(0,GY+.05,GZ-.8),(0,GY+.1,-4.4),.14,.17),.08),dark,'yoke')
shape((-.25,-1.5,-3.8),(.25,-1.3,-3.45),.006,lambda g:D.rbox(g,(0,GY-.18,GZ-.76),(.17,.025,.09),.03),gold,'plate')
# seat
seat=M((30,48,104),rough=.45,coat=.2,bump=('leather',18,.35))
shape((-1.75,.6,-4.4),(1.75,1.7,-.7),.025,lambda g:U(D.rbox(g,(0,1.15,-2.7),(1.45,.25,1.75),.24),U(D.cap(g,(-1.35,.98,-4),(-1.30,.98,-1.25),.20),D.cap(g,(1.35,.98,-4),(1.30,.98,-1.25),.20)),.15),seat,'seat')
shape((-.9,.8,-1.2),(.9,1.6,.2),.02,lambda g:D.rbox(g,(0,1.2,-.55),(.66,.2,.36),.2),seat,'headrest')
# cabin: windows with sky, frames, overhead switches
def plane(c,sx,sz,m):
    bpy.ops.mesh.primitive_plane_add(size=1,location=c,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.scale=(sx,sz,1); o.data.materials.append(m); return o
def skymat():
    m=bpy.data.materials.new('sky'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); out=n.new('ShaderNodeOutputMaterial'); e=n.new('ShaderNodeEmission'); geo=n.new('ShaderNodeNewGeometry'); sep=n.new('ShaderNodeSeparateXYZ'); l.new(geo.outputs['Position'],sep.inputs[0])
    mr=n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-2.2; mr.inputs['From Max'].default_value=2.0; l.new(sep.outputs['Z'],mr.inputs[0]); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*lin((205,232,255)),1); r.color_ramp.elements[1].color=(*lin((48,118,224)),1); l.new(mr.outputs[0],r.inputs[0])
    mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.9,1,2.1); l.new(geo.outputs['Position'],mp.inputs[0]); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1.3; t.inputs['Detail'].default_value=9; t.inputs['Roughness'].default_value=.62; l.new(mp.outputs[0],t.inputs['Vector']); cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.50; cr.color_ramp.elements[1].position=.68; l.new(t.outputs[0],cr.inputs[0])
    mix=n.new('ShaderNodeMix'); mix.data_type='RGBA'; l.new(cr.outputs[0],mix.inputs['Factor']); l.new(r.outputs[0],mix.inputs['A']); mix.inputs['B'].default_value=(1,.98,.96,1); l.new(mix.outputs['Result'],e.inputs['Color']); e.inputs['Strength'].default_value=1.15; l.new(e.outputs[0],out.inputs[0]); return m
plane((0,4.2,-.2),12,8,skymat())
wall=M((58,66,86),rough=.55,bump=('noise',14,.15)); frame=M((34,38,52),rough=.35,coat=.3)
def bar(a,b,r,m):
    a_,b_=np.array(a,float),np.array(b,float); shape(np.minimum(a_,b_)-r-.1,np.maximum(a_,b_)+r+.1,.03,lambda g:D.cap(g,a,b,r),m,'bar')
for s in(-1,1):
    bar((s*.55,3.2,-1.4),(s*.95,3.0,3.2),.15,frame); bar((s*2.55,2.4,-1.6),(s*2.2,2.4,3.2),.30,frame)
plane((0,3.3,-3.3),9,3.6,wall); bar((-2.8,3.0,-1.45),(2.8,3.0,-1.45),.16,frame)
plane((0,2.9,3.25),9,2.2,wall)
cols=((255,176,60),(80,235,140),(255,70,60),(90,190,255))
for j in range(3):
    for i in range(11):
        x=-1.75+.35*i; z=2.35+.30*j
        bar((x,2.75,z),(x,2.62,z+.07),.035,M((190,196,210),rough=.25,metal=1.))
        if (i*7+j*3)%3==0: ball_((x+.12,2.8,z+.05),.04,M(cols[(i+j)%4],emit=4.5),None)
# instrument panels to the sides
for s in(-1,1):
    shape((s*2.0-.85,1.5,-3.6),(s*2.0+.85,2.4,-1.5),.03,lambda g:D.rbox(g,(s*2.0,2.0,-2.55),(.68,.22,.85),.14),dark,'panel')
    for j in range(5):
        for i in range(4):
            if (i+j*2)%3!=1: ball_((s*(1.55+.27*i),1.76,-2.0-.25*j),.05,M(cols[(i*3+j)%4],emit=3.5),None)
    # blurred things close to the camera
    shape((s*1.2-.6,-4.6,-4.2),(s*1.2+.6,-3.6,-2.4),.025,lambda g:U(D.cap(g,(s*1.30,-4.1,-4.0),(s*1.08,-4.1,-3.05),.10),D.ell(g,(s*1.06,-4.1,-2.95),(.22,.18,.17)),.06),M((200,48,40) if s>0 else (40,44,56),rough=.25,coat=1),'lever')
def light(loc,to,e,size,c):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=lin(c); o=bpy.data.objects.new('a',l); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
light((-4.0,-6.0,2.6),(0,0,-1),620,3.2,(255,234,208)); light((4.5,-4.5,-.5),(0,0,-1),190,3,(170,205,255)); light((-2.6,1.8,2.0),(0,0,-.3),300,1.4,(140,200,255)); light((2.8,1.6,1.4),(0,0,-.3),360,1.2,(255,170,110)); light((0,-4,-4.0),(0,0,-.6),60,2.5,(255,214,170))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); b.inputs[0].default_value=(.16,.20,.32,1); b.inputs[1].default_value=.8
c=bpy.data.cameras.new('c'); c.lens=80; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; k=A['push']; o.location=(-1.5+.35*k,-12.6+1.7*k,-.15+.05*k); tgt=Vector((0,-.2,-1.0+.22*k)); o.rotation_euler=(tgt-o.location).to_track_quat('-Z','Y').to_euler()
c.dof.use_dof=True; f_=empty((-.1,-.9,0)); c.dof.focus_object=f_; c.dof.aperture_fstop=.34
sc.render.resolution_x,sc.render.resolution_y=(540,960) if prev else (1080,1920); sc.cycles.samples=20 if prev else 72; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
if A.get('cu'):
    for ob in list(sc.objects):
        if ob.name.startswith('lever'): ob.hide_render=True
    k=A['cuk']; o.location=(-2.5+.2*k,-6.6+.5*k,-1.85); tgt=Vector((-.78,-1.2,-2.8)); o.rotation_euler=(tgt-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=112+10*k; f_.location=(-.82,-1.35,-2.8); c.dof.aperture_fstop=.5
if not prev: sc.cycles.samples=32; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.adaptive_min_samples=8
if os.environ.get('CROP'): sc.render.use_border=True; sc.render.use_crop_to_border=True; sc.render.border_min_x=.2; sc.render.border_max_x=.8; sc.render.border_min_y=.3; sc.render.border_max_y=.62
sc.render.filepath=os.environ['OUT']; print('built',time.time()-T); bpy.ops.render.render(write_still=True); print('done',time.time()-T)
