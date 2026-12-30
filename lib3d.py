import bpy, math, random, numpy as np, cv2, os, skia
from mathutils import Vector, noise
import bmesh
ctr=[1]
def reset(w=1080,h=1920,samples=40):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.max_bounces=4; s.cycles.transparent_max_bounces=24
    s.cycles.diffuse_bounces=2; s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=True; s.render.threads_mode='AUTO'
    s.view_settings.view_transform='Standard'; s.render.image_settings.media_type='MULTI_LAYER_IMAGE'; s.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; s.render.image_settings.color_depth='32'
    v=bpy.context.view_layer
    if v is None: v=s.view_layers[0]
    v.use_pass_normal=v.use_pass_z=v.use_pass_object_index=True
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05
    ctr[0]=1; MC.clear(); return s
def lin(c): return tuple(((x/255)/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c)
MC={}
def mat(c,var=.14,sc=2.0,rough=.75,emit=0,metal=0,stretch=None):
    k=(c,var,sc,rough,emit,metal,stretch)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    L=lin(c)
    if var:
        g=n.new('ShaderNodeNewGeometry'); mp=n.new('ShaderNodeMapping'); t=n.new('ShaderNodeTexNoise'); r=n.new('ShaderNodeValToRGB')
        mp.inputs['Scale'].default_value=stretch or (1,1,1); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=5
        r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64
        r.color_ramp.elements[0].color=(*[x*(1-var*1.7) for x in L],1); r.color_ramp.elements[1].color=(*[min(1,x*(1+var)) for x in L],1)
        l.new(g.outputs['Position'],mp.inputs['Vector']); l.new(mp.outputs[0],t.inputs['Vector']); l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=(*L,1)
    if emit: b.inputs['Emission Color'].default_value=(*L,1); b.inputs['Emission Strength'].default_value=emit
    MC[k]=m; return m
def add(me,m,g=None,loc=(0,0,0),rot=(0,0,0),bev=0,smooth=False):
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if g is None: ctr[0]+=1; g=ctr[0]
    o.pass_index=g
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def grp(): ctr[0]+=1; return ctr[0]
def box(loc,size,m,rot=(0,0,0),bev=0,g=None):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts); me=bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); return add(me,m,g,loc,rot,bev)
def cyl(a,b,r,m,g=None,r2=None,seg=20):
    a,b=Vector(a),Vector(b); d=b-a; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length); me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free()
    o=add(me,m,g,(a+b)/2,(0,0,0),0,False); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); 
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return o
def beam(a,b,w,m,g=None,h=None):
    a,b=Vector(a),Vector(b); d=b-a; o=box((a+b)/2,(w,h or w,d.length),m,g=g); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return o
def ball(loc,r,m,g=None,sc=(1,1,1),bump=0,sub=3):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        k=1+bump*noise.noise(v.co*1.7+Vector(loc))+bump*.42*noise.noise(v.co*5.2+Vector(loc)*2)+bump*.2*noise.noise(v.co*11+Vector(loc)); v.co=Vector((v.co.x*r*sc[0]*k,v.co.y*r*sc[1]*k,v.co.z*r*sc[2]*k))
    me=bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); return add(me,m,g,loc,smooth=True)
def ground(size,m,h=0,f=None,n=60,loc=(0,0,0)):
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=n,y_segments=n,size=size/2)
    for v in bm.verts: v.co.z=h+(f(v.co.x+loc[0],v.co.y+loc[1]) if f else 0)
    me=bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free(); return add(me,m,None,loc,smooth=True)
def tree(x,y,z,h,c=(70,160,70)):
    cyl((x,y,z-.3),(x,y,z+h*.5),h*.05,mat((120,78,48)),r2=h*.035); g=grp(); m=mat(c,.2,3)
    for dx,dy,dz,r in((0,0,.68,.27),(-.17,.05,.55,.2),(.18,-.03,.57,.21),(.03,.1,.86,.18)): ball((x+dx*h,y+dy*h,z+dz*h),r*h,m,g,bump=.3,sub=5 if h<6 else 4)
def sun(rot,e,c=(255,240,215),ang=.02):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=lin(c); l.angle=ang; o=bpy.data.objects.new('s',l); o.rotation_euler=[math.radians(a) for a in rot]; bpy.context.scene.collection.objects.link(o)
def point(loc,e,c,r=.5):
    l=bpy.data.lights.new('p','POINT'); l.energy=e; l.color=lin(c); l.shadow_soft_size=r; o=bpy.data.objects.new('p',l); o.location=loc; bpy.context.scene.collection.objects.link(o)
def world(c,s):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=next(x for x in w.node_tree.nodes if x.type=='BACKGROUND'); b.inputs[0].default_value=(*lin(c),1); b.inputs[1].default_value=s
def camera(loc,target,lens=28,roll=0):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); o.location=loc; bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
    q=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'
    from mathutils import Quaternion
    o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(roll)); return o
def sprite(img,loc,h,emit=.45,foot=1718/1800,lean=.35,flip=False,shadow=True,ch=True,roll=0,asp=1400/1800):
    """upright 2D cut-out standing at loc, turned to the camera"""
    cam=bpy.context.scene.camera; w=h*asp; m=bpy.data.materials.new('sp'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(img),check_existing=True); t.extension='CLIP'
    b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
    l.new(t.outputs['Color'],b.inputs['Base Color']); l.new(t.outputs['Alpha'],b.inputs['Alpha']); l.new(t.outputs['Color'],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    me=bpy.data.meshes.new('sp'); zb=-(1-foot)*h; s=-1 if flip else 1
    me.from_pydata([(-w/2,0,zb),(w/2,0,zb),(w/2,0,zb+h),(-w/2,0,zb+h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); uv=[(0,0),(1,0),(1,1),(0,1)]
    for i,x in enumerate(uv): u.data[i].uv=(1-x[0] if flip else x[0],x[1])
    d=cam.location-Vector(loc); yaw=math.atan2(d.y,d.x)+math.pi/2; pitch=math.atan2(d.z,math.hypot(d.x,d.y))
    o=add(me,m,5000 if ch else 6000,loc); o.rotation_euler=(-pitch*lean,math.radians(roll),yaw); o.visible_shadow=shadow; return o
def cloud(cv,x,y,s,col=(255,255,255),sh=(196,214,240)):
    pts=[(-1.5,.1,.55),(-.8,-.25,.75),(0,-.55,.95),(.85,-.2,.75),(1.55,.12,.5)]
    p=skia.Path()
    for a,b,r in pts: p.addCircle(x+a*s,y+b*s,r*s)
    p.addRect(skia.Rect.MakeLTRB(x-1.5*s,y,x+1.55*s,y+.62*s)); p=skia.Simplify(p) or p
    cl=skia.Path(); cl.addRect(skia.Rect.MakeLTRB(x-3*s,y-3*s,x+3*s,y+.6*s)); p=skia.Op(p,cl,skia.kIntersect_PathOp)
    cv.drawPath(p,skia.Paint(AntiAlias=True,Color=skia.Color(*sh))); q=skia.Path(p); q.offset(-.1*s,-.16*s); cv.save(); cv.clipPath(p,doAntiAlias=True); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
    for a,b,r in pts:                                             # soft volume inside every puff
        X,Y=x+a*s,y+b*s; cv.drawCircle(X,Y,r*s,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(X-r*s*.35,Y-r*s*.45),r*s*1.45,[skia.Color(*col,190),skia.Color(*col,0),skia.Color(*sh,120)],[0,.55,1])))
    cv.drawRect(skia.Rect.MakeLTRB(x-3*s,y-.2*s,x+3*s,y+.7*s),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-.2*s),skia.Point(0,y+.62*s)],[skia.Color(*sh,0),skia.Color(*sh,210)]))); cv.restore()
def sky(w,h,top,bot,clouds=(),hor=.6,stars=0,col=(255,255,255),sh=(196,214,240)):
    s=skia.Surface(w,h); cv=s.getCanvas(); cv.scale(w/1080,h/1920)
    cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,1920*hor)],[skia.Color(*top),skia.Color(*bot)])))
    rnd=random.Random(4)
    for _ in range(stars): cv.drawCircle(rnd.random()*1080,rnd.random()*1100,rnd.choice((1.5,2.2,3.4)),skia.Paint(AntiAlias=True,Color=skia.Color(255,250,225,rnd.randint(120,255))))
    for c in clouds: cloud(cv,*c,col=col,sh=sh)
    return s.toarray()[:,:,2::-1].astype(np.float32)/255
def render(out,bg,ink=(30,20,32),far=60,sat=1.12,con=1.08,bloom=.0,vig=.12,line=1.0,haze=None):
    s=bpy.context.scene; s.render.filepath='/tmp/'+out+'.exr'; (os.environ.get('SKIP') or bpy.ops.render.render(write_still=True))
    import OpenEXR
    ch=OpenEXR.File('/tmp/'+out+'.exr',separate_channels=True).parts; ch={k:v for p in ch for k,v in p.channels.items()}
    def g(sfx): return next(ch[k].pixels for k in ch if k.endswith(sfx))
    pre=[k for k in ch if 'Combined' in k][0].rsplit('.',1)[0]
    rgb=np.dstack([ch[f'{pre}.{c}'].pixels for c in'RGB']).astype(np.float32); a=ch[f'{pre}.A'].pixels.astype(np.float32)[...,None]
    zk=[k for k in ch if 'Depth' in k or k.endswith('.Z') and 'Normal' not in k][0]; z=np.minimum(ch[zk].pixels.astype(np.float32),1e4)
    N=np.dstack([g('Normal.'+c) for c in'XYZ']).astype(np.float32); ID=next(ch[k].pixels for k in ch if 'Index' in k).astype(np.float32)
    H,W=z.shape; sc=W/1080
    srgb=lambda x: np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
    al=np.clip(a,0,1); col=srgb(np.clip(rgb/np.maximum(a,1e-4),0,None)); col=col/(1+np.maximum(col-.86,0)*.62)
    if haze is not None:
        f=np.clip((z-haze[1])/haze[2],0,haze[3])[...,None]; col=col*(1-f)+np.array(haze[0],np.float32)/255*f
    e=np.zeros((H,W),np.float32); nd=np.zeros((H,W),np.float32)
    for dy,dx in((0,1),(1,0)):
        sh=lambda x: np.roll(x,(-dy,-dx),(0,1))
        e=np.maximum(e,(sh(ID)!=ID).astype(np.float32)*.9); e=np.maximum(e,(np.abs(sh(z)-z)>np.minimum(sh(z),z)*.05).astype(np.float32))
        nd=np.maximum(nd,np.clip((1-np.sum(sh(N)*N,2))*1.6-.45,0,1)*.7)
    e=np.maximum(e,nd); mask=cv2.dilate(((ID>=5000)&(ID<7000)).astype(np.uint8),np.ones((3,3),np.uint8)); e[mask>0]=0; e[0]=e[-1]=0; e[:,0]=e[:,-1]=0
    fade=np.clip(1.15-cv2.erode(z,np.ones((3,3)))/far,.0,1); e*=fade
    near=(cv2.erode(z,np.ones((3,3)))<far*.28)&(mask==0)
    e2=cv2.dilate(e,np.ones((3,3),np.uint8)); e=np.where(near,e2,e); e=np.clip(cv2.GaussianBlur(e,(0,0),.75*max(sc,.6))*1.35*line,0,1)[...,None]
    im=col*al+bg*(1-al); im=im*(1-e)+np.array(ink,np.float32)/255*e; im=np.clip(im,0,1)
    if bloom:
        q=cv2.resize(np.clip(im-.72,0,1),(W//4,H//4),interpolation=cv2.INTER_AREA); im=im+cv2.resize(cv2.GaussianBlur(q,(0,0),14*sc),(W,H))*bloom
    gy=im.mean(2,keepdims=True); im=gy+(im-gy)*sat; im=(im-.5)*con+.5
    yy,xx=np.mgrid[0:H,0:W]; r=((xx/W-.5)**2+(yy/H-.5)**2)[...,None]*2; im*=1-vig*r**1.5*1.6
    return (np.clip(im,0,1)*255).astype(np.uint8)
FT='/home/claude/tt/t2d/toon2d/fonts'
def titles(im,out,title=None,cap=None,hi=None):
    H,W=im.shape[:2]; rgba=np.dstack([im,np.full((H,W),255,np.uint8)]).copy(); s=skia.Surface(W,H); cv=s.getCanvas(); cv.drawImage(skia.Image.fromarray(rgba,skia.kRGBA_8888_ColorType),0,0); cv.scale(W/1080,H/1920)
    f=[x for x in os.listdir(FT) if 'oppins' in x][0]; tf=skia.Typeface.MakeFromFile(FT+'/'+f)
    def txt(t,y,size,col,st):
        F=skia.Font(tf,size); w=F.measureText(t)
        if w>960: F=skia.Font(tf,size*960/w); w=F.measureText(t)
        b=skia.TextBlob.MakeFromString(t,F); x=540-w/2
        p=skia.Paint(AntiAlias=True,Color=skia.Color(24,16,28)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeJoin(skia.Paint.kRound_Join)
        cv.drawTextBlob(b,x,y+6,p); cv.drawTextBlob(b,x,y,p); cv.drawTextBlob(b,x,y,skia.Paint(AntiAlias=True,Color=skia.Color(*col)))
    if title:
        for i,t in enumerate(title): txt(t,255+i*122,118,(255,214,48) if i==len(title)-1 else (255,255,255),30)
    if cap: txt(cap,1370,92,(255,255,255),24)
    s.makeImageSnapshot().save(out,skia.kPNG)
