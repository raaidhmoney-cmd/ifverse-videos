"""Short 5 - everything modelled in real 3D: jet, runway, people, bikes. World moves past; jet flies toward -Y."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib3d import *; from mathutils import Matrix, Euler; import bmesh
F32=np.float32
def noise3(x): return noise.noise(Vector(x))
class Rig:
    """a group of parts hanging on one empty"""
    def __init__(s,parent=None):
        s.o=bpy.data.objects.new('rig',None); bpy.context.scene.collection.objects.link(s.o); s.o.rotation_mode='XYZ'
        if parent: s.o.parent=parent.o if isinstance(parent,Rig) else parent
    def add(s,*obs):
        for ob in obs: ob.parent=s.o
        return obs[0] if len(obs)==1 else obs
    def at(s,loc=None,rot=None,sc=None):
        if loc is not None: s.o.location=loc
        if rot is not None: s.o.rotation_euler=[math.radians(a) for a in rot]
        if sc is not None: s.o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc
        return s
def lathe(prof,m,seg=48,axis='Y',keep=None,g=None,mats=None):
    """prof=[(pos,radius,zoff)] along the axis; keep(ang,i)->material index or None to leave a hole"""
    V=[];F_=[];MI=[]
    for p,r,z in prof:
        for k in range(seg): a=2*math.pi*k/seg; V.append((r*math.sin(a),p,r*math.cos(a)+z))
    for i in range(len(prof)-1):
        for k in range(seg):
            q=keep((k+.5)/seg*360,i) if keep else 0
            if q is None: continue
            k2=(k+1)%seg; F_.append((i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k)); MI.append(q)
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F_); me.update()
    for mm in (mats or [m]): me.materials.append(mm)
    me.polygons.foreach_set('material_index',MI); o=add(me,None,g,smooth=True); return o
def slab(pts,th,m,g=None,bev=.03):
    """flat wing-like shape: pts are the 3D outline, th=(root,tip) handled per point"""
    n=len(pts); V=[(x,y,z+t/2) for (x,y,z),t in zip(pts,th)]+[(x,y,z-t/2) for (x,y,z),t in zip(pts,th)]; F_=[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('w'); me.from_pydata(V,[],F_); me.update(); o=add(me,m,g,bev=bev); return o
def torus(R,r,m,g=None,seg=40):
    V=[];F_=[]; q=12
    for i in range(seg):
        a=2*math.pi*i/seg
        for j in range(q): b=2*math.pi*j/q; V.append((r*math.sin(b),(R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a)))
    for i in range(seg):
        for j in range(q): F_.append((i*q+j,i*q+(j+1)%q,((i+1)%seg)*q+(j+1)%q,((i+1)%seg)*q+j))
    me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F_); me.update(); return add(me,m,g,smooth=True)
class Tube:
    """a bendy limb: rebuilt every frame from shoulder, bend and hand"""
    def __init__(s,m,r,g=None,r2=None):
        s.cu=bpy.data.curves.new('tube','CURVE'); s.cu.dimensions='3D'; s.cu.bevel_depth=1; s.cu.bevel_resolution=5; s.cu.resolution_u=10; s.cu.use_fill_caps=True; sp=s.cu.splines.new('NURBS'); sp.points.add(4); sp.order_u=4; sp.use_endpoint_u=True; s.r=r; s.r2=r2 or r; s.cu.materials.append(m)
        s.o=bpy.data.objects.new('tube',s.cu); bpy.context.scene.collection.objects.link(s.o); s.o.pass_index=g or grp()
    def set(s,a,b,pole,l1,l2):
        a,b=Vector(a),Vector(b); d=b-a; L=min(d.length,(l1+l2)*.995); u=d.normalized(); b=a+u*L; x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); p=Vector(pole); p=(p-u*p.dot(u)).normalized(); k=a+u*x+p*h
        P=[a,a.lerp(k,.72),k,k.lerp(b,.28),b]
        for i,(q,c) in enumerate(zip(s.cu.splines[0].points,P)): q.co=(*c,1); q.radius=s.r+(s.r2-s.r)*i/4
        return k,b
FACES=[]; OLD=[]
def mitten(r,sx,m):
    """one smooth cartoon hand: wrist at the origin, fingers along +Z, thumb toward sx"""
    bm=bmesh.new()
    def blob(c,rad,sc=(1,1,1)):
        g=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
        for v in g['verts']: v.co=Vector((v.co.x*rad*sc[0]+c[0],v.co.y*rad*sc[1]+c[1],v.co.z*rad*sc[2]+c[2]))
    def cap(a,b,r0,r1):
        a,b=Vector(a),Vector(b)
        for i in range(9): u=i/8; blob(a.lerp(b,u),r0+(r1-r0)*u)
    blob((0,0,.62*r),r,(.98,.62,.92)); cap((0,0,-.1*r),(0,0,.5*r),.62*r,.7*r)
    for q,L in((-1,1.90),(0,2.12),(1,1.96)): cap((q*.40*r,0,1.0*r),(q*.50*r,-.14*r,L*r),.32*r,.28*r)
    cap((sx*.55*r,-.05*r,.35*r),(sx*1.40*r,-.2*r,1.08*r),.34*r,.27*r)
    me=bpy.data.meshes.new('hand'); bm.to_mesh(me); bm.free(); o=add(me,m,None,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=r*.09; md.use_smooth_shade=True
    sm=o.modifiers.new('s','SMOOTH'); sm.factor=.7; sm.iterations=6
    return o
def hairback(R,m,cut=83.):
    """back-of-head hair as one clean shell: its edge is a true circle behind the ears, so it never looks jagged"""
    V=[(0,R*1.035,0)]; F_=[]; n=96; rings=[(cut*i/24,1.035) for i in range(1,25)]+[(cut+1.2,.99)]
    for th,rr in rings:
        t=math.radians(th); V+=[(R*rr*math.sin(t)*math.cos(2*math.pi*j/n),R*rr*math.cos(t),R*rr*.95*math.sin(t)*math.sin(2*math.pi*j/n)) for j in range(n)]
    F_+=[(0,1+j,1+(j+1)%n) for j in range(n)]
    for i in range(len(rings)-1):
        a=1+i*n; F_+=[(a+j,a+n+j,a+n+(j+1)%n,a+(j+1)%n) for j in range(n)]
    me=bpy.data.meshes.new('hairback'); me.from_pydata(V,[],F_); me.update(); return add(me,m,None,smooth=True)
class Person:
    """round-headed cartoon person, faces -Y. origin = middle of the hips. All sizes in metres."""
    def __init__(s,skin=(250,204,168),shirt=(230,70,60),stripe=None,pants=(70,90,150),shoe=(250,250,250),hair=(120,70,40),style='boy',R=.34,bodyh=.55,bodyw=.24,parent=None,sleeve=None,limb=.062,brow=None,capc=(255,200,58),capb=(238,120,40),band=(3,),fx={}):
        s.capc=capc; s.capb=capb
        s.R=R; s.root=Rig(parent); s.bh=bodyh; s.bw=bodyw; M=lambda c,**k:mat(c,0,rough=k.pop('rough',.55),**k); s.sk=M(skin); sh=M(shirt,rough=.8); inkm=M((34,24,34),rough=.35); W=M((255,255,255),rough=.25); hr=M(hair,rough=.7); g=grp()
        prof=[(-.06,.02),(-.05,bodyw*.80),(.04,bodyw*.98),(bodyh*.35,bodyw),(bodyh*.7,bodyw*.88),(bodyh*.9,bodyw*.66),(bodyh,bodyw*.32),(bodyh+.02,.01)]
        s.body=s.root.add(lathe([(z,r,0) for z,r in prof],None,32,mats=[sh,M(stripe) if stripe else sh],keep=lambda a,i:(1 if stripe and i in band else 0))); sb=s.body.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=2; s.root.add(ball((0,0,.035),bodyw*.93,M(pants,rough=.85),None,(1,.86,.52),sub=5)); s.body.rotation_euler=(math.radians(90),0,0); s.body.scale=(1,1,-1) if False else (1,1,1)
        cr=s.root.add(torus(bodyw*.40,.024*bodyw/.24,M(stripe or tuple(min(255,int(v*1.25+18)) for v in shirt),rough=.8))); cr.rotation_euler=(0,math.radians(90),0); cr.location=(0,0,bodyh*.955)
        s.neck=Rig(s.root).at((0,0,bodyh+R*.99)); H=s.neck; gh=grp()
        s.root.add(cyl((0,0,bodyh-.06),(0,0,bodyh+R*.22),min(R*.26,bodyw*.46),s.sk)); H.add(ball((0,0,0),R,s.sk,gh,(1,.96,.95),sub=5)); [H.add(ball((sx*R*1.03,.0,-.06*R),R*.20,s.sk,None,(.62,.9,1.18),sub=4)) for sx in(-1,1)]; ek=M(tuple(int(v*k_) for v,k_ in zip(skin,(.86,.66,.62)))); [H.add(ball((sx*R*1.12,-.09*R,-.06*R),R*.085,ek,None,(.5,.6,1.2),sub=3)) for sx in(-1,1)]
        # hand-drawn face on a patch that hugs the head
        V=[];F_=[];nu,nv_=48,48; RR=R*1.014
        for j in range(nv_+1):
            for i in range(nu+1):
                x=(-1+2*i/nu); z=(-1+2*j/nv_); k=max(1e-6,math.hypot(x,z)); m_=max(abs(x),abs(z)); x,z=x*m_/k*.985,z*m_/k*.985; V.append((x*RR,-math.sqrt(max(0,1-x*x-z*z))*RR*.96,z*RR*.95))
        F_=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv_) for i in range(nu)]; me=bpy.data.meshes.new('face'); me.from_pydata(V,[],F_); me.update(); uv=me.uv_layers.new(name='u'); 
        for lp in me.loops: v=V[lp.vertex_index]; uv.data[lp.index].uv=(.5+.43*v[0]/RR,.5+.43*v[2]/(RR*.95))
        s.img=bpy.data.images.new('face',1000,1000,alpha=True); s.img.alpha_mode='STRAIGHT'; fm=bpy.data.materials.new('face'); fm.use_nodes=True; n=fm.node_tree.nodes; l=fm.node_tree.links; bs=next(x for x in n if x.type=='BSDF_PRINCIPLED'); tx=n.new('ShaderNodeTexImage'); tx.image=s.img; s.tx=tx; tx.interpolation='Cubic'; tx.extension='CLIP'; l.new(tx.outputs[0],bs.inputs['Base Color']); l.new(tx.outputs[1],bs.inputs['Alpha']); l.new(tx.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.16; bs.inputs['Roughness'].default_value=.6; bs.inputs['Specular IOR Level'].default_value=0; fc=H.add(add(me,fm,gh,smooth=True)); fc.visible_shadow=False; FACES.append(fc)
        s.fk=dict(skin=skin,brow=brow or tuple(int(v*.72) for v in hair),fringe=(hair,style) if style in('boy','girl') else None); s.fk.update(fx)
        if style=='cap': s.fk['hy']=37
        # hair / hats
        if style in('boy','girl'):
            H.add(ball((0,R*.20,R*.10),R*1.03,hr,None,(1.03,.96,1.0),sub=5))
            if style=='boy':
                cc=M(s.capc,rough=.6); H.add(ball((0,R*.16,R*.52),R*1.05,cc,None,(1.02,1.0,.78),sub=5)); H.add(lathe([(0,R*1.095,0),(R*.13,R*1.095,0)],M(s.capb,rough=.6),44)); c=H.o.children[-1]; c.rotation_euler=(math.radians(90),0,0); c.location=(0,R*.15,R*.53); H.add(ball((0,R*.16,R*1.34),R*.11,M(s.capb),None))
            if style=='girl': s.tails=[]; [s.tails.append((sx,H.add(ball((sx*R*1.12,R*.32,-R*.28),R*.32,hr,None,(.7,.7,1.3))))) or H.add(ball((sx*R*1.05,R*.30,R*.10),R*.12,M((255,206,70)),None)) for sx in(-1,1)]
        if style=='curly':
            H.add(ball((0,R*.22,R*.12),R*1.00,hr,None,(1.02,.94,.98),sub=5)); gc=grp(); rc=random.Random(4)
            for q in range(34):
                th=rc.uniform(-.55,3.7); ph=rc.uniform(.05,1.12); d=(math.cos(th)*math.sin(ph),math.sin(th)*math.sin(ph),math.cos(ph))
                if d[1]<-.30 and d[2]<.72: continue
                H.add(ball((d[0]*R*1.02,d[1]*R*.98+R*.06,d[2]*R*1.02+R*.05),R*rc.uniform(.20,.29),hr,gc,bump=.12,sub=3))
            for q in range(6): a=math.radians(-50+20*q); H.add(ball((math.sin(a)*R*.72,-R*.58*math.cos(a)-R*.05,R*(.72+.06*math.cos(a*2))),R*.21,hr,gc,bump=.12,sub=3))
        if style=='cap':
            H.add(hairback(R,hr)); wh=M((252,250,244),rough=.6); nv=M((36,48,96),rough=.5); gd=M((250,196,70),rough=.3,metal=.3)
            H.add(lathe([(0,R*.99,0),(R*.26,R*1.0,0)],nv,40)).rotation_euler=(math.radians(90),0,0); c=H.o.children[-1]; c.location=(0,-.02*R,R*.42)
            H.add(ball((0,.0,R*.80),R*1.20,wh,None,(1,1.0,.30),sub=4)); v=H.add(ball((0,-R*.92,R*.38),R*.62,M((30,28,44),rough=.18),None,(1,.62,.10),sub=4)); v.rotation_euler=(math.radians(16),0,0); H.add(ball((0,-R*1.03,R*.60),R*.12,gd,None,(1,.5,1.15)))
        s.sh=sh; sl=M(sleeve or shirt,rough=.8); s.armL=[Tube(sl,limb*1.42,r2=limb*1.08) for _ in(0,1)]; s.hands=[Rig() for _ in(0,1)]; s.legs=[Tube(M(pants,rough=.85),limb*1.75,r2=limb*1.32) for _ in(0,1)]; s.shoes=[Rig() for _ in(0,1)]
        for i in(0,1):
            sx=-1 if i==0 else 1; hd=s.hands[i]; hr_=limb*1.45; hd.add(mitten(hr_,sx,s.sk))
            s.shoes[i].add(ball((0,-.05,0),.085,M((44,42,58) if style=='cap' else (216,58,52)),None,(.86,1.65,.75),sub=5)); s.shoes[i].add(ball((0,-.128,-.012),.066,M((252,250,244)),None,(.98,.95,.72),sub=5)); [s.shoes[i].add(box((0,-.045-.028*q,.062-.007*q),(.075,.012,.012),M((252,250,244)),rot=(math.radians(16),0,math.radians(14*(1 if q%2 else -1))),bev=.004)) for q in range(3)]; s.shoes[i].add(box((0,-.05,-.052),(.13,.27,.03),M((250,250,250)),bev=.012))
        s.limb=limb; s.shl=[ball((0,0,0),limb*1.44,sl,s.armL[i].o.pass_index,sub=4) for i in(0,1)]   # round shoulder, so the sleeve never shows a cut end
        for o_ in s.shl:
            if not o_.users_collection: bpy.context.scene.collection.objects.link(o_)
    def face(s,mood='scared',mo='grit',**k):
        import face2d; a=face2d.draw(mood=mood,mo=mo,**{**s.fk,**k}); o=s.tx.image; im=bpy.data.images.new('face',1000,1000,alpha=True); im.alpha_mode='STRAIGHT'; im.pixels.foreach_set((a[::-1].astype(F32)/255).ravel()); im.update(); s.tx.image=im   # never free the old one: a new face on the same address makes the renderer mix two people up (jobs restart every 24 frames)
    def head(s,rot=(0,0,0),off=(0,0,0),sq=1.): s.neck.o.location=(off[0],off[1],s.bh+s.R*.99+off[2]); s.neck.o.rotation_euler=[math.radians(a) for a in rot]; s.neck.o.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq)
    def limbs(s,handsW,feetW,pole=((-1,0,-.6),(1,0,-.6)),kpole=((-.25,-1,0),(.25,-1,0)),hrot=((0,0,0),(0,0,0)),srot=((0,0,0),(0,0,0)),la=(.26,.26),ll=(.34,.36)):
        bpy.context.view_layer.update(); M=s.root.o.matrix_world
        for i,sx in enumerate((-1,1)):
            a=M@Vector((sx*s.bw*.70,0,s.bh*.79)); s.shl[i].location=a; k,b=s.armL[i].set(a,handsW[i],pole[i],*la); u=(b-k).normalized(); R3=M.to_3x3().normalized(); y=R3@Vector((0,1 if u.z<.15 else -1,0)); y=(y-u*y.dot(u)).normalized(); E=(Matrix((y.cross(u),y,u)).transposed()@Euler([math.radians(a) for a in (hrot[i][0],hrot[i][1],0)],'XYZ').to_matrix()).to_euler('XYZ'); s.hands[i].at(b,[math.degrees(a) for a in E])
            s.shoes[i].o.scale=(1,)*3 if feetW else (.0001,)*3; s.legs[i].o.hide_render=not feetW
            if feetW: a=M@Vector((sx*s.bw*.46,0,.0)); k,b=s.legs[i].set(a,feetW[i],kpole[i],*ll); s.shoes[i].at(b+Vector((0,0,-.03)),srot[i])
class Strand:
    def __init__(s,m,L=.24,r=.0085,ph=0):
        s.L=L; s.ph=ph; s.cu=bpy.data.curves.new('st','CURVE'); s.cu.dimensions='3D'; s.cu.bevel_depth=r; s.cu.bevel_resolution=2; s.cu.use_fill_caps=True; sp=s.cu.splines.new('NURBS'); sp.points.add(5); sp.order_u=4; sp.use_endpoint_u=True; s.cu.materials.append(m); s.o=bpy.data.objects.new('st',s.cu); bpy.context.scene.collection.objects.link(s.o); s.o.pass_index=grp()
    def set(s,a,t,sx,back=(0,1,0)):
        b=Vector(back)
        for i,q in enumerate(s.cu.splines[0].points): u=i/5; w=u*.055*math.sin(t*26+s.ph-u*5); q.co=(*(Vector(a)+b*s.L*u+Vector((sx*(.05*u+w*.8),0,.035*math.sin(s.ph*3)*u+w-.03*u*u))),1)
class Bike:
    """rides toward -Y. origin on the ground under the pedals"""
    def __init__(s,col=(240,180,50),parent=None):
        s.root=Rig(parent); M=mat; ty=M((44,40,50),0,rough=.8); rim=M((236,240,246),0,rough=.25,metal=.4); fr=M(col,0,rough=.3); ch=M((200,206,216),0,rough=.25,metal=.6); blk=M((40,36,46),0,rough=.6); s.r=.31
        s.wh=[]; s.fork=Rig(s.root).at((0,-.36,.62))
        for k in(0,1):
            w=Rig(s.fork if k==0 else s.root).at((0,-.12,-.31) if k==0 else (0,.50,.31)); g=grp(); w.add(torus(s.r-.035,.036,ty),torus(s.r-.075,.014,rim)); [w.add(cyl((0,0,0),(0,(s.r-.08)*math.cos(a),(s.r-.08)*math.sin(a)),.0045,rim,g,seg=6)) for a in np.linspace(0,2*math.pi,11)[:-1]]; w.add(cyl((-.05,0,0),(.05,0,0),.028,ch)); s.wh.append(w)
        f=s.fork; g=grp(); f.add(*[cyl((sx*.055,-.12,-.31),(sx*.05,0,.02),.016,fr,g) for sx in(-1,1)]); f.add(cyl((0,0,0),(0,.05,.30),.022,fr,g)); f.add(cyl((-.27,.09,.36),(.27,.09,.36),.017,ch)); f.add(*[cyl((sx*.17,.09,.36),(sx*.30,.09,.36),.027,blk) for sx in(-1,1)]); f.add(cyl((0,.03,.24),(0,.09,.36),.02,ch)); f.add(ball((0,-.03,.20),.055,M((255,244,190),0,emit=.8),None,(1,.7,1)))
        g=grp(); BB=(0,.10,.30); ST=(0,.24,.68); s.root.add(cyl((0,-.33,.66),(0,.22,.62),.024,fr,g),cyl((0,-.34,.58),BB,.026,fr,g),cyl(BB,ST,.022,fr,g),cyl(BB,(0,.50,.31),.014,fr,g),cyl(ST,(0,.50,.31),.013,fr,g)); s.root.add(ball((0,.26,.72),.12,blk,None,(.8,1.25,.36)))
        def arc(par,c,r0,a0,a1,m,w=.05):
            V=[];F_=[]; n_=14
            for i in range(n_+1): a=math.radians(a0+(a1-a0)*i/n_); V+=[(-w,c[1]+r0*math.cos(a),c[2]+r0*math.sin(a)),(0,c[1]+(r0+.02)*math.cos(a),c[2]+(r0+.02)*math.sin(a)),(w,c[1]+r0*math.cos(a),c[2]+r0*math.sin(a))]
            for i in range(n_): F_+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
            me=bpy.data.meshes.new('mg'); me.from_pydata(V,[],F_); me.update(); return par.add(add(me,m,None,smooth=True))
        arc(s.root,(0,.50,.31),s.r+.03,10,150,fr); arc(s.fork,(0,-.12,-.31),s.r+.03,20,120,fr); s.root.add(box((0,.86,.44),(.07,.02,.05),M((236,40,40),0,emit=.5),bev=.01))
        g=grp(); s.root.add(beam((.055,.10,.375),(.055,.50,.355),.012,blk,g),beam((.055,.10,.235),(.055,.50,.265),.012,blk,g),cyl((.045,.50,.31),(.06,.50,.31),.045,ch))
        s.cr=Rig(s.root).at(BB); s.cr.add(cyl((.05,0,0),(.05,0,.14),.012,ch),cyl((-.05,0,0),(-.05,0,-.14),.012,ch),cyl((.03,0,0),(.045,0,0),.075,ch)); s.ped=[Rig(s.root) for _ in(0,1)]; [p.add(box((0,0,0),(.10,.09,.022),blk,bev=.006)) for p in s.ped]
    def set(s,ph,steer=0):
        """ph = crank angle in radians"""
        s.cr.o.rotation_euler=(ph,0,0); [setattr(w.o,'rotation_euler',(ph*2.4,0,0)) for w in s.wh]; s.fork.o.rotation_euler=(0,0,math.radians(steer)); P=[]
        for i,sx in enumerate((-1,1)): a=ph+(math.pi if i==0 else 0); p=(sx*.115,.10-.14*math.sin(a),.30+.14*math.cos(a)); s.ped[i].at(p); P.append(p)
        bpy.context.view_layer.update(); M=s.root.o.matrix_world; F=s.fork.o.matrix_world; return [M@(Vector(p)+Vector((0,.02,.065))) for p in P],[F@Vector((sx*.235,.075,.375)) for sx in(-1,1)]
def rider(P,B,ph,lean=16,bob=1.,steer=0,hrot=(0,0,0),stand=0):
    """sit a person on a bike and connect hands and feet"""
    feet,grips=B.set(ph,steer); sw=math.sin(ph); M=B.root.o; P.root.o.parent=M; P.root.o.location=(sw*.035*bob,.22-stand*.10,.80+stand*.10+.012*math.cos(2*ph)*bob); P.root.o.rotation_euler=(math.radians(lean),math.radians(-sw*4*bob),0); P.limbs(grips,feet,hrot=((0,0,0),(0,0,0)))
# ---------------------------------------------------------------- the jet (nose at y=0, flies toward -Y, axis at z=0)
def jet(windows=True):
    J=Rig(); wh=mat((250,250,252),.03,.6,rough=.28); rd=mat((236,74,52),0,rough=.3); nv=mat((38,56,120),0,rough=.3); gy=mat((176,186,206),.05,1,rough=.35); dk_=mat((44,42,60),0,rough=.5); ch=mat((206,212,224),0,rough=.2,metal=.6); ty=mat((44,40,50),0,rough=.8)
    R=2.5; prof=[]; from scipy.interpolate import PchipInterpolator as PI
    top=PI([0,.08,.3,.7,1.0,2.0,2.7,4.2,26,40],[-.80,-.42,-.02,.50,.80,2.02,2.34,2.5,2.5,2.9]); bot=PI([0,.08,.3,.7,1.5,2.7,4.2,26,40],[-.84,-1.22,-1.52,-1.80,-2.12,-2.38,-2.5,-2.5,1.9])
    for y in np.concatenate([np.linspace(0,1,8)**2*.80,np.linspace(.86,2.0,17),np.linspace(2.1,4.4,12),np.linspace(5.4,26,14),np.linspace(28,40,8)]): t,b_=float(top(y)),float(bot(y)); prof.append((float(y),(t-b_)/2,(t+b_)/2))
    Y=[p[0] for p in prof]
    y0w=.80
    def keep(a,i):
        aa=a if a<=180 else a-360; y=(Y[i]+Y[i+1])/2
        if windows and y0w<y<2.0 and 3.4<abs(aa)<64: return None                       # windscreen (left and right pane)
        if 62<abs(aa)<=84: return 1 if y>.62 else 0
        if 84<abs(aa)<=92: return 2 if y>.62 else 0
        if abs(aa)>128 and y>1.6: return 3
        return 0
    f=J.add(lathe(prof,None,120,mats=[wh,rd,nv,gy],keep=keep)); f.pass_index=7700; so=f.modifiers.new('s','SOLIDIFY'); so.thickness=.10; so.offset=-1
    J.add(ball((0,.015,-.82),.12,wh,f.pass_index,(1,.12,1),sub=4))
    seam=mat((196,204,220),0,rough=.4)
    def ring(y,m=seam,w_=.018): t,b_=float(top(y)),float(bot(y)); t2,b2=float(top(y+w_)),float(bot(y+w_)); return J.add(lathe([(y,(t-b_)/2+.006,(t+b_)/2),(y+w_,(t2-b2)/2+.006,(t2+b2)/2)],m,120,g=f.pass_index))
    ring(.40); ring(2.25); ring(3.6)
    # dark cockpit tub behind the windscreen
    if windows:
        J.add(box((0,3.4,.6),(3.3,.1,2.9),mat((70,74,104),0,rough=.8))); J.add(box((0,3.0,.12),(3.8,2.6,.1),mat((60,60,84),0,rough=.8))); J.add(box((0,1.25,.30),(2.2,.40,.24),dk_,bev=.08))
    for i in range(16):                                                                       # cabin windows
        for sx in(-1,1): a=math.radians(74); y=6.4+i*1.15; J.add(ball((sx*R*math.sin(a),y,R*math.cos(a)),.21,mat((70,110,160),0,rough=.1),None,(.22,.8,1.15)))
    for sx in(-1,1):
        w=[(sx*1.6,12,-1.0),(sx*1.6,19.5,-1.0),(sx*19,24.6,1.35),(sx*19,22.4,1.35)]; J.add(slab(w,(.9,.5,.14,.14),gy)); J.add(slab([(sx*18.6,22.3,1.35),(sx*18.6,24.7,1.35),(sx*19.5,26,3.3),(sx*19.5,25.0,3.3)],(.12,)*4,rd,bev=.02))
        ex,ey,ez=sx*7.0,11.0,-2.35; J.add(lathe([(0,1.22,0),(.10,1.36,0),(.5,1.46,0),(2.2,1.45,0),(4.2,1.05,0)],nv,40)).location=(ex,ey,ez); J.add(lathe([(.02,1.24,0),(.9,1.10,0)],dk_,40)).location=(ex,ey,ez); J.add(cyl((ex,ey+.9,ez),(ex,ey+1.0,ez),1.12,dk_,seg=40)); J.add(lathe([(-.02,1.20,0),(-.08,1.28,0),(.06,1.37,0)],ch,40)).location=(ex,ey,ez)
        for k in range(16): a=2*math.pi*k/16+.1; o=J.add(box((ex+math.cos(a)*.62,ey+.72,ez+math.sin(a)*.62),(.92,.05,.20),ch,g=7990)); o.rotation_euler=(math.radians(28),-a,0)
        J.add(ball((ex,ey+.55,ez),.30,mat((240,240,246),0,rough=.3),None,(1,1.3,1))); J.add(box((ex,ey+3.2,ez+1.65),(.24,4.2,1.1),gy,bev=.05))
        J.add(slab([(sx*.8,35.5,1.5),(sx*.8,39,1.5),(sx*7.0,41.2,2.2),(sx*7.0,39.6,2.2)],(.35,.3,.1,.1),gy))
        gx=sx*3.6; J.add(cyl((gx*.9,17.5,-1.2),(gx,17.5,-4.5),.17,ch)); J.add(cyl((gx*.55,17.4,-1.6),(gx,17.5,-3.4),.09,ch))
        for wx in(-.42,.42):
            for wy in(-.72,.72): J.add(cyl((gx+wx-.17,17.5+wy,-4.55),(gx+wx+.17,17.5+wy,-4.55),.56,ty,seg=28)); J.add(cyl((gx+wx-.19,17.5+wy,-4.55),(gx+wx+.19,17.5+wy,-4.55),.25,ch,seg=20))
        J.add(ball((sx*1.9,12.1,-1.15),.24,mat((255,250,220),0,emit=6),None,(1,.5,1)))
    J.add(slab([(0,31,2.2),(0,38.4,2.2),(0,41.4,10.4),(0,38.6,10.4)],(.0,)*4,rd)); t=J.o.children[-1]
    bpy.data.objects.remove(t); V=[(sx*th,y,z) for sx in(-1,1) for (y,z,th) in((30.5,2.0,.24),(38.4,2.2,.16),(41.4,10.4,.07),(38.6,10.4,.09))]; me=bpy.data.meshes.new('fin'); me.from_pydata(V,[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); J.add(add(me,rd,None,bev=.03)); J.add(box((0,38.9,8.2),(.32,3.4,1.0),mat((255,206,72),0,rough=.3)))
    bpy.context.view_layer.update(); J.gear=[o for o in J.o.children if 16.5<o.location.y<18.5 and o.location.z<-2]
    return J
# ---------------------------------------------------------------- the old air base
def runway_mat():
    m=bpy.data.materials.new('rw'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=.85
    g=n.new('ShaderNodeTexCoord');
    def nz(sc,st,det=6): mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=st; t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=det; l.new(g.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],t.inputs[0]); return t.outputs[0]
    r=n.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.34; e[0].color=(*lin((104,98,116)),1); e[1].position=.66; e[1].color=(*lin((158,150,164)),1); l.new(nz(.55,(1,.18,1)),r.inputs[0])
    r2=n.new('ShaderNodeValToRGB'); e=r2.color_ramp.elements; e[0].position=.42; e[0].color=(.62,.60,.66,1); e[1].position=.56; e[1].color=(1,1,1,1); l.new(nz(9,(1,1,1),8),r2.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; l.new(r.outputs[0],mx.inputs[6]); l.new(r2.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],b.inputs['Base Color']); return m
def airbase(y0=-60,y1=420,W=11,crowd=True):
    """returns a rig that can slide along Y"""
    A=Rig(); rn=random.Random(3); gr=mat((112,176,66),.22,.35,rough=.9,stretch=(1,.5,1)); L=y1-y0
    A.add(box((0,(y0+y1)/2,-.06),(2*W,L,.12),runway_mat(),g=7600)); o=A.add(ground(1200,gr,0,None,2)); o.location=(0,200,-.09); o.pass_index=7601
    wl=mat((250,246,232),.10,1.5,rough=.7)
    for y in np.arange(y0,y1,12): A.add(box((0,y,.004),(.55,6.2,.012),wl,g=7602))
    for sx in(-1,1): A.add(box((sx*(W-.7),(y0+y1)/2,.004),(.35,L,.012),wl,g=7602))
    for i in range(46): x0=rn.uniform(-W+.5,W-.5); y=rn.uniform(y0,y1); a=[(x0,y)]; [a.append((a[-1][0]+rn.uniform(-.7,.7),a[-1][1]+rn.uniform(.5,1.4))) for _ in range(6)]; [A.add(beam((*p,.004),(*q,.004),.05,mat((70,62,78),0,rough=.9),g=7602,h=.008)) for p,q in zip(a,a[1:])]
    sk=mat((86,80,98),.12,2,rough=.95); pt=mat((96,90,108),.10,1.5,rough=.9)
    for i in range(44):
        x0=rn.choice((-3.6,3.6,-1.6,1.9,-6,6.4))+rn.uniform(-.5,.5); y=rn.uniform(y0,y1-20); w=rn.uniform(.16,.30); n_=8; Lk=rn.uniform(6,17); bend=rn.uniform(-.7,.7); V=[]; [V.extend([(x0+bend*(q/n_)**2-w/2*(1-abs(2*q/n_-1)**6),y+Lk*q/n_,.0025),(x0+bend*(q/n_)**2+w/2*(1-abs(2*q/n_-1)**6),y+Lk*q/n_,.0025)]) for q in range(n_+1)]
        me=bpy.data.meshes.new('sk'); me.from_pydata(V,[],[(2*q,2*q+1,2*q+3,2*q+2) for q in range(n_)]); me.update(); A.add(add(me,sk,7602))
    for i in range(0): A.add(box((rn.uniform(-W+2,W-2),rn.uniform(y0,y1),.0005),(rn.uniform(1.2,3),rn.uniform(1.4,4),.004),pt,g=7602))
    # tyre stacks + cones along the edge (it is a race track now)
    ty=mat((52,46,58),.05,3,rough=.85); rd=mat((238,72,54),0,rough=.6); wt=mat((250,248,240),0,rough=.6); og=mat((255,128,40),0,rough=.5)
    for y in np.arange(y0,y1,9):
        for sx in(-1,1):
            k=int(y//9)
            if (k+sx)%2:
                for h in range(3): t=torus(.36,.17,(ty,rd if k%4==0 else wt,ty)[h],seg=24); t.rotation_euler=(0,math.radians(90),0); t.location=(sx*(W+.75),y,.17+h*.31); A.add(t)
            else: A.add(cyl((sx*(W+.2),y,0),(sx*(W+.2),y,.75),.24,og,r2=.04)); A.add(cyl((sx*(W+.2),y,.32),(sx*(W+.2),y,.47),.165,wt,r2=.12)); A.add(box((sx*(W+.2),y,.02),(.55,.55,.05),og,bev=.01))
    # grass tufts
    rg=np.random.default_rng(5); n=9000; X=rg.uniform(W+.6,W+34,n)*rg.choice((-1,1),n); Y=rg.uniform(y0,y1,n); V=[];F_=[]
    h=rg.uniform(.16,.5,n); a=rg.uniform(0,6.28,n)
    for q in range(4): b=a+q*1.6; dx,dy=np.cos(b)*.12,np.sin(b)*.12; V.append(np.stack([np.stack([X-dy*.35,Y+dx*.35,h*0-.05],1),np.stack([X+dy*.35,Y-dx*.35,h*0-.05],1),np.stack([X+dx*1.7,Y+dy*1.7,h],1)],1))
    V=np.concatenate(V).reshape(-1,3); me=bpy.data.meshes.new('gr'); me.from_pydata(V.tolist(),[],np.arange(len(V)).reshape(-1,3).tolist()); A.add(add(me,mat((150,204,74),.15,.6,rough=.8),7603))
    # tents, flags, crowd, trees
    cols=((238,72,54),(255,200,66),(60,150,220),(250,250,244),(110,200,120),(240,130,190))
    for i,y in enumerate(np.arange(y0+14,y1,26)):
        for sx in(-1,1):
            x=sx*(W+15+rn.uniform(0,6)); c=mat(cols[(i+(sx>0)*2)%6],0,rough=.7); [A.add(cyl((x+a,y+b,0),(x+a,y+b,2.5),.06,wt)) for a in(-2,2) for b in(-2,2)]; A.add(cyl((x,y,2.4),(x,y,4.3),3.3,c,r2=.05,seg=4)); A.add(cyl((x,y,4.2),(x,y,5.3),.04,wt)); A.add(box((x+.4,y,5.1),(.8,.03,.4),c))
    HM=[mat(c,0,rough=.7) for c in((250,204,168),(200,142,100),(140,92,64),(255,222,190))]; SM=[mat(c,0,rough=.8) for c in cols]; hm=[mat(c,0) for c in((90,54,36),(40,30,34),(214,160,80))]
    if crowd:
        for i in range(int(L/2.2)):
            sx=rn.choice((-1,1)); x=sx*(W+rn.uniform(5,12)); y=rn.uniform(y0,y1); q=rn.uniform(.8,1.1); g=grp(); A.add(ball((x,y,.75*q),.33,rn.choice(SM),g,(1,.8,1.5),sub=2),ball((x,y,1.62*q),.36,rn.choice(HM),None,sub=2),ball((x+sx*.05,y+.03,1.72*q),.37,rn.choice(hm),None,(1,1,.9),sub=2)); fx=-sx; ek=mat((34,24,34),0,rough=.4); wk=mat((255,255,255),0,rough=.4); [A.add(ball((x+fx*.315,y+dy,1.66*q),.085,wk,None,(.45,1,1.1),sub=2),ball((x+fx*.352,y+dy,1.66*q),.042,ek,None,(.5,1,1),sub=1)) for dy in(-.13,.13)]; A.add(ball((x+fx*.335,y,1.45*q),.06,mat((110,30,46),0),None,(.4,.9,1.1),sub=2)); up=rn.random()<.6; sk_=A.o.children[-1]; hd=rn.choice(HM); [A.add(cyl((x,y+dy*.30,1.0*q),(x+fx*.12,y+dy*(.62 if up else .46),(1.75 if up else .55)*q),.065,hd,g,seg=10)) for dy in(-1,1)]
    pr=[]
    for c in range(3):
        g=Rig(); h=1; tr=mat((120,80,56),.1,3); g.add(cyl((0,0,-.1),(0,0,.5),.05,tr,r2=.03)); m=mat(((70,146,72),(104,168,66),(52,124,84))[c],.22,2.2,rough=.8); gi=grp()
        for dx,dy,dz,r in((0,0,.66,.27),(-.18,.05,.54,.2),(.18,-.05,.56,.21),(.03,.1,.86,.18),(-.08,-.16,.62,.18)): g.add(ball((dx,dy,dz),r,m,gi,bump=.42,sub=4))
        pr.append([(q.data,q.matrix_basis.copy(),q.pass_index) for q in g.o.children]); [bpy.data.objects.remove(q) for q in list(g.o.children)]; bpy.data.objects.remove(g.o)
    for i in range(int(L/3.4)):
        for sx in(-1,1):
            h=rn.uniform(7,13); x=sx*(W+36+rn.uniform(0,22)); y=y0+i*3.4+rn.uniform(-2,2); T=Matrix.Translation((x,y,0))@Matrix.Rotation(rn.uniform(0,6),4,'Z')@Matrix.Scale(h,4)
            for d,mb,pi in pr[rn.randrange(3)]: ob=bpy.data.objects.new('tr',d); bpy.context.scene.collection.objects.link(ob); ob.pass_index=pi; ob.parent=A.o; ob.matrix_local=T@mb
    return A
# ---------------------------------------------------------------- render one frame -> graded, inked RGB
def sky(cols,w=1080,h=1920,hor=.6,cl=((210,400,120),(900,250,140),(985,760,60)),seed=2,sunp=None,lo=(236,168,160),hi=(255,246,230)):
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kit; kit.OVER=1.; kit.Q=w/1080; return kit.sky2(cols,cl,hor=hor,hi=hi,lo=lo,glow=sunp,seed=seed)
def shoot(path,samples=8,pc=1.):
    s=bpy.context.scene; c=s.cycles; r=s.render; r.use_persistent_data=True; c.use_adaptive_sampling=True; c.adaptive_threshold=float(__import__('os').environ.get('ATH','.12')); c.adaptive_min_samples=12 if 'ATH' in __import__('os').environ else 6; c.denoising_prefilter='ACCURATE' if 'ATH' in __import__('os').environ else 'FAST'; c.max_bounces=4 if 'ATH' in __import__('os').environ else 3
    cam=s.camera; bpy.context.view_layer.update(); M=np.array(cam.matrix_world)[:3,:3]; np.save(path+'.npy',np.concatenate([M.ravel(),[cam.data.lens]]))
    c.samples=samples; c.use_denoising=True; c.pixel_filter_type='BLACKMAN_HARRIS'; r.resolution_percentage=int(pc*100); r.filepath=path+'.exr'; bpy.ops.render.render(write_still=True)
    c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; c.pixel_filter_type='BOX'; c.max_bounces=0; r.resolution_percentage=int(pc*200); r.filepath=path+'_l.exr'; [setattr(o,'hide_render',True) for o in FACES]; bpy.ops.render.render(write_still=True); [setattr(o,'hide_render',False) for o in FACES]; open(path+'.done','w').close()
def ink(path,bg,haze=None,far=60,out=None,sat=1.18,con=1.08,W=1080,H=1920,lift=1.,rk=.62):
    import OpenEXR
    ch={k:v.pixels.astype(F32) for p in OpenEXR.File(path+'.exr',separate_channels=True).parts for k,v in p.channels.items()}; g=lambda t:ch['ViewLayer.'+t]
    rgb=np.dstack([g('Combined.'+c) for c in'RGB'])*lift; a=np.clip(g('Combined.A'),0,1)[...,None]; z=np.minimum(g('Depth.Z'),1e4); N=np.dstack([g('Normal.'+c) for c in'XYZ']); ID=g('Object Index.X'); h,w=z.shape; k=w/1080
    h0,w0,ID0,z0=h,w,ID,z
    srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055); col=srgb(np.clip(rgb/np.maximum(a,1e-4),0,None)); col=col/(1+np.maximum(col-.86,0)*.62)
    if haze: f=np.clip((z-haze[1])/haze[2],0,haze[3])[...,None]; col=col*(1-f)+np.array(haze[0],F32)/255*f
    # warm light on the edges that face the low sun behind them
    cm=np.load(path+'.npy'); Mc=cm[:9].reshape(3,3).astype(F32); fl_=cm[9]/36*h; yy,xx=np.mgrid[0:h,0:w].astype(F32); ray=np.dstack([(xx-w/2)/fl_,-(yy-h/2)/fl_,-np.ones((h,w),F32)]); ray/=np.linalg.norm(ray,axis=2,keepdims=True); ray=ray@Mc.T; ndv=np.clip(-np.sum(ray*N,2),0,1); side=Mc@np.array((-.75,.62,-.35),F32); rim=np.clip((1-ndv-.52)/.40,0,1)**1.5*np.clip(np.sum(N*side,2)*1.5+.15,0,1)*np.clip((16-z)/4,0,1)*(~((ID>=7600)&(ID<7700))); rim=cv2.GaussianBlur(rim.astype(F32),(0,0),1.2*k)[...,None]; col=col+(1-np.clip(col,0,1)*.55)*np.array((1.,.80,.50),F32)*rim*rk
    q_={kk:v.pixels.astype(F32) for p in OpenEXR.File(path+'_l.exr',separate_channels=True).parts for kk,v in p.channels.items()}; g2=lambda t:q_['ViewLayer.'+t]; z=np.minimum(g2('Depth.Z'),1e4); N=np.dstack([g2('Normal.'+c) for c in'XYZ']); ID=g2('Object Index.X'); h,w=z.shape; k=w/1080
    e=np.zeros((h,w),F32)
    for dy,dx in((0,1),(1,0)):
        sh=lambda x:np.roll(x,(-dy,-dx),(0,1)); i1=ID; i2=sh(ID); fl=((i1>=7600)&(i1<7700)&(i2>=7600)&(i2<7700))|(i1==7650)|(i2==7650); e=np.maximum(e,((i1!=i2)&~fl)*.95); e=np.maximum(e,((np.abs(sh(z)-z)>np.minimum(sh(z),z)*.07)&~fl)*1.); e=np.maximum(e,np.clip((1-np.sum(sh(N)*N,2))*1.4-.5,0,1)*.5*~fl*(((ID!=7700)&(ID!=7800))|(sh(ID)!=ID)))
    e[:2]=e[-2:]=0; e[:,:2]=e[:,-2:]=0; zn=cv2.erode(z,np.ones((3,3),np.uint8)); e*=np.clip(1.1-zn/far,0,1); B=lambda r:cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))); r1=max(2,int(round(5*k))); r2=max(2,int(round(3*k)))
    e=np.where(zn<far*.16,B(r1),np.where(zn<far*.4,B(r2),e)); e=cv2.resize(np.clip(cv2.GaussianBlur(e,(0,0),.9)*1.12,0,1),(w0,h0),interpolation=cv2.INTER_AREA)[...,None]; h,w,z,ID=h0,w0,z0,ID0; b=cv2.resize(bg,(w,h),interpolation=cv2.INTER_CUBIC); im=col*a+b*(1-a); im=im*(1-e)+np.array((36,22,40),F32)/255*e
    m=im.mean(2,keepdims=True); im=((m+(im-m)*sat)-.5)*con+.5; im=np.clip(im,0,1).astype(F32); z=np.where(a[...,0]>.5,z,1e4)
    if (w,h)!=(W,H): im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4 if w<W else cv2.INTER_AREA); z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST); ID=cv2.resize(ID,(W,H),interpolation=cv2.INTER_NEAREST)
    im=np.clip(im,0,1)
    if out: cv2.imwrite(out,(im[...,::-1]*255).astype(np.uint8))
    return im,z,ID
