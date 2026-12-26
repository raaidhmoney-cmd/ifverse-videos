import sys; import os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.dirname(H),H]
import bpy,math,random,numpy as np
from mathutils import Vector,noise
import sdf as D
from sdf import V,F,U,S,I
from lib3d import lin
R=random.Random(1)
# ------------------------------------------------------------------ materials
def M(c=None,rough=.5,sss=0,srad=(1,.35,.2),sscale=.12,metal=0,coat=0,sheen=0,bump=None,emit=0,attr=False,trans=0,spec=.5,var=0,aniso=0):
    """bump=(kind,scale,strength)"""
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED'); I_=b.inputs
    col=(*lin(c),1) if c else (1,1,1,1); I_['Base Color'].default_value=col; I_['Roughness'].default_value=rough; I_['Metallic'].default_value=metal; I_['Coat Weight'].default_value=coat; I_['Coat Roughness'].default_value=.08; I_['Specular IOR Level'].default_value=spec; I_['Transmission Weight'].default_value=trans; I_['Anisotropic'].default_value=aniso
    if sheen: I_['Sheen Weight'].default_value=sheen; I_['Sheen Roughness'].default_value=.35
    if sss: I_['Subsurface Weight'].default_value=sss; I_['Subsurface Radius'].default_value=srad; I_['Subsurface Scale'].default_value=sscale
    if emit: I_['Emission Color'].default_value=col; I_['Emission Strength'].default_value=emit
    src=None
    if attr: a=n.new('ShaderNodeAttribute'); a.attribute_name='Col'; src=a.outputs['Color']
    tc=n.new('ShaderNodeTexCoord')
    if var:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=3.; t.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],t.inputs['Vector']); h=n.new('ShaderNodeHueSaturation'); mp=n.new('ShaderNodeMapRange'); mp.inputs['To Min'].default_value=1-var; mp.inputs['To Max'].default_value=1+var; mp.inputs['From Min'].default_value=.3; mp.inputs['From Max'].default_value=.7
        l.new(t.outputs[0],mp.inputs[0]); l.new(mp.outputs[0],h.inputs['Value']); h.inputs['Color'].default_value=col
        if src: l.new(src,h.inputs['Color'])
        src=h.outputs[0]
    if src: l.new(src,I_['Base Color'])
    if bump:
        kind,sc,st=bump; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=.02
        if kind=='weave':
            w=[]
            for d in('X','Z'):
                q=n.new('ShaderNodeTexWave'); q.bands_direction=d; q.inputs['Scale'].default_value=sc; q.inputs['Distortion'].default_value=.6; l.new(tc.outputs['Object'],q.inputs['Vector']); w.append(q)
            a=n.new('ShaderNodeMath'); a.operation='ADD'; l.new(w[0].outputs[1],a.inputs[0]); l.new(w[1].outputs[1],a.inputs[1]); l.new(a.outputs[0],bp.inputs['Height'])
        else:
            t=n.new('ShaderNodeTexVoronoi' if kind=='leather' else 'ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; l.new(tc.outputs['Object'],t.inputs['Vector']); l.new(t.outputs[0],bp.inputs['Height'])
            if kind!='leather': t.inputs['Detail'].default_value=8
        l.new(bp.outputs[0],I_['Normal'])
    return m
def obj(name,v,f,m,col=None,par=None):
    me=bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(F).ravel()); me.loops.add(len(f)*3); me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start',np.arange(0,len(f)*3,3,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(f),bool))
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[col,np.ones(len(col))].astype(F).ravel())
    me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def empty(loc=(0,0,0),rot=(0,0,0),s=1,par=None):
    o=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; o.scale=(s,)*3
    if par: o.parent=par
    return o
def strands(name,paths,r,m,par=None):
    """paths: list of (points Nx3, width factor)"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=1; c.resolution_u=3
    for P,w in paths:
        n=len(P); s=c.splines.new('POLY'); s.points.add(n-1); s.points.foreach_set('co',np.c_[P,np.ones(n)].astype(F).ravel()); u=np.linspace(0,1,n); s.points.foreach_set('radius',(w*np.clip(np.minimum(u*6+.35,(1-u)*2.2+.06),0,1)).astype(F))
    c.materials.append(m); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def tuft(P,Rr,n,rnd,ln=(.35,.6),t0=(0,.62),fuzz=.10,seg=12,flat=1.):
    """hairs that run along a fat bent path"""
    P=np.array(P,float); Rr=np.array(Rr,float); k=np.linspace(0,1,len(P)); from_=lambda t:np.stack([np.interp(t,k,P[:,i]) for i in range(3)],-1); out=[]
    from scipy.interpolate import CubicSpline
    cs=CubicSpline(k,P); rs=lambda t:np.interp(t,k,Rr)
    for _ in range(n):
        a=rnd.uniform(*t0); b=min(1.03,a+rnd.uniform(*ln)); t=np.linspace(a,b,seg); p=cs(np.clip(t,0,1)); d=cs(np.clip(t,0,1),1); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; up=np.array((0,0,1.)); s=np.cross(d,up); s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9; w=np.cross(s,d); ph=rnd.uniform(0,2*math.pi)+np.linspace(0,rnd.uniform(-.5,.5),seg); q=1+fuzz*rnd.uniform(-.6,1)+np.linspace(0,rnd.uniform(-.1,.25),seg)*fuzz*4
        out.append((p+(np.cos(ph)*rs(t)*q)[:,None]*s*flat+(np.sin(ph)*rs(t)*q)[:,None]*w,rnd.uniform(.7,1.35)))
    return out
def smooth(e0,e1,x): t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
# ------------------------------------------------------------------ head
EY=(.305,-.66,.13); ER=.285
def eyeimg(iris,size=1024,pup=.42):
    y,x=np.mgrid[0:size,0:size].astype(F); x=(x+.5)/size*2-1; y=(y+.5)/size*2-1; r=np.hypot(x,y); a=np.arctan2(y,x); im=np.ones((size,size,3),F)*np.array((.93,.92,.92),F); im*=1-.10*smooth(.55,1.,r)[...,None]*np.array((.3,1,1))
    ir=.47; rr=r/ir; rs=np.random.RandomState(3); f=sum(np.sin(a*k+rs.uniform(0,6.28))*rs.uniform(.3,1) for k in rs.randint(18,90,26))/9; c=np.array(lin(iris),F); hi=np.clip(c*3.2+.03,0,1); base=c*(1-smooth(.35,.95,rr))[...,None]*1.0+hi*smooth(.35,.95,rr)[...,None]*.75; base=base*(1+.45*f[...,None]); base*=1+.9*np.clip(-y/ir,-.6,1)[...,None]*smooth(.3,.8,rr)[...,None]
    base=base*(1-.93*smooth(.80,1.0,rr))[...,None]; base=base*(1-smooth(pup+.05,pup-.03,rr))[...,None]+.003; k=(1-smooth(.985,1.03,rr))[...,None]; return np.clip(im*(1-k)+base*k,0,1)
def head(h=.016,skin=(250,196,158),iris=(92,54,28),blink=0.,up=52,lo=34,look=(0,0),mouth=(.17,.07,.0),brow=(0,.0),nose=1.,jaw=1.,par=None,old=True,tilt=5,blush=1.):
    """blink 0..1; up/lo lid opening in degrees; mouth=(half width, half height, corner lift)"""
    g=D.G((-1.12,-1.36,-1.35),(1.12,1.05,1.02),h); eul=D.eul
    d=D.ell(g,(0,.08,.20),(.90,.90,.88)); d=U(d,D.ell(g,(0,-.10,-.30),(.76,.74,.60)),.34); d=U(d,D.ell(g,(0,-.36,-.66),(.34*jaw,.36,.23)),.24); d=U(d,D.cap(g,(0,.10,-.55),(0,.16,-1.5),.38,.42),.22)
    for s in(-1,1):
        d=U(d,D.ell(g,(s*.44,-.52,-.27),(.27,.25,.23)),.20); d=S(d,D.ball(g,(s*EY[0],-.98,EY[2]+.02),.25),.20)                    # cheek, socket
        d=U(d,D.cap(g,(s*.12,-.84,.50),(s*.52,-.64,.47),.10,.08),.16)                                                                # brow ridge
        e=D.ell(g,(s*.93,.06,-.02),(.085,.21,.27),eul(0,0,s*24)); e=S(e,D.ell(g,(s*1.015,-.03,.02),(.07,.13,.18),eul(0,0,s*24)),.05); e=U(e,D.ell(g,(s*.96,-.02,-.12),(.04,.07,.06)),.05); d=U(d,e,.07)
    nz=D.ell(g,(0,-.99,-.12),(.205*nose,.21,.175)); nz=U(nz,D.cap(g,(0,-.74,.26),(0,-.93,-.02),.075,.11),.12); [nz:=U(nz,D.ell(g,(s*.165*nose,-.90,-.17),(.085,.11,.085)),.07) for s in(-1,1)]; [nz:=S(nz,D.ell(g,(s*.09*nose,-.98,-.29),(.045,.06,.05)),.05) for s in(-1,1)]; d=U(d,nz,.09)
    # mouth: soft lips round an opening
    w,hh,cl=mouth; mz=-.54; mx=g.x; bend=cl*(mx/.3)**2; zz=g.z-mz-bend; q=np.sqrt((mx/w)**2+(zz/max(hh,.012))**2+1e-6); q2=(q-1)*min(w,max(hh,.02)*1.6); front=np.clip((-.45-g.y)*4,0,1); lip=np.sqrt(np.maximum(q2,-.05)**2+np.minimum(d+.012,0)**2+np.maximum(d,0)**2*1.0)-.045
    d=np.where(g.y<-.4,U(d,lip,.05),d); d=np.where(g.y<-.35,S(d,I(q2,-(g.y+1.3),.02),.045),d)
    if old:
        for s in(-1,1): d=S(d,D.chain(g,[(s*.24,-1.0,-.20),(s*.40,-.86,-.36),(s*.46,-.74,-.54)],[.016,.020,.008],.02),.05); d=S(d,D.chain(g,[(s*.60,-.60,.16),(s*.74,-.46,.21)],[.010,.004]),.03); d=S(d,D.chain(g,[(s*.60,-.61,.08),(s*.75,-.46,.06)],[.010,.004]),.03)
        for z_ in(.60,): d=S(d,D.chain(g,[(-.36,-.74,z_-.02),(0,-.86,z_),(.36,-.74,z_-.02)],[.006,.012,.006]),.04)
    for s in(-1,1):
        c=(s*EY[0],EY[1],EY[2]); d=S(d,D.ball(g,c,ER+.002),.012); x,y,z=g.x-c[0],g.y-c[1],g.z-c[2]; t=math.radians(tilt*s); zr=z*math.cos(t)-x*math.sin(t)*-1*-1; shell=D.ball(g,c,ER+.034); a=math.radians(up*(1-blink)-6*blink); b=math.radians(lo*(1-blink)+8*blink)
        ul=I(shell,-(zr*math.cos(a)+y*math.sin(a)),.030); ll=I(D.ball(g,c,ER+.026),-(-zr*math.cos(b)+y*math.sin(b)),.028); ll=S(ll,D.ball(g,c,ER+.002),.004); ul=S(ul,D.ball(g,c,ER+.002),.004); d=U(d,ul,.05); d=U(d,ll,.07); d=S(d,D.ball(g,c,ER+.001),0)
    v,f=g.mesh(d); x,y,z=v.T; base=np.array(lin(skin)); red=np.array(lin((236,104,84))); deep=np.array(lin((206,96,78))); G_=lambda c,r:np.exp(-(((v-np.array(c))/r)**2).sum(1)); k=blush*(.55*G_((0,-1.1,-.14),.22)+.50*(G_((.50,-.74,-.24),.24)+G_((-.50,-.74,-.24),.24))+.45*(G_((1.,0,0),.25)+G_((-1.,0,0),.25))); col=base*(1-np.clip(k,0,.8))[:,None]+red*np.clip(k,0,.8)[:,None]
    ql=np.sqrt((x/(w+.03))**2+((z-mz-cl*(x/.3)**2)/(hh+.045))**2); kl=(1-smooth(.85,1.25,ql))*(y<-.5)*.62; col=col*(1-kl)[:,None]+deep*kl[:,None]
    inn=(1-smooth(.75,.98,np.sqrt((x/w)**2+((z-mz-cl*(x/.3)**2)/max(hh,.012))**2)))*smooth(-.86,-.76,y)*(y<-.2); col=col*(1-inn)[:,None]+np.array(lin((92,20,26)))*inn[:,None]
    o=obj('head',v,f,M(rough=.46,sss=.28,srad=(1,.32,.16),sscale=.10,attr=True,bump=('noise',38,.10),coat=.04,var=.03),col,par); lash=[]
    for s in(-1,1):
        c=np.array((s*EY[0],EY[1],EY[2])); bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=64,radius=ER); e=bpy.context.object; me=e.data; im=eyeimg(iris); img=bpy.data.images.new('eye',1024,1024,float_buffer=True); img.colorspace_settings.name='Linear Rec.709'; img.pixels.foreach_set(np.c_[im[::-1].reshape(-1,3),np.ones(1024*1024)].astype(F).ravel()); uv=me.uv_layers.active.data
        for lp in me.loops:
            p=me.vertices[lp.vertex_index].co/ER; r=math.acos(max(-1,min(1,-p.y)))/(math.pi/2); q=math.hypot(p.x,p.z)+1e-9; uv[lp.index].uv=(.5+.5*min(r,1)*p.x/q,.5+.5*min(r,1)*p.z/q)
        for vv in me.vertices:                                       # the clear bulge over the iris
            p=vv.co/ER; r=math.acos(max(-1,min(1,-p.y))); k=max(0,1-(r/.80)**2)**1.5; vv.co*=1+.035*k
        m=M(rough=.10,coat=1.,spec=.6); n=m.node_tree.nodes; t=n.new('ShaderNodeTexImage'); t.image=img; t.extension='EXTEND'; b=next(q for q in n if q.type=='BSDF_PRINCIPLED'); m.node_tree.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Coat Roughness'].default_value=.02; me.materials.clear(); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); e.parent=par; e.location=c; e.rotation_euler=(math.radians(look[1]),0,math.radians(look[0]-s*2))
        a0=math.radians(up*(1-blink)-6*blink)
        P=[]
        for i in range(25):                                          # dark lash line on the edge of the lid
            u=-1+2*i/24; th=u*math.radians(66); r_=ER+.030; t=math.radians(tilt*s); a=a0; p=np.array((r_*math.sin(th),-r_*math.cos(th)*math.cos(a),r_*math.cos(th)*math.sin(a))); zq=p[2]+p[0]*math.sin(t); P.append(c+np.array((p[0],p[1],zq)))
        lash.append((np.array(P),1.))
    strands('lash',lash,.017,M((38,24,24),rough=.6),par); return o
def teeth(par,w=.17,hh=.07,cl=0,z=-.54):
    g=D.G((-.4,-1.0,-.8),(.4,-.3,-.3),.012); d=D.ell(g,(0,-.52,z+hh*.9+.03),(w*1.15,.30,.085)); d=I(d,-(g.z-(z+hh*.18)),.02); x=np.broadcast_to(g.x,np.broadcast_shapes(g.x.shape,g.y.shape,g.z.shape)); d=d+.010*np.exp(-((np.mod(x+.045,.09)-.045)/.007)**2); v,f=g.mesh(d); obj('teeth',v,f,M((250,246,236),rough=.16,sss=.1,coat=.6),None,par)
    d=D.ell(g,(0,-.50,z-hh*1.1),(w*.85,.28,.08)); v,f=g.mesh(d); obj('tongue',v,f,M((226,96,96),rough=.3,sss=.2,coat=.4),None,par)
def bushy(P,Rr,n,m,par,rnd,r=.0085,h=.014,**k):
    a=np.array(P); lo=a.min(0)-.25; hi=a.max(0)+.25; g=D.G(lo,hi,h); from scipy.interpolate import CubicSpline
    kk=np.linspace(0,1,len(P)); cs=CubicSpline(kk,a); t=np.linspace(0,1,14); d=D.chain(g,cs(t),np.interp(t,kk,Rr)*.93,.02); v,f=g.mesh(d); obj('fluff',v,f,m,None,par); strands('hair',tuft(P,Rr,n,rnd,**k),r,m,par)
