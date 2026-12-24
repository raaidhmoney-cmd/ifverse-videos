import sys,time
SHN=sys.argv[1]; F0,F1,STEP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); SPP=int(sys.argv[5]); RSC=float(sys.argv[6]); ODIR=sys.argv[7]
import os
if not(len(sys.argv)>9 and sys.argv[9]=='mat') and all(os.path.exists(f'{ODIR}/{SHN}{f:03d}.json') for f in range(F0,F1,STEP)): sys.exit()
src=open('set3d.py').read(); sys.argv=['x','2','8','.5','zz']; i=src.index("# ------------------------------------------------------------ the place"); exec(src[:i])
F2=pickle.load(open('film2.pkl','rb')); PU=(.42,.07,1.)
for k in('fb','fh'):
    b=M[k].node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*PU,1)
def ramp(m,cs):
    for n in m.node_tree.nodes:
        if n.type=='VALTORGB':
            for e,c in zip(n.color_ramp.elements,cs): e.color=(*c,1)
ramp(M['fb'],((.008,.007,.010),(.022,.020,.028))); ramp(M['fh'],((.012,.010,.016),(.04,.035,.05))); ramp(M['fbl'],((.10,.0,.30),(1.2,.12,3.0),(3.6,1.7,6.0)))
M['fa']=metal('ka',(.075,.070,.095),.22,.6); M['fd']=metal('kd',(.035,.033,.042),.30); M['eyef']=emi('keye',(.62,.22,1.),12); M['gem']=icem('kg',(.4,.05,.9),9,.6,1.2); CR=cloth('capeK',(.020,.014,.030),(.26,.05,.55))
# ---------------- the gorge, the lake behind the wall, the wall itself
rock,n,l,b=newmat('rock'); g=N(n,'ShaderNodeNewGeometry'); tn=N(n,'ShaderNodeTexNoise'); tn.inputs['Scale'].default_value=.22; tn.inputs['Detail'].default_value=9; sv=N(n,'ShaderNodeMapping'); sv.inputs['Scale'].default_value=(.4,.4,1.8); l.new(g.outputs['Position'],sv.inputs[0]); l.new(sv.outputs[0],tn.inputs['Vector']); ra=N(n,'ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.32; ra.color_ramp.elements[0].color=(.045,.035,.034,1); ra.color_ramp.elements[1].position=.70; ra.color_ramp.elements[1].color=(.24,.17,.13,1); l.new(tn.outputs['Fac'],ra.inputs[0]); l.new(ra.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; t2=N(n,'ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=1.4; t2.inputs['Detail'].default_value=9; l.new(g.outputs['Position'],t2.inputs['Vector']); bp=N(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.8; l.new(t2.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
def hgt(x,y):
    a=abs(x); w=27+5*noise.noise((y*.03,1,1))+max(0,y-6)*.30; k=max(0,min(1,(a-w)/22)); k=k*k*(3-2*k); r_=noise.ridged_multi_fractal((x*.016,y*.016,4),1,2.1,6,1,2)
    return (-34 if y<0 else -9)+k*(44+30*r_)+2.0*noise.noise((x*.12,y*.12,3))*(.3+k)
gx=[math.copysign(abs(u)**1.5*230,u) for u in np.linspace(-1,1,260)]; gy=[-120+420*(v**1.1) for v in np.linspace(0,1,300)]; V=[(x,y,hgt(x,y)) for y in gy for x in gx]; nw=len(gx); me=bpy.data.meshes.new('g'); me.from_pydata(V,[],[(j*nw+i,j*nw+i+1,(j+1)*nw+i+1,(j+1)*nw+i) for j in range(len(gy)-1) for i in range(nw-1)]); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(rock); sc.collection.objects.link(bpy.data.objects.new('g',me))
Cc=((.105,.10,.115),(.065,.062,.075),(.018,.016,.022)); W_=Cc; ST=stone('dam',*Cc); ST.node_tree.nodes['Brick Texture'].inputs['Scale'].default_value=.62; SC=SW=stone('dam2',*Cc); roofb=roofr=flat('rk',(.022,.012,.040),.6); bluec=redc=flat('bk',(.10,.02,.24),.8)
R0_=92.; NA_=120; V=[];Fc=[]
for i in range(NA_+1):
    a=math.radians(-24+48*i/NA_); x=R0_*math.sin(a); yb=R0_*math.cos(a)-R0_
    for z,dy in((0,-3.),(-36,-9.),(0,3.),(-36,3.)): V.append((x*(1+dy/R0_*-1*0),-(yb)*.55+dy,z))   # bows out toward the lake
for i in range(NA_): q=i*4; Fc+=[(q,q+4,q+5,q+1),(q+2,q+3,q+7,q+6),(q,q+2,q+6,q+4)]
me=bpy.data.meshes.new('dm'); me.from_pydata(V,[],Fc); me.materials.append(ST); sc.collection.objects.link(bpy.data.objects.new('dm',me))
yw=lambda x:(R0_-math.sqrt(R0_*R0_-x*x))*.55
for i in range(-17,18):
    x=i*2.0
    if abs(x)<1.9: continue
    box(x,yw(x)-2.75,.55,1.15,.55,1.1,SC,0,.06); 
    if i%2: box(x,yw(x)+2.7,.35,1.5,.5,.7,SC,0,.05)
for x in(-30,-20,-10,10,20,30): cyl(x,yw(x)-4.5,-18,2.1,38,stone('b%d'%x,*Cc,cyl=(2.1,38)),40,1.7); cyl(x,yw(x)-3.4,1.35,1.55,.5,SC,32)
for x in(-20,20): tower(x,yw(x)-.2,3.0,9,True,roofb,0)
GT=[(-15,-11),(0,-11),(15,-11)]
for x,z in GT:
    box(x,yw(x)-5.05,z,5.2,1.2,5.6,SC,0,.1); box(x,yw(x)-5.5,z-.3,3.8,.8,4.4,dark,0,0)
castle(-36,60,True,1.05)
# lake
wm,n,l,b=newmat('lake'); b.inputs['Base Color'].default_value=(.010,.030,.055,1); b.inputs['Roughness'].default_value=.06; g=N(n,'ShaderNodeNewGeometry'); LMP=N(n,'ShaderNodeMapping'); LMP.inputs['Scale'].default_value=(.6,1.2,1); l.new(g.outputs['Position'],LMP.inputs[0]); t3=N(n,'ShaderNodeTexNoise'); t3.inputs['Scale'].default_value=.9; t3.inputs['Detail'].default_value=5; l.new(LMP.outputs[0],t3.inputs['Vector']); bp=N(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.3; l.new(t3.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
me=bpy.data.meshes.new('lk'); me.from_pydata([(-160,1,-3.2),(160,1,-3.2),(160,300,-3.2),(-160,300,-3.2)],[],[(0,1,2,3)]); me.materials.append(wm); sc.collection.objects.link(bpy.data.objects.new('lk',me))
me=bpy.data.meshes.new('rv'); me.from_pydata([(-60,-120,-31),(60,-120,-31),(60,-6,-31),(-60,-6,-31)],[],[(0,1,2,3)]); me.materials.append(wm); sc.collection.objects.link(bpy.data.objects.new('rv',me))
# water bursting out of the gates
fm,n,l,b=newmat('fall'); g=N(n,'ShaderNodeNewGeometry'); FMP=N(n,'ShaderNodeMapping'); FMP.inputs['Scale'].default_value=(1.5,1.5,.28); l.new(g.outputs['Position'],FMP.inputs[0]); t4=N(n,'ShaderNodeTexNoise'); t4.inputs['Scale'].default_value=1.2; t4.inputs['Detail'].default_value=7; t4.inputs['Roughness'].default_value=.65; l.new(FMP.outputs[0],t4.inputs['Vector']); ra=N(n,'ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.38; ra.color_ramp.elements[0].color=(.05,.16,.24,1); ra.color_ramp.elements[1].position=.62; ra.color_ramp.elements[1].color=(.80,.88,.92,1); l.new(t4.outputs['Fac'],ra.inputs[0]); l.new(ra.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.35; b.inputs['Emission Color'].default_value=(.5,.7,.9,1); b.inputs['Emission Strength'].default_value=.05
FA_=[]
for gi,(x0,z0) in enumerate(GT):
    me=bpy.data.meshes.new('fa'); nu,nv=22,60; me.from_pydata([(0,0,0)]*(nu*nv),[],[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]); me.materials.append(fm); [setattr(p,'use_smooth',True) for p in me.polygons]; sc.collection.objects.link(bpy.data.objects.new('fa',me)); FA_.append((me,x0,z0))
def falls(t):
    for me,x0,z0 in FA_:
        co=[]
        for j in range(60):
            s=j/59*2.0; y=yw(x0)-5.1-7.5*s; z=z0-.3-4.9*s*s*1.05
            for i in range(22): u=i/21*2-1; w_=1.8*(1+.55*s); n_=noise.noise((u*2.5+x0,s*3.-t*4.5,t))+.5*noise.noise((u*6+x0,s*8-t*9,t)); co+=[x0+u*w_+.25*n_*s,y-.5*(1-u*u)-.7*n_*(.3+s),z+.6*(1-u*u)+.6*n_*(.2+s)]
        me.vertices.foreach_set('co',co); me.update()
SHOT=2; info={}; CAM=dict(loc=(0,-8,2),at=(0,0,1.8),lens=30,f=4,foc=8); j0=src.index('w=bpy.data.worlds.new("w")'); j1=src.index("for k,c in(('fire',(1,.33,.06))"); exec(src[j0:j1].replace("2:(17,-62)","2:(24,-128)" if SHN=="DM" else "2:(9,-72)"))
L.data.energy=7.5 if SHN=='DM' else 5.2; L.data.color=(1,.50,.26); w.node_tree.nodes['Background'].inputs[1].default_value=.062; q.data.energy=55; q.location=(-3.2,-8.2,4.4); q.data.color=(.80,.80,1); q.rotation_euler=(Vector((0,-1.2,1.6))-q.location).to_track_quat('-Z','Y').to_euler()
def lamp(p,col,e,r_=.15): d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=col; d.shadow_soft_size=r_; o=bpy.data.objects.new('p',d); o.location=p; sc.collection.objects.link(o); return o
LP=[lamp((0,0,0),(.45,.12,1),0) for _ in range(3)]; LP[2].location=(1.6,.6,2.6); LP[2].data.energy=150; lamp((-36,52,16),(.5,.15,1),26000,2.); lamp((-36,50,34),(.5,.15,1),22000,2.)
for x in(-20,20): lamp((x,yw(x)-4.6,3.5),(.5,.15,1),700,.4)
if SHN=='DM': q.location=(-14,-46,14); q.data.size=22; q.data.energy=26000; q.data.color=(1,.62,.36); q.rotation_euler=(Vector((4,0,-10))-q.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',cd); sc.collection.objects.link(c); sc.camera=c; cd.dof.use_dof=True; cd.clip_end=3000
r=sc.render; r.engine='CYCLES'; r.use_persistent_data=True; C=sc.cycles; C.samples=SPP; C.use_denoising=True; C.use_adaptive_sampling=False; C.max_bounces=4; C.diffuse_bounces=2; C.glossy_bounces=2; C.transmission_bounces=4; C.sample_clamp_indirect=5; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1920*RSC),int(1080*RSC); r.resolution_percentage=100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'
C.use_fast_gi=True; C.fast_gi_method='REPLACE'; C.ao_bounces=1; C.ao_bounces_render=1; w.light_settings.distance=6
for m_ in list(bpy.data.materials)+[w]:
    if m_.node_tree:
        for n_ in m_.node_tree.nodes:
            if n_.type=='TEX_NOISE': n_.inputs['Detail'].default_value=min(5 if m_ is not w else 7,n_.inputs['Detail'].default_value)
hs=open('film3d.py').read(); a=hs.index("hz_=["); b_=hs.index("C.denoising_quality="); exec(hs[a:b_].replace("hz_=[.80*.95,.64*.95,.52*.95]","hz_=[.30,.20,.22]").replace("-190","-150").replace(".40; l_.new(m3_",(".34" if SHN=="DM" else ".55")+"; l_.new(m3_"))
r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,1,.052,.948
def camset(loc,at,lens,f,foc): c.location=loc; c.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; cd.dof.aperture_fstop=f; cd.dof.focus_distance=foc
sm=lambda u:u*u*(3-2*u); P2=lambda v:(lambda q_:(q_.x*1920,(1-q_.y)*1080,q_.z))(w2c(sc,c,Vector(v))); KO=[]
os.makedirs(ODIR,exist_ok=True)
for f in range(F0,F1,STEP):
    t1=time.time(); fn=f'{ODIR}/{SHN}{f:03d}'
    if os.path.exists(fn+'.json') and os.path.exists(fn+'.exr'): continue
    t=f/24.+(0 if SHN=='DM' else 2); falls(t); LMP.inputs['Location'].default_value=(t*.2,t*.5,0); FMP.inputs['Location'].default_value=(0,0,t*2.6); d=F2['film']['DK'][0 if SHN=='DM' else min(69,f)][0]
    if SHN=='DM': d=F2['film']['DK'][f%70][0]
    for o in KO: me=o.data; bpy.data.objects.remove(o); (me and me.users==0) and bpy.data.meshes.remove(me)
    before=set(sc.objects); pos=(0,-1.2,.02); yaw=-.95; e=place(build('k',d,d['x'],True),pos,yaw,.98 if SHN!='DM' else 1.5); KO=[o for o in sc.objects if o not in before]
    if SHN=='DM': u=sm(f/47.); camset((15-9*u,-64+13*u,-17+18*u),(0,0,-7+4.2*u),26+3*u,8,55)
    else: u=sm(min(1,f/60.)); camset((1.0-.55*u,-6.0+2.0*u,1.55+.25*u),(-.10,-1.2,1.66+.50*u),37+3*u,2.0,4.9-2.0*u)
    a,b2=[Vector(tipw(d,d['x'],pos,yaw,.98,w_)) for w_ in('base','tip')]; LP[0].location=a.lerp(b2,.3)+Vector((0,-.15,0)); LP[1].location=a.lerp(b2,.8)+Vector((0,-.15,0)); LP[0].data.energy=LP[1].data.energy=18+3*math.sin(f*1.7)
    bpy.context.view_layer.update(); hp=Vector(((d['hd'][0]-d['x'])*U*.98,0,(898-d['hd'][1])*U*.98)); hp.rotate(Matrix.Rotation(yaw,3,'Z')); info=dict(shot=SHN,f=f,t=t,dark=[tuple(a),tuple(b2)],dark2=[P2(a),P2(b2)],hs=[P2(Vector(pos)+hp)],gnd=[P2((x,0,z)) for x in(-1.5,1.5) for z in(0,1,2.5)],sun=P2(c.location+sdv*4000),gates=[P2((x,yw(x)-18,-30)) for x,z in GT])
    r.filepath=fn+'.exr'; bpy.ops.render.render(write_still=True); json.dump(info,open(fn+'.json','w')); print(fn,round(time.time()-t1,1),flush=True)
