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
