import sys
RUNS=('RH','RS','FT','TP')
SHN=sys.argv[1]; F0,F1,STEP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); SPP=int(sys.argv[5]); RSC=float(sys.argv[6]); ODIR=sys.argv[7]
import os
if not(len(sys.argv)>9 and sys.argv[9]=='mat') and all(os.path.exists(f'{ODIR}/{SHN}{f:03d}.json') for f in range(F0,F1,STEP)): sys.exit()
SM={'WP':1,'R0':1,'RV':1,'LF':1,'LI':1,'A':1,'WF':2,'WI':2,'B':2,'AR':2,'AF':2,'HT':2,'LO':1,'DR':1}.get(SHN,3)
PLAIN=SHN in('DR',)
src=open('set3d.py').read(); argv=sys.argv; sys.argv=['x',str(SM),'8','.5','zz']
i=src.index("# ------------------------------------------------------------ armies"); exec(src[:i])
import time; FD=pickle.load(open('film.pkl','rb')); F2=pickle.load(open('film2.pkl','rb')); FD['run']=F2['run']; T0=time.time()
def merged(nm,d,hi=False):
    ob=build(nm,d,d['x'],hi); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); V=[];Fc=[];Mi=[];Sm=[];UVs=[];ms=[]; vo_=0
    for o in ob:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)) if len(o.modifiers) else o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); V.append(co.reshape(-1,3)); mm=me.materials[0]; ix=len(ms); ms.append(mm); uvl=me.uv_layers.active.data if len(me.uv_layers) else None
        for p in me.polygons:
            Fc.append([v+vo_ for v in p.vertices]); Mi.append(ix); Sm.append(p.use_smooth); UVs+= [tuple(uvl[l].uv) if uvl else (0,0) for l in p.loop_indices]
        vo_+=n
    m=bpy.data.meshes.new(nm+'M'); m.from_pydata(np.concatenate(V).tolist(),[],Fc); [m.materials.append(x) for x in ms]; m.polygons.foreach_set('material_index',Mi); m.polygons.foreach_set('use_smooth',Sm); uv=m.uv_layers.new(); uv.data.foreach_set('uv',np.array(UVs,np.float32).ravel()); m.update()
    for o in ob: bpy.data.objects.remove(o)
    return m
IDLE={k:merged('i_'+k,d) for k,d in FD['idle'].items()}
RUN={k:[merged(f'r_{k}{i}',d) for i,d in enumerate(L)] for k,L in FD['run'].items()} if SHN in RUNS else {}
PAIR={}
if False:
    for v_ in('V1','V2'):
        for a_ in(0,1): PAIR[(v_,a_)]=[merged(f'p{v_}{a_}{i}',dict(L_[a_],x=505 if v_=='V1' else 1230)) for i,L_ in enumerate(F2['V'][v_]) if i%2==0]
print('meshes',time.time()-T0,flush=True)
def nob(me,loc,yaw,s): o=bpy.data.objects.new('S',me); o.location=loc; o.rotation_euler=(0,0,yaw); o.scale=(s,s,s); sc.collection.objects.link(o); return o
KS={-1:('spear','axe','hammer'),1:('shield','twin','archer')}; WAIT=[]
for side in(-1,1):
    r=random.Random(11 if side<0 else 23)
    for row in range(17):
        for c in range(8):
            y=-4.6+row*1.35+r.uniform(-.15,.15); x=side*(wid(y)+1.55+c*1.20+(row%2)*.5+r.uniform(-.14,.14)); x0=x+mid(y); yw=r.uniform(-.10,.10)+(-.12 if side<0 else .12); s=r.uniform(.70,.78); gz=[ground(x0+a_,y+b_) for a_ in(-.45,0,.45) for b_ in(-.3,.3)]
            if min(gz)<-.32 or max(gz)-min(gz)>.35: continue
            if (SM==3 or SHN in('LO','RV2')) and y<3.4 and SHN not in('LO',): continue            # these are the ones already on the bridge
            WAIT.append((nob(IDLE[KS[side][(row+c)%3]],(x0,y,min(gz)-.01),yw,s),yw,s,r.uniform(0,6.28)))
RNS=[]
if SHN in RUNS:
    for side in(-1,1):
        r=random.Random(31+side)
        for col in range(9):
            for ln,y0 in enumerate((1.62,.55,-.50,-1.55)):
                k=KS[side][(col*2+ln)%3]; off=col*1.55+(0,.75,.3,1.0)[ln]+r.uniform(-.15,.15); RNS.append((nob(RUN[k][0],(0,0,0),0,1),k,side,off,y0+r.uniform(-.12,.12),r.randrange(10),r.uniform(.72,.78),r.uniform(.95,1.05)))
# banners that really wave
FL=[]
FNX,FNY=109,73
def flag(x,y,h,m,s):
    z0=ground(x,y); cyl(x,y,z0+h/2,.045,h,wood,10); cyl(x,y,z0+h+.12,.02,.34,gold,8,.09); a_,b_=FNX-1,FNY-1; me=bpy.data.meshes.new('f'); me.from_pydata([(0,0,0)]*(FNX*FNY),[],[(j*FNX+i,j*FNX+i+1,(j+1)*FNX+i+1,(j+1)*FNX+i) for j in range(b_) for i in range(a_)]); me.materials.append(m); me.materials.append(gold); mi=np.zeros(a_*b_,np.int32); jj,ii=np.divmod(np.arange(a_*b_),a_); u=(ii+.5)/a_*1.95; v=(jj+.5)/b_*1.15; du,dv=np.abs(u-.84),np.abs(v-.575); d=du/.34+dv/.36; ed=np.minimum.reduce([u,1.95-u,v,1.15-v]); mi[(ed<.055)|((d<1)&(d>.74))|(np.hypot(du,dv)<.085)|((d<.62)&(np.minimum(du,dv)<.022))]=1; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',np.ones(a_*b_,bool))
    o=bpy.data.objects.new('f',me); sc.collection.objects.link(o); FL.append((me,x,y,z0+h,s,random.random()*6))
def wave(t):
    v,u=np.meshgrid(np.linspace(0,1,FNY),np.linspace(0,1,FNX),indexing='ij')
    for me,x,y,z,s,ph in FL:
        q=u*7+v*1.5-t*7+ph; co=np.stack([x+s*u*1.95,y+(.24*np.sin(q)+.05*np.sin(q*2.3+v*4))*u,z-.1-v*1.15-.22*u*u+.10*np.sin(u*6-t*6+ph)*u],-1); me.vertices.foreach_set('co',co.ravel()); me.update()
for i in range(6): flag(-10.9-i*1.9,-2.6+i*1.9,4.0+.2*(i%2),redc,1); flag(10.9+i*1.9,-2.6+i*1.9,4.0+.2*(i%2),bluec,1)
info={}; SHOT=SM
CAM=dict(loc=(0,-8,2),at=(0,0,1.8),lens=30,f=4,foc=8)
j0=src.index('w=bpy.data.worlds.new("w")'); j1=src.index("for k,c in(('fire',(1,.33,.06))"); exec(src[j0:j1])
if SHN in('C1','C2'): q.data.energy=60
def lamp(col,e,r_=.12): d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=col; d.shadow_soft_size=r_; o=bpy.data.objects.new('p',d); sc.collection.objects.link(o); return o
LP=[lamp((1,.33,.06),26 if SM<3 else 24),lamp((1,.33,.06),26 if SM<3 else 24),lamp((.18,.52,1),24),lamp((.18,.52,1),24)]; LH=lamp((1,.72,.45),0,.2)
cd=bpy.data.cameras.new('c'); c=bpy.data.objects.new('c',cd); sc.collection.objects.link(c); sc.camera=c; cd.dof.use_dof=True; cd.clip_end=3000
r=sc.render; r.engine='CYCLES'; r.use_persistent_data=True; C=sc.cycles; C.samples=SPP; C.use_denoising=True; C.use_adaptive_sampling=False; C.max_bounces=4; C.diffuse_bounces=2; C.glossy_bounces=2; C.transmission_bounces=4; C.sample_clamp_indirect=5; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1920*RSC),int(1080*RSC); r.resolution_percentage=100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'
OPT=(sys.argv[8:] or argv[8:] or ['n5,gi'])[0]
if 'n5' in OPT:
    for m_ in list(bpy.data.materials)+[w]:
        if m_.node_tree:
            for n_ in m_.node_tree.nodes:
                if n_.type=='TEX_NOISE': n_.inputs['Detail'].default_value=min(5 if m_ is not w else 7,n_.inputs['Detail'].default_value)
if 'gi' in OPT: C.use_fast_gi=True; C.fast_gi_method='REPLACE'; C.ao_bounces=1; C.ao_bounces_render=1; w.light_settings.distance=6; w.light_settings.ao_factor=1.
if 'ad' in OPT: C.use_adaptive_sampling=True; C.adaptive_threshold=.06; C.adaptive_min_samples=4
# air: warm haze by distance, inside every material
hz_=[.80*.95,.64*.95,.52*.95]
for m_ in list(bpy.data.materials):
    if not m_.node_tree or m_.users==0: continue
    n_,l_=m_.node_tree.nodes,m_.node_tree.links; out_=[q for q in n_ if q.type=='OUTPUT_MATERIAL'][0]
    if not out_.inputs['Surface'].links: continue
    src_=out_.inputs['Surface'].links[0].from_socket; cd_=n_.new('ShaderNodeCameraData'); mt_=n_.new('ShaderNodeMath'); mt_.operation='SUBTRACT'; mt_.inputs[1].default_value=9; l_.new(cd_.outputs['View Distance'],mt_.inputs[0]); m1_=n_.new('ShaderNodeMath'); m1_.operation='DIVIDE'; m1_.inputs[1].default_value=-190; l_.new(mt_.outputs[0],m1_.inputs[0]); m2_=n_.new('ShaderNodeMath'); m2_.operation='EXPONENT'; l_.new(m1_.outputs[0],m2_.inputs[0]); m3_=n_.new('ShaderNodeMath'); m3_.operation='SUBTRACT'; m3_.inputs[0].default_value=1; m3_.use_clamp=True; l_.new(m2_.outputs[0],m3_.inputs[1]); m4_=n_.new('ShaderNodeMath'); m4_.operation='MULTIPLY'; m4_.inputs[1].default_value=.40; l_.new(m3_.outputs[0],m4_.inputs[0]); lp_=n_.new('ShaderNodeLightPath'); m5_=n_.new('ShaderNodeMath'); m5_.operation='MULTIPLY'; l_.new(m4_.outputs[0],m5_.inputs[0]); l_.new(lp_.outputs['Is Camera Ray'],m5_.inputs[1]); em_=n_.new('ShaderNodeEmission'); em_.inputs[0].default_value=(*hz_,1); mx_=n_.new('ShaderNodeMixShader'); l_.new(m5_.outputs[0],mx_.inputs[0]); l_.new(src_,mx_.inputs[1]); l_.new(em_.outputs[0],mx_.inputs[2]); l_.new(mx_.outputs[0],out_.inputs['Surface'])
C.denoising_quality='BALANCED' if hasattr(C,'denoising_quality') else None
r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,1,.052,.948
KO=[]
def kings(pair,xs,yaws,ys=None,sc_=.98,zz=.035):
    global KO
    for o in KO: me=o.data; bpy.data.objects.remove(o); (me and me.users==0) and bpy.data.meshes.remove(me)
    KO=[]; out=[]
    ys=ys or [0]*len(pair)
    for d,x,yw,yy in zip(pair,xs,yaws,ys):
        before=set(sc.objects); e=place(build('k',d,d['x'],True),(x,yy,zz),yw,sc_); KO+=[o for o in sc.objects if o not in before and o.type=='MESH']; KE.append(e); out.append([tuple(tipw(d,d['x'],(x,yy,zz),yw,sc_,w_)) for w_ in('base','tip')])
    while len(KE)>2: bpy.data.objects.remove(KE.pop(0))
    return out
KE=[]
def camset(loc,at,lens,f,foc): c.location=loc; c.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; cd.dof.aperture_fstop=f; cd.dof.focus_distance=foc
sm=lambda u:u*u*(3-2*u)
def P2(v): q_=w2c(sc,c,Vector(v)); return (q_.x*1920,(1-q_.y)*1080,q_.z)
os.makedirs(ODIR,exist_ok=True); MAT=len(argv)>9 and argv[9]=='mat'
if MAT:
    for o in list(sc.objects):
        if o.type in('MESH','LIGHT') and o is not LH and o not in LP: bpy.data.objects.remove(o)
    WAIT=[];RNS=[];FL=[]; r.film_transparent=True; C.samples=1; C.use_denoising=False; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'

