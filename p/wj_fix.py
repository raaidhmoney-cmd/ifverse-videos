import bmesh
from mathutils import Matrix
from world import mitten
def soft_(blobs,m,vox,g=None):
    bm=bmesh.new()
    for c,rad in blobs:
        v_=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=rad,matrix=Matrix.Translation(c))
    me=bpy.data.meshes.new('soft'); bm.to_mesh(me); bm.free(); o=add(me,m,g,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=vox; md.use_smooth_shade=True
    q=o.modifiers.new('s','SMOOTH'); q.iterations=4; q.factor=.6; return o
def brow_(pts,thick=.022):
    P_=[Vector(p) for p in pts]; B_=[]
    for i in range(len(P_)-1):
        for k in range(8):
            u=(i+k/8)/(len(P_)-1); B_.append((P_[i].lerp(P_[i+1],k/8),thick*(.42+.58*math.sin(math.pi*min(.94,max(.06,u)))**.7)))
    soft_(B_,mat((70,38,22),0,rough=.8),.005)
def paw_(wrist,toward,r=.14,palm=(0,-1,0),sx=1):
    z=(Vector(toward)-Vector(wrist)).normalized(); y=-Vector(palm); y=y-z*y.dot(z); y.normalize(); x=y.cross(z)
    o=mitten(r,sx,fur); o.location=Vector(wrist); o.rotation_euler=Matrix((x,y,z)).transposed().to_euler(); return o
def mouth_(bx,hz,tube):
    def sy(x,z): return -.45-.212*math.sqrt(max(.04,1-(x/.277)**2-((z-(hz-.14))/.193)**2))-.004
    mz=hz-.178
    tube([(bx,sy(0,z),z) for z in np.linspace(hz-.105,mz-.004,5)],.008,dk)
    for s in(-1,1): tube([(bx+s*u*.115,sy(u*.115,mz-.022*math.sin(math.pi*u)+.022*u),mz-.022*math.sin(math.pi*u)+.022*u) for u in np.linspace(0,1,12)],.0095,dk)
    N=16; V=[(bx+u*.062,sy(u*.062,mz-.012),mz-.012) for u in np.linspace(-1,1,N)]
    V+=[(bx+u*.062,sy(u*.062,mz-.012-.068*math.sqrt(max(0,1-u*u))),mz-.012-.068*math.sqrt(max(0,1-u*u))) for u in np.linspace(-1,1,N)]
    me=bpy.data.meshes.new('mo'); me.from_pydata(V,[],[(i,i+1,N+i+1,N+i) for i in range(N-1)]); me.update(); add(me,mat((58,14,24),0,rough=.8),None)
    tube([V[N+i] for i in range(N)],.008,dk)
    for s in(-1,1): box((bx+s*.019,sy(s*.019,mz-.028)-.006,mz-.028),(.033,.012,.032),W,bev=.009)
