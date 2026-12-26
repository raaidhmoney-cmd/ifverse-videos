"""smooth sculpting: shapes are distance fields that melt into each other, then become one clean mesh"""
import numpy as np
from skimage import measure
F=np.float32
def V(*a): return np.array(a,F)
class G:
    """a block of space to sculpt in"""
    def __init__(s,lo,hi,h):
        s.lo=np.array(lo,F); s.h=h; n=[int(np.ceil((b-a)/h))+1 for a,b in zip(lo,hi)]
        s.x,s.y,s.z=[a.astype(F) for a in np.meshgrid(*[lo[i]+h*np.arange(n[i]) for i in range(3)],indexing='ij',sparse=True)]
    def mesh(s,d):
        v,f,_,_=measure.marching_cubes(np.array(np.broadcast_to(d,np.broadcast_shapes(d.shape,s.x.shape,s.y.shape,s.z.shape)),dtype=F),0,spacing=(s.h,)*3); return v+s.lo,f[:,::-1]
def ell(g,c,r,rot=None):
    x,y,z=g.x-c[0],g.y-c[1],g.z-c[2]
    if rot is not None: x,y,z=[rot[0][i]*x+rot[1][i]*y+rot[2][i]*z for i in range(3)]
    k0=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2); k1=np.sqrt((x/r[0]**2)**2+(y/r[1]**2)**2+(z/r[2]**2)**2)+1e-6; return k0*(k0-1)/k1
def ball(g,c,r): return np.sqrt((g.x-c[0])**2+(g.y-c[1])**2+(g.z-c[2])**2)-r
def cap(g,a,b,ra,rb=None,t_=False):
    a,b=V(*a),V(*b); d=b-a; t=np.clip(((g.x-a[0])*d[0]+(g.y-a[1])*d[1]+(g.z-a[2])*d[2])/(d@d),0,1); rb=ra if rb is None else rb
    q=np.sqrt((g.x-a[0]-t*d[0])**2+(g.y-a[1]-t*d[1])**2+(g.z-a[2]-t*d[2])**2)-(ra+(rb-ra)*t); return (q,t) if t_ else q
def chain(g,P,R,k=.02):
    d=None
    for i in range(len(P)-1): q=cap(g,P[i],P[i+1],R[i],R[i+1]); d=q if d is None else U(d,q,k)
    return d
def rbox(g,c,s,r,rot=None):
    x,y,z=g.x-c[0],g.y-c[1],g.z-c[2]
    if rot is not None: x,y,z=[rot[0][i]*x+rot[1][i]*y+rot[2][i]*z for i in range(3)]
    q=[np.abs(a)-b+r for a,b in zip((x,y,z),s)]; return np.sqrt(sum(np.maximum(a,0)**2 for a in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
def U(a,b,k=0):
    if not k: return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def S(a,b,k=0):
    """a with b carved out"""
    if not k: return np.maximum(a,-b)
    h=np.maximum(k-np.abs(a+b),0)/k; return np.maximum(a,-b)+h*h*k*.25
def I(a,b,k=0):
    if not k: return np.maximum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k; return np.maximum(a,b)+h*h*k*.25
def poly(u,v,P):
    """signed distance to a 2D polygon"""
    u,v=np.broadcast_arrays(u,v); P=np.array(P,F); d=np.full(u.shape,1e9,F); s=np.ones(u.shape,F); n=len(P)
    for i in range(n):
        a,b=P[i],P[i-1]; e=b-a; wx,wy=u-a[0],v-a[1]; t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1); d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2)
        c1=v>=a[1]; c2=v<b[1]; c3=e[0]*wy>e[1]*wx; s=np.where((c1&c2&c3)|(~c1&~c2&~c3),-s,s)
    return s*np.sqrt(d)
def patch(d,q,t,r=.012):
    """a piece of cloth of thickness t lying on surface d, cut to the 2D shape q"""
    return I(np.abs(d-t*.35)-t*.65,q,r)
def eul(rx=0,ry=0,rz=0):
    a,b,c=np.radians([rx,ry,rz]); Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); Ry=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]); Rz=np.array([[np.cos(c),-np.sin(c),0],[np.sin(c),np.cos(c),0],[0,0,1]]); return (Rz@Ry@Rx).astype(F)
