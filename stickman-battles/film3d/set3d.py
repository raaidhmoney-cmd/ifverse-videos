import sys, pickle, json, os, time
SHOT=int(sys.argv[1]); SP=int(sys.argv[2]); RES=float(sys.argv[3]); OUT=sys.argv[4]
exec(open('helpers.py').read())
import numpy as np, bmesh
def link(me,loc,rz=0): o=bpy.data.objects.new('o',me); o.location=loc; o.rotation_euler=(0,0,rz); sc.collection.objects.link(o); return o
def box(x,y,z,sx,sy,sz,m,rz=0,bv=.06):
    a,b_,c=sx/2,sy/2,sz/2; me=bpy.data.meshes.new('bx'); me.from_pydata([(-a,-b_,-c),(a,-b_,-c),(a,b_,-c),(-a,b_,-c),(-a,-b_,c),(a,-b_,c),(a,b_,c),(-a,b_,c)],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); me.materials.append(m); o=link(me,(x,y,z),rz); return bev(o,bv) if bv else o
def cyl(x,y,z,r,h,m,v=48,r2=None):
    r2=r if r2 is None else r2; V=[(math.cos(2*math.pi*k/v)*q,math.sin(2*math.pi*k/v)*q,zz) for q,zz in((r,-h/2),(r2,h/2)) for k in range(v)]; Fc=[(k,(k+1)%v,v+(k+1)%v,v+k) for k in range(v)]+[tuple(range(v))[::-1],tuple(range(v,2*v))]; me=bpy.data.meshes.new('cy'); me.from_pydata(V,[],Fc); uv=me.uv_layers.new()
    for p in me.polygons:
        if p.index<v:
            p.use_smooth=True; k=p.index
            for li,(uu,vv) in zip(p.loop_indices,((k/v,0),((k+1)/v,0),((k+1)/v,1),(k/v,1))): uv.data[li].uv=(uu,vv)
    me.materials.append(m); return link(me,(x,y,z))
from mathutils import noise, Matrix
PR=pickle.load(open('prims.pkl','rb')); U=.005; GYP=898.
# ------------------------------------------------------------ materials
def metal(nm,c,rough,coat=0.,bump=.25,wear=.5,met=1.):
    m,n,l,b=newmat(nm); tc=N(n,"ShaderNodeTexCoord"); no=N(n,"ShaderNodeTexNoise"); no.inputs["Scale"].default_value=9; no.inputs["Detail"].default_value=8; l.new(tc.outputs["Object"],no.inputs["Vector"])
    r=N(n,"ShaderNodeMapRange"); r.inputs[1].default_value=.35; r.inputs[2].default_value=.7; r.inputs[3].default_value=max(.03,rough-.08); r.inputs[4].default_value=min(1,rough+.30*wear); l.new(no.outputs["Fac"],r.inputs[0]); l.new(r.outputs[0],b.inputs["Roughness"])
    ra=N(n,"ShaderNodeValToRGB"); ra.color_ramp.elements[0].position=.35; ra.color_ramp.elements[0].color=(*[v*.55 for v in c],1); ra.color_ramp.elements[1].position=.62; ra.color_ramp.elements[1].color=(*c,1); l.new(no.outputs["Fac"],ra.inputs[0]); l.new(ra.outputs[0],b.inputs["Base Color"])
    n2=N(n,"ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=42; n2.inputs["Detail"].default_value=6; l.new(tc.outputs["Object"],n2.inputs["Vector"]); bp=N(n,"ShaderNodeBump"); bp.inputs["Strength"].default_value=bump; bp.inputs["Distance"].default_value=.01; l.new(n2.outputs["Fac"],bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"]); b.inputs["Metallic"].default_value=met; b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.08; return m
def lava(nm,c,sc_,em):
    m=metal(nm,c,.42,0,.6,1.,.85); n=m.node_tree.nodes; l=m.node_tree.links; b=n["Principled BSDF"]; tc=N(n,"ShaderNodeTexCoord"); d=N(n,"ShaderNodeTexNoise"); d.inputs["Scale"].default_value=6; l.new(tc.outputs["Object"],d.inputs["Vector"]); mx=N(n,"ShaderNodeMix",data_type='VECTOR'); mx.inputs[0].default_value=.20; l.new(tc.outputs["Object"],mx.inputs[4]); l.new(d.outputs["Color"],mx.inputs[5])
    v=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); v.inputs["Scale"].default_value=sc_; l.new(mx.outputs[1],v.inputs["Vector"]); r=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); r.inputs[1].default_value=.040; r.inputs[2].default_value=.0; l.new(v.outputs[0],r.inputs[0]); g=N(n,"ShaderNodeTexNoise"); g.inputs["Scale"].default_value=3.2; l.new(tc.outputs["Object"],g.inputs["Vector"]); gr=N(n,"ShaderNodeMapRange"); gr.inputs[1].default_value=.42; gr.inputs[2].default_value=.62; gr.inputs[3].default_value=.05; l.new(g.outputs["Fac"],gr.inputs[0]); mu=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(r.outputs[0],mu.inputs[0]); l.new(gr.outputs[0],mu.inputs[1]); m2=N(n,"ShaderNodeMath",operation='MULTIPLY'); m2.inputs[1].default_value=em; l.new(mu.outputs[0],m2.inputs[0]); b.inputs["Emission Color"].default_value=(1,.20,.02,1); l.new(m2.outputs[0],b.inputs["Emission Strength"])
    bp=N(n,"ShaderNodeBump",invert=True); bp.inputs["Strength"].default_value=.9; bp.inputs["Distance"].default_value=.03; l.new(r.outputs[0],bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"]); return m
def icem(nm,c,sc_,tr=.45,em=0.,rough=.07):
    m,n,l,b=newmat(nm); tc=N(n,"ShaderNodeTexCoord"); v=N(n,"ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=sc_; l.new(tc.outputs["Object"],v.inputs["Vector"]); sb=N(n,"ShaderNodeVectorMath",operation='SUBTRACT'); sb.inputs[1].default_value=(.5,.5,.5); l.new(v.outputs["Color"],sb.inputs[0]); s2=N(n,"ShaderNodeVectorMath",operation='SCALE'); s2.inputs[3].default_value=.75; l.new(sb.outputs[0],s2.inputs[0]); ge=N(n,"ShaderNodeNewGeometry"); ad=N(n,"ShaderNodeVectorMath"); l.new(ge.outputs["Normal"],ad.inputs[0]); l.new(s2.outputs[0],ad.inputs[1]); nn=N(n,"ShaderNodeVectorMath",operation='NORMALIZE'); l.new(ad.outputs[0],nn.inputs[0]); l.new(nn.outputs[0],b.inputs["Normal"])
    e=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); e.inputs["Scale"].default_value=sc_; l.new(tc.outputs["Object"],e.inputs["Vector"]); r=N(n,"ShaderNodeMapRange"); r.inputs[1].default_value=.06; r.inputs[2].default_value=0; l.new(e.outputs[0],r.inputs[0]); mx=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(r.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(*c,1); mx.inputs[7].default_value=(.75,.92,1,1); l.new(mx.outputs[2],b.inputs["Base Color"])
    b.inputs["Roughness"].default_value=rough; b.inputs["IOR"].default_value=1.4; b.inputs["Transmission Weight"].default_value=tr; b.inputs["Coat Weight"].default_value=1; b.inputs["Coat Roughness"].default_value=.03; b.inputs["Metallic"].default_value=.25; b.inputs["Emission Color"].default_value=(.10,.45,1,1); b.inputs["Emission Strength"].default_value=em; return m
def hot(nm):
    m,n,l,b=newmat(nm); tc=N(n,"ShaderNodeTexCoord"); no=N(n,"ShaderNodeTexNoise"); no.inputs["Scale"].default_value=7; no.inputs["Detail"].default_value=8; no.inputs["Distortion"].default_value=1.2; l.new(tc.outputs["Object"],no.inputs["Vector"]); ra=N(n,"ShaderNodeValToRGB"); e=ra.color_ramp.elements; e[0].position=.36; e[0].color=(.35,.02,.0,1); e[1].position=.66; e[1].color=(6.5,3.0,.55,1); q=e.new(.50); q.color=(3.2,.52,.03,1); l.new(no.outputs["Fac"],ra.inputs[0]); l.new(ra.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.5*EK; b.inputs["Base Color"].default_value=(.08,.06,.05,1); b.inputs["Metallic"].default_value=1; b.inputs["Roughness"].default_value=.3; return m
def emi(nm,c,k): m,n,l,b=newmat(nm); b.inputs["Base Color"].default_value=(0,0,0,1); b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=k; return m
EK={1:.8,2:.8,3:1.3}[SHOT]
M=dict(fb=lava('fb',(.045,.038,.036),7.5,13),fa=metal('fa',(.42,.018,.010),.26,.5),fd=metal('fd',(.06,.05,.048),.30),fh=lava('fh',(.09,.065,.055),8,9),ib=icem('ib',(.10,.38,.80),7.5,.20,.03),ia=metal('ia',(.72,.78,.86),.20,0,.15,.3),id=metal('id',(.045,.12,.30),.24,.5),ic=icem('ic',(.30,.66,1.),6,.75,.10,.04),bl=metal('bl',(.75,.76,.80),.14),fbl=hot('fbl'),ibl=icem('ibl',(.20,.58,1.),9,.45,.75*EK,.04),eyef=emi('eyef',(1,.50,.10),11),eyei=emi('eyei',(.25,.75,1),9),gem=icem('gem',(.02,.6,.45),9,.6,.6),gemr=icem('gemr',(.7,.02,.05),9,.6,.6),
 rw=metal('rw',(.40,.022,.014),.28,.5),bw=metal('bw',(.020,.085,.36),.26,.5),rb=metal('rb',(.085,.055,.050),.36),bb=metal('bb',(.055,.08,.15),.34),gold=metal('gold',(.83,.47,.12),.24),plume=flat('plume',(.42,.012,.012),.9),leath=flat('leath',(.07,.035,.02),.75),edge=metal('edge',(.80,.81,.85),.12))
for k,v in (('sr','rb'),('sb','bb'),('sh','edge'),('stone','rb')): M[k]=M[v]
def cloth(nm,c,c2):
    m,n,l,b=newmat(nm); uv=N(n,"ShaderNodeTexCoord"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(uv.outputs["UV"],sp.inputs[0]); 
    a=N(n,"ShaderNodeMath",operation='SUBTRACT'); a.inputs[1].default_value=.5; l.new(sp.outputs[0],a.inputs[0]); ab=N(n,"ShaderNodeMath",operation='ABSOLUTE'); l.new(a.outputs[0],ab.inputs[0]); g=N(n,"ShaderNodeMath",operation='GREATER_THAN'); g.inputs[1].default_value=.445; l.new(ab.outputs[0],g.inputs[0]); g2=N(n,"ShaderNodeMath",operation='GREATER_THAN'); g2.inputs[1].default_value=.95; l.new(sp.outputs[1],g2.inputs[0]); mxx=N(n,"ShaderNodeMath",operation='MAXIMUM'); l.new(g.outputs[0],mxx.inputs[0]); l.new(g2.outputs[0],mxx.inputs[1])
    no=N(n,"ShaderNodeTexNoise"); no.inputs["Scale"].default_value=4; no.inputs["Detail"].default_value=8; l.new(uv.outputs["Object"],no.inputs["Vector"]); ra=N(n,"ShaderNodeValToRGB"); ra.color_ramp.elements[0].position=.3; ra.color_ramp.elements[0].color=(*[v*.45 for v in c],1); ra.color_ramp.elements[1].position=.65; ra.color_ramp.elements[1].color=(*c,1); l.new(no.outputs["Fac"],ra.inputs[0]); mx=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(mxx.outputs[0],mx.inputs[0]); l.new(ra.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*c2,1); l.new(mx.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85; b.inputs["Sheen Weight"].default_value=.4; b.inputs["Transmission Weight"].default_value=.0
    wv=N(n,"ShaderNodeTexWave"); wv.inputs["Scale"].default_value=90; l.new(uv.outputs["UV"],wv.inputs["Vector"]); bp=N(n,"ShaderNodeBump"); bp.inputs["Strength"].default_value=.12; bp.inputs["Distance"].default_value=.004; l.new(wv.outputs["Fac"],bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"]); return m
CR,CI=cloth('capeR',(.42,.012,.010),(.55,.30,.07)),cloth('capeI',(.10,.26,.55),(.72,.80,.90))
# ------------------------------------------------------------ characters: primitives to real meshes
def Q(p): return np.array([p[0],-p[2],-p[1]])*U
def frame_(d): 
    d=d/(np.linalg.norm(d)+1e-9); a=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0]); u=np.cross(d,a); u/=np.linalg.norm(u); return d,u,np.cross(d,u)
def capsule(a,b,ra,rb,seg=20,rings=6):
    a,b=np.array(a,float),np.array(b,float); d,u,v=frame_(b-a if np.linalg.norm(b-a)>1e-6 else np.array([0,0,1.])); V=[];Fc=[]; rows=[]
    for i in range(rings+1): t=-math.pi/2+math.pi/2*i/rings; rows.append((a+d*math.sin(t)*ra,ra*math.cos(t)))
    for i in range(rings+1): t=math.pi/2*i/rings; rows.append((b+d*math.sin(t)*rb,rb*math.cos(t)))
    for c,r in rows:
        for k in range(seg): q=2*math.pi*k/seg; V.append(c+(u*math.cos(q)+v*math.sin(q))*max(r,1e-5))
    for i in range(len(rows)-1):
        for k in range(seg): k2=(k+1)%seg; Fc.append((i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k))
    return V,Fc
def boxm(c,Rm,h,bv):
    V=[];n=3; b=min(bv,min(h)*.45); S=[]
    for sx in(-1,1):
        for sy in(-1,1):
            for sz in(-1,1):
                V+= [np.array([sx*(h[0]-b),sy*(h[1]-b),sz*h[2]]),np.array([sx*(h[0]-b),sy*h[1],sz*(h[2]-b)]),np.array([sx*h[0],sy*(h[1]-b),sz*(h[2]-b)])]
    return [c+Rm.T@v for v in V],None
def blade(c,Rm,w,L,th,tip):
    V=[];Fc=[]; ys=[-L,-L*.4,L*.2,L-tip*.98,L-tip*.6,L-tip*.3,L] if tip<2*L*.95 else [-L,-L*.6,-L*.2,L*.2,L*.6,L]
    for y in ys: k=max(.02,min(1,(L-y)/tip)); V+=[np.array([-w*k,y,0]),np.array([0,y,-th*k]),np.array([w*k,y,0]),np.array([0,y,th*k])]
    for i in range(len(ys)-1):
        for k in range(4): k2=(k+1)%4; Fc.append((i*4+k,i*4+k2,i*4+4+k2,i*4+4+k))
    Fc+=[(0,1,2,3),tuple(len(V)-4+k for k in range(4))]; return [c+Rm.T@v for v in V],Fc
BODY={'fb','ib','rb','bb'}
def build(nm,d,x0,hi=True):
    """returns list of objects centred at x0 (rig px) with feet at 0"""
    G={}; ob=[]
    for t,mt,p in d['prims']:
        g=G.setdefault(mt,bmesh.new())
        if t==0:
            V,Fc=capsule(p[1:4],p[4:7],p[7],p[8],24 if hi else 12,7 if hi else 4)
        else:
            c=np.array(p[1:4]); Rm=np.array(p[4:13]).reshape(3,3); D=p[13:]
            if t==2: V,Fc=boxm(c,Rm,D[:3],D[3])
            elif t==3:   # disc
                V,Fc=[],[]; sg=6
                for z in(-D[1],D[1]):
                    for k in range(sg*4): q=2*math.pi*k/(sg*4); V.append(c+Rm.T@np.array([math.cos(q)*D[0]*1.08,math.sin(q)*D[0]*1.08,z]))
                n_=sg*4; Fc=[(k,(k+1)%n_,n_+(k+1)%n_,n_+k) for k in range(n_)]+[tuple(range(n_)),tuple(range(n_,2*n_))]
            elif t==4: V,Fc=blade(c,Rm,D[0],D[1],D[2],D[3])
            else: continue
        vs=[g.verts.new(Q((v[0]-x0,v[1]-GYP,v[2]))) for v in V]
        if Fc is None: bmesh.ops.convex_hull(g,input=vs)
        else:
            for f in Fc:
                try: g.faces.new([vs[i] for i in f])
                except ValueError: pass
    for mt,g in G.items():
        bmesh.ops.recalc_face_normals(g,faces=g.faces); me=bpy.data.meshes.new(nm+mt); g.to_mesh(me); g.free(); me.materials.append(M[mt]); o=bpy.data.objects.new(nm+mt,me); sc.collection.objects.link(o); ob.append(o)
        if hi and mt in BODY:
            r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.011; s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=9
            for p in me.polygons: p.use_smooth=True
            r.use_smooth_shade=True
        else:
            for p in me.polygons: p.use_smooth=mt not in('ic','ibl','edge','bl','fbl')
            if hi and mt not in('ic','ibl','bl','fbl','edge','eyef','eyei'): bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_auto_smooth(angle=.7); o.select_set(False)
    if d['cape'] is not None:
        g=np.array(d['cape'],float); h,w=g.shape[:2]; V=[Q((g[j,i,0]-x0,g[j,i,1]-GYP,g[j,i,2]*1.6)) for j in range(h) for i in range(w)]; me=bpy.data.meshes.new('cape'); me.from_pydata([tuple(v) for v in V],[],[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(h-1) for i in range(w-1)]); uv=me.uv_layers.new()
        for lp in me.loops: j,i=divmod(lp.vertex_index,w); uv.data[lp.index].uv=(i/(w-1),j/(h-1))
        me.materials.append(CR if d['s']>0 else CI); o=bpy.data.objects.new('cape',me); sc.collection.objects.link(o); s=o.modifiers.new('ss','SUBSURF'); s.levels=s.render_levels=3 if hi else 1; so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.012; [setattr(p,'use_smooth',True) for p in me.polygons]
        tx=bpy.data.textures.get('wr') or bpy.data.textures.new('wr','CLOUDS'); tx.noise_scale=.28; dp=o.modifiers.new('d','DISPLACE'); dp.texture=tx; dp.strength=.07; dp.mid_level=.5; ob.append(o)
    if not hi:   # bake, so every soldier is a true instance
        bpy.context.view_layer.update(); dg_=bpy.context.evaluated_depsgraph_get()
        for o in ob:
            if len(o.modifiers): me=bpy.data.meshes.new_from_object(o.evaluated_get(dg_)); o.modifiers.clear(); o.data=me
    return ob
def place(ob,loc,yaw=0.,s=1.,link=False):
    e=bpy.data.objects.new('e',None); sc.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,yaw); e.scale=(s,s,s)
    for o in ob:
        if link: o2=o.copy(); sc.collection.objects.link(o2); o2.parent=e; o2.hide_render=False
        else: o.parent=e
    return e
def tipw(d,x0,loc,yaw,s,which): p=d[which]; v=Vector(Q((p[0]-x0,p[1]-GYP,40))); v.rotate(Matrix.Rotation(yaw,3,'Z')); return Vector(loc)+v*s
# ------------------------------------------------------------ the place: canyon, dry river, bridge, two castles
def mid(y): return 0 if y<9 else 7*math.sin((y-9)*.028)*min(1,(y-9)/40)
def wid(y): k=max(0,min(1,(y-3.5)/6)); k=k*k*(3-2*k); return 7.6-3.3*k+.7*noise.noise((y*.13,2.2,0))+max(0,y-16)*.05
def ground(x,y):
    n=noise.multi_fractal((x*.05,y*.05,1),1,2.1,5); xx=x-mid(y); w=wid(y)+.6*noise.noise((x*.4,y*.4,5))+.35*noise.noise((x*1.3,y*1.3,7)); t=(abs(xx)-w)/1.5; t=max(0,min(1,t)); t=t*t*(3-2*t); st=.35*math.floor(t*5)/5+.65*t
    top=.10*n+max(0,abs(xx)-26)*.03*(1+n); bed=-6+.12*n+.5*max(0,abs(xx)/w-.6)**2; return bed*(1-st)+top*st+(.30*noise.noise((x*.9,y*.9,9)) if .05<t<.95 else 0)
gx=[math.copysign(abs(u)**1.9*105,u) for u in np.linspace(-1,1,521)]; gy=[-24+260*(v**1.75) for v in np.linspace(0,1,430)]
V=[(x,y,ground(x,y)) for y in gy for x in gx]; nw=len(gx); me=bpy.data.meshes.new('g'); me.from_pydata(V,[],[(j*nw+i,j*nw+i+1,(j+1)*nw+i+1,(j+1)*nw+i) for j in range(len(gy)-1) for i in range(nw-1)]); [setattr(p,'use_smooth',True) for p in me.polygons]; go=bpy.data.objects.new('g',me); sc.collection.objects.link(go)
m,n,l,b=newmat("ground"); g=N(n,"ShaderNodeNewGeometry"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],sp.inputs[0]); sn=N(n,"ShaderNodeSeparateXYZ"); l.new(g.outputs["Normal"],sn.inputs[0])
def noi(s,dt=8,r=.55): q=N(n,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=s; q.inputs["Detail"].default_value=dt; q.inputs["Roughness"].default_value=r; l.new(g.outputs["Position"],q.inputs["Vector"]); return q.outputs["Fac"]
def rmp(f,a,ca,b_,cb): q=N(n,"ShaderNodeValToRGB"); e=q.color_ramp.elements; e[0].position=a; e[0].color=(*ca,1); e[1].position=b_; e[1].color=(*cb,1); l.new(f,q.inputs[0]); return q.outputs[0]
def mr(f,a,b_): q=N(n,"ShaderNodeMapRange"); q.inputs[1].default_value=a; q.inputs[2].default_value=b_; l.new(f,q.inputs[0]); return q.outputs[0]
def mixc(f,a,b_): q=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(f,q.inputs[0]); l.new(a,q.inputs[6]); l.new(b_,q.inputs[7]); return q.outputs[2]
def mixf_(f,a,b_): q=N(n,"ShaderNodeMix",data_type='FLOAT'); l.new(f,q.inputs[0]); l.new(a,q.inputs[2]); l.new(b_,q.inputs[3]); return q.outputs[0]
sand=rmp(noi(.4,10),.3,(.36,.235,.135),.7,(.62,.45,.28)); 
sv=N(n,"ShaderNodeMapping"); sv.inputs["Scale"].default_value=(.25,.25,2.2); l.new(g.outputs["Position"],sv.inputs[0]); ns=N(n,"ShaderNodeTexNoise"); ns.inputs["Scale"].default_value=1.; ns.inputs["Detail"].default_value=10; l.new(sv.outputs[0],ns.inputs["Vector"]); cliff=rmp(ns.outputs["Fac"],.32,(.12,.065,.040),.68,(.42,.255,.155))
vo=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); vo.inputs["Scale"].default_value=1.15; l.new(g.outputs["Position"],vo.inputs["Vector"]); ck=mr(vo.outputs[0],.0,.055); mud=mixc(ck,rmp(noi(1),.4,(.035,.022,.015),.6,(.05,.03,.02)),rmp(noi(.7,9),.3,(.23,.155,.10),.7,(.44,.32,.215)))
fb_=mr(sp.outputs[2],-4.9,-5.45); fs=mr(sn.outputs[2],.93,.74); c1=mixc(fs,sand,cliff); l.new(mixc(fb_,c1,mud),b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.95
h1=mixf_(fs,noi(3,12,.62),ns.outputs["Fac"]); mu=N(n,"ShaderNodeMath",operation='MULTIPLY'); mu.inputs[1].default_value=.9; l.new(ck,mu.inputs[0]); hh=mixf_(fb_,h1,mu.outputs[0]); bp=N(n,"ShaderNodeBump"); bp.inputs["Strength"].default_value=.8; bp.inputs["Distance"].default_value=.22; l.new(hh,bp.inputs["Height"]); l.new(bp.outputs[0],b.inputs["Normal"]); go.data.materials.append(m)
rock,nn,ll,bb=newmat("rock"); bb.inputs["Base Color"].default_value=(.27,.175,.115,1); bb.inputs["Roughness"].default_value=1; tn=N(nn,"ShaderNodeTexNoise"); tn.inputs["Scale"].default_value=2.4; tn.inputs["Detail"].default_value=12; bq=N(nn,"ShaderNodeBump"); bq.inputs["Strength"].default_value=.9; bq.inputs["Distance"].default_value=.2; ll.new(tn.outputs["Fac"],bq.inputs["Height"]); ll.new(bq.outputs[0],bb.inputs["Normal"])
# mountains
bpy.ops.mesh.primitive_grid_add(x_subdivisions=360,y_subdivisions=90,size=1,location=(0,560,-6)); mt=bpy.context.object; mt.scale=(1500,420,1); bpy.ops.object.transform_apply(scale=True,location=False); mt.data.materials.append(rock)
for v in mt.data.vertices: f=1-abs(v.co.y)/210; p=(v.co.x*.0055,v.co.y*.0055,3); v.co.z=max(0,f)*165*(noise.ridged_multi_fractal(p,1,2.1,6,1,2)*.42)*(.35+.85*min(1,abs(v.co.x)/300))
for p in mt.data.polygons: p.use_smooth=True
# boulders on the cliff edge and in the bed
for i in range(120):
    y=random.uniform(-12,60); sd=random.choice([-1,1]); bed=random.random()<.45; x=mid(y)+(random.uniform(-6,6) if bed else sd*(wid(y)+random.uniform(1.6,9)))
    if not bed and abs(y)<3.6 and abs(x)<10.5: continue
    s_=random.uniform(.10,.55)*(1.3 if bed else 1); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=s_,location=(x,y,ground(x,y)+s_*.2)); o=bpy.context.object; o.data.materials.append(rock); q=random.random()*50
    for v in o.data.vertices: v.co*=1+.42*noise.noise(v.co*1.5/s_+Vector((q,0,0)))
# bridge
HL,BW=10.2,2.35; Vv=[];Ff=[]; ns_=90
for i in range(ns_+1):
    x=-HL+2*HL*i/ns_; a=max(0,1-(x/6.6)**2); lo=-1.15-(1-math.sqrt(a))*4.3 if a>0 else -5.6
    if abs(x)>=6.6: lo=-6.4
    for y in(-BW,BW): Vv+=[(x,y,.0),(x,y,lo)]
for i in range(ns_):
    q=i*4; Ff+=[(q,q+4,q+6,q+2),(q+1,q+3,q+7,q+5),(q,q+1,q+5,q+4),(q+2,q+6,q+7,q+3)]
me=bpy.data.meshes.new('br'); me.from_pydata(Vv,[],Ff); bo=bpy.data.objects.new('br',me); sc.collection.objects.link(bo); BS=stone('bridge',(.46,.36,.27),(.32,.25,.19),(.12,.09,.07)); BS.node_tree.nodes['Brick Texture'].inputs['Scale'].default_value=2.1; me.materials.append(BS)
for i in range(40):
    a=math.pi*(i+.5)/40; x=-6.6*math.cos(a); z=-5.45+4.3*math.sin(a)*1.0; an=math.atan2(6.6*math.sin(a),4.3*math.cos(a)); 
    for y in(-BW-.04,BW+.04): o=box(x*1.03,y,z+.18,.44,.16,.62,BS,0,.03); o.rotation_euler=(0,-(math.atan2(4.3*math.cos(a),6.6*math.sin(a))),0)
SL,n,l,b=newmat("slab"); g=N(n,"ShaderNodeNewGeometry"); oi=N(n,"ShaderNodeObjectInfo"); q1=N(n,"ShaderNodeTexNoise"); q1.inputs["Scale"].default_value=2.2; q1.inputs["Detail"].default_value=12; q1.inputs["Roughness"].default_value=.65; l.new(g.outputs["Position"],q1.inputs["Vector"]); r1=N(n,"ShaderNodeValToRGB"); r1.color_ramp.elements[0].position=.30; r1.color_ramp.elements[0].color=(.17,.125,.09,1); r1.color_ramp.elements[1].position=.70; r1.color_ramp.elements[1].color=(.50,.39,.29,1); l.new(q1.outputs["Fac"],r1.inputs[0]); hs=N(n,"ShaderNodeHueSaturation"); vr_=N(n,"ShaderNodeMapRange"); vr_.inputs[3].default_value=.72; vr_.inputs[4].default_value=1.18; l.new(oi.outputs["Random"],vr_.inputs[0]); l.new(vr_.outputs[0],hs.inputs["Value"]); l.new(r1.outputs[0],hs.inputs["Color"]); l.new(hs.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.85
q2=N(n,"ShaderNodeTexNoise"); q2.inputs["Scale"].default_value=11; q2.inputs["Detail"].default_value=12; q2.inputs["Roughness"].default_value=.7; l.new(g.outputs["Position"],q2.inputs["Vector"]); vk=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); vk.inputs["Scale"].default_value=.9; l.new(g.outputs["Position"],vk.inputs["Vector"]); ek=N(n,"ShaderNodeMapRange"); ek.inputs[2].default_value=.012; l.new(vk.outputs[0],ek.inputs[0]); ma=N(n,"ShaderNodeMath",operation='MULTIPLY_ADD'); ma.inputs[1].default_value=.8; l.new(ek.outputs[0],ma.inputs[0]); l.new(q2.outputs["Fac"],ma.inputs[2]); bp2=N(n,"ShaderNodeBump"); bp2.inputs["Strength"].default_value=.55; bp2.inputs["Distance"].default_value=.035; l.new(ma.outputs[0],bp2.inputs["Height"]); l.new(bp2.outputs[0],b.inputs["Normal"])
for sy in(-1,1):
    for i in range(22):
        x=-HL+.5+(2*HL-1)*i/21; box(x,sy*(BW-.02),.14+random.uniform(-.02,.02),.90,.42,.30,SL,random.uniform(-.02,.02),.04)
    for i in(-3,-2,-1,0,1,2,3):
        if (sy<0 and abs(i)<2) or (i==0): continue
        x=i*3.05; box(x,sy*BW,.58,.52,.52,1.1,BS,0,.05); box(x,sy*BW,1.17,.68,.68,.16,SL,0,.04); cyl(x,sy*BW,1.34,.20,.22,dark,16,.27)
# deck paving
y=-BW+.36
while y<BW-.3:
    d_=random.uniform(.46,.66); x=-HL-random.uniform(0,.5)
    while x<HL:
        w_=random.uniform(.62,1.25); box(x+w_/2,y+d_/2,.0+random.uniform(-.008,.012),w_-.022,d_-.022,.09,SL,random.uniform(-.006,.006),.018); x+=w_
    y+=d_
castle(-47,92,False,.95); castle(47,92,True,.95)
pt=flat("trunk",(.20,.11,.055),.9); lf=flat("leaf",(.055,.15,.028),.6)
def palm(x,y,h):
    z0=ground(x,y)
    tv=[];tf=[]
    for i in range(46):
        t=i/45; rr_=(.21-.10*t)*(1+.13*(i%2)); cx_=x+math.sin(t*8.5*.14)*.8; tv+=[(cx_+math.cos(k*.5236)*rr_,y+math.sin(k*.5236)*rr_,z0-.2+(h+.25)*t) for k in range(12)]
    tf=[(i*12+k,i*12+(k+1)%12,(i+1)*12+(k+1)%12,(i+1)*12+k) for i in range(45) for k in range(12)]; me=bpy.data.meshes.new('tr'); me.from_pydata(tv,[],tf); me.materials.append(pt); link(me,(0,0,0))
    tx=x+math.sin(8.5*.14)*.8
    for k in range(15):
        a=k/15*6.283+random.uniform(-.1,.1); L=random.uniform(2.3,3.1); vs=[];fs=[]
        for s_ in(-1,1):
            for i in range(15):
                t=i/14; r=L*t; z=z0+h+.8*math.sin(t*2.6)-1.7*t*t; r2=min(L,r+.34); w=.52*math.sin(math.pi*min(1,t*.93+.07))+.02; q=len(vs); vs+=[(tx+math.cos(a)*r,y+math.sin(a)*r,z),(tx+math.cos(a)*(r+.09),y+math.sin(a)*(r+.09),z),(tx+math.cos(a)*r2-math.sin(a)*w*s_,y+math.sin(a)*r2+math.cos(a)*w*s_,z-.24)]; fs.append((q,q+1,q+2))
        me=bpy.data.meshes.new("l"); me.from_pydata(vs,[],fs); o=bpy.data.objects.new("l",me); me.materials.append(lf); sc.collection.objects.link(o)
for x,y,h in((-13,19,5.5),(-15,22,6.5),(-19,17,6),(14,20,6),(17,24,6.8),(21,18,5.6),(-26,26,7),(28,28,7),(-12,30,6),(13,32,6)): palm(x,y,h)
# ------------------------------------------------------------ armies: the same people in every shot
AR={k:build('s_'+k,PR[k],PR[k]['x'],False) for k in('axe','spear','hammer','archer','twin','shield')}; AB={}
if SHOT==3: AB={k:build('c_'+k,PR[k],PR[k]['x'],False) for k in PR if k.startswith('b_')}
for d in list(AR.values())+list(AB.values()):
    for o in d: o.hide_render=True
def army(side):
    ks=('spear','axe','hammer') if side<0 else ('shield','twin','archer'); r=random.Random(11 if side<0 else 23)
    for row in range(17):
        for c in range(8):
            y=-4.6+row*1.35+r.uniform(-.15,.15); x=side*(wid(y)+1.55+c*1.20+(row%2)*.5+r.uniform(-.14,.14)); x0=x+mid(y); gz=[ground(x0+a_,y+b_) for a_ in(-.45,0,.45) for b_ in(-.3,.3)]
            if min(gz)<-.32 or max(gz)-min(gz)>.35: continue
            place(AR[ks[(row+c)%3]],(x0,y,min(gz)-.01),(-side if 0 else 0)+r.uniform(-.10,.10)+(-.12 if side<0 else .12),r.uniform(.70,.78),True)
def flagpole(x,y,h,m,s):
    z0=ground(x,y); cyl(x,y,z0+h/2,.045,h,wood,10); cyl(x,y,z0+h+.12,.02,.34,gold,8,.09); vs=[];fs=[]
    for j in range(13):
        for i in range(19): u=i/18; v=j/12; vs.append((x+s*u*2.0*(1),y+.22*math.sin(u*7+v*1.5+x)*u,z0+h-.1-v*1.15-.25*u*u+.10*math.sin(u*6+x)*u-(0 if abs(v-.5)*2>1-0 else 0)))
    for j in range(12):
        for i in range(18): q=j*19+i; fs.append((q,q+1,q+20,q+19))
    me=bpy.data.meshes.new('f'); me.from_pydata(vs,[],fs); me.materials.append(m); me.materials.append(gold); [setattr(p,'use_smooth',True) for p in me.polygons]
    for p in me.polygons:
        k=p.index; i=k%18; j=k//18
        if j in(0,11) or (abs(i-7.5)/3.4+abs(j-5.5)/3.4<1 and abs(i-7.5)/1.9+abs(j-5.5)/1.9>1): p.material_index=1
    o=bpy.data.objects.new('f',me); sc.collection.objects.link(o); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=.01
if SHOT in(1,2): army(-1); army(1)
for i in range(6): flagpole(-10.9-i*1.9,-2.6+i*1.9,4.0+.2*(i%2),redc,1); flagpole(10.9+i*1.9,-2.6+i*1.9,4.0+.2*(i%2),bluec,1)
if SHOT==3:   # each army keeps to its own side and can only come across the bridge, running behind its king
    r=random.Random(5); RN={-1:('b_spear_r','b_axe_r','b_hammer_r'),1:('b_shield_r','b_twin_r','b_shield_r')}
    army(-1); army(1)
    for sd in(-1,1):
        n_=0
        for c_ in range(11):
            for ln,y0 in enumerate((1.75,.92,.10,-.85)):
                x=2.35+c_*1.12+(ln%2)*.55+(0,.15,1.0,2.1)[ln]+r.uniform(-.12,.12)
                if x>13.5: continue
                kk=RN[sd][(c_+ln)%3]; n_+=1; y=y0+r.uniform(-.10,.10)+(max(0,x-10)*.25*(1 if ln<2 else -1)); place(AB[kk],(sd*x,y,.035 if x<10.2 else ground(sd*x,y)-.02),r.uniform(-.10,.10),r.uniform(.72,.78),True)
# ------------------------------------------------------------ the kings and the camera
info={}
def king(key,x,y,yaw,s,z=.035):
    d=PR[key]; ob=build('k_'+key,d,d['x'],True); place(ob,(x,y,z),yaw,s); info['fire' if d['s']>0 else 'ice']=[tuple(tipw(d,d['x'],(x,y,z),yaw,s,w)) for w in('base','tip')]
if SHOT==1: king('fk',-1.55,0,-.10,.98); king('ik',1.55,0,.10,.98); CAM=dict(loc=(.70,-7.1,1.95),at=(.05,6,2.05),lens=24,f=5.6,foc=7.7)
if SHOT==2: king('fk',-.80,0,-.30,.98); king('ik',.80,0,.30,.98); CAM=dict(loc=(.22,-4.35,1.78),at=(0,0,2.06),lens=45,f=2.0,foc=4.1)
if SHOT==3:
    d1,d2=PR['d56_fk'],PR['d56_ik']; cx=(d1['x']+d2['x'])/2; 
    for key in('d56_fk','d56_ik'): d=PR[key]; d['x']=cx; king(key,0,0,-.10,.98,.035)
    CAM=dict(loc=(.55,-6.0,1.50),at=(0,0,1.72),lens=30,f=3.2,foc=5.9)
info['cam']=CAM
# light: low warm sun behind and to the side, clear blue sky
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; sky=n.new("ShaderNodeTexSky")
try: sky.sky_type='MULTIPLE_SCATTERING'
except Exception: sky.sky_type='NISHITA'
EL,AZ={1:(21,-118),2:(17,-62),3:(15,-58)}[SHOT]; EL,AZ=math.radians(EL),math.radians(AZ); sdv=Vector((math.sin(AZ)*math.cos(EL),math.cos(AZ)*math.cos(EL),math.sin(EL))); sky.sun_elevation=EL; sky.sun_rotation=AZ; sky.sun_disc=False
tc=N(n,"ShaderNodeTexCoord"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"],sp.inputs[0]); ad=N(n,"ShaderNodeMath"); ad.inputs[1].default_value=.16; l.new(sp.outputs[2],ad.inputs[0]); dv=[]
for i in(0,1): q=N(n,"ShaderNodeMath",operation='DIVIDE'); l.new(sp.outputs[i],q.inputs[0]); l.new(ad.outputs[0],q.inputs[1]); dv.append(q)
cb=N(n,"ShaderNodeCombineXYZ"); l.new(dv[0].outputs[0],cb.inputs[0]); l.new(dv[1].outputs[0],cb.inputs[1]); cb.inputs[2].default_value={1:1.3,2:1.3,3:4.}[SHOT]; cn=N(n,"ShaderNodeTexNoise"); cn.inputs["Scale"].default_value=1.05; cn.inputs["Detail"].default_value=12; cn.inputs["Roughness"].default_value=.60; cn.inputs["Distortion"].default_value=.35; l.new(cb.outputs[0],cn.inputs["Vector"])
cr=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); cr.inputs[1].default_value={1:.44,2:.44,3:.40}[SHOT]; cr.inputs[2].default_value=.68; cr.inputs[4].default_value=.92; l.new(cn.outputs["Fac"],cr.inputs[0]); hz=N(n,"ShaderNodeMapRange"); hz.inputs[1].default_value=.0; hz.inputs[2].default_value=.10; l.new(sp.outputs[2],hz.inputs[0]); mm=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(cr.outputs[0],mm.inputs[0]); l.new(hz.outputs[0],mm.inputs[1])
sh=N(n,"ShaderNodeValToRGB"); sh.color_ramp.elements[0].position=.55; sh.color_ramp.elements[0].color=(5.2,4.1,3.1,1); sh.color_ramp.elements[1].position=.80; sh.color_ramp.elements[1].color=(1.7,1.65,1.9,1); l.new(cn.outputs["Fac"],sh.inputs[0]); mx=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(mm.outputs[0],mx.inputs[0]); l.new(sky.outputs[0],mx.inputs[6]); l.new(sh.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],n["Background"].inputs[0]); n["Background"].inputs[1].default_value=.135
bpy.ops.object.light_add(type='SUN'); L=bpy.context.object; L.rotation_euler=(-sdv).to_track_quat('-Z','Y').to_euler(); L.data.energy=8.2; L.data.angle=.012; L.data.color=(1,.64,.34)
def pl(p,c,e,r=.25): bpy.ops.object.light_add(type='POINT',location=p); q=bpy.context.object; q.data.energy=e; q.data.color=c; q.data.shadow_soft_size=r
# a big soft bounce from the camera side, as a film crew would set
bpy.ops.object.light_add(type='AREA',location=(CAM['loc'][0]-3.5,CAM['loc'][1]-.5,5.2)); q=bpy.context.object; q.data.size=4.5; q.data.energy={1:160,2:130,3:200}[SHOT]; q.data.color=(1,.90,.80); q.rotation_euler=(Vector((0,0,1.4))-q.location).to_track_quat('-Z','Y').to_euler()
for k,c in(('fire',(1,.33,.06)),('ice',(.18,.52,1))):
    a,b_=[Vector(v) for v in info[k]]
    for u in(.3,.8): pl(a.lerp(b_,u)+Vector((0,-.12,0)),c,{1:26,2:20,3:22}[SHOT],.12)
if SHOT==3: hp=(Vector(info['fire'][0]).lerp(Vector(info['fire'][1]),.5)+Vector(info['ice'][0]).lerp(Vector(info['ice'][1]),.5))/2; pl(hp+Vector((0,-.35,0)),(1,.72,.45),110,.2); info['hit']=tuple(hp)
bpy.ops.object.camera_add(location=CAM['loc']); c=bpy.context.object; c.data.lens=CAM['lens']; c.rotation_euler=(Vector(CAM['at'])-c.location).to_track_quat('-Z','Y').to_euler(); sc.camera=c; c.data.dof.use_dof=True; c.data.dof.focus_distance=CAM['foc']; c.data.dof.aperture_fstop=CAM['f']; c.data.clip_end=3000
r=sc.render; r.engine='CYCLES'; sc.cycles.use_denoising=True; sc.cycles.samples=SP; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.max_bounces=6; sc.cycles.transmission_bounces=5; sc.cycles.sample_clamp_indirect=6; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1920*RES),int(1080*RES); r.resolution_percentage=100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.filepath=OUT+'.exr'
bpy.context.view_layer.update()
def P2(v): q=w2c(sc,c,Vector(v)); return (q.x*1920,(1-q.y)*1080,q.z)
info['sun']=P2(c.location+sdv*4000); 
for k in('fire','ice'): info[k+'2']=[P2(v) for v in info[k]]
if SHOT==3: info['hit2']=P2(info['hit'])
info['kings']=[P2((x,0,z)) for x in(-1.5,1.5) for z in(0,1,2.5)]; json.dump(info,open(OUT+'.json','w')); t0=time.time(); DO=len(sys.argv)<6
def rd(path): im=bpy.data.images.load(path); W_,H_=im.size; a=np.empty(W_*H_*4,np.float32); im.pixels.foreach_get(a); return a.reshape(H_,W_,4)[::-1].copy()
r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'
if DO: r.filepath=OUT+'.exr'; bpy.ops.render.render(write_still=True); print('RENDER',time.time()-t0); np.save(OUT+'.npy',rd(OUT+'.exr')[...,:3])
m=bpy.data.materials.new('z'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); cd=n.new('ShaderNodeCameraData'); e=n.new('ShaderNodeEmission'); mo=n.new('ShaderNodeOutputMaterial'); ml=n.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.01; l.new(cd.outputs['View Z Depth'],ml.inputs[0]); l.new(ml.outputs[0],e.inputs['Strength']); l.new(e.outputs[0],mo.inputs['Surface'])
bpy.context.view_layer.material_override=m; w.node_tree.nodes['Background'].inputs[1].default_value=0; [setattr(o,'hide_render',True) for o in sc.objects if o.type=='LIGHT']; r.film_transparent=True; sc.cycles.samples=1; sc.cycles.use_adaptive_sampling=False; sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; sc.cycles.filter_width=.01; c.data.dof.use_dof=False; r.filepath=OUT+'_z.exr'; bpy.ops.render.render(write_still=True); a=rd(OUT+'_z.exr'); np.save(OUT+'_d.npy',np.where(a[...,3]<.5,9999,a[...,0]*100).astype(np.float32)); print('DEPTH ok',np.percentile(a[...,0]*100,[1,10,50,90]))
