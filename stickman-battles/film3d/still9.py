import sys; SHOT9=sys.argv[1]; SPP=int(sys.argv[2]); RSC=float(sys.argv[3]); _O=sys.argv[4]
src=open('/home/claude/studio/usb2/f3/set3d.py').read(); sys.argv=['x','3','8','.5','zz']; exec(src[:src.index("# ------------------------------------------------------------ the place")].replace('voxel_size=.011','voxel_size=.0075')); OUT=_O
sys.path.insert(0,'/home/claude/studio/usb2/f3'); import heroes as Hr; os.chdir('/home/claude/studio/usb2/f3'); rnd=random.Random(5); info={}
a0=open('arena.py').read(); exec(a0[a0.index("def nodes(nm)"):a0.index("FLOOR=rock(")]); ROCK=rock('rk',(.010,.010,.012),(.040,.036,.037),1.6,None,False,False)
def pv(x,h,le,n_,f_,fn,ff,hd): return [x,h,le,*n_,*f_,fn[0],fn[1],ff[0],ff[1],.5,hd,.5]
if SHOT9=='G':    # the fist is caught and starts to freeze
    A=Hr.make(True,pv(0,214,.34,(168,8),(-46,-30),(96,0),(-140,0),-.04),(1,.05)); B=Hr.make(False,pv(338,226,.02,(134,6),(-66,-34),(268,0),(452,0),-.02),(.95,.15)); CAMT,CAMD,AZ_,EL_=(.80,0,1.60),4.75,-12,2
if SHOT9=='K':    # the flying kick, the frozen arm bursts
    A=Hr.make(True,pv(0,206,-.56,(120,96),(40,120),(70,0),(-80,30),-.45),(-.75,-.25)); B=Hr.make(False,pv(228,342,-.42,(-56,74),(66,30),(-24,302),(250,250),.42),(1.,-.2)); CAMT,CAMD,AZ_,EL_=(.24,0,1.55),5.15,-14,-5
SC=1.; mw=lambda d,p,z=40:Vector(Q((p[0],p[1]-GYP,z)))
for d in(A,B):
    ob=build('h',d,0.,True)
    for g_ in d['strips']: ob+=build('c',dict(d,prims=[],cape=g_),0.,True)
    for o in ob: pass
JA,JB=A['J'],B['J']; w_=mw(A,JA['wN'],34); e_=mw(A,JA['eN'],42); info['wr'],info['el']=tuple(w_),tuple(e_); info['hA'],info['hB']=tuple(mw(A,A['head'],0)),tuple(mw(B,B['head'],0)); info['bB']=tuple(mw(B,B['back'],-22)); info['bA']=tuple(mw(A,A['back'],-22)); info['aN']=tuple(mw(B,JB['aN'],28))
AV=[];AF=[]
def spike(c,d,w_,L):
    d=Vector(d).normalized(); Rm=np.array(d.to_track_quat('Y','Z').to_matrix()).T; V,Fc=blade(np.array(c)+np.array(d)*L*.5,Rm,w_,L*.5,w_*.8,L*.8); q=len(AV); AV.extend(V); AF.extend([tuple(v+q for v in f) for f in Fc])
if SHOT9=='G':
    ax=(e_-w_).normalized()                                                                                              # ice creeps from the caught fist up to the elbow
    V,Fc=capsule(np.array(w_)-np.array(ax)*.10,np.array(e_)+np.array(ax)*.05,.098,.085,28,8); o=meshob(V,Fc,M['ibl'],smooth=False)
    for v in o.data.vertices: v.co+=Vector((noise.noise(v.co*16),noise.noise(v.co*16+Vector((9,0,0))),noise.noise(v.co*16+Vector((0,9,0)))))*.030
    for i in range(70):
        u=rnd.random()**1.3; c=w_.lerp(e_+(e_-w_)*.35,u); a=rnd.uniform(0,6.28); n1=ax.cross(Vector((0,1,0))).normalized(); n2=ax.cross(n1); d=(n1*math.cos(a)+n2*math.sin(a)+ax*rnd.uniform(.2,.9)).normalized(); L=rnd.uniform(.07,.24)*(1-.45*u); spike(c+d*.05,d,L*.17,L)
    for i in range(18): c=mw(B,JB['wF'],-24)+Vector((rnd.uniform(-.04,.04),rnd.uniform(-.04,.04),0)); spike(c,(-1+rnd.uniform(-.25,.25),rnd.uniform(-.25,.25),rnd.uniform(-.1,.5)),.03,rnd.uniform(.12,.42))
else:
    ct=mw(B,JB['aN'],28)+Vector((-.05,0,0)); info['ct']=tuple(ct); w2=mw(A,JA['wN'],34)
    for i in range(210):
        o_=ct if i%3 else w2; a,b_=rnd.uniform(0,6.283),rnd.uniform(-1.,1.); q=abs(rnd.gauss(0,1))*.62+.10; d=Vector((math.cos(a)*math.cos(b_)-.35,math.sin(b_)*.9,math.sin(a)*math.cos(b_)+.15)); p=o_+d*q
        if p.y<-1.6: continue
        L=rnd.uniform(.03,.17)*(1.2-.35*min(q,2)); spike(p,Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)))+d*1.4,L*rnd.uniform(.2,.42),L)
if AV: meshob(AV,AF,M['ic'])
# ground: broken rock, only a dark hint of a place, everything else is lit fog
n_=90; V=[(x,y,(.12*noise.noise((x*.8,y*.8,1))+.05*noise.noise((x*3,y*3,2)))*min(1,max(.12,abs(y)-.35))) for j in range(n_) for i in range(n_) for x,y in[((i/(n_-1)-.5)*14,(j/(n_-1))*12-2.2)]]; meshob(V,[(j*n_+i,j*n_+i+1,(j+1)*n_+i+1,(j+1)*n_+i) for j in range(n_-1) for i in range(n_-1)],ROCK,smooth=True)
for i in range(60):
    x,y=rnd.uniform(-4,4),rnd.uniform(-1.7,4.); 
    if abs(y)<.62 and -1.2<x<2.8: continue
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=rnd.uniform(.05,.28),location=(x,y,0)); o=bpy.context.object; o.data.materials.append(ROCK)
    for v in o.data.vertices: v.co*=1+.45*noise.noise(v.co*5+Vector((i,0,0)))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links
bx=bpy.data.materials.new('fog'); bx.use_nodes=True; n2=bx.node_tree.nodes; l2=bx.node_tree.links; n2.clear(); tc=n2.new("ShaderNodeNewGeometry"); sp=n2.new("ShaderNodeVectorMath"); sp.operation='DISTANCE'; sp.inputs[1].default_value=(CAMT[0]+.5,7.5,2.4); l2.new(tc.outputs['Position'],sp.inputs[0]); r_=n2.new("ShaderNodeValToRGB"); mp=n2.new("ShaderNodeMapRange"); mp.inputs[2].default_value=9; l2.new(sp.outputs['Value'],mp.inputs[0]); l2.new(mp.outputs[0],r_.inputs[0]); e=r_.color_ramp.elements; e[0].color=(.62,.70,.72,1); e[1].color=(.020,.030,.036,1); q=e.new(.30); q.color=(.30,.36,.38,1); q=e.new(.62); q.color=(.085,.11,.125,1); nz=n2.new("ShaderNodeTexNoise"); nz.inputs['Scale'].default_value=.35; nz.inputs['Detail'].default_value=9; l2.new(tc.outputs['Position'],nz.inputs['Vector']); ml=n2.new("ShaderNodeMapRange"); ml.inputs[1].default_value=.3; ml.inputs[2].default_value=.7; ml.inputs[3].default_value=.55; ml.inputs[4].default_value=1.25; l2.new(nz.outputs['Fac'],ml.inputs[0]); em=n2.new("ShaderNodeEmission"); l2.new(r_.outputs[0],em.inputs[0]); l2.new(ml.outputs[0],em.inputs[1]); mo=n2.new("ShaderNodeOutputMaterial"); l2.new(em.outputs[0],mo.inputs[0]); meshob([(-22,7.6,-4),(22,7.6,-4),(22,7.6,18),(-22,7.6,18)],[(0,1,2,3)],bx)
n["Background"].inputs[0].default_value=(.10,.13,.15,1); n["Background"].inputs[1].default_value=.55
def area(loc,at,size,en,col): bpy.ops.object.light_add(type='AREA',location=loc); q=bpy.context.object; q.data.size=size; q.data.energy=en; q.data.color=col; q.rotation_euler=(Vector(at)-q.location).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False
T_=CAMT; area((T_[0]+2.6,3.0,3.9),T_,1.6,420,(.80,.92,1)); area((T_[0]-2.6,2.6,3.6),T_,1.4,380,(1,.78,.58)); area((T_[0]-2.9,-3.0,3.4),T_,1.5,95,(1,.86,.74)); area((T_[0]+2.8,-2.6,1.2),T_,1.6,42,(.55,.78,1))
def pt(p,c_,e_,r_): q=bpy.data.lights.new('p','POINT'); q.energy=e_; q.color=c_; q.shadow_soft_size=r_; o=bpy.data.objects.new('p',q); o.location=p; sc.collection.objects.link(o)
pt(Vector(info['hA'])+Vector((-.05,.10,.42)),(1,.40,.08),26,.12)
if SHOT9=='G': pt(w_+Vector((0,-.25,.12)),(.25,.62,1),22,.10)
else: pt(Vector(info['ct'])+Vector((.0,-.3,0)),(.60,.82,1),40,.12)
bpy.ops.object.camera_add(); c=bpy.context.object; a,e_=math.radians(AZ_),math.radians(EL_); tg=Vector(CAMT); c.location=tg+Vector((math.sin(a)*math.cos(e_),-math.cos(a)*math.cos(e_),math.sin(e_)))*CAMD; c.location.z=max(.22,c.location.z); c.rotation_euler=((tg-c.location).to_track_quat('-Z','Y')@__import__('mathutils').Quaternion((0,0,1),math.radians(-4 if SHOT9=='G' else 6))).to_euler(); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36; c.data.lens=44 if SHOT9=='G' else 40; sc.camera=c; c.data.dof.use_dof=True; c.data.dof.focus_distance=CAMD-.05; c.data.dof.aperture_fstop=2.4; c.data.clip_end=300
r=sc.render; r.engine='CYCLES'; C=sc.cycles; C.samples=SPP; C.use_denoising=True; C.use_adaptive_sampling=True; C.adaptive_threshold=.03; C.max_bounces=6; C.transmission_bounces=5; C.sample_clamp_indirect=5; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1080*RSC),int(1920*RSC); r.resolution_percentage=100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'
bpy.context.view_layer.update(); P2=lambda v:(lambda q:(q.x*1080,(1-q.y)*1920,q.z))(w2c(sc,c,Vector(v))); info['p2']={k:P2(v) for k,v in info.items()}; json.dump(info,open(OUT+'.json','w')); T0=time.time(); print('ready',flush=True)
def rd(p): im=bpy.data.images.load(p); W_,H_=im.size; a=np.empty(W_*H_*4,np.float32); im.pixels.foreach_get(a); return a.reshape(H_,W_,4)[::-1].copy()
r.filepath=OUT+'.exr'; bpy.ops.render.render(write_still=True); np.save(OUT+'.npy',rd(OUT+'.exr')[...,:3]); print('render',round(time.time()-T0),flush=True)
z0=a0[a0.index("m=bpy.data.materials.new('z')"):]; T0=time.time(); exec(z0)
