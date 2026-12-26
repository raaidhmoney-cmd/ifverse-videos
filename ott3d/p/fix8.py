s=open('world.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,1)
# two-pass render: colour, then a clean double-size line pass
i=s.index("def shoot("); j=s.index("def ink(")
s=s[:i]+'''def shoot(path,samples=8,pc=1.):
    s=bpy.context.scene; c=s.cycles; r=s.render; r.use_persistent_data=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.12; c.adaptive_min_samples=6; c.denoising_prefilter='FAST'; c.max_bounces=3
    cam=s.camera; bpy.context.view_layer.update(); M=np.array(cam.matrix_world)[:3,:3]; np.save(path+'.npy',np.concatenate([M.ravel(),[cam.data.lens]]))
    c.samples=samples; c.use_denoising=True; c.pixel_filter_type='BLACKMAN_HARRIS'; r.resolution_percentage=int(pc*100); r.filepath=path+'.exr'; bpy.ops.render.render(write_still=True)
    c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; c.pixel_filter_type='BOX'; c.max_bounces=0; r.resolution_percentage=int(pc*200); r.filepath=path+'_l.exr'; bpy.ops.render.render(write_still=True)
'''+s[j:]
R("h,w=z.shape; k=w/1080","h,w=z.shape; k=w/1080\n    h0,w0,ID0,z0=h,w,ID,z")
R("    e=np.zeros((h,w),F32)\n","""    # warm light on the edges that face the low sun behind them
    cm=np.load(path+'.npy'); Mc=cm[:9].reshape(3,3).astype(F32); fl_=cm[9]/36*h; yy,xx=np.mgrid[0:h,0:w].astype(F32); ray=np.dstack([(xx-w/2)/fl_,-(yy-h/2)/fl_,-np.ones((h,w),F32)]); ray/=np.linalg.norm(ray,axis=2,keepdims=True); ray=ray@Mc.T; ndv=np.clip(-np.sum(ray*N,2),0,1); side=Mc@np.array((-.75,.62,-.35),F32); rim=np.clip((1-ndv-.52)/.40,0,1)**1.5*np.clip(np.sum(N*side,2)*1.5+.15,0,1)*np.clip((16-z)/4,0,1)*(~((ID>=7600)&(ID<7700))); rim=cv2.GaussianBlur(rim.astype(F32),(0,0),1.2*k)[...,None]; col=col+(1-np.clip(col,0,1)*.55)*np.array((1.,.80,.50),F32)*rim*.62
    q_={kk:v.pixels.astype(F32) for p in OpenEXR.File(path+'_l.exr',separate_channels=True).parts for kk,v in p.channels.items()}; g2=lambda t:q_['ViewLayer.'+t]; z=np.minimum(g2('Depth.Z'),1e4); N=np.dstack([g2('Normal.'+c) for c in'XYZ']); ID=g2('Object Index.X'); h,w=z.shape; k=w/1080
    e=np.zeros((h,w),F32)\n""")
R("e=np.clip(cv2.GaussianBlur(e,(0,0),.7)*1.15,0,1)[...,None]; b=","e=cv2.resize(np.clip(cv2.GaussianBlur(e,(0,0),.9)*1.12,0,1),(w0,h0),interpolation=cv2.INTER_AREA)[...,None]; h,w,z,ID=h0,w0,z0,ID0; b=")
# jet detail
R("    # dark cockpit tub","""    seam=mat((196,204,220),0,rough=.4)
    def ring(y,m=seam,w_=.018): t,b_=float(top(y)),float(bot(y)); t2,b2=float(top(y+w_)),float(bot(y+w_)); return J.add(lathe([(y,(t-b_)/2+.006,(t+b_)/2),(y+w_,(t2-b2)/2+.006,(t2+b2)/2)],m,120,g=f.pass_index))
    ring(.40); ring(2.25); ring(3.6)
    for sx in(-1,1):
        J.add(beam((sx*.10,.86,.62),(sx*.62,1.02,.80),.035,mat((40,38,52),0,rough=.5),h=.03)); J.add(cyl((sx*1.30,.95,-.95),(sx*1.62,.80,-1.0),.035,ch)); J.add(cyl((sx*1.62,.82,-1.0),(sx*1.62,.45,-1.0),.030,ch))
    # dark cockpit tub""")
# streamers + swinging pigtails
R("class Bike:",'''class Strand:
    def __init__(s,m,L=.24,r=.0085,ph=0):
        s.L=L; s.ph=ph; s.cu=bpy.data.curves.new('st','CURVE'); s.cu.dimensions='3D'; s.cu.bevel_depth=r; s.cu.bevel_resolution=2; s.cu.use_fill_caps=True; sp=s.cu.splines.new('NURBS'); sp.points.add(5); sp.order_u=4; sp.use_endpoint_u=True; s.cu.materials.append(m); s.o=bpy.data.objects.new('st',s.cu); bpy.context.scene.collection.objects.link(s.o); s.o.pass_index=grp()
    def set(s,a,t,sx,back=(0,1,0)):
        b=Vector(back)
        for i,q in enumerate(s.cu.splines[0].points): u=i/5; w=u*.055*math.sin(t*26+s.ph-u*5); q.co=(*(Vector(a)+b*s.L*u+Vector((sx*(.05*u+w*.8),0,.035*math.sin(s.ph*3)*u+w-.03*u*u))),1)
class Bike:''')
R("[H.add(ball((sx*R*1.12,R*.32,-R*.28),R*.32,hr,None,(.7,.7,1.3))) and H.add(","s.tails=[]; [s.tails.append((sx,H.add(ball((sx*R*1.12,R*.32,-R*.28),R*.32,hr,None,(.7,.7,1.3))))) or H.add(")
open('world.py','w').write(s)
for fn in('hook1.py','hook3.py'):
    h=open(fn).read()
    mk="\nfrom world import Strand; SC=((236,72,58),(255,206,70),(80,170,235)); ST=[[(sx,Strand(mat(SC[k],0,rough=.6),ph=i*2+k*2.1+sx)) for sx in(-1,1) for k in range(3)] for i in(0,1)]\ndef flutter(i,p,b,t,s=1.):\n    bpy.context.view_layer.update(); F=b.fork.o.matrix_world\n    for sx,q in ST[i]: q.L=.26*s; q.set(F@Vector((sx*.305,.09,.36)),t,sx)\n    for sx,o in getattr(p,'tails',[]): o.rotation_euler=(math.radians(16+12*math.sin(t*17+sx)),math.radians(sx*(8+7*math.sin(t*13))),0)\n"
    i=h.index("\n",h.index("kids=[(Person")); h=h[:i]+mk+h[i:]
    if fn=='hook1.py': a="    ct=t*14; bpy"; assert a in h; h=h.replace(a,"    [flutter(i,p,b,t) for i,(p,b) in enumerate(kids)]\n"+a)
    else: a="    nd.at(rot"; assert a in h; h=h.replace(a,"    [flutter(i,p,b,t,1.45) for i,(p,b) in enumerate(kids)]\n"+a)
    open(fn,'w').write(h)
