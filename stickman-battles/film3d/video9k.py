import sys; SHN=sys.argv[1]; F0,F1,STEP=map(int,sys.argv[2:5]); SPP=int(sys.argv[5]); RSC=float(sys.argv[6]); _O=sys.argv[7]
src=open('/home/claude/studio/usb2/f3/set3d.py').read(); sys.argv=['x','3','8','.5','zz']; exec(src[:src.index("# ------------------------------------------------------------ the place")].replace('voxel_size=.011','voxel_size=.0085')); ODIR=_O
sys.path.insert(0,'/home/claude/studio/usb2/f3'); import duel9k as U9; os.chdir('/home/claude/studio/usb2/f3'); os.makedirs(ODIR,exist_ok=True); rnd=random.Random(3); info={}; T0=time.time(); Dd=pickle.load(open('duel9k.pkl','rb')); MX=__import__('mathutils'); Mx=MX.Matrix; rad=math.radians
a0=open('arena.py').read(); s0=open('still9.py').read(); CX=160.; WX=lambda px:(px-CX)*U
exec(a0[a0.index("def nodes(nm)"):a0.index("FLOOR=rock(")]); ARENA=True; TG0={'S1':0,'S6':0}.get(SHN,(({'S2':450,'S3':440,'S4':440,'S5':340,'I1':-120,'I2':200,'C1':224,'B1':660,'C2':480,'K1':-200,'K2':200,'K3':-150,'K4':-280,'K5':-100,'K6':300}.get(SHN,160))-160)*U)
def area(loc,at,size,en,col): bpy.ops.object.light_add(type='AREA',location=loc); q=bpy.context.object; q.data.size=size; q.data.energy=en; q.data.color=col; q.rotation_euler=(Vector(at)-q.location).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; return q
if ARENA:
    exec(a0[a0.index("FLOOR=rock("):a0.index("# ---------------------------------------------------------------- the two fighters")])
    L0=a0[a0.index("w=bpy.data.worlds.new"):a0.index("def area(loc")]; exec(L0)
    area((-5.5,3.8,4.8),(-1,0,1.2),1.8,560,(1,.46,.18)); area((5.5,3.8,4.8),(1,0,1.2),1.8,560,(.30,.62,1)); area((-3.4,-5.2,4.4),(-.6,0,1.2),2.4,210,(1,.84,.72)); area((3.4,-5.2,4.4),(.8,0,1.2),2.4,190,(.76,.88,1)); area((0,9,9),(0,0,0),4,200,(.95,.88,.85))
    if TG0: area((TG0+2.4,2.8,3.6),(TG0,0,1.5),1.4,170,(.55,.80,1)); area((TG0-2.4,2.4,3.4),(TG0,0,1.5),1.3,170,(1,.62,.36))     # the same stage; only two more lamps for the close work
else:
    TGX=WX({'S2':450,'S3':440,'S4':440,'S5':340}[SHN]); CAMT=(TGX,0,1.55)
    exec(s0[s0.index("ROCK=rock("):s0.index("def pv(")].strip() if "ROCK=rock(" in s0 else ''); g0=s0[s0.index("# ground: broken rock"):s0.index("def area(loc")].replace("-1.2<x<2.8","-3.6<x<3.6"); exec(g0)
    area((TGX+2.6,3.0,3.9),CAMT,1.6,420,(.80,.92,1)); area((TGX-2.6,2.6,3.6),CAMT,1.4,380,(1,.78,.58)); area((TGX-2.9,-3.0,3.4),CAMT,1.5,95,(1,.86,.74)); area((TGX+2.8,-2.6,1.2),CAMT,1.6,42,(.55,.78,1))
def lamp(col,r_=.12): q=bpy.data.lights.new('p','POINT'); q.energy=0; q.color=col; q.shadow_soft_size=r_; o=bpy.data.objects.new('p',q); sc.collection.objects.link(o); return o
LH_,LW_,LX_,LF_=lamp((1,.40,.08)),lamp((.25,.62,1),.10),lamp((1,.90,.82),.15),lamp((1,.40,.08),.10)
bpy.ops.object.camera_add(); c=bpy.context.object; c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36; c.data.dof.use_dof=True; c.data.clip_end=3000; sc.camera=c
r=sc.render; r.engine='CYCLES'; r.use_persistent_data=True; C=sc.cycles; C.samples=SPP; C.use_denoising=True; C.use_adaptive_sampling=False; C.max_bounces=5; C.diffuse_bounces=2; C.glossy_bounces=3; C.transmission_bounces=4; C.sample_clamp_indirect=4; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1080*RSC)//2*2,int(1920*RSC)//2*2; r.resolution_percentage=100; C.use_fast_gi=True; C.fast_gi_method='REPLACE'; C.ao_bounces=1; C.ao_bounces_render=1; w.light_settings.distance=5
bpy.context.view_layer.use_pass_z=True
if hasattr(r.image_settings,'media_type'): r.image_settings.media_type='MULTI_LAYER_IMAGE'
r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'
def fmat(d): x0=d['hip'][0]; hp=Mx.Translation((0,0,d['hh']*U)); return Mx.Translation((WX(x0),0,0))@hp@Mx.Rotation(d['yaw'],4,'Z')@Mx.Rotation(d['roll'],4,'Y')@hp.inverted()
ACT=[]
def clear():
    global ACT
    for o in ACT:
        me=o.data; bpy.data.objects.remove(o)
        if me and me.users==0: bpy.data.meshes.remove(me)
    ACT=[]
class Ice:
    def __init__(s): s.V,s.F=[],[]
    def add(s,p,d,w_,L):
        if L<.004: return
        d=Vector(d).normalized(); Rm=np.array(d.to_track_quat('Y','Z').to_matrix()).T; V,Fc=blade(np.array(p)+np.array(d)*L*.5,Rm,w_,L*.5,w_*.8,L*.8); q=len(s.V); s.V+=V; s.F+=[tuple(v+q for v in f) for f in Fc]
    def done(s,m):
        if s.V: ACT.append(meshob(s.V,s.F,m))
UP=U9.fight(); 
def WP(q,t,key,z=0.):   # any body point of a fighter at any fight time, in the world
    fi=UP['P'][q]; J,P,kN,kF=U9.pose(fi,t); p={'hand':kN,'back':kF}.get(key) or J[key]; p=(p[0],p[1],z if z else {'hand':34 if q==0 else 34,'back':-22}.get(key,0)); v=U9.fwd(np.array(p,float),J['hip'],J['yaw'],J['roll']); return Vector((WX(v[0]),-v[2]*U,(898-v[1])*U))
sm=lambda u:u*u*(3-2*u); ip=lambda x,a,b: float(np.interp(x,a,b))
from scipy.interpolate import PchipInterpolator as PC
def cam(tg,az,el,dist,lens=40,fs=2.8,roll=0,foc=None):
    a,e=rad(az),rad(el); tg=Vector(tg); c.location=tg+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*dist; c.location.z=max(c.location.z,.16); c.rotation_euler=((tg-c.location).to_track_quat('-Z','Y')@MX.Quaternion((0,0,1),rad(roll))).to_euler(); c.data.lens=lens; c.data.dof.aperture_fstop=fs; c.data.dof.focus_distance=foc or (tg-c.location).length
S1K=dict(t=[20,28,36,41,51,56,61,66],x=[60,40,175,215,238,335,400,445],z=[1.22,1.25,1.32,1.32,1.36,1.22,1.28,1.45],az=[-60,-44,-16,-6,17,12,-6,-16],el=[3,3,2,1,-4,-2,1,2],d=[5.5,5.3,4.6,4.5,5.0,5.5,5.5,4.6])
KK={k:PC(S1K['t'],v) for k,v in S1K.items() if k!='t'}
HP=dict(ignite=(0,9,'hand'),melt=(0,28.5,'hand'),jab=(1,36,'hd'),cross=(1,41.2,'ch'),kick=(1,51,'ch'),catch=(0,66.4,'hand'),upper=(0,86,'hd'),roar=(0,111.5,'hip'),wall=(0,123.6,'back'),burst=(0,131.6,'back'),smash=(0,138,'ch'),fall=(0,150,'hip'),land=(1,147,'hip'),wave=(1,198,'hand'),final=(0,214.5,'hip'))
HPOS={k:WP(q,t,key) for k,(q,t,key) in HP.items()}
HPOS['jab']+=Vector((-.24,-.1,0)); HPOS['cross']=WP(0,41.3,'back')+Vector((.06,-.05,0)); HPOS['kick']=WP(0,51,'aF')+Vector((.08,0,.02)); HPOS['upper']=WP(1,86,'back')+Vector((-.02,0,.05)); HPOS['smash']=WP(1,138,'aN')+Vector((-.08,0,0)); HPOS['fall'].z=.02; HPOS['wave'].z=.05; HPOS['final'].z=.75; XA9=HPOS['final'].x+.03; XB9=WX(432); WALX=WX(592); HPOS['wall']=Vector((WALX-.12,-.05,HPOS['wall'].z)); HPOS['burst']=Vector((WALX,-.05,1.3)); HPOS['roar'].z=.05; HPOS['land'].z=.02
RR=lambda s_: random.Random(s_)
ARM=[(a_.uniform(0,1)**1.2,a_.uniform(0,6.28),a_.uniform(.2,.9),a_.uniform(.07,.24)) for a_ in[RR(7)] for _ in range(80)]
SHR=[(a_.random(),a_.uniform(0,6.283),a_.uniform(-1.1,1.1),abs(a_.gauss(0,1))*.075+.02,a_.uniform(.03,.17),(a_.gauss(0,1),a_.gauss(0,1),a_.gauss(0,1)),a_.uniform(-.25,.25)) for a_ in[RR(9)] for _ in range(230)]
GSP=[(a_.uniform(0,6.283),a_.uniform(.45,1.75),a_.uniform(.25,1.0),a_.uniform(-.2,.2),a_.uniform(0,1.5)) for a_ in[RR(12)] for _ in range(64)]
Tt=Dd[SHN]['T']; print('ready',round(time.time()-T0,1),flush=True)
for f in range(F0,min(F1,len(Tt)),STEP):
    fn=f'{ODIR}/{SHN}{f:03d}'; t1=time.time()
    if os.path.exists(fn+'.json'): continue
    t=Tt[f]; row=Dd[SHN]['fr'][f]; clear(); info={}; u=f/max(1,len(Tt)-1)
    for d in (row if t<214.5 else row[1:]):
        dd=dict(d,cape=None,x=d['hip'][0]); m=fmat(d); ob=build('h',dd,dd['x'],True)
        for o in ob: o.matrix_world=m; ACT.append(o)
        for g_ in d['strips']:
            for o in build('c',dict(dd,prims=[],cape=g_/np.array([1,1,1.6],np.float32)),CX,True): ACT.append(o)
    # ---- ice that lives and breaks
    I_=Ice(); w0,e0=WP(0,t,'hand',34),WP(0,t,'eN',42)
    if 24<=t<28.5:
        h0,h1=WP(1,24,'hand'),HPOS['melt']; v=(t-24)/4.5
        for i in range(7): q=RR(40+i); p=h0.lerp(h1,v-.035*i)+Vector((0,q.uniform(-.06,.06),q.uniform(-.07,.07)+.10*math.sin(math.pi*v))); L=q.uniform(.22,.52); I_.add(p,(-1,q.uniform(-.05,.05),q.uniform(-.06,.06)-.15*(v-.5)),L*.12,L)
    if 28.5<=t<35:
        for i in range(60): q=RR(70+i); a,b=q.uniform(-1.3,1.3),q.uniform(-1,1); sp=q.uniform(.02,.11); g=t-28.5; k=(1-math.exp(-g*.35))/.35; p=HPOS['melt']+Vector((math.cos(a)*sp*k,math.sin(b)*sp*k*.7,math.sin(a)*sp*k-.0042*g*g)); L=q.uniform(.03,.13); p.z>0 and I_.add(p,(math.sin(g*q.uniform(.2,.8)+i),math.cos(g*.5+i),q.gauss(0,1)),L*.3,L)
    if 66.6<=t<138:
        g=min(1,(t-66.6)/11.); ax=(e0-w0).normalized(); n1=ax.cross(Vector((0,1,0))).normalized(); n2=ax.cross(n1); en=w0.lerp(e0+ax*.10,max(.08,g)); V,Fc=capsule(np.array(w0-ax*.10),np.array(en),.055+.043*min(1,g*3),.045+.040*g,24,7); ns=[noise.noise(Vector(v)*16-w0*16) for v in V]; cn=[(Vector(v)-w0) for v in V]; V=[Vector(v)+(cn[i]-ax*cn[i].dot(ax)).normalized()*ns[i]*.028 for i,v in enumerate(V)]; ACT.append(meshob(V,Fc,M['ibl']))
        for u_,a,b,L in ARM:
            k=sm(max(0,min(1,(g*1.15-u_*.95)*5)))
            if k>0: dd_=(n1*math.cos(a)+n2*math.sin(a)+ax*b).normalized(); p=w0.lerp(e0+(e0-w0)*.32,u_)+dd_*.045; L2=L*(1-.45*u_)*k; I_.add(p,dd_,L2*.17,L2)
    if 138<=t<162:
        g=t-138; w8,e8=WP(0,138,'hand',34),WP(0,138,'eN',42); k=(1-math.exp(-g*.16))/.16
        for i,(u_,a,b,sp,L,dr,sp2) in enumerate(SHR):
            o_=HPOS['smash'] if i%3 else w8.lerp(e8,u_); dv=Vector((math.cos(a)*math.cos(b)*1.0-.25,math.sin(b)*.8,math.sin(a)*math.cos(b)+.25)); p=o_+dv*(.03+sp*k)-Vector((0,0,.0021*g*g))
            if p.z<.01: p.z=.01
            if p.y<-1.9: continue
            I_.add(p,Vector(dr)+dv*1.2+Vector((math.sin(g*sp2*2),math.cos(g*sp2*2),0))*.8,L*.30,L)
    if 75<t<92:
        g=sm(min(1,(t-75)/6)); b0=WP(1,t,'back'); bd=(b0-WP(1,t,'eF',-40)).normalized()
        for i in range(20): q=RR(200+i); L=q.uniform(.10,.30)*g; I_.add(b0+Vector((q.uniform(-.05,.05),q.uniform(-.05,.05),q.uniform(-.05,.05))),bd+Vector((q.uniform(-.7,.7),q.uniform(-.7,.7),q.uniform(-.7,.7))),L*.18,L)
    if t>=147:
        for a,q,L,dr,dl in GSP:
            k=max(0,min(1,(t-147-dl-q*1.2)/2.2)); k=1-(1-k)**3; x0=HPOS['land'].x+.05; y=q*math.sin(a); 
            if math.sin(a)<-.45 and q<1.2: L*=.35
            I_.add((x0+q*math.cos(a),y,-.06),(math.cos(a)*.45+dr,math.sin(a)*.35+dr,1),L*k*.14,L*k)
        k=1-math.exp(-(t-147)/3.); n_=64; V=[(HPOS['land'].x,0,.012)]+[(HPOS['land'].x+k*1.9*(1+.28*noise.noise((math.cos(2*math.pi*i/n_)*2.2,math.sin(2*math.pi*i/n_)*2.2,4))+.1*math.sin(2*math.pi*i/n_*9))*math.cos(2*math.pi*i/n_),k*1.7*(1+.28*noise.noise((math.cos(2*math.pi*i/n_)*2.2,math.sin(2*math.pi*i/n_)*2.2,4)))*math.sin(2*math.pi*i/n_),.007) for i in range(n_)]; ACT.append(meshob(V,[(0,1+i,1+(i+1)%n_) for i in range(n_)],M['ib']))
    if t<24:                                                                        # crystals grow in his open hand
        g=sm(max(0,min(1,(t-6)/9))); p0=WP(1,t,'hand')+Vector((-.05,0,.06))
        for i in range(26): q=RR(300+i); a,b=q.uniform(0,6.28),q.uniform(-.2,1.4); d=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); L=q.uniform(.10,.34)*sm(max(0,min(1,g*1.6-q.uniform(0,.6)))); I_.add(p0+d*.03,d,L*.17,L)
        for i in range(24): q=RR(340+i); a=q.uniform(0,6.28)+t*.22*(1 if i%2 else -1); rr=(1.1-.85*g)*q.uniform(.3,1); L=q.uniform(.03,.09)*g; I_.add(p0+Vector((math.cos(a)*rr,math.sin(a)*rr*.6,q.uniform(-.35,.45)*(1.1-g*.6))),(math.sin(t*.4+i),math.cos(t*.3+i),.4),L*.35,L)
    if 120.6<=t<131.6:                                                              # the wall
        for i in range(34):
            q=RR(400+i); y=(i%17-8)*.135+q.uniform(-.04,.04); xo=q.uniform(-.13,.13)+(.10 if i<17 else -.05); L=q.uniform(1.35,2.25)*(1-.14*abs(y)); k=max(0,min(1,(t-120.6-abs(y)*.9-q.uniform(0,.5))/1.5)); k=1-(1-k)**3; I_.add((WALX+xo,y,-.1),(q.uniform(-.10,.10),q.uniform(-.08,.08)+y*.10,1),.155,L*k)
        for i in range(16): q=RR(450+i); y=q.uniform(-1.2,1.2); L=q.uniform(.25,.7)*max(0,min(1,(t-121.6)/1.5)); I_.add((WALX+q.uniform(-.45,.35),y,-.05),(q.uniform(-.7,.5),y*.4,1),L*.16,L)
    if 131.6<=t<150:
        g=t-131.6; k=(1-math.exp(-g*.10))/.10
        for i in range(190):
            q=RR(500+i); y=q.uniform(-1.1,1.1); z=q.uniform(.1,1.9); a=q.uniform(-1.,1.)+math.pi; sp=q.uniform(.02,.12); dv=Vector((math.cos(a)*1.,y*.7+q.gauss(0,.3),(z-.7)*.5+q.uniform(-.1,.6))); p=Vector((WALX+q.uniform(-.15,.15),y,z))+dv*sp*k-Vector((0,0,.0032*g*g)); p.z=max(.01,p.z); L=q.uniform(.05,.40)*(1 if p.z>.02 else .7)*(1 if i%4==0 else max(0,min(1,1.35-(g-2.6)/3.4)))
            if p.y<-1.7: continue
            I_.add(p,Vector((math.sin(g*q.uniform(-.3,.3)+i),math.cos(g*.2+i),q.gauss(0,1))),L*.22,L)
    if 109<t<119:                                                                   # the floor cannot hold him: stones lift
        St=Ice(); g=t-109; x0=WP(0,t,'hip').x
        for i in range(46): q=RR(600+i); a,rr=q.uniform(0,6.283),q.uniform(.4,1.9); L=q.uniform(.03,.13); z=max(0,g-q.uniform(0,3))*q.uniform(.05,.17); z>0 and St.add((x0+rr*math.cos(a),rr*math.sin(a)*.8,z),(math.sin(t*.15+i),math.cos(t*.12+i),.5),L*.6,L)
        St.done(CRAG)
    # ---- the great sword
    if t>=186:
        g=sm(max(0,min(1,(t-186)/9.5))); fall=max(0,min(1,(t-211.2)/3.3))**2.2; bob=.05*math.sin(t*.5)*(1-min(1,max(0,(t-209)/2))); tipz=(3.05+bob)*(1-fall)-.55*fall; S_=Ice(); Ln=3.5*g
        if t>214.5: tipz=-.55
        if g>.03:
            S_.add((XA9,0,tipz+3.5),(0,0,-1),.40*g**.5,Ln); S_.add((XA9,.0,tipz+3.42),(1,0,-.12),.11*g,.95*g); S_.add((XA9,.0,tipz+3.42),(-1,0,-.12),.11*g,.95*g); S_.add((XA9,0,tipz+3.35),(0,0,1),.10*g,.95*g)
            for i in range(12): q=RR(800+i); u_=q.uniform(.0,.8); S_.add((XA9+q.choice((-1,1))*.26*(1-u_*.8)*g,0,tipz+3.45-3.0*u_*g),(q.choice((-1,1))*1.,q.uniform(-.3,.3),q.uniform(.2,.9)),.05*g,q.uniform(.16,.42)*g)
            S_.done(M['ibl'])
        for i in range(90):                                                          # the frost of the whole valley flows into it
            q=RR(820+i); a=q.uniform(0,6.283)+t*q.uniform(.10,.28); k=max(0,min(1,(t-185-q.uniform(0,7))/5)); rr=(3.4*(1-k)+.35)*q.uniform(.6,1); al=1 if t<211 else max(0,1-(t-211)/2)
            if 0<k<1 and al>0: I_.add((XA9+rr*math.cos(a),rr*math.sin(a)*.7,tipz+q.uniform(.2,3.6)*k+.6*(1-k)),(math.sin(t*.3+i),math.cos(t*.27+i),.4),.03,q.uniform(.05,.17)*al)
    # ---- the wave that takes him
    if t>=197:
        for i in range(120):
            q=RR(950+i); u_=i/119.; x=XB9-.75+(XA9+.25-XB9+.75)*u_; y=q.gauss(0,.26); k=max(0,min(1,(t-197.6-u_*4.6)/1.1)); k=1-(1-k)**3; L=q.uniform(.14,.50)*(1.1-.35*abs(y)); I_.add((x,y,-.04),(-.55+q.uniform(-.3,.3),y*.5+q.uniform(-.2,.2),1),L*.17,L*k)
        k=max(0,min(1,(t-201.5)/4)); k=1-(1-k)**2
        if k>0: n_=48; ACT.append(meshob([(XA9,0,.013)]+[(XA9+k*1.35*(1+.3*noise.noise((math.cos(6.2832*i/n_)*2,math.sin(6.2832*i/n_)*2,9)))*math.cos(6.2832*i/n_),k*1.25*(1+.3*noise.noise((math.cos(6.2832*i/n_)*2,math.sin(6.2832*i/n_)*2,9)))*math.sin(6.2832*i/n_),.008) for i in range(n_)],[(0,1+i,1+(i+1)%n_) for i in range(n_)],M['ib']))
    if 201<=t<214.5:                                                                 # up his legs, over the chest, last the head
        prt=[('aN','kN',.085,.10,201,28,24),('aF','kF',.085,.10,201.4,-28,-24),('kN','hip',.105,.125,202.6,20,0),('kF','hip',.105,.125,202.8,-20,0),('hip','ch',.135,.165,203.8,0,0),('sh','eN',.095,.085,204.8,30,40),('sh','eF',.095,.085,204.9,-30,-40),('eN','wN',.085,.08,205.6,42,34),('eF','wF',.085,.08,205.7,-40,-22),('hd','hd',.262,.262,206.4,0,0)]
        for j_,(a,b,r1,r2,ts,z1,z2) in enumerate(prt):
            k=max(0,min(1,(t-ts)/1.3))
            if k<=0: continue
            p1,p2=WP(0,t,a,z1),WP(0,t,b,z2); p2=p1.lerp(p2,k) if a!=b else p1+Vector((.005,0,0)); r_=r1*(.6+.4*k) if a==b else r1; V,Fc=capsule(np.array(p1),np.array(p2),r_,r2*(.6+.4*k) if a==b else r2,24,7); V=[Vector(v)*1. for v in V]; cc=(p1+p2)/2; V=[v+(v-cc).normalized()*noise.noise(v*11+Vector((j_,0,0)))*.022 for v in V]; ACT.append(meshob(V,Fc,M['ibl']))
            for i in range(7): q=RR(1100+j_*20+i); c0=p1.lerp(p2,q.random()); d_=Vector((q.gauss(0,1),q.gauss(0,1)-.2,q.gauss(0,.8)+.4)).normalized(); L=q.uniform(.06,.20)*k; I_.add(c0+d_*r1*.8,d_,L*.19,L)
    if t>=214.5:
        g=t-214.5; k=(1-math.exp(-g*.13))/.13; St=Ice()
        for i in range(300):
            q=RR(1400+i); key=q.choice(('hd','ch','hip','kN','kF','eN','eF','ch','hd')); p0=WP(0,214.4,key)+Vector((q.gauss(0,.10),q.gauss(0,.10),q.gauss(0,.12))); a,b=q.uniform(0,6.283),q.uniform(-.35,1.25); sp=abs(q.gauss(0,1))*.10+.03; dv=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); p=p0+dv*sp*k-Vector((0,0,.0040*g*g)); p.z=max(.012,p.z)
            if p.y<-2.6: continue
            L=q.uniform(.04,.24); (St if i%4==0 else I_).add(p,Vector((math.sin(g*q.uniform(-.4,.4)+i),math.cos(g*.3+i),q.gauss(0,1)))+dv*.6,L*(.42 if i%4==0 else .26),L*(.6 if i%4==0 else 1))
        St.done(M['fb'])
        for i in range(46): q=RR(1800+i); a=6.283*i/46+q.uniform(-.1,.1); rr=.35+q.uniform(0,.75); kk=max(0,min(1,(g-rr*.6)/.9)); L=q.uniform(.35,1.05)*(1.15-.4*rr); I_.add((XA9+rr*math.cos(a),rr*math.sin(a),-.05),(math.cos(a)*.9,math.sin(a)*.9,1),L*.14,L*(1-(1-kk)**3))
    I_.done(M['ic'])
    # ---- camera: always moving, always close to the blow
    act=[(q_,ty) for q_,ty in Dd['hits'] if q_<=t and ty not in('melt','ignite','burst')]; sk=0
    if act: fr=min(i for i,v in enumerate(Tt) if v>=act[-1][0]-1e-6) if Tt[0]<=act[-1][0] else -99; ag=f-fr; sk=dict(jab=.030,cross=.035,kick=.06,catch=.05,upper=.06,smash=.07,fall=.06,land=.03,roar=.05,wall=.05,wave=.025,final=.12)[act[-1][1]]*math.exp(-ag/3.2) if ag<30 else 0
    J_=Vector((sk*math.sin(f*2.7),0,sk*math.cos(f*3.3)))
    if SHN=='I1': h=WP(0,t,'hand').lerp(WP(0,t,'hd'),ip(t,[3,9,13],[.0,.25,.75])); cam(h+Vector((.02,0,.02))+J_,ip(t,[2,9,13],[62,44,34]),ip(t,[2,13],[-8,-2]),ip(t,[2,8.6,9.6,13],[1.9,1.55,1.75,2.3]),42,2.2,ip(t,[2,13],[-5,3]))
    if SHN=='I2': h=WP(1,t,'hand').lerp(WP(1,t,'hd'),ip(t,[6,12,18],[.10,.30,.62])); cam(h+Vector((0,0,.03)),ip(t,[6,18],[-64,-36]),ip(t,[6,18],[8,-2]),ip(t,[6,18],[1.7,2.15]),42,2.2,ip(t,[6,18],[5,-3]))
    if SHN=='B1': cam((WX(ip(t,[94.5,101,109],[560,640,740])),0,1.35),ip(t,[94.5,109],[-26,-8]),ip(t,[94.5,109],[-6,-2]),5.6,38,3.2,ip(t,[94.5,109],[-5,3]))
    if SHN=='C1': v=ip(t,[107,118],[0,1]); cam(Vector((WX(236),0,ip(v,[0,1],[1.05,1.45])))+J_*1.0+Vector((.010*math.sin(f*2.9),0,.010*math.cos(f*3.7)))*(t>111),ip(v,[0,1],[48,-10]),ip(v,[0,1],[-9,-14]),ip(v,[0,.35,1],[3.3,4.0,4.4]),36,2.8,ip(v,[0,1],[-6,4]))
    if SHN=='C2': cam(Vector((WX(ip(t,[117.5,121,124,130.4],[330,440,505,520])),0,ip(t,[117.5,124,130.4],[1.35,1.45,1.40])))+J_,ip(t,[117.5,123,130.4],[-30,-14,6]),ip(t,[117.5,130.4],[-3,1]),ip(t,[117.5,122,130.4],[5.2,6.6,6.0]),36,3.2,ip(t,[117.5,130.4],[-3,2]))
    if SHN=='K1': cam((ip(u,[0,1],[-2.0,-1.75]),0,ip(u,[0,1],[.62,.86])),ip(u,[0,1],[-66,-52]),ip(u,[0,1],[3,1]),ip(u,[0,1],[3.9,4.3]),36,3.2,ip(u,[0,1],[-5,2]))
    if SHN=='K2': v=sm(ip(u,[.22,.95],[0,1])); cam((ip(v,[0,1],[XB9,-.55]),0,ip(v,[0,1],[1.75,3.0])),ip(v,[0,1],[34,-4]),ip(v,[0,1],[-13,-7]),ip(v,[0,1],[4.0,9.6]),36,4.,ip(v,[0,1],[5,0]))
    if SHN=='K3': v=sm(ip(t,[196.4,203.5],[0,1])); cam(Vector((ip(v,[0,1],[1.2,XA9+.05]),0,ip(v,[0,1],[.85,.98])))+J_,ip(u,[0,1],[-24,20]),ip(v,[0,1],[10,1]),ip(v,[0,1],[4.8,3.9]),38,2.8,ip(u,[0,1],[-4,3]))
    if SHN=='K4': h=WP(0,t,'hd'); cam(h+Vector((.02,0,-.04)),ip(u,[0,1],[44,34]),ip(u,[0,1],[-4,2]),ip(u,[0,1],[1.95,1.5]),44,2.2,ip(u,[0,1],[5,1]))
    if SHN=='K5': cam(Vector((ip(u,[0,1],[XA9+.55,XA9+.75]),0,ip(t,[210.6,214.4,217],[2.6,1.75,1.7])))+J_,ip(u,[0,1],[14,-10]),ip(u,[0,1],[-5,-2]),ip(t,[210.6,214.4,223],[8.6,7.0,7.6]),36,3.6,ip(u,[0,1],[-3,3]))
    if SHN=='K6': v=sm(u); cam((ip(v,[0,1],[-.55,-.25]),0,ip(v,[0,1],[1.25,1.45])),ip(v,[0,1],[-34,-20]),ip(v,[0,1],[2,-3]),ip(v,[0,1],[7.2,8.2]),36,4.5,0)
    if SHN=='S1': q={k:float(v(t)) for k,v in KK.items()}; cam(Vector((WX(q['x']),0,q['z']))+J_,q['az'],q['el'],q['d'],40,3.2,2*math.sin(t*.12))
    if SHN=='S2': v=sm(min(1,max(0,(f-6)/34))); cam(Vector((WX(ip(v,[0,1],[452,455])),0,ip(v,[0,1],[1.58,1.68])))+J_,ip(v,[0,1],[-10,-24]),ip(v,[0,1],[1,4]),ip(v,[0,1],[4.8,3.75]),42,2.2,ip(v,[0,1],[0,-5]))
    if SHN=='S3': v=sm(u); h=WP(0,t,'hd'); cam(h+Vector((.10,0,-.05))+J_,ip(v,[0,1],[46,34]),ip(v,[0,1],[-3,2]),ip(v,[0,1],[1.75,1.35]),44,2.0,4)
    if SHN=='S4': cam(Vector((WX(ip(t,[80,86,94],[455,435,385])),0,ip(t,[80,86,94],[1.35,1.45,1.75])))+J_,ip(t,[80,85,94],[20,-6,-16]),ip(t,[80,85,94],[-2,-10,-13]),ip(t,[80,85.4,87.6,94],[4.9,4.1,4.1,5.0]),40,2.6,ip(t,[80,86,94],[-3,4,2]))
    if SHN=='S5': v=ip(f,[0,14,36,43],[0,.30,.92,1]); cam(Vector((WX(ip(t,[130.4,134.4,137,140,143.6],[520,480,385,350,290])),0,ip(t,[130.4,134.4,138,143],[1.5,1.95,1.52,1.50])))+J_,ip(v,[0,1],[30,-22]),ip(v,[0,.5,1],[-3,-6,-2]),ip(v,[0,.35,1],[6.4,5.5,5.3]),40,2.6,ip(v,[0,1],[-4,6]))
    if SHN=='S6':
        v=sm(max(0,min(1,(f-13)/24))); cam(Vector((WX(ip(t,[141,147,153],[60,-90,-190])+ (520*v)),0,ip(v,[0,1],[1.05,1.10])))+J_,ip(f,[0,14,39],[12,-14,-52]),ip(v,[0,1],[3,1.5]),ip(f,[0,14,39],[6.2,5.8,6.4]),38,4.,0,None)
    hA=WP(0,t,'hd'); hot_=ip(t,[150,161,176,186,198,206],[1,.25,.25,.6,.6,0])
    LH_.location=hA+Vector((0,.12,.42)); LH_.data.energy=(1 if t>9 else .15)*(1+3.5*sm(max(0,min(1,(t-109)/3)))*(t<119))*(26 if SHN not in('S1','S6') else 34)*hot_*(.9+.1*math.sin(f*2.1)); LF_.location=WP(0,t,'back')+Vector((0,-.2,.05)); LF_.data.energy=(16 if not 122<t<131.6 else 70)*hot_*(0 if t<9 else 1); LW_.location=(w0 if t<138 and t>66 else WP(1,t,'hand'))+Vector((0,-.26,.1)); LW_.data.energy=(22*min(1,max(0,(t-66)/6)) if 66<t<138 else (24 if t<24 else 12))
    al=[(q_,ty) for q_,ty in Dd['hits'] if q_<=t]; 
    if al and Tt[0]<=al[-1][0]: ag=f-min(i for i,v in enumerate(Tt) if v>=al[-1][0]-1e-6); LX_.location=HPOS[al[-1][1]]+Vector((0,-.32,.12)); LX_.data.energy=90*math.exp(-ag/4.)*(al[-1][1] not in('land','fall','roar'))
    else: LX_.data.energy=0
    LW_.location=Vector((XA9+.5,-.9,3.6)) if 186<t<214 and SHN in('K2','K5') else LW_.location; LW_.data.energy=ip(t,[186,195],[10,160]) if 186<t<214 and SHN in('K2','K5') else LW_.data.energy
    if t>=214.5: LX_.data.energy=420*math.exp(-(t-214.5)/2.2)+24; LX_.data.color=(.62,.84,1); LX_.location=(XA9,-.7,1.1)
    bpy.context.view_layer.update(); P2=lambda v:(lambda q:(q.x*1080,(1-q.y)*1920,q.z))(w2c(sc,c,Vector(v)))
    hs=[max(0,t-.45*i) for i in range(9)]; info=dict(f=f,t=t,hA=[P2(WP(0,q,'hd')) for q in hs],hB=P2(WP(1,t,'hd')),nA=[P2(WP(0,q,'hand')) for q in hs],bA=[P2(WP(0,q,'back')) for q in hs],nB=[P2(WP(1,q,'hand')) for q in hs[:6]],bB=[P2(WP(1,q,'back')) for q in hs[:6]],foot=[P2(WP(0,q,'aF')) for q in hs],eA=P2(e0),feet=[P2(WP(0,t,'aN')),P2(WP(0,t,'aF'))],hipA=P2(WP(0,t,'hip')),sw=[P2((XA9,0,(3.05*(1-max(0,min(1,(t-211.2)/3.3))**2.2)-.55*max(0,min(1,(t-211.2)/3.3))**2.2 if t<214.5 else -.55)+z)) for z in(0,1.7,3.45)],top=P2(WP(0,t,'hip')+Vector((0,0,3.4))),wal=[P2((WALX-.16,y,z)) for y,z in((0,1.2),(0,0),(0,2.1),(-1,1),(1,1))],ft=[P2((WP(q,t,'hip').x,-.1,0)) for q in(0,1)],hits=[(min(i for i,v in enumerate(Tt) if v>=q_-1e-6),ty,P2(HPOS[ty])) for q_,ty in Dd['hits'] if Tt[0]<=q_<=t],cam=[tuple(c.location),tuple(c.rotation_euler),c.data.lens])
    r.filepath=fn+'.exr'; bpy.ops.render.render(write_still=True); json.dump(info,open(fn+'.json','w')); print(fn,round(time.time()-t1,1),flush=True)
