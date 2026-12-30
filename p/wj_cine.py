# depth pass: stronger key, darker fill, rim light, textured ground, set dressing
import random as _R, os as _o
_g=_R.Random(11); _shot=_o.environ.get('SHOT','')
for _l in list(bpy.context.scene.objects):
    if _l.type=='LIGHT' and _l.data.type=='SUN': _l.data.energy*=1.12; _l.data.angle=.03
_bg=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0]; _bg.inputs[1].default_value*=.62
sun((-58,0,28),2.2,(255,214,160),.05)          # rim from behind
def _tex(m,sc,dark,bumpk):
    n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    base=b.inputs['Base Color']
    col=tuple(base.default_value)
    if base.is_linked: src=base.links[0].from_socket
    else:
        rgb=n.new('ShaderNodeRGB'); rgb.outputs[0].default_value=col; src=rgb.outputs[0]
    co=n.new('ShaderNodeTexCoord'); no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sc; no.inputs['Detail'].default_value=8; no.inputs['Roughness'].default_value=.68
    l.new(co.outputs['Object'],no.inputs['Vector'])
    rp=n.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=.38; e[0].color=(dark,dark,dark,1); e[1].position=.66; e[1].color=(1.08,1.08,1.08,1); l.new(no.outputs['Fac'],rp.inputs['Fac'])
    mx=n.new('ShaderNodeVectorMath'); mx.operation='MULTIPLY'; l.new(src,mx.inputs[0]); l.new(rp.outputs['Color'],mx.inputs[1]); l.new(mx.outputs[0],base)
    bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bumpk; bp.inputs['Distance'].default_value=.06; l.new(no.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],b.inputs['Normal'])
_done=set()
for _ob in list(bpy.context.scene.objects):
    if _ob.type=='MESH' and max(_ob.dimensions)>100 and _ob.dimensions.z<1 and _ob.data.materials:
        _m=_ob.data.materials[0].copy(); _ob.data.materials[0]=_m; _tex(_m,1.6,.62,.55)
def _clear(x,y): return abs(x)>1.9 or y>4.2
if _shot!='ship':
    _green=_shot=='zoo'
    _peb=[mat(c,0,rough=.95) for c in((138,104,76),(176,140,100),(110,88,72))]
    for i in range(240):
        x=_g.uniform(-9,9); y=_g.uniform(-1.5,14)
        if not _clear(x,y) and _g.random()<.75: continue
        s=_g.uniform(.025,.085); ball((x,y,s*.35),s,_peb[i%3],None,(1.3,1,.6),bump=.5,sub=2)
    _bl=[mat(c,0,rough=.9) for c in(((66,128,50),(94,152,58),(48,104,44)) if _green else ((150,128,62),(172,148,74),(118,112,56)))]
    for i in range(150 if _green else 80):
        x=_g.uniform(-8,8); y=_g.uniform(-1,13)
        if not _clear(x,y): continue
        for k in range(6):
            dx=_g.uniform(-.1,.1); cyl((x+dx*.4,y,0),(x+dx*1.8,y+_g.uniform(-.06,.06),_g.uniform(.14,.34)),.022,_bl[k%3],7600+i%90,r2=.002,seg=5)
if _shot in('war','') and _o.environ.get('SCN','')=='war':
    _wd=mat((96,70,48),.25,6,rough=.95); _st=mat((150,132,112),.2,3,rough=.95)
    for x,y,h in((-4.6,7.5,2.6),(-3.9,7.5,1.5),(-5.3,7.5,1.9),(5.2,9,3.1),(6.0,9,1.8),(4.4,9,1.2)):
        box((x,y,h/2),(.72,.5,h),_st,bev=.08,rot=(0,_g.uniform(-.05,.05),0))
    for x in(-6,-4.4,-2.9,2.9,4.4,6):
        cyl((x,5.6,0),(x+_g.uniform(-.15,.15),5.6,.85),.055,_wd,None,seg=8)
    for z in(.42,.72):
        for x0,x1 in((-6,-2.9),(2.9,6)): cyl((x0,5.6,z),(x1,5.6,z),.012,mat((60,56,58),0,metal=.6),None,seg=6)
