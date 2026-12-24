import bpy, math, random, json, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def newmat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes["Principled BSDF"]
def N(n,t,**kw):
    x=n.new(t)
    for k,v in kw.items(): setattr(x,k,v)
    return x
def stone(name,c1,c2,mort,cyl=None):
    m,n,l,b=newmat(name); br=N(n,"ShaderNodeTexBrick"); br.inputs["Mortar Size"].default_value=.018; br.inputs["Mortar Smooth"].default_value=.35; br.inputs["Bias"].default_value=-.1
    br.inputs["Color1"].default_value=(*c1,1); br.inputs["Color2"].default_value=(*c2,1); br.inputs["Mortar"].default_value=(*mort,1); br.inputs["Scale"].default_value=1.0
    br.inputs["Brick Width"].default_value=1.25; br.inputs["Row Height"].default_value=.55
    if cyl:
        uv=N(n,"ShaderNodeTexCoord"); mp=N(n,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(round(2*math.pi*cyl[0]/1.25)*1.25,cyl[1],1); l.new(uv.outputs["UV"],mp.inputs[0]); src=mp.outputs[0]
    else:
        ge=N(n,"ShaderNodeNewGeometry"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(ge.outputs["Position"],sp.inputs[0]); ad=N(n,"ShaderNodeMath"); l.new(sp.outputs[0],ad.inputs[0]); l.new(sp.outputs[1],ad.inputs[1]); cb=N(n,"ShaderNodeCombineXYZ"); l.new(ad.outputs[0],cb.inputs[0]); l.new(sp.outputs[2],cb.inputs[1]); src=cb.outputs[0]
    l.new(src,br.inputs["Vector"])
    g2=N(n,"ShaderNodeNewGeometry"); st=N(n,"ShaderNodeTexNoise"); st.inputs["Scale"].default_value=.35; st.inputs["Detail"].default_value=8; l.new(g2.outputs["Position"],st.inputs["Vector"])
    ra=N(n,"ShaderNodeValToRGB"); ra.color_ramp.elements[0].position=.33; ra.color_ramp.elements[0].color=(.42,.36,.32,1); ra.color_ramp.elements[1].position=.62; ra.color_ramp.elements[1].color=(1.08,1.04,1,1); l.new(st.outputs["Fac"],ra.inputs[0])
    mx=N(n,"ShaderNodeMix",data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=.85; l.new(br.outputs["Color"],mx.inputs[6]); l.new(ra.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs["Base Color"])
    fn=N(n,"ShaderNodeTexNoise"); fn.inputs["Scale"].default_value=5; fn.inputs["Detail"].default_value=10; fn.inputs["Roughness"].default_value=.65; l.new(g2.outputs["Position"],fn.inputs["Vector"])
    b1=N(n,"ShaderNodeBump"); b1.inputs["Strength"].default_value=.55; b1.inputs["Distance"].default_value=.12; l.new(fn.outputs["Fac"],b1.inputs["Height"])
    b2=N(n,"ShaderNodeBump",invert=True); b2.inputs["Strength"].default_value=1; b2.inputs["Distance"].default_value=.10; l.new(br.outputs["Fac"],b2.inputs["Height"]); l.new(b1.outputs[0],b2.inputs["Normal"]); l.new(b2.outputs[0],b.inputs["Normal"]); b.inputs["Roughness"].default_value=.92
    return m
def flat(nm,c,r=.7,metal=0):
    m,n,l,b=newmat(nm); b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=r; b.inputs["Metallic"].default_value=metal; return m
W_=((.62,.43,.27),(.50,.34,.21),(.24,.16,.10)); Cc=((.52,.52,.55),(.41,.43,.47),(.20,.21,.24))
SW,SC=stone("warm",*W_),stone("cool",*Cc)
dark=flat("dark",(.02,.014,.012),.9); wood=flat("wood",(.16,.075,.03),.8); redc=flat("redc",(.55,.015,.012),.75); bluec=flat("bluec",(.015,.10,.50),.75); gold=flat("gold",(1,.62,.18),.25,1); roofr=flat("roofr",(.30,.035,.02),.8); roofb=flat("roofb",(.03,.08,.20),.8)
def bev(o,w=.06):
    d=o.modifiers.new("b","BEVEL"); d.width=w; d.segments=2; return o
def box(x,y,z,sx,sy,sz,m,rz=0,bv=.06):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rz)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); return bev(o,bv) if bv else o
def cyl(x,y,z,r,h,m,v=48,r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=(x,y,z))
    else: bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h,location=(x,y,z))
    o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else None; return o
def banner(x,y,z,w,h,m,rz=0):
    vs=[];fs=[];nx,nz=26,40
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx-.5; v=j/nz; t=max(0,(v-.84)/.16); zz=-h*v+(h*.10*(1-abs(u)*2)*t); amp=.05*w*(.25+v)
            vs.append((u*w*(1-.05*v),-math.cos(u*17+v*2.2)*amp-.05*math.sin(v*7+u*3)*w*v,zz))
    for j in range(nz):
        for i in range(nx): q=j*(nx+1)+i; fs.append((q,q+1,q+nx+2,q+nx+1))
    me=bpy.data.meshes.new("b"); me.from_pydata(vs,[],fs); [setattr(p,'use_smooth',True) for p in me.polygons]
    me.materials.append(m); me.materials.append(gold)
    for p in me.polygons:
        c=p.center; u,vv=c.x/w,-c.z/h
        if abs(u)>.42 or vv<.03 or (abs(u)/.23+abs(vv-.42)/(.23*w/h)<1 and abs(u)/.13+abs(vv-.42)/(.13*w/h)>1): p.material_index=1
    o=bpy.data.objects.new("b",me); o.location=(x,y-.12,z); o.rotation_euler=(0,0,rz); sc.collection.objects.link(o)
    cyl(x,y-.1,z+.03,.07,w*1.12,wood,12).rotation_euler=(0,math.pi/2,rz)
def tower(x,y,r,h,cool,roof=None,z0=0,face=-math.pi/2):
    cc=Cc if cool else W_; m=stone("t%f%f"%(x,y),*cc,cyl=(r,h)); flatm=SC if cool else SW
    cyl(x,y,z0+h/2,r,h,m); cyl(x,y,z0+1.2,r*1.10,2.4,m,48,r*1.01)
    m2=stone("tt%f%f"%(x,y),*cc,cyl=(r*1.16,2.2)); 
    n=max(12,int(r*7))
    for k in range(n):
        a=2*math.pi*k/n; box(x+r*1.07*math.cos(a),y+r*1.07*math.sin(a),z0+h-1.0,.5,.42,1.0,flatm,a)
    cyl(x,y,z0+h+.35,r*1.17,1.7,m2)
    n=max(8,int(r*3.2)); wd=2*math.pi*r*1.10/n*.56
    for k in range(n):
        a=2*math.pi*(k+.5)/n; box(x+r*1.07*math.cos(a),y+r*1.07*math.sin(a),z0+h+1.2+.62+random.uniform(-.04,.04),r*.20,wd,1.3,flatm,a+random.uniform(-.02,.02),.08)
    if roof: 
        cyl(x,y,z0+h+1.2+2.2,r*.82,4.4,m); cyl(x,y,z0+h+5.6+r*1.3,r*1.12,r*2.6,roof,48,.02); cyl(x,y,z0+h+5.6+r*2.6+1.2,.05,3,dark,8)
        box(x+.95,y,z0+h+5.6+r*2.6+2.1,1.8,.05,1.0,redc if not cool else bluec,0,0)
    for zz in ((.38,.66) if y>30 else ()):
        box(x+math.cos(face)*r*.97,y+math.sin(face)*r*.97,z0+h*zz,.55,.5,1.7,dark,0,0)
    return m
def castle(cx,cy,cool,s=1.):
    st=SC if cool else SW; rf=roofb if cool else roofr; bn=bluec if cool else redc
    box(cx,cy,6.5*s,40*s,6*s,13*s,st); 
    for i in range(21): box(cx+(i-10)*1.95*s,cy-2.7*s,13*s+.65,1.1*s,.7*s,1.3*s,st)
    for tx,h,r in((-20,20,3.6),(-7,25,3.4),(7,25,3.4),(20,20,3.6)): tower(cx+tx*s,cy-2*s,r*s,h*s,cool,rf)
    box(cx,cy+10*s,14*s,20*s,14*s,28*s,st); tower(cx,cy+10*s,5.2*s,38*s,cool,rf)
    for i in range(10): box(cx+(i-4.5)*2.1*s,cy+3.3*s,28*s+.7,1.2*s,.7*s,1.4*s,st)
    box(cx,cy-3.2*s,4*s,6*s,.8*s,8*s,st); box(cx,cy-3.7*s,3.1*s,3.9*s,.6*s,6.2*s,wood,0,0)
    for i in range(5): box(cx+(i-2)*.8*s,cy-4.05*s,3.1*s,.10*s,.12*s,6.2*s,dark,0,0)
    for tx in(-13.5,13.5): banner(cx+tx*s,cy-3.2*s,11.5*s,3*s,7*s,bn)
castle(-43,98,False,1.12); castle(43,98,True,1.12)
# sand with dry river bed
m,n,l,b=newmat("sand"); g=N(n,"ShaderNodeNewGeometry"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],sp.inputs[0])
nz=N(n,"ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=.16; nz.inputs["Detail"].default_value=9; l.new(g.outputs["Position"],nz.inputs["Vector"])
cr=N(n,"ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.44,.26,.13,1); cr.color_ramp.elements[1].color=(.76,.53,.31,1); cr.color_ramp.elements[0].position=.3; cr.color_ramp.elements[1].position=.7; l.new(nz.outputs["Fac"],cr.inputs[0])
rn=N(n,"ShaderNodeTexNoise"); rn.inputs["Scale"].default_value=.05; l.new(g.outputs["Position"],rn.inputs["Vector"])
e=N(n,"ShaderNodeMath",operation='MULTIPLY_ADD'); e.inputs[1].default_value=14; e.inputs[2].default_value=-7; l.new(rn.outputs["Fac"],e.inputs[0]); e2=N(n,"ShaderNodeMath"); l.new(sp.outputs[0],e2.inputs[0]); l.new(e.outputs[0],e2.inputs[1]); ab=N(n,"ShaderNodeMath",operation='ABSOLUTE'); l.new(e2.outputs[0],ab.inputs[0])
rv=N(n,"ShaderNodeMapRange"); rv.inputs[1].default_value=10.5; rv.inputs[2].default_value=8.0; l.new(ab.outputs[0],rv.inputs[0])
vo=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); vo.inputs["Scale"].default_value=.62; l.new(g.outputs["Position"],vo.inputs["Vector"]); vr=N(n,"ShaderNodeMapRange"); vr.inputs[1].default_value=0; vr.inputs[2].default_value=.07; l.new(vo.outputs[0],vr.inputs[0])
mud=N(n,"ShaderNodeMix",data_type='RGBA'); mud.inputs[6].default_value=(.07,.04,.025,1); mud.inputs[7].default_value=(.33,.21,.13,1); l.new(vr.outputs[0],mud.inputs[0])
mix=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(rv.outputs[0],mix.inputs[0]); l.new(cr.outputs[0],mix.inputs[6]); l.new(mud.outputs[2],mix.inputs[7]); l.new(mix.outputs[2],b.inputs["Base Color"])
wv=N(n,"ShaderNodeTexWave"); wv.inputs["Scale"].default_value=.95; wv.inputs["Distortion"].default_value=11; wv.inputs["Detail"].default_value=3; l.new(g.outputs["Position"],wv.inputs["Vector"])
hm=N(n,"ShaderNodeMix",data_type='FLOAT'); l.new(rv.outputs[0],hm.inputs[0]); wm=N(n,"ShaderNodeMath",operation="MULTIPLY"); wm.inputs[1].default_value=.16; l.new(wv.outputs["Fac"],wm.inputs[0]); fnz=N(n,"ShaderNodeTexNoise"); fnz.inputs["Scale"].default_value=.7; fnz.inputs["Detail"].default_value=12; l.new(g.outputs["Position"],fnz.inputs["Vector"]); wa=N(n,"ShaderNodeMath"); l.new(wm.outputs[0],wa.inputs[0]); l.new(fnz.outputs["Fac"],wa.inputs[1]); l.new(wa.outputs[0],hm.inputs[2]); l.new(vr.outputs[0],hm.inputs[3])
bp=N(n,"ShaderNodeBump"); bp.inputs["Strength"].default_value=.5; bp.inputs["Distance"].default_value=.35; l.new(hm.outputs[0],bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"]); b.inputs["Roughness"].default_value=.95
bpy.ops.mesh.primitive_grid_add(x_subdivisions=260,y_subdivisions=260,size=900,location=(0,300,0)); gd=bpy.context.object; gd.data.materials.append(m)
from mathutils import noise
for v in gd.data.vertices:
    x,y=v.co.x,v.co.y+300; d=max(0,abs(x)-75)/60+max(0,y-150)/60; v.co.z=min(d,1.8)*9*(noise.noise((x*.016,y*.016,1))+.35)
bpy.ops.object.shade_smooth()
# mountains
rock,nn,ll,bb=newmat("rock"); bb.inputs["Base Color"].default_value=(.30,.19,.13,1); bb.inputs["Roughness"].default_value=1
bpy.ops.mesh.primitive_grid_add(x_subdivisions=300,y_subdivisions=70,size=1,location=(0,620,-8)); mt=bpy.context.object; mt.scale=(1500,330,1); bpy.ops.object.transform_apply(scale=True,location=False); mt.data.materials.append(rock)
for v in mt.data.vertices:
    f=1-abs(v.co.y)/165; p=(v.co.x*.0062,v.co.y*.0062,3); v.co.z=max(0,f)*150*(noise.multi_fractal(p,1,2.1,6)*.55)*(.45+.75*min(1,abs(v.co.x)/330))
for p in mt.data.polygons: p.use_smooth=True
# palms
pt=flat("trunk",(.22,.12,.06),.9); lf=flat("leaf",(.05,.14,.025),.6)
def palm(x,y,h):
    for i in range(9): o=cyl(x+math.sin(i*.14)*.8,y,h*(i+.5)/9,.26-.012*i,h/9*1.08,pt,10)
    tx=x+math.sin(8.5*.14)*.8
    for k in range(13):
        a=k/13*6.283+random.uniform(-.1,.1); L=random.uniform(2.9,3.8); vs=[];fs=[]
        for i in range(9):
            t=i/8; r=L*t; z=h+.9*math.sin(t*2.6)-1.9*t*t; w=.42*math.sin(math.pi*min(1,t*.93+.07))+.02
            for s_ in(-1,0,1): vs.append((tx+math.cos(a)*r-math.sin(a)*w*s_,y+math.sin(a)*r+math.cos(a)*w*s_,z-(.22 if s_ else 0)))
        for i in range(8):
            for j in(0,1): q=i*3+j; fs.append((q,q+1,q+4,q+3))
        me=bpy.data.meshes.new("l"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("l",me); me.materials.append(lf); sc.collection.objects.link(o)
for x,y,h in((-31,58,8),(-34,63,7),(33,57,8),(36,64,9),(-23,62,7),(-26,66,9),(-19,71,6),(24,64,8),(20,70,6.5),(29,60,7)): palm(x,y,h)
# rocks
for i in range(46):
    x=random.choice([-1,1])*random.uniform(7,34); y=random.uniform(31,85); s_=random.uniform(.25,1.1)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=s_,location=(x,y,s_*.25)); o=bpy.context.object; o.data.materials.append(rock)
    sd=random.random()*50
    for v in o.data.vertices: v.co*=1+.38*noise.noise(v.co*1.6/s_+Vector((sd,0,0)))
# light
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; wn=w.node_tree.nodes; wl=w.node_tree.links; sky=wn.new("ShaderNodeTexSky")
try: sky.sky_type='MULTIPLE_SCATTERING'
except Exception: sky.sky_type='NISHITA'
EL,AZ=math.radians(11),math.radians(7)
sd=Vector((math.sin(AZ)*math.cos(EL),math.cos(AZ)*math.cos(EL),math.sin(EL)))
sky.sun_elevation=EL; sky.sun_rotation=AZ; sky.sun_disc=False
wl.new(sky.outputs[0],wn["Background"].inputs[0]); wn["Background"].inputs[1].default_value=.16
bpy.ops.object.light_add(type='SUN'); L=bpy.context.object; L.rotation_euler=(-sd).to_track_quat('-Z','Y').to_euler(); L.data.energy=6.5; L.data.angle=.02; L.data.color=(1,.60,.30)
r=sc.render; r.engine='CYCLES'; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'
import numpy as np
def shoot(path,sp,w_,h_):
    sc.cycles.samples=sp; r.resolution_x,r.resolution_y,r.resolution_percentage=w_,h_,100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.filepath=path+'.exr'; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(path+'.exr'); a=np.empty(w_*h_*4,np.float32); im.pixels.foreach_get(a); np.save(path+'.npy',a.reshape(h_,w_,4)[::-1,:,:3].copy())
k=float(sys.argv[1]); 
bpy.ops.object.camera_add(location=(0,31,2.6)); pc=bpy.context.object; pc.data.type='PANO'
try: pc.data.panorama_type='EQUIRECTANGULAR'
except Exception: pc.data.cycles.panorama_type='EQUIRECTANGULAR'
pc.rotation_euler=(math.pi/2,0,0); sc.camera=pc; shoot('pano',16,512,256)
bpy.ops.object.camera_add(location=(0,20,1.35)); c=bpy.context.object; c.data.lens=33; c.rotation_euler=(math.radians(94.5),0,0); sc.camera=c
c.data.dof.use_dof=True; c.data.dof.focus_distance=13; c.data.dof.aperture_fstop=.55
bpy.context.view_layer.update()
def P(x,y,z): q=w2c(sc,c,Vector((x,y,z))); return (q.x*1920,(1-q.y)*1080,q.z)
S=(c.location+sd*4000); json.dump({"sun":P(*S),"g":{str(y):[P(x,y,0) for x in range(-30,31,2)] for y in range(26,80,2)}},open("proj2.json","w")); print("SUN",P(*S),"ground@31",P(0,31,0))
shoot(sys.argv[3],int(sys.argv[2]),int(1920*k),int(1080*k))
dg=bpy.context.evaluated_depsgraph_get(); fr=c.data.view_frame(scene=sc); tl=min(fr,key=lambda q:(q.x,-q.y)); br_=max(fr,key=lambda q:(q.x,-q.y)); D=np.full((270,480),9999.,np.float32); R3=c.matrix_world.to_3x3(); org=c.matrix_world.translation
for j in range(270):
    for i in range(480):
        q=Vector((tl.x+(br_.x-tl.x)*(i+.5)/480,tl.y+(br_.y-tl.y)*(j+.5)/270,tl.z)); hit,loc,_,_,_,_=sc.ray_cast(dg,org,(R3@q).normalized())
        if hit: D[j,i]=-(R3.transposed()@(loc-org)).z
np.save("depth2.npy",D)
