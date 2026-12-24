import sys
SHN=sys.argv[1]; F0,F1,STEP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); SPP=int(sys.argv[5]); RSC=float(sys.argv[6]); ODIR=sys.argv[7]
SM={'A':1,'B':2,'C1':3,'C2':3,'D':3}[SHN]
src=open('set3d.py').read(); argv=sys.argv; sys.argv=['x',str(SM),'8','.5','zz']
i=src.index("# ------------------------------------------------------------ armies"); exec(src[:i])
import time; FD=pickle.load(open('film.pkl','rb')); T0=time.time()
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
RUN={k:[merged(f'r_{k}{i}',d) for i,d in enumerate(L)] for k,L in FD['run'].items()} if SM==3 else {}
print('meshes',time.time()-T0,flush=True)
def nob(me,loc,yaw,s): o=bpy.data.objects.new('S',me); o.location=loc; o.rotation_euler=(0,0,yaw); o.scale=(s,s,s); sc.collection.objects.link(o); return o
KS={-1:('spear','axe','hammer'),1:('shield','twin','archer')}; WAIT=[]
for side in(-1,1):
    r=random.Random(11 if side<0 else 23)
    for row in range(17):
        for c in range(8):
            y=-4.6+row*1.35+r.uniform(-.15,.15); x=side*(wid(y)+1.55+c*1.20+(row%2)*.5+r.uniform(-.14,.14)); x0=x+mid(y); yw=r.uniform(-.10,.10)+(-.12 if side<0 else .12); s=r.uniform(.70,.78); gz=[ground(x0+a_,y+b_) for a_ in(-.45,0,.45) for b_ in(-.3,.3)]
            if min(gz)<-.32 or max(gz)-min(gz)>.35: continue
            if SM==3 and y<3.4: continue            # these are the ones already on the bridge
            WAIT.append((nob(IDLE[KS[side][(row+c)%3]],(x0,y,min(gz)-.01),yw,s),yw,s,r.uniform(0,6.28)))
RNS=[]
if SM==3:
    for side in(-1,1):
        r=random.Random(31+side)
        for col in range(9):
            for ln,y0 in enumerate((1.62,.55,-.50,-1.55)):
                k=KS[side][(col*2+ln)%3]; off=col*1.55+(0,.75,.3,1.0)[ln]+r.uniform(-.15,.15); RNS.append((nob(RUN[k][0],(0,0,0),0,1),k,side,off,y0+r.uniform(-.12,.12),r.randrange(10),r.uniform(.72,.78),r.uniform(.95,1.05)))
# banners that really wave
FL=[]
def flag(x,y,h,m,s):
    z0=ground(x,y); cyl(x,y,z0+h/2,.045,h,wood,10); cyl(x,y,z0+h+.12,.02,.34,gold,8,.09); vs=[(0,0,0)]*(13*19); fs=[(j*19+i,j*19+i+1,j*19+i+20,j*19+i+19) for j in range(12) for i in range(18)]; me=bpy.data.meshes.new('f'); me.from_pydata(vs,[],fs); me.materials.append(m); me.materials.append(gold)
    for p in me.polygons:
        i,j=p.index%18,p.index//18; p.use_smooth=True
        if j in(0,11) or (abs(i-7.5)/3.4+abs(j-5.5)/3.4<1 and abs(i-7.5)/1.9+abs(j-5.5)/1.9>1): p.material_index=1
    o=bpy.data.objects.new('f',me); sc.collection.objects.link(o); FL.append((me,x,y,z0+h,s,random.random()*6))
for i in range(6): flag(-10.9-i*1.9,-2.6+i*1.9,4.0+.2*(i%2),redc,1); flag(10.9+i*1.9,-2.6+i*1.9,4.0+.2*(i%2),bluec,1)
def wave(t):
    for me,x,y,z,s,ph in FL:
        co=[]
        for j in range(13):
            for i in range(19): u=i/18; v=j/12; q=u*7+v*1.5-t*7+ph; co+=[x+s*u*1.95,y+.24*math.sin(q)*u,z-.1-v*1.15-.22*u*u+.10*math.sin(u*6-t*6+ph)*u]
        me.vertices.foreach_set('co',co); me.update()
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
def kings(pair,xs,yaws):
    global KO
    for o in KO: me=o.data; bpy.data.objects.remove(o); (me and me.users==0) and bpy.data.meshes.remove(me)
    KO=[]; out=[]
    for d,x,yw in zip(pair,xs,yaws):
        before=set(sc.objects); e=place(build('k',d,d['x'],True),(x,0,.035),yw,.98); KO+=[o for o in sc.objects if o not in before and o.type=='MESH']; KE.append(e); out.append([tuple(tipw(d,d['x'],(x,0,.035),yw,.98,w_)) for w_ in('base','tip')])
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
for f in range(F0,F1,STEP):
    t1=time.time(); fn=f'{ODIR}/{SHN}{f:03d}'
    if (os.path.exists(fn+'_m.png') if MAT else os.path.exists(fn+'.json') and os.path.exists(fn+'.exr')): continue
    t=f/24.+{'A':0,'B':2.6,'C1':6,'C2':7.2,'D':8.4}[SHN]; info={}; hold=lambda a,k:a*(math.sin(t*1.1*k)*.6+math.sin(t*2.3*k+1)*.4); wave(t)
    for o,yw,s,ph in WAIT: o.scale=(s,s,s*(1+.007*math.sin(t*2.4+ph))); o.rotation_euler=(.012*math.sin(t*1.3+ph),.010*math.sin(t*1.7+ph*2),yw+.03*math.sin(t*.9+ph))
    if SHN=='A': u=sm(min(1,f/61)); K_=FD['A'][f]; xs,ya=(-1.55,1.55),(-.10,.10); camset((.95-.45*u+hold(.01,1),-8.9+1.9*u,2.75-.85*u+hold(.01,1.3)),(.05,6,1.75+.30*u),24,5.6,8.9-1.9*u)
    if SHN=='B': u=f/81.; K_=FD['B'][f]; sb=sm(max(0,min(1,(f-44)/14.))); hx_=.80+.52*sb; bob_=.030*math.sin(math.pi*2*max(0,min(1,(f-44)/14.)))*(1 if f<58 else 0); xs,ya=(-hx_,hx_),(-.30,.30); camset((.34-.22*u+hold(.006,1),-4.75+.50*u,1.80+hold(.006,1.4)),(0,0,2.06),45,2.0,4.5-.5*u)
    st=0.
    if SHN in('C1','C2'):
        s=-1 if SHN=='C1' else 1; K_=None; st=f; u=f/29.; b=.035*math.sin(f*1.25); camset((s*(1.0+.9*(1-u))*-1*1.0+s*0,-.35+hold(.03,3),.92+b*.5+.12*u),(s*9,.15,1.30),25,3.2,5.6)
    if SHN=='D':
        T=FD['T']; l=T[f]; K_=FD['D'][f]; u=f/68.; st=l*1.; xs,ya=(0,0),(-.10,-.10); sh_=0 if l<9 else .055*math.exp(-(f-13)/5.); cx=(FD['D'][20][0]['x']+FD['D'][20][1]['x'])/2; xs=((K_[0]['x']-cx)*U,(K_[1]['x']-cx)*U); camset((.75-.55*u+sh_*math.sin(f*2.7),-6.5+1.15*sm(u)+0,1.42+sh_*math.cos(f*3.3)),(0,0,1.72+.10*u),30,3.2,6.4-1.1*sm(u))
    if RNS:
        for o,k,side,off,y0,ph,s,v in RNS:
            sp=.166*v; front=(6.6 if SHN!='D' else 5.0); x=side*(front+off-sp*st); 
            if SHN=='D':   # nobody walks in front of the two kings
                lim=(1.05 if y0>.9 else 1.75 if y0>.2 else 2.55 if y0>-1 else 3.3)+off*.42; q0=side*x; x=side*(q0 if q0>lim+.8 else lim+.8*math.exp((q0-lim-.8)/.8))
            on=abs(x)<10.3; y=y0*(1 if on else 1+.10*(abs(x)-10.3)); o.data=RUN[k][int(ph+st*1.0)%10]; o.location=(x,y,.035 if on else ground(x,y)-.02); o.scale=(s,s,s); o.rotation_euler=(0,0,.05*math.sin(ph))
            if SHN in('C1','C2'): o.hide_render=(side!=(-1 if SHN=='C1' else 1)); 
    if K_:
        kk=kings(K_,xs,ya)
        for q_,(a,b_) in enumerate(kk):
            a,b_=Vector(a),Vector(b_); LP[q_*2].location=a.lerp(b_,.3)+Vector((0,-.12,0)); LP[q_*2+1].location=a.lerp(b_,.8)+Vector((0,-.12,0)); info[('fire','ice')[q_]]=[tuple(a),tuple(b_)]
        fl=.9+.1*math.sin(f*2.1)+.07*math.sin(f*3.7); LP[0].data.energy=LP[1].data.energy=25*fl
    else:
        for o in LP: o.data.energy=0
    if SHN=='D':
        hp=(Vector(info['fire'][0]).lerp(Vector(info['fire'][1]),.45)+Vector(info['ice'][0]).lerp(Vector(info['ice'][1]),.55))/2; info['hit']=tuple(hp); LH.location=hp+Vector((0,-.35,0)); LH.data.energy=0 if l<9 else 60+230*math.exp(-(f-13)/7.); info['l']=l
    bpy.context.view_layer.update(); info['shot']=SHN; info['f']=f; info['t']=t
    for k in('fire','ice'):
        if k in info: info[k+'2']=[P2(v) for v in info[k]]
    if SHN=='B': info['hd']=[P2((x_,0,2.06)) for x_ in xs]
    if 'hit' in info: info['hit2']=P2(info['hit'])
    info['sun']=P2(c.location+sdv*4000); info['gnd']=[P2((x,0,z)) for x in(-1.5,1.5) for z in(0,1,2.5)]; info['cam']=[tuple(c.location),tuple(c.rotation_euler),cd.lens]
    print('prep',round(time.time()-t1,1));
    if MAT: r.filepath=fn+'_m.png'; bpy.ops.render.render(write_still=True); continue
    r.filepath=fn+'.exr'; bpy.ops.render.render(write_still=True); 
    json.dump(info,open(fn+'.json','w')); print(fn,round(time.time()-t1,1),flush=True)
