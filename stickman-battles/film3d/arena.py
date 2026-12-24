import sys; SPP=int(sys.argv[1]); RSC=float(sys.argv[2]); _O5=sys.argv[3]
src=open('/home/claude/studio/usb2/f3/set3d.py').read(); sys.argv=['x','3','8','.5','zz']; exec(src[:src.index("# ------------------------------------------------------------ the place")].replace('voxel_size=.011','voxel_size=.0085'))
OUT=_O5; import time; T0=time.time(); H2=pickle.load(open('heroes.pkl','rb')); rnd=random.Random(3); info={}
def nodes(nm): m,n,l,b=newmat(nm); return m,n,l,b
def meshob(V,Fc,m,loc=(0,0,0),smooth=False):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(v) for v in V],[],Fc); me.materials.append(m); [setattr(p,'use_smooth',smooth) for p in me.polygons]; o=link(me,loc); return o
# ---------------------------------------------------------------- stone that is warm on the fire side and frosted on the ice side
def rock(nm,c1,c2,bsc=2.2,brick=None,groove=False,frost=True):
    m,n,l,b=nodes(nm); g=N(n,"ShaderNodeNewGeometry"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"],sp.inputs[0]); nz=N(n,"ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=bsc; nz.inputs["Detail"].default_value=12; nz.inputs["Roughness"].default_value=.65; l.new(g.outputs["Position"],nz.inputs["Vector"]); ra=N(n,"ShaderNodeValToRGB"); ra.color_ramp.elements[0].position=.34; ra.color_ramp.elements[0].color=(*c1,1); ra.color_ramp.elements[1].position=.66; ra.color_ramp.elements[1].color=(*c2,1); l.new(nz.outputs["Fac"],ra.inputs[0]); col=ra.outputs[0]
    fine=N(n,"ShaderNodeTexNoise"); fine.inputs["Scale"].default_value=bsc*9; fine.inputs["Detail"].default_value=10; l.new(g.outputs["Position"],fine.inputs["Vector"]); b1=N(n,"ShaderNodeBump"); b1.inputs["Strength"].default_value=.5; b1.inputs["Distance"].default_value=.03; l.new(fine.outputs["Fac"],b1.inputs["Height"]); b2=N(n,"ShaderNodeBump"); b2.inputs["Strength"].default_value=.8; b2.inputs["Distance"].default_value=.18; l.new(nz.outputs["Fac"],b2.inputs["Height"]); l.new(b1.outputs[0],b2.inputs["Normal"]); nr=b2.outputs[0]
    if brick:
        br=N(n,"ShaderNodeTexBrick"); br.inputs["Scale"].default_value=1.; br.inputs["Brick Width"].default_value=brick[0]; br.inputs["Row Height"].default_value=brick[1]; br.inputs["Mortar Size"].default_value=.022; br.inputs["Mortar Smooth"].default_value=.3; cb=N(n,"ShaderNodeCombineXYZ"); ad=N(n,"ShaderNodeMath"); l.new(sp.outputs[0],ad.inputs[0]); l.new(sp.outputs[1],ad.inputs[1]); l.new(ad.outputs[0],cb.inputs[0]); l.new(sp.outputs[2],cb.inputs[1]); l.new(cb.outputs[0],br.inputs["Vector"]); b3=N(n,"ShaderNodeBump",invert=True); b3.inputs["Distance"].default_value=.10; l.new(br.outputs["Fac"],b3.inputs["Height"]); l.new(nr,b3.inputs["Normal"]); nr=b3.outputs[0]; mm=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(br.outputs["Fac"],mm.inputs[0]); l.new(col,mm.inputs[6]); mm.inputs[7].default_value=(.015,.012,.012,1); col=mm.outputs[2]
    if frost:
        nw=N(n,"ShaderNodeSeparateXYZ"); l.new(g.outputs["Normal"],nw.inputs[0]); up=N(n,"ShaderNodeMapRange"); up.inputs[1].default_value=.35; up.inputs[2].default_value=.8; l.new(nw.outputs[2],up.inputs[0]); sd=N(n,"ShaderNodeMapRange"); sd.inputs[1].default_value=.2; sd.inputs[2].default_value=2.2; l.new(sp.outputs[0],sd.inputs[0]); q=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); q.inputs[1].default_value=.40; q.inputs[2].default_value=.62; l.new(nz.outputs["Fac"],q.inputs[0]); a1=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(up.outputs[0],a1.inputs[0]); l.new(sd.outputs[0],a1.inputs[1]); a2=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(a1.outputs[0],a2.inputs[0]); l.new(q.outputs[0],a2.inputs[1]); mf=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(a2.outputs[0],mf.inputs[0]); l.new(col,mf.inputs[6]); mf.inputs[7].default_value=(.55,.72,.88,1); col=mf.outputs[2]; rr=N(n,"ShaderNodeMapRange"); rr.inputs[3].default_value=.72; rr.inputs[4].default_value=.22; l.new(a2.outputs[0],rr.inputs[0]); l.new(rr.outputs[0],b.inputs["Roughness"])
    else: b.inputs["Roughness"].default_value=.8
    if groove:   # carved rings and spokes, lava runs in them on one side, blue light on the other
        rad=N(n,"ShaderNodeVectorMath",operation='LENGTH'); cx=N(n,"ShaderNodeCombineXYZ"); l.new(sp.outputs[0],cx.inputs[0]); l.new(sp.outputs[1],cx.inputs[1]); l.new(cx.outputs[0],rad.inputs[0]); mk=None
        for R_,w_ in((1.15,.030),(2.75,.040),(2.95,.020),(4.55,.035)):
            s1=N(n,"ShaderNodeMath",operation='SUBTRACT'); s1.inputs[1].default_value=R_; l.new(rad.outputs["Value"],s1.inputs[0]); ab=N(n,"ShaderNodeMath",operation='ABSOLUTE'); l.new(s1.outputs[0],ab.inputs[0]); lt=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); lt.inputs[1].default_value=w_*1.3; lt.inputs[2].default_value=w_*.8; l.new(ab.outputs[0],lt.inputs[0])
            if mk is None: mk=lt.outputs[0]
            else: mxx=N(n,"ShaderNodeMath",operation='MAXIMUM'); l.new(mk,mxx.inputs[0]); l.new(lt.outputs[0],mxx.inputs[1]); mk=mxx.outputs[0]
        at=N(n,"ShaderNodeMath",operation='ARCTAN2'); l.new(sp.outputs[1],at.inputs[0]); l.new(sp.outputs[0],at.inputs[1]); fr=N(n,"ShaderNodeMath",operation='MULTIPLY'); fr.inputs[1].default_value=8/math.pi/2*2; l.new(at.outputs[0],fr.inputs[0]); f2=N(n,"ShaderNodeMath",operation='FRACT'); l.new(fr.outputs[0],f2.inputs[0]); s5=N(n,"ShaderNodeMath",operation='SUBTRACT'); s5.inputs[1].default_value=.5; l.new(f2.outputs[0],s5.inputs[0]); a5=N(n,"ShaderNodeMath",operation='ABSOLUTE'); l.new(s5.outputs[0],a5.inputs[0]); m5=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(a5.outputs[0],m5.inputs[0]); l.new(rad.outputs["Value"],m5.inputs[1]); sm=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); sm.inputs[1].default_value=.035; sm.inputs[2].default_value=.018; l.new(m5.outputs[0],sm.inputs[0]); bd=N(n,"ShaderNodeMapRange"); bd.inputs[1].default_value=2.96; bd.inputs[2].default_value=2.98; l.new(rad.outputs["Value"],bd.inputs[0]); be=N(n,"ShaderNodeMapRange"); be.inputs[1].default_value=4.55; be.inputs[2].default_value=4.53; l.new(rad.outputs["Value"],be.inputs[0]); q1=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(sm.outputs[0],q1.inputs[0]); l.new(bd.outputs[0],q1.inputs[1]); q2=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(q1.outputs[0],q2.inputs[0]); l.new(be.outputs[0],q2.inputs[1]); mxx=N(n,"ShaderNodeMath",operation='MAXIMUM'); l.new(mk,mxx.inputs[0]); l.new(q2.outputs[0],mxx.inputs[1]); mk=mxx.outputs[0]
        side=N(n,"ShaderNodeValToRGB"); e=side.color_ramp.elements; e[0].position=.46; e[0].color=(4.5,1.05,.10,1); e[1].position=.54; e[1].color=(.25,1.6,4.2,1); sx=N(n,"ShaderNodeMapRange"); sx.inputs[1].default_value=-5; sx.inputs[2].default_value=5; l.new(sp.outputs[0],sx.inputs[0]); l.new(sx.outputs[0],side.inputs[0]); fl=N(n,"ShaderNodeMapRange"); fl.inputs[1].default_value=.35; fl.inputs[2].default_value=.6; fl.inputs[3].default_value=.25; l.new(nz.outputs["Fac"],fl.inputs[0]); em=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(mk,em.inputs[0]); l.new(fl.outputs[0],em.inputs[1]); l.new(side.outputs[0],b.inputs["Emission Color"]); k3=N(n,"ShaderNodeMath",operation='MULTIPLY'); k3.inputs[1].default_value=1.7; l.new(em.outputs[0],k3.inputs[0]); l.new(k3.outputs[0],b.inputs["Emission Strength"]); b4=N(n,"ShaderNodeBump",invert=True); b4.inputs["Distance"].default_value=.06; l.new(mk,b4.inputs["Height"]); l.new(nr,b4.inputs["Normal"]); nr=b4.outputs[0]
    l.new(col,b.inputs["Base Color"]); l.new(nr,b.inputs["Normal"]); return m
FLOOR=rock('floor',(.022,.019,.019),(.085,.072,.066),1.6,None,True); BLOCK=rock('block',(.05,.042,.04),(.16,.135,.12),1.3,(1.5,.62)); CRAG=rock('crag',(.022,.019,.020),(.10,.085,.080),.8); STAT=rock('stat',(.045,.042,.045),(.17,.155,.15),.9); FAR1=rock('far1',(.018,.012,.011),(.07,.045,.036),.12,None,False,False); FAR2=rock('far2',(.025,.10,.27),(.17,.44,.84),.10,None,False,False)
# ---------------------------------------------------------------- the stage: a round slab hung over the abyss
R0=5.35; nA=160; V=[];Fc=[]; prof=[(0,0),(1.6,0),(3.2,0),(4.7,0),(4.72,.0),(4.78,.10),(5.28,.10),(R0,.04),(R0,-.75),(5.05,-.85),(5.0,-1.35),(4.3,-2.1),(3.1,-3.6),(1.6,-5.6),(.3,-7.6)]
for j,(q,z) in enumerate(prof):
    for i in range(nA): a=2*math.pi*i/nA; k=1+(.05*noise.noise((math.cos(a)*2,math.sin(a)*2,z)) if j>=9 else 0)+(.10*noise.noise((math.cos(a)*4,math.sin(a)*4,z*1.3)) if j>=11 else 0); V.append((q*k*math.cos(a),q*k*math.sin(a),z+(.5*noise.noise((math.cos(a)*3,math.sin(a)*3,z+5)) if j>=11 else 0)))
for j in range(len(prof)-1):
    for i in range(nA): i2=(i+1)%nA; Fc.append((j*nA+i,j*nA+i2,(j+1)*nA+i2,(j+1)*nA+i))
o=meshob(V,[f[::-1] for f in Fc],FLOOR); o.data.materials.append(BLOCK); o.data.materials.append(CRAG)
for p in o.data.polygons: j=p.index//nA; p.material_index=0 if j<7 else 1 if j<10 else 2
for i in range(26):                                                                                                         # worn blocks on the rim, broken here and there
    a=2*math.pi*i/26+.1
    if math.sin(a)<-.35 or rnd.random()<.25: continue
    h=rnd.choice((.35,.35,.5,.22)); box(5.05*math.cos(a),5.05*math.sin(a),.10+h/2,.42,.95,h,BLOCK,a+rnd.uniform(-.06,.06),.05)
# chains from the stage up into the dark
iron=metal('iron',(.10,.085,.075),.38)
def ring(c,d,up,R_=.34,r_=.085):
    d=Vector(d).normalized(); u=(Vector(up)-d*Vector(up).dot(d)).normalized(); V=[];Fc=[]; A,B=22,8
    for i in range(A):
        a=2*math.pi*i/A; ct=d*math.cos(a)*R_*1.45+u*math.sin(a)*R_; tn=ct.normalized(); w=d.cross(u)
        for j in range(B): b=2*math.pi*j/B; V.append(Vector(c)+ct+tn*math.cos(b)*r_+w*math.sin(b)*r_)
    for i in range(A):
        for j in range(B): Fc.append((i*B+j,((i+1)%A)*B+j,((i+1)%A)*B+(j+1)%B,i*B+(j+1)%B))
    return V,Fc
for x0,y0,x1,y1,z1 in((-4.6,2.4,-13,9.5,9.5),(4.6,2.4,13,9.5,9.5),(-4.9,-1.4,-12,-1.5,9),(4.9,-1.4,12,-1.5,9)):
    p0,p1=Vector((x0,y0,.0)),Vector((x1,y1,z1)); L=(p1-p0).length; n_=int(L/.74); AV=[];AF=[]
    for i in range(n_): u=(i+.5)/n_; c=p0.lerp(p1,u)-Vector((0,0,1))*1.0*math.sin(math.pi*u); V,Fc=ring(c,p1-p0,(0,0,1) if i%2 else (0.3,1,0)); q=len(AV); AV+=V; AF+=[tuple(v+q for v in f) for f in Fc]
    meshob(AV,AF,iron,smooth=True); box(x0*.985,y0*.985,.16,.7,.7,.34,iron,math.atan2(y0,x0),.05)
# ---------------------------------------------------------------- old broken pillars standing in the abyss around the stage, nobody else is here
def pillar(x,y,h,r_,lean,seed):
    n_,m_=40,30; V=[];Fc=[]
    for j in range(m_):
        z=-9+(h+9)*j/(m_-1)
        for i in range(n_):
            a=2*math.pi*i/n_; fl=1-.07*(abs(math.sin(a*8))**.6); k=1+.10*noise.noise((math.cos(a)*1.7+seed,math.sin(a)*1.7,z*.45)); zz=z+(.9*noise.noise((math.cos(a)*1.4,math.sin(a)*1.4,seed*3.1)) if j==m_-1 else 0); V.append((x+lean*z*.05+r_*fl*k*math.cos(a),y+r_*fl*k*math.sin(a),zz))
    for j in range(m_-1):
        for i in range(n_): i2=(i+1)%n_; Fc.append((j*n_+i,j*n_+i2,(j+1)*n_+i2,(j+1)*n_+i))
    Fc.append(tuple((m_-1)*n_+i for i in range(n_))); meshob(V,Fc,BLOCK,smooth=False)
    for zc in(.2,h*.62):
        if zc<h-1: cyl(x+lean*zc*.05,y,zc,r_*1.16,.34,BLOCK,40)
for q_ in((-7.4,5.6,6.4,.85,-1,1),(-10.2,10.,9.5,1.15,.6,2),(-5.0,12.5,4.6,.9,0,3),(-14.5,8.,7.5,1.2,-.5,4),(7.4,5.6,5.2,.85,1,5),(10.2,10.,10.2,1.15,-.6,6),(5.0,12.5,5.4,.9,0,7),(14.5,8.,8.4,1.2,.5,8)): pillar(*q_)
AV=[];AF=[]                                                                                                                  # frost grows on the ones on his side
# braziers: fire bowls left, blue fire right
BZ=[]
for x,y in((-3.9,3.75),(3.9,3.75)):
    cyl(x,y,.45,.26,.9,BLOCK,16,.18); cyl(x,y,1.05,.22,.36,iron,24,.52); BZ.append((x,y,1.16)); q=bpy.data.lights.new('b','POINT'); q.energy=120; q.color=(1,.36,.08) if x<0 else (.16,.50,1); q.shadow_soft_size=.25; o=bpy.data.objects.new('b',q); o.location=(x,y-.15,1.75); sc.collection.objects.link(o)
# ---------------------------------------------------------------- volcano and glacier, lava lake and ice lake
def mount(cx,cy,R_,h,m,seed,sharp,crater=0,n_=150):
    V=[];Fc=[]
    for j in range(n_):
        for i in range(n_):
            x,y=(i/(n_-1)*2-1)*R_,(j/(n_-1)*2-1)*R_; d=math.hypot(x,y)/R_; k=max(0,1-d); a=math.atan2(y,x); rd=abs(noise.noise((x*.10+seed,y*.10,seed)))*2; z=h*(k**sharp)*(1-.30*abs(math.sin(a*7+noise.noise((x*.05,y*.05,seed))*4))*(1-k))+(1-rd)*h*.16*min(1,k*3)+noise.noise((x*.35,y*.35,seed+3))*h*.035
            if crater and k>1-crater: z=min(z,h*(1-crater)**sharp*1.02-(k-(1-crater))*h*.8)
            V.append((cx+x,cy+y,z-9))
    for j in range(n_-1):
        for i in range(n_-1): q=j*n_+i; Fc.append((q,q+1,q+n_+1,q+n_))
    return meshob(V,Fc,m,smooth=True)
m,n,l,b=nodes('volc'); g=N(n,"ShaderNodeNewGeometry"); mp=N(n,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.16,.16,.035); l.new(g.outputs["Position"],mp.inputs[0]); nz=N(n,"ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=1.; nz.inputs["Detail"].default_value=7; nz.inputs["Distortion"].default_value=.7; l.new(mp.outputs[0],nz.inputs["Vector"]); s1=N(n,"ShaderNodeMath",operation='SUBTRACT'); s1.inputs[1].default_value=.5; l.new(nz.outputs["Fac"],s1.inputs[0]); ab=N(n,"ShaderNodeMath",operation='ABSOLUTE'); l.new(s1.outputs[0],ab.inputs[0]); r_=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); r_.inputs[1].default_value=.009; r_.inputs[2].default_value=.0; l.new(ab.outputs[0],r_.inputs[0]); b.inputs["Base Color"].default_value=(.018,.013,.013,1); b.inputs["Roughness"].default_value=.9; b.inputs["Emission Color"].default_value=(1,.17,.012,1); k3=N(n,"ShaderNodeMath",operation='MULTIPLY'); k3.inputs[1].default_value=3.2; l.new(r_.outputs[0],k3.inputs[0]); l.new(k3.outputs[0],b.inputs["Emission Strength"]); VOL=m
mount(-64,120,46,50,VOL,3,1.35,.12); mount(-88,120,42,34,FAR1,5,1.1); mount(-16,150,40,24,FAR1,8,1.1)
mount(56,116,42,48,FAR2,11,1.7); mount(70,104,36,40,FAR2,14,1.6); mount(20,140,38,34,FAR2,17,1.6); mount(98,120,44,44,FAR2,21,1.5)
m,n,l,b=nodes('lake'); g=N(n,"ShaderNodeNewGeometry"); v=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); nn=N(n,"ShaderNodeTexNoise"); nn.inputs["Scale"].default_value=.5; l.new(g.outputs["Position"],nn.inputs["Vector"]); mv=N(n,"ShaderNodeMix",data_type='VECTOR'); mv.inputs[0].default_value=.55; l.new(g.outputs["Position"],mv.inputs[4]); l.new(nn.outputs["Color"],mv.inputs[5]); v.inputs["Scale"].default_value=.55; l.new(mv.outputs[1],v.inputs["Vector"]); r_=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); r_.inputs[1].default_value=.16; r_.inputs[2].default_value=.0; l.new(v.outputs[0],r_.inputs[0]); b.inputs["Base Color"].default_value=(.02,.012,.01,1); b.inputs["Roughness"].default_value=.7; b.inputs["Emission Color"].default_value=(1,.20,.015,1); k3=N(n,"ShaderNodeMath",operation='MULTIPLY'); k3.inputs[1].default_value=8; l.new(r_.outputs[0],k3.inputs[0]); l.new(k3.outputs[0],b.inputs["Emission Strength"]); LAV=m
meshob([(-160,-20,-8.6),(0,-20,-8.6),(0,170,-8.6),(-160,170,-8.6)],[(0,1,2,3)],LAV)
m,n,l,b=nodes('icel'); g=N(n,"ShaderNodeNewGeometry"); v=N(n,"ShaderNodeTexVoronoi",feature='DISTANCE_TO_EDGE'); v.inputs["Scale"].default_value=.30; l.new(g.outputs["Position"],v.inputs["Vector"]); r_=N(n,"ShaderNodeMapRange"); r_.inputs[1].default_value=.06; r_.inputs[2].default_value=.0; l.new(v.outputs[0],r_.inputs[0]); mx=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(r_.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(.03,.14,.26,1); mx.inputs[7].default_value=(.7,.85,.95,1); l.new(mx.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.12; b.inputs["Emission Color"].default_value=(.05,.3,.7,1); b.inputs["Emission Strength"].default_value=.18; meshob([(0,-20,-8.6),(160,-20,-8.6),(160,170,-8.6),(0,170,-8.6)],[(0,1,2,3)],m)
# ---------------------------------------------------------------- the two fighters
SC=1.0; XF,XI=-2.02,2.02
def wp(d,p,x,yaw,z=40): v=Vector(Q((p[0]-d['x'],p[1]-GYP,z))); v.rotate(Matrix.Rotation(yaw,3,'Z')); return Vector((x,0,.0))+v*SC
for d,x,yw in((H2[0],XF,-.16),(H2[1],XI,.16)):
    ob=build('h',d,d['x'],True)
    for g_ in d['strips']: ob+=[o for o in build('c',dict(d,prims=[],cape=g_),d['x'],True)]
    place(ob,(x,0,0),yw,SC); k='f' if d['s']>0 else 'i'; info[k]=dict(hand=tuple(wp(d,d['hand'],x,yw,42)),back=tuple(wp(d,d['back'],x,yw,-22)),head=tuple(wp(d,d['head'],x,yw,0)),hip=tuple(wp(d,d['hip'],x,yw,0)))
hf,hi=Vector(info['f']['hand']),Vector(info['i']['hand']); CEN=(hf+hi)/2+Vector((.0,0,.04)); info['cen']=tuple(CEN)
# ice: spikes break out of the floor behind and around him, a lance storm flies from his hand
AV=[];AF=[]
def spike(c,d,w_,L):
    d=Vector(d).normalized(); Rm=np.array(d.to_track_quat('Y','Z').to_matrix()).T; V,Fc=blade(np.array(c)+np.array(d)*L*.5,Rm,w_,L*.5,w_*.8,L*.8); q=len(AV); AV.extend(V); AF.extend([tuple(v+q for v in f) for f in Fc])
for i in range(74):
    x=XI+rnd.uniform(-.35,1.9); y=rnd.uniform(-1.5,1.9); d_=math.hypot(x-XI,y)
    if d_<.62 or (abs(y)<.5 and x<XI+.5): continue
    L=rnd.uniform(.25,1.0)*(1.25 if y>.3 or x>XI+.8 else .45); spike((x,y,-.06),((x-XI)*.35+rnd.uniform(-.2,.2),y*.22+rnd.uniform(-.2,.2),1),L*.13,L)
for i in range(46): u=rnd.random(); p=hi.lerp(CEN,.10+.82*u); rr=.05+.13*rnd.random(); a=rnd.uniform(0,6.28); L=rnd.uniform(.16,.46); spike(p+Vector((0,math.cos(a)*rr,math.sin(a)*rr)),(-1,rnd.uniform(-.06,.06),rnd.uniform(-.05,.05)),L*.11,L)
ob=meshob(AV,AF,M['ic']); 
V=[(XI+.15+0,0,.012)]; n_=64                                                                                                # frozen floor under him
for i in range(n_): a=2*math.pi*i/n_; q=1.75*(1+.28*noise.noise((math.cos(a)*2.2,math.sin(a)*2.2,4))+.10*math.sin(a*9)); V.append((XI+.2+q*math.cos(a)*1.05,q*math.sin(a),.006))
meshob(V,[(0,1+i,1+(i+1)%n_) for i in range(n_)],M['ib'])
# rock torn loose, hanging in the pull of the two powers
for i in range(34):
    a=rnd.uniform(0,6.28); q=rnd.uniform(.5,3.6); s_=rnd.uniform(.015,.06); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=s_,location=(CEN.x+q*math.cos(a),rnd.uniform(-1.4,1.6),max(.1,1.2+q*math.sin(a)*.6))); o=bpy.context.object; o.data.materials.append(CRAG)
    for v in o.data.vertices: v.co*=1+.5*noise.noise(v.co*9+Vector((i,0,0)))
    if (Vector((o.location.x,0,o.location.z))-Vector((XF,0,1.2))).length<.9 or (Vector((o.location.x,0,o.location.z))-Vector((XI,0,1.2))).length<.9: bpy.data.objects.remove(o)
# ---------------------------------------------------------------- light and sky
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=N(n,"ShaderNodeTexCoord"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(tc.outputs["Generated"],sp.inputs[0])
hx=N(n,"ShaderNodeMapRange"); hx.inputs[1].default_value=-.55; hx.inputs[2].default_value=.45; l.new(sp.outputs[0],hx.inputs[0]); lo=N(n,"ShaderNodeValToRGB"); e=lo.color_ramp.elements; e[0].color=(.80,.16,.030,1); e[1].color=(.07,.24,.42,1); q=e.new(.50); q.color=(.26,.15,.20,1); l.new(hx.outputs[0],lo.inputs[0]); hi_=N(n,"ShaderNodeValToRGB"); e=hi_.color_ramp.elements; e[0].color=(.050,.016,.022,1); e[1].color=(.008,.022,.055,1); l.new(hx.outputs[0],hi_.inputs[0]); vz=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); vz.inputs[1].default_value=.02; vz.inputs[2].default_value=.42; l.new(sp.outputs[2],vz.inputs[0]); mx=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(vz.outputs[0],mx.inputs[0]); l.new(lo.outputs[0],mx.inputs[6]); l.new(hi_.outputs[0],mx.inputs[7])
mp=N(n,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1.5,1.5,4.2); l.new(tc.outputs["Generated"],mp.inputs[0]); cn=N(n,"ShaderNodeTexNoise"); cn.inputs["Scale"].default_value=1.5; cn.inputs["Detail"].default_value=12; cn.inputs["Roughness"].default_value=.62; cn.inputs["Distortion"].default_value=.6; l.new(mp.outputs[0],cn.inputs["Vector"]); cr=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); cr.inputs[1].default_value=.44; cr.inputs[2].default_value=.70; l.new(cn.outputs["Fac"],cr.inputs[0]); cc=N(n,"ShaderNodeValToRGB"); e=cc.color_ramp.elements; e[0].color=(1.0,.24,.05,1); e[1].color=(.14,.32,.52,1); q=e.new(.5); q.color=(.42,.30,.36,1); l.new(hx.outputs[0],cc.inputs[0]); mc=N(n,"ShaderNodeMix",data_type='RGBA'); cf=N(n,"ShaderNodeMath",operation='MULTIPLY'); cf.inputs[1].default_value=.75; l.new(cr.outputs[0],cf.inputs[0]); l.new(cf.outputs[0],mc.inputs[0]); l.new(mx.outputs[2],mc.inputs[6]); l.new(cc.outputs[0],mc.inputs[7])
md=Vector((.0,1,.262)).normalized(); dt=N(n,"ShaderNodeVectorMath",operation='DOT_PRODUCT'); dt.inputs[1].default_value=md; l.new(tc.outputs["Generated"],dt.inputs[0]); mo=N(n,"ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); mo.inputs[1].default_value=math.cos(.090); mo.inputs[2].default_value=math.cos(.086); l.new(dt.outputs["Value"],mo.inputs[0]); mt=N(n,"ShaderNodeTexNoise"); mt.inputs["Scale"].default_value=11; mt.inputs["Detail"].default_value=8; l.new(tc.outputs["Generated"],mt.inputs["Vector"]); mr=N(n,"ShaderNodeValToRGB"); mr.color_ramp.elements[0].position=.38; mr.color_ramp.elements[0].color=(.62,.52,.50,1); mr.color_ramp.elements[1].position=.62; mr.color_ramp.elements[1].color=(1.55,1.42,1.32,1); l.new(mt.outputs["Fac"],mr.inputs[0]); hd=N(n,"ShaderNodeMath",operation='MULTIPLY_ADD'); hd.inputs[1].default_value=-.55; hd.inputs[2].default_value=1; l.new(cr.outputs[0],hd.inputs[0]); mf=N(n,"ShaderNodeMath",operation='MULTIPLY'); l.new(mo.outputs[0],mf.inputs[0]); l.new(hd.outputs[0],mf.inputs[1]); mm=N(n,"ShaderNodeMix",data_type='RGBA'); l.new(mf.outputs[0],mm.inputs[0]); l.new(mc.outputs[2],mm.inputs[6]); l.new(mr.outputs[0],mm.inputs[7]); l.new(mm.outputs[2],n["Background"].inputs[0]); n["Background"].inputs[1].default_value=.55
def area(loc,at,size,en,col): bpy.ops.object.light_add(type='AREA',location=loc); q=bpy.context.object; q.data.size=size; q.data.energy=en; q.data.color=col; q.rotation_euler=(Vector(at)-q.location).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; return q
area((-6.5,3.6,4.8),(XF,0,1.2),1.8,620,(1,.42,.14)); area((6.5,3.6,4.8),(XI,0,1.2),1.8,430,(.28,.60,1)); area((-2.6,-5.6,4.6),(XF,0,1.2),2.4,340,(1,.80,.64)); area((2.6,-5.6,4.6),(XI,0,1.2),2.4,160,(.72,.86,1)); area((0,9,9),(0,0,0),4,200,(.95,.88,.85))
def pt(p,c_,e_,r_): q=bpy.data.lights.new('p','POINT'); q.energy=e_; q.color=c_; q.shadow_soft_size=r_; o=bpy.data.objects.new('p',q); o.location=p; sc.collection.objects.link(o)
pt(CEN+Vector((0,-.35,.1)),(1,.86,.80),60,.25); pt(hf+Vector((.25,-.30,0)),(1,.36,.07),70,.15); pt(hi+Vector((-.2,-.30,0)),(.22,.58,1),70,.15); pt(Vector(info['f']['back'])+Vector((-.05,-.2,.05)),(1,.36,.07),34,.12)
bpy.ops.object.camera_add(location=(.0,-7.4,.86)); c=bpy.context.object; c.data.lens=35; c.rotation_euler=(Vector((0,0,1.42))-c.location).to_track_quat('-Z','Y').to_euler(); sc.camera=c; c.data.dof.use_dof=True; c.data.dof.focus_distance=7.6; c.data.dof.aperture_fstop=3.2; c.data.clip_end=3000
r=sc.render; r.engine='CYCLES'; C=sc.cycles; C.samples=SPP; C.use_denoising=True; C.use_adaptive_sampling=True; C.adaptive_threshold=.03; C.max_bounces=6; C.transmission_bounces=5; C.sample_clamp_indirect=5; sc.view_settings.view_transform='Standard'; r.resolution_x,r.resolution_y=int(1920*RSC),int(1080*RSC); r.resolution_percentage=100; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'
bpy.context.view_layer.update(); P2=lambda v:(lambda q:(q.x*1920,(1-q.y)*1080,q.z))(w2c(sc,c,Vector(v)))
info['p2']={k:{a:P2(v) for a,v in info[k].items()} for k in('f','i')}; info['c2']=P2(CEN); info['bz2']=[P2(v) for v in BZ]; info['ft']=[P2((XF,-.2,0)),P2((XI,-.2,0))]; json.dump(info,open(OUT+'.json','w')); print('ready',round(time.time()-T0),flush=True)
def rd(p): im=bpy.data.images.load(p); W_,H_=im.size; a=np.empty(W_*H_*4,np.float32); im.pixels.foreach_get(a); return a.reshape(H_,W_,4)[::-1].copy()
r.filepath=OUT+'.exr'; bpy.ops.render.render(write_still=True); np.save(OUT+'.npy',rd(OUT+'.exr')[...,:3]); print('render',round(time.time()-T0),flush=True)
m=bpy.data.materials.new('z'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); cd=n.new('ShaderNodeCameraData'); e=n.new('ShaderNodeEmission'); mo=n.new('ShaderNodeOutputMaterial'); ml=n.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.01; l.new(cd.outputs['View Z Depth'],ml.inputs[0]); l.new(ml.outputs[0],e.inputs['Strength']); l.new(e.outputs[0],mo.inputs['Surface'])
bpy.context.view_layer.material_override=m; w.node_tree.nodes['Background'].inputs[1].default_value=0; [setattr(o,'hide_render',True) for o in sc.objects if o.type=='LIGHT']; r.film_transparent=True; C.samples=1; C.use_adaptive_sampling=False; C.use_denoising=False; C.max_bounces=0; C.filter_width=.01; c.data.dof.use_dof=False; r.filepath=OUT+'_z.exr'; bpy.ops.render.render(write_still=True); a=rd(OUT+'_z.exr'); np.save(OUT+'_d.npy',np.where(a[...,3]<.5,9999,a[...,0]*100).astype(np.float32)); print('done',round(time.time()-T0),flush=True)
