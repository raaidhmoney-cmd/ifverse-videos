import sys
SHN=sys.argv[1]; F0,F1,STEP=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); SPP=int(sys.argv[5]); RSC=float(sys.argv[6]); ODIR=sys.argv[7]
import os
if not(len(sys.argv)>9 and sys.argv[9]=='mat') and all(os.path.exists(f'{ODIR}/{SHN}{f:03d}.json') for f in range(F0,F1,STEP)): sys.exit()
SM={'R0':1,'RV':1,'LF':1,'LI':1,'A':1,'WF':2,'WI':2,'B':2,'AR':2,'AF':2,'HT':2,'LO':1,'DR':1}.get(SHN,3)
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
RUN={k:[merged(f'r_{k}{i}',d) for i,d in enumerate(L)] for k,L in FD['run'].items()} if SHN in('C1','C2','D') else {}
PAIR={}
if SHN in('MW','V1','V2','V3','KC'):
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
if SHN in('C1','C2','D'):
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

E2=F2['film']; DU=F2['duel']; TT=F2['T']; rq=random.Random(8)
def tl(*S): T=[]; [T.extend([a+(b-a)*i/n for i in range(n)]) for a,b,n in S]; return T
VT=dict(V1=tl((0,14,12),(14,19,12),(19,41,19)),V2=tl((0,25,21),(25,30,12),(30,41,10)),V3=tl((0,12,11),(12,17,14),(17,35,17)))
def lerpK(L,l):   # soldiers move at any speed: blend the two nearest poses
    j=min(len(L)-1,int(l)); k=min(len(L)-1,j+1); u=l-j; o=[]
    for a,b in zip(L[j],L[k]):
        if u<.02 or len(a['prims'])!=len(b['prims']): o.append(dict(a)); continue
        d=dict(a); d['prims']=[(p[0],p[1],[x+(y-x)*u for x,y in zip(p[2],q[2])]) for p,q in zip(a['prims'],b['prims'])]; d['x']=a['x']+(b['x']-a['x'])*u
        for w_ in('base','tip'): d[w_]=tuple(x+(y-x)*u for x,y in zip(a[w_],b[w_]))
        if a['cape'] is not None: d['cape']=a['cape']*(1-u)+b['cape']*u
        o.append(d)
    return o
# pairs that fight in the background, each man with his own opponent
PRS=[]; VC0=dict(V1=-3.9,V2=3.9)
if PAIR:
    rp=random.Random(4); spots=[]
    if SHN=='MW': spots=[(x,y) for x in(-8.6,-5.7,5.7,8.6) for y in(1.75,.55,-.65,-1.8)]+[(-2.9,1.85),(0.1,1.95),(2.9,1.85),(-3.1,-1.85),(3.1,-1.85)]
    if SHN=='V1': spots=[(-8.6,1.7),(-5.6,1.9),(-2.6,1.75),(.3,1.9),(3.2,1.7)]
    if SHN=='V2': spots=[(8.6,1.7),(5.6,1.9),(2.6,1.8),(-.3,1.9),(-3.2,1.7)]
    if SHN=='V3': spots=[(-7.6,1.7),(-4.4,1.9),(-1.4,1.8),(1.7,1.9),(4.7,1.8),(7.7,1.7)]
    if SHN=='KC': spots=[(-7.6,1.75),(-4.6,1.9),(-1.6,1.85),(1.4,1.95),(4.4,1.85),(7.4,1.75)]
    for i,(x,y) in enumerate(spots):
        v_=('V1','V2')[(i+(i//4))%2]; v_={'V1':'V2','V2':'V1'}[SHN] if SHN in('V1','V2') and abs(x-VC0[SHN])<3.6 else v_; s_=rp.uniform(.72,.78); PRS.append((v_,x+rp.uniform(-.2,.2),y+rp.uniform(-.08,.08),rp.uniform(-12,16),s_,[nob(PAIR[(v_,a_)][0],(x,y,.035),rp.uniform(-.08,.08),s_) for a_ in(0,1)]))
def arrow_():
    ob=[]; m1,m2=M['edge'],M['ibl']; me=bpy.data.meshes.new('ar'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=10,radius1=.011,radius2=.011,depth=.86); bm.to_mesh(me); bm.free(); me.materials.append(M['leath']); o1=bpy.data.objects.new('ar',me); sc.collection.objects.link(o1); o1.rotation_euler=(0,math.pi/2,0)
    me=bpy.data.meshes.new('at'); me.from_pydata([(-.62,0,0),(-.46,0,.045),(-.40,0,0),(-.46,0,-.045),(-.47,.014,0),(-.47,-.014,0)],[],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)]); me.materials.append(m2); o2=bpy.data.objects.new('at',me); sc.collection.objects.link(o2)
    me=bpy.data.meshes.new('af'); V=[];Fc=[]
    for k in range(3): a=k*2.094; q=len(V); V+=[(x_,math.cos(a)*r_,math.sin(a)*r_) for x_,r_ in((.24,.012),(.30,.055),(.44,.060),(.42,.012))]; Fc.append((q,q+1,q+2,q+3))
    me.from_pydata(V,[],Fc); me.materials.append(M['ia']); o3=bpy.data.objects.new('af',me); sc.collection.objects.link(o3); e=bpy.data.objects.new('are',None); sc.collection.objects.link(e)
    for o in(o1,o2,o3): o.parent=e
    return e
ARW=arrow_() if SHN in('AF','HT') else None
WAT=None
if SHN in('RV','LO','DR'):
    m,n,l,b=newmat('water'); g=N(n,'ShaderNodeNewGeometry'); VY=N(n,'ShaderNodeValue'); VT_=N(n,'ShaderNodeValue'); mp=N(n,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.,.55,1.); l.new(g.outputs['Position'],mp.inputs[0]); cx_=N(n,'ShaderNodeCombineXYZ'); l.new(VT_.outputs[0],cx_.inputs[1]); l.new(cx_.outputs[0],mp.inputs['Location'])
    nz=N(n,'ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=6; nz.inputs['Distortion'].default_value=.8; l.new(mp.outputs[0],nz.inputs['Vector']); bp=N(n,'ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.25; l.new(nz.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    sp=N(n,'ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'],sp.inputs[0]); sb=N(n,'ShaderNodeMath',operation='SUBTRACT'); l.new(sp.outputs[1],sb.inputs[0]); l.new(VY.outputs[0],sb.inputs[1]); fr=N(n,'ShaderNodeMapRange'); fr.inputs[1].default_value=0; fr.inputs[2].default_value=9; fr.inputs[3].default_value=1.; fr.inputs[4].default_value=.0; l.new(sb.outputs[0],fr.inputs[0]); n2=N(n,'ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.8; n2.inputs['Detail'].default_value=9; n2.inputs['Roughness'].default_value=.7; l.new(mp.outputs[0],n2.inputs['Vector'])
    ad=N(n,'ShaderNodeMath',operation='ADD'); l.new(fr.outputs[0],ad.inputs[0]); l.new(n2.outputs['Fac'],ad.inputs[1]); fm=N(n,'ShaderNodeMapRange'); fm.inputs[1].default_value=.86; fm.inputs[2].default_value=1.30; l.new(ad.outputs[0],fm.inputs[0]); mx=N(n,'ShaderNodeMix',data_type='RGBA'); l.new(fm.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.012,.13,.20,1); mx.inputs[7].default_value=(.60,.70,.73,1); l.new(mx.outputs[2],b.inputs['Base Color']); rr_=N(n,'ShaderNodeMapRange'); rr_.inputs[3].default_value=.05; rr_.inputs[4].default_value=.7; l.new(fm.outputs[0],rr_.inputs[0]); l.new(rr_.outputs[0],b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.8
    ys=np.concatenate([np.linspace(0,9,150),np.linspace(9.3,90,110)]); nx_=170; Vw=[(0,0,0)]*(len(ys)*nx_); me=bpy.data.meshes.new('w'); me.from_pydata(Vw,[],[(j*nx_+i,j*nx_+i+1,(j+1)*nx_+i+1,(j+1)*nx_+i) for j in range(len(ys)-1) for i in range(nx_-1)]); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]; WAT=bpy.data.objects.new('w',me); sc.collection.objects.link(WAT)
    # the haze pass was added before this material existed, so give the water its own
def water(yf,lev,t):
    co=np.empty((len(ys),nx_,3))
    for j,d_ in enumerate(ys):
        k=1-math.exp(-d_/1.6); y=yf+d_; c0=mid(y); W_=wid(y)+3.
        for i in range(nx_):
            x=c0+W_*(2*i/(nx_-1)-1); jag=1.3*noise.noise((x*.55,t*.9,3))+.5*noise.noise((x*1.7,t*1.6,8)); yy=y+jag*math.exp(-d_/3.); h=.16*noise.noise((x*.6,y*.35+t*2.2,t*.7))+.07*noise.noise((x*1.7,y*1.1+t*3.5,t))+math.exp(-d_/3.2)*(.55*abs(noise.noise((x*.9,y*.9+t*3,t*1.4)))+.42*abs(noise.noise((x*2.3,y*2.3+t*4,t*2.2)))+.20*noise.noise((x*5.2,y*5.2,t*4)))+.30*math.exp(-((d_-.9)/.8)**2); co[j,i]=(x,yy,-6.35+(lev+6.35)*k+h*k)
    WAT.data.vertices.foreach_set('co',co.ravel()); WAT.data.update(); VY.outputs[0].default_value=yf; VT_.outputs[0].default_value=t*2.6
DROP=[]
if SHN=='DR':
    me=bpy.data.meshes.new('d'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=14,radius=1); bm.to_mesh(me); bm.free(); [setattr(p,'use_smooth',True) for p in me.polygons]; mw,n,l,b=newmat('drop'); b.inputs['Base Color'].default_value=(.75,.92,1,1); b.inputs['Roughness'].default_value=.02; b.inputs['Transmission Weight'].default_value=.9; b.inputs['IOR'].default_value=1.33; me.materials.append(mw)
    for i in range(46): o=bpy.data.objects.new('dr',me); sc.collection.objects.link(o); o.hide_render=True; DROP.append(o)
    for o in list(sc.objects):
        if o.name.startswith('Icosphere') and (Vector((o.location.x,o.location.y))-Vector((.2,-7.4))).length<2.6: bpy.data.objects.remove(o)
    bpy.ops.object.light_add(type='SPOT',location=(-2.2,-5.2,-3.2)); q=bpy.context.object; q.data.energy=420; q.data.color=(1,.70,.42); q.data.spot_size=.9; q.data.shadow_soft_size=.05; q.rotation_euler=(Vector((0,-7,-6))-q.location).to_track_quat('-Z','Y').to_euler()
    DZ=ground(0,-7.0); mp_,n,l,b=newmat('pud'); b.inputs['Base Color'].default_value=(.05,.045,.04,1); b.inputs['Roughness'].default_value=.03; b.inputs['Specular IOR Level'].default_value=1.; me=bpy.data.meshes.new('pu'); me.from_pydata([(0,0,0)]*(64*14),[],[(j*64+i,j*64+(i+1)%64,(j+1)*64+(i+1)%64,(j+1)*64+i) for j in range(13) for i in range(64)]); me.materials.append(mp_); [setattr(p,'use_smooth',True) for p in me.polygons]; PUD=bpy.data.objects.new('pu',me); sc.collection.objects.link(PUD)
TOF=dict(A=0,B=2.6,C1=6,C2=7.2,D=8.4,R0=20,LF=23,LI=25,WF=27,WI=29,AR=31,AF=33,HT=35,MW=37,V1=40,V2=42,V3=44,KC=46,KP1=49,KP2=51,KR=53,DR=55,RV=57,LO=60)
L_=lambda x,a,b: float(np.interp(x,a,b))
VC=dict(V1=(([0,10,14,19,30,42],[500,500,545,556,430,390]),([0,10,14,19,42],[620,560,590,585,640]),([0,8,14,19,28,42],[1.22,1.26,1.50,1.66,1.28,1.34]),505,-3.9),
 V2=(([0,8,18,25,30,42],[1220,1250,1240,1215,1205,1270]),([0,8,18,25,30,42],[630,600,480,500,498,590]),([0,8,18,25,30,42],[1.20,1.30,1.22,1.46,1.62,1.20]),1230,3.9),
 V3=(([0,9,12,16,20,28,36],[1330,1300,1240,870,880,960,1080]),([0,12,16,20,28,36],[590,585,585,580,480,450]),([0,9,12,16,20,28,36],[1.55,1.72,1.40,1.55,1.72,1.18,1.30]),1050,0.))
for f in range(F0,F1,STEP):
    t1=time.time(); fn=f'{ODIR}/{SHN}{f:03d}'
    if (os.path.exists(fn+'_m.png') if MAT else os.path.exists(fn+'.json') and os.path.exists(fn+'.exr')): continue
    t=f/24.+TOF[SHN]; info={}; hold=lambda a,k:a*(math.sin(t*1.1*k)*.6+math.sin(t*2.3*k+1)*.4); wave(t); st=0.; K_=None; ys_=None; ksc=.98; hit=None
    beat=(lambda ph:.10*max(0,math.sin((f%12)/12*math.pi*2-ph*.10))**2) if SHN in('LF','LI') else (lambda ph:0)
    for o,yw,s,ph in WAIT:
        o.scale=(s,s,s*(1+.007*math.sin(t*2.4+ph))); o.rotation_euler=(.012*math.sin(t*1.3+ph),.010*math.sin(t*1.7+ph*2),yw+.03*math.sin(t*.9+ph))
        if SHN in('LF','LI','MW'):
            if not hasattr(o,'z0_') and 'z0' not in o: o['z0']=o.location.z
            o.location.z=o['z0']+(beat(ph) if SHN!='MW' else .13*max(0,math.sin(t*9+ph*2))**2)
    if SHN=='A': u=sm(min(1,f/61)); K_=FD['A'][f]; xs,ya=(-1.55,1.55),(-.10,.10); camset((.95-.45*u+hold(.01,1),-8.9+1.9*u,2.75-.85*u+hold(.01,1.3)),(.05,6,1.75+.30*u),24,5.6,8.9-1.9*u)
    if SHN=='B': u=f/81.; K_=FD['B'][f]; sb=sm(max(0,min(1,(f-44)/14.))); hx_=.80+.52*sb; xs,ya=(-hx_,hx_),(-.30,.30); camset((.34-.22*u+hold(.006,1),-4.75+.50*u,1.80+hold(.006,1.4)),(0,0,2.06),45,2.0,4.5-.5*u)
    if SHN=='R0': u=sm(f/79.); camset((-1.9+2.3*u+hold(.02,1),-17.5+4.6*u,-5.35+7.4*u**1.3+hold(.02,1.3)),(.2*u,2.+4*u,-3.4+4.3*u),22+3*u,5.6,17-5*u)
    if SHN in('LF','LI'): s=-1 if SHN=='LF' else 1; u=f/47.; camset((s*(5.0+hold(.02,2)),-6.6+3.3*u,1.30+hold(.03,2)),(s*9.6,-3.4+3.6*u,1.30),33,2.8,4.6)
    if SHN in('WF','WI'):
        s=-1 if SHN=='WF' else 1; u=sm(min(1,f/40.)); x=s*(5.6-.036*f); K_=E2[SHN][f]; xs,ya=(x,),(-.08*-s,); K_=[dict(K_[0])]; b=.02*math.sin(f*.4); camset((x-s*(2.5+.35*u),-1.6-.35*u,.42+.72*u+b),(x+s*.15,0,.40+1.38*u+b),32-3*u,2.6,3.0+.45*u)
    if SHN=='AR': u=f/43.; ax,ay=8.9,1.5; K_=[E2['AR'][f][0]]; xs,ya,ys_,ksc=(ax,),(.22,),(ay,),.78; camset((ax-1.62+.15*u+hold(.008,2),ay-1.95+.25*u,1.62+hold(.008,2)),(ax-.24,ay,1.47),44,2.0,2.35-.2*u)
    if SHN in('AF','HT'):
        A0,A1=Vector((8.3,1.5,1.36)),Vector((-1.10,.02,2.50))
        def apos(q): p=A0.lerp(A1,q); p.z+=.55*math.sin(math.pi*q); return p
    if SHN=='AF':
        q=L_(f,[0,6,26,35],[.16,.42,.74,.95]); p=apos(q); d=(apos(q+.01)-p).normalized(); ARW.location=p; ARW.rotation_mode='QUATERNION'; ARW.rotation_quaternion=(-d).to_track_quat('X','Z')@__import__('mathutils').Quaternion((1,0,0),f*.55); K_=E2['HD'][min(23,int(f*.6))]; xs,ya=(-1.32,1.32),(-.30,.30); camset((p.x+.85,p.y-1.15,p.z+.10),(p.x-.45,p.y,p.z-.03),30,2.2,1.35)
    if SHN=='HT':
        K_=[E2['HT'][f][0]]; xs,ya=(-1.32,),(-.30,); u=sm(min(1,f/34.)); u2=sm(max(0,min(1,(f-34)/6.))); sk=.03*math.exp(-max(0,f-10)/3.)*(f>=10)+.035*(f>35)*math.exp(-max(0,f-36)/8.)
        camset((-.15-.25*u+sk*math.sin(f*2.7),-2.80+.75*u-1.35*u2,2.02-.22*u-.25*u2+sk*math.cos(f*3.1)),(-1.25+.08*u,0,2.14+.03*u+.10*u2),42,2.2,2.9-.7*u+1.3*u2)
        ARW.rotation_mode='QUATERNION'
        if f<10: q=.80+.20*f/9.5; p=apos(q); d=(apos(q+.01)-p).normalized(); ARW.location=p; ARW.rotation_quaternion=(-d).to_track_quat('X','Z')
        else: g=f-10; ARW.location=A1+Vector((.055*g,-.03*g,.075*g-.0042*g*g)); ARW.rotation_quaternion=__import__('mathutils').Quaternion((.2,1,.1),g*.62)
        ARW.scale=(1,1,1) if f<30 else (.001,)*3; info['hitp']=tuple(A1)
    if SHN in('C1','C2'):
        s=-1 if SHN=='C1' else 1; st=f; u=f/29.; b=.035*math.sin(f*1.25); camset((s*(1.0+.9*(1-u))*-1*1.0,-.35+hold(.03,3),.92+b*.5+.12*u),(s*9,.15,1.30),25,3.2,5.6)
    if SHN=='D':
        l=TT['D'][f]-45.; fi=f-8; K_=DU['D'][f]; u=max(0,fi)/68.; st=l; ya=(-.10,-.10); sh_=0 if l<9 else .055*math.exp(-(fi-13)/5.); cx=(DU['D'][28][0]['x']+DU['D'][28][1]['x'])/2; xs=((K_[0]['x']-cx)*U,(K_[1]['x']-cx)*U); w8=max(0,-fi)/8.; camset((.75-.55*u+sh_*math.sin(f*2.7),-6.5-.9*w8+1.15*sm(u),1.42-.3*w8+sh_*math.cos(f*3.3)),(0,0,1.72+.10*u),30,3.2,6.4+.9*w8-1.1*sm(u)); hit=(l>=9,(fi-13)); info['l']=l
    if SHN=='MW': u=sm(f/63.); K_=DU['D'][min(76,52+f//3)]; cx=(K_[0]['x']+K_[1]['x'])/2; xs=((K_[0]['x']-cx)*U,(K_[1]['x']-cx)*U); ya=(0,0); camset((-7.5+9.5*u,-11.5+2.2*u,6.6-2.2*u),(-.8+1.0*u,.4,.55),25,5.6,12-2*u)
    if SHN in('V1','V2','V3'):
        l=VT[SHN][f]; K_=lerpK(F2['V'][SHN],l); X,Y,Z,c0,wx=VC[SHN]; ksc=.78; e_=U*ksc; xs=[wx+(d['x']-c0)*e_ for d in K_]; ya=[-.05,-.05]; ys_=[-.55,-.55]; hl={'V1':14,'V2':25,'V3':16}[SHN]; ts=f-min(i for i,v in enumerate(VT[SHN]) if v>=hl); sk=.05*math.exp(-ts/4.) if ts>=0 else 0; z_=L_(l,*Z); px=wx+(L_(l,*X)-c0)*e_; dist=1920/z_*e_/1.03; cz=.035+(898-L_(l,*Y))*e_; or_={'V1':.5,'V2':-.5,'V3':.4}[SHN]*(1-2*f/len(VT[SHN]))
        camset((px+or_+sk*math.sin(f*2.7),-.55-dist,max(.5,cz-.25)+sk*math.cos(f*3.1)),(px,-.55,cz+.05),35,2.8,dist); hit=(ts>=0,ts); info['l']=l; info['ts']=ts
        W_=lambda p:(wx+(p[0]-c0)*e_,-.65,.035+(898-p[1])*e_); info['w']=[[W_(d['base']),W_(d['tip'])] for d in K_]
        if K_[0].get('arrow') or K_[1].get('arrow'): info['arrow']=W_((K_[0].get('arrow') or K_[1].get('arrow')))
    if SHN=='KC':
        l=TT['KC'][f]-109; K_=DU['KC'][f]; c0=1000; xs=[(d['x']-c0)*U*.98-.6 for d in K_]; ya=(-.08,-.08); mxx=L_(l,[0,7,20,30,54],[930,930,960,1100,1190]); px=(mxx-c0)*U-.6; ds=L_(l,[0,7,12,19,24,54],[5.6,4.7,5.2,4.9,5.6,6.6]); ts=min([f-q for q in(7,24) if f>=q] or [99]); sk=.06*math.exp(-ts/4.); camset((px+.9-1.5*f/61+sk*math.sin(f*2.7),-ds,1.05+sk*math.cos(f*3.1)),(px,0,1.62),30,3.2,ds); hit=(f>=7,ts); info['l']=l; info['ts']=ts
    if SHN in('KP1','KP2'):
        K_=[DU[SHN][f][0 if SHN=='KP1' else 1]]; s=-1 if SHN=='KP1' else 1; x=s*2.6; xs,ya=(x,),(-.15 if s<0 else .15,); u=sm(f/33.); camset((x-s*(1.25-.5*u)+hold(.01,3),-2.9+.55*u,.62+.2*u),(x,0,1.75+.32*u),26,2.6,3.0-.5*u)
    if SHN=='KR':
        l=TT['KR'][f]-211; K_=DU['KR'][f]; c0=1200; xs=[(d['x']-c0)*U*.98 for d in K_]; ya=(-.06,-.06); u=sm(min(1,f/24.)); camset((.5-.4*u,-7.4+2.0*u,.75+.55*u),(0,0,1.55+.75*u),28,3.2,7.4-2.*u); info['l']=l
    if SHN=='DR':
        P0=Vector((0,-7.0,DZ)); u=sm(f/47.); camset((.55-.12*u,-8.35+.18*u,DZ+.42-.06*u),(0,-7.0,DZ+.10+.10*(1-min(1,f/12.))),55,2.4,1.42); [setattr(o,'hide_render',True) for o in DROP]; imp=13
        if f<imp: o=DROP[0]; o.hide_render=False; v_=1.05-(1.05-.02)*(f/(imp-.5))**1.6; o.location=P0+Vector((0,0,v_)); o.scale=(.030,.030,.040)
        g=(f-imp+.5); PUD.hide_render=f<imp
        if f>=imp:
            R_=.24*(1-math.exp(-g/7.))+.0025*g; co=[]
            for j in range(14):
                for i in range(64): a=i/64*6.2832; rr=R_*(j/13.)*(1+.16*noise.noise((math.cos(a)*1.6,math.sin(a)*1.6,2))+.07*noise.noise((math.cos(a)*5,math.sin(a)*5,7))); wv=.018*math.exp(-g/11.)*math.sin(rr*52-g*1.15)*math.exp(-rr*2.5); co+=[P0.x+rr*math.cos(a),P0.y+rr*math.sin(a),P0.z+.012+wv-.02*(j==13)]
            PUD.data.vertices.foreach_set('co',co); PUD.data.update(); rz=random.Random(3)
            for o in DROP[1:]:
                a=rz.uniform(0,6.283); vr_,vz=rz.uniform(.006,.020),rz.uniform(.018,.050); sz=rz.uniform(.003,.012); z=vz*g-.0021*g*g
                if z>0: o.hide_render=False; o.location=P0+Vector((math.cos(a)*vr_*g,math.sin(a)*vr_*g,z)); o.scale=(sz,sz,sz*1.15)
        water(60,-7.5,t)
    if SHN=='RV': u=sm(f/71.); water(26-41*(f/71.)**.92,-4.75+.35*u,t); K_=E2['LO'][0]; xs,ya=(-1.32,1.32),(-.3,.3); camset((-.9+.5*u+hold(.02,1),-16.4+.6*u,-3.9+.7*u+hold(.02,1.4)),(.1,2,-2.6+.5*u),24,5.6,15)
    if SHN=='LO': u=sm(f/63.); water(-40,-3.0+.35*u,t); K_=E2['LO'][f]; xs,ya=(-1.32,1.32),(-.18,.18); camset((.62-.5*u+hold(.01,1),-6.0-1.5*u,2.05+1.55*u+hold(.01,1.3)),(.05,7,1.35-.75*u),26,5.6,6.2+1.5*u)
    if RNS:
        for o,k,side,off,y0,ph,s,v in RNS:
            sp=.166*v; front=(6.6 if SHN!='D' else 5.0); x=side*(front+off-sp*st)
            if SHN=='D':   # nobody walks in front of the two kings
                lim=(1.05 if y0>.9 else 1.75 if y0>.2 else 2.55 if y0>-1 else 3.3)+off*.42; q0=side*x; x=side*(q0 if q0>lim+.8 else lim+.8*math.exp((q0-lim-.8)/.8))
            on=abs(x)<10.3; y=y0*(1 if on else 1+.10*(abs(x)-10.3)); o.data=RUN[k][int(ph+st+100)%10]; o.location=(x,y,.035 if on else ground(x,y)-.02); o.scale=(s,s,s); o.rotation_euler=(0,0,.05*math.sin(ph))
            if SHN in('C1','C2'): o.hide_render=(side!=(-1 if SHN=='C1' else 1))
    for v_,x,y,d0,s_,ob in PRS:
        n_=len(PAIR[(v_,0)]); q=(f*.95+d0); q=max(0,q); q=q%(2*(2*n_-2)) if SHN=='MW' else q; q=min(q,2*n_-1) if q<2*n_ else max(0,4*n_-2-q)
        for a_ in(0,1): ob[a_].data=PAIR[(v_,a_)][min(n_-1,int(q/2))]
    for o in LP: o.data.energy=0
    if K_:
        kk=kings(K_,xs,ya,ys_,ksc)
        if SHN not in('V1','V2','V3','AR'):
            for d,(a,b_) in zip(K_,kk):
                q_=0 if d['s']>0 else 1; a,b_=Vector(a),Vector(b_); fl=(.9+.1*math.sin(f*2.1)+.07*math.sin(f*3.7)) if q_==0 else 1.
                for h_,u_ in((0,.3),(1,.8)): LP[q_*2+h_].location=a.lerp(b_,u_)+Vector((0,-.12,0)); LP[q_*2+h_].data.energy=25*fl*(1+(2.5*sm(min(1,f/20.)) if SHN in('KP1','KP2') else 0))
                info[('fire','ice')[q_]]=[tuple(a),tuple(b_)]
    LH.data.energy=0
    if SHN in('D','KC') and 'fire' in info:
        hp=(Vector(info['fire'][0]).lerp(Vector(info['fire'][1]),.45)+Vector(info['ice'][0]).lerp(Vector(info['ice'][1]),.55))/2; info['hit']=tuple(hp); LH.location=hp+Vector((0,-.35,0)); LH.data.energy=0 if not hit[0] else (60 if SHN=='D' else 5)+230*math.exp(-hit[1]/7.)
    if SHN in('V1','V2','V3'):
        a_,b_=[Vector(w_[1]) for w_ in info['w']]; hp=(a_+b_)/2 if SHN!='V3' else a_; info['hit']=tuple(hp); LH.location=hp+Vector((0,-.3,0)); LH.data.energy=0 if not hit[0] else 120*math.exp(-hit[1]/5.)
    bpy.context.view_layer.update(); info['shot']=SHN; info['f']=f; info['t']=t
    for k in('fire','ice'):
        if k in info: info[k+'2']=[P2(v) for v in info[k]]
    if 'w' in info: info['w2']=[[P2(v) for v in w_] for w_ in info['w']]
    if 'arrow' in info: info['arrow2']=P2(info['arrow'])
    if ARW: info['arw2']=[P2(ARW.matrix_world@Vector(v)) for v in((-.6,0,0),(.44,0,0))]
    if 'hitp' in info: info['hitp2']=P2(info['hitp'])
    if K_ and SHN not in('V1','V2','V3'): info['hd']=[P2((x_,(ys_ or [0]*3)[i_],2.06*ksc/.98)) for i_,x_ in enumerate(xs)]; info['hs']=[P2(tuple(Vector((x_,(ys_ or [0]*3)[i_],.035))+Vector(((K_[i_]['hd'][0]-K_[i_]['x'])*U*ksc,0,(898-K_[i_]['hd'][1])*U*ksc)))) for i_,x_ in enumerate(xs)] if 'hd' in K_[0] else []
    if 'hit' in info: info['hit2']=P2(info['hit'])
    info['sun']=P2(c.location+sdv*4000); info['gnd']=[P2((x,0,z)) for x in(-1.5,1.5) for z in(0,1,2.5)]; info['cam']=[tuple(c.location),tuple(c.rotation_euler),cd.lens]
    if MAT: r.filepath=fn+'_m.png'; bpy.ops.render.render(write_still=True); continue
    r.filepath=fn+'.exr'; bpy.ops.render.render(write_still=True)
    json.dump(info,open(fn+'.json','w')); print(fn,round(time.time()-t1,1),flush=True)
