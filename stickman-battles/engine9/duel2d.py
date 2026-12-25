import sys,math,random,json,os,subprocess; sys.path.insert(0,'/home/claude/studio/stickman_battles'); sys.path.insert(0,'/home/claude/studio/usb8'); _a=sys.argv; sys.argv=['x']
import numpy as np,skia
import fire_ice as F
from fire_ice import C,D,P,INK,clamp,lerp,mix,smooth,ease,path_of,stroke,fill,radial,limb,head,burst,impact_lines
from ep1 import text,pop
from ep2 import bolt
import bvh; sys.argv=_a
W,H,FPS=1080,1920,60; SC=17.5; LW=43.; HR=54.
RED=dict(base=(226,38,34),shadow=(122,8,14),hi=(255,120,96),spec=(255,236,226)); STEEL=dict(base=(104,126,152),shadow=(36,48,68),hi=(196,214,232),spec=(255,255,255))
EY={id(RED):(255,190,70),id(STEEL):(90,220,255)}
JN=['hip','chest','neck','head','shL','elL','haL','shR','elR','haR','thL','knL','ftL','toL','thR','knR','ftR','toR']
def clip(k,az): 
    o=bvh.view(bvh.load(k),az); A=np.stack([o[j] for j in JN],1); A[...,1]-=np.percentile(np.minimum(A[:,13,1],A[:,17,1]),4); return A*SC,o['face']
CL={}
def getc(k,az):
    if (k,az) not in CL: CL[(k,az)]=clip(k,az)
    return CL[(k,az)]
def samp(A,s): f=max(0,min(len(A)-1.001,s*60)); i=int(f); u=f-i; return A[i]*(1-u)+A[i+1]*u
class Seg:
    def __init__(s,t0,k,az,tm,x=None,bl=.12,flip=False): s.t0,s.A,s.x,s.bl=t0,getc(k,az)[0],x,bl; s.tt=[a for a,_ in tm]; s.ss=[b for _,b in tm]; s.fl=-1 if flip else 1; s.h0=samp(s.A,s.ss[0])[0,0]
    def pose(s,t): p=samp(s.A,float(np.interp(t,s.tt,s.ss))).copy(); p[:,0]=(p[:,0]-s.h0)*s.fl; return p
class Fighter:
    def __init__(s,face,x0,segs,off=(),reacts=(),mat=None,name=''):
        s.face,s.segs,s.off,s.rx,s.mat,s.name=face,segs,off,reacts,mat,name; x=x0; s.lock=(); s.lift=[(0,0)]; s.rot=[(0,0)]
        for i,g in enumerate(segs):
            if g.x is None: g.x=x if i==0 else segs[i-1].x+segs[i-1].pose(g.t0)[0,0]*1.
    def offset(s,t):
        X=Y=0.
        for a,b,dx,dy,kind in s.off:
            u=clamp((t-a)/(b-a)); 
            if kind=='out': X+=dx*(1-(1-u)**3)
            elif kind=='in': X+=dx*u**2.2
            elif kind=='arc': X+=dx*(1-(1-u)**1.35); Y+=dy*4*u*(1-u)
            else: X+=dx*u*u*(3-2*u)
        return X,Y
    def at(s,t):
        i=max([j for j,g in enumerate(s.segs) if g.t0<=t] or [0]); g=s.segs[i]; p=g.pose(t); p[:,0]+=g.x
        if i>0 and t<g.t0+g.bl: q=s.segs[i-1].pose(t); q[:,0]+=s.segs[i-1].x; u=(t-g.t0)/g.bl; u=u*u*(3-2*u); p=q*(1-u)+p*u
        X,Y=s.offset(t); 
        for a,amp,tau in s.rx:       # the body gives way to a blow, then comes back
            if t>=a:
                d=t-a; th=amp*(1-math.exp(-d/.028))*math.exp(-d/tau); hp=p[0].copy()
                for j,k in((1,.45),(2,.8),(3,1.25),(4,.8),(5,.95),(6,1.2),(7,.8),(8,.95),(9,1.2)):
                    v=p[j]-hp; a_=th*k; p[j,0]=hp[0]+v[0]*math.cos(a_)-v[1]*math.sin(a_); p[j,1]=hp[1]+v[0]*math.sin(a_)+v[1]*math.cos(a_)
        la=float(np.interp(t,[a for a,_ in s.lift],[b for _,b in s.lift])); ra=float(np.interp(t,[a for a,_ in s.rot],[b for _,b in s.rot]))
        if abs(ra)>1e-3: h=p[0].copy(); v=p-h; p[:,0]=h[0]+v[:,0]*math.cos(ra)-v[:,1]*math.sin(ra); p[:,1]=h[1]+v[:,0]*math.sin(ra)+v[:,1]*math.cos(ra)
        o=p.copy(); o[:,0]=s.face*p[:,0]+X; o[:,1]=-(p[:,1]+Y)-LW*.42; g=-float(o[:,1].max())-15.; o[:,1]+=g*(1-clamp((g-26)/40.)) if la<40 or g<0 else 0; o[:,1]+=-float(o[:,1].max())-15. if any(a<=t<b for a,b in s.lock) else 0; o[:,1]+=(g if g>66 else 0)*clamp(1-la/220.)*min(1,abs(ra)*1.2)*(1 if s.rot[-1][0]>0 else 0); o[:,1]-=la; return o     # screen: y down, floor at 0
J={n:i for i,n in enumerate(JN)}
TIP=dict(base=(206,212,222),shadow=(112,120,136),hi=(248,250,255),spec=(255,255,255))
def draw_f(cv,p,mat,face,lights,alpha=255):
    tip=TIP if mat is RED else mat; ftip=TIP if mat is RED else None
    q=lambda n:(float(p[J[n],0]),float(p[J[n],1])); dz=lambda ns:sum(p[J[n],2] for n in ns)/len(ns); far=dict(base=F.shade(mat['base'],.80),shadow=F.shade(mat['shadow'],.80),hi=F.shade(mat['hi'],.82),spec=mat['spec'])
    hp=q('hip'); ch=q('chest'); nk=q('neck'); hd=q('head'); ux,uy=hd[0]-nk[0],hd[1]-nk[1]; L=math.hypot(ux,uy) or 1; hc=(nk[0]+ux/L*HR*1.02,nk[1]+uy/L*HR*1.02); z0=dz(['hip','chest','neck'])
    it=[]
    for s in'LR':
        sh=q('sh'+s); sh=(lerp(nk[0],sh[0],.62),lerp(nk[1],sh[1],.62)+8); th=q('th'+s); th=(lerp(hp[0],th[0],.6),lerp(hp[1],th[1],.6))
        it.append((dz(['el'+s,'ha'+s])-z0,'arm',[sh,q('el'+s),q('ha'+s)])); it.append((dz(['kn'+s,'ft'+s])-z0-3,'leg',[th,q('kn'+s),q('ft'+s),q('to'+s)]))
    it.sort(key=lambda v:v[0]); body=False
    def torso():
        limb(cv,[hp,ch,nk],LW*1.10,mat,lights,alpha); head(cv,hc,HR,mat,lights,alpha); eyes2(cv,hc,(ux/L,uy/L),mat,face,p)
    for z,kd,pts in it:
        if z>0 and not body: torso(); body=True
        m=mat if z>0 else far; 
        if kd=='leg': ft,to=pts[2],pts[3]; d=math.hypot(to[0]-ft[0],to[1]-ft[1]) or 1; to=(ft[0]+(to[0]-ft[0])/d*min(d,34),ft[1]+(to[1]-ft[1])/d*min(d,34)); limb(cv,pts[:3],LW,m,lights,alpha); limb(cv,[ft,to],LW*.98,TIP if mat is RED else m,lights,alpha)
        else: limb(cv,pts,LW*.92,m,lights,alpha); head(cv,pts[2],LW*.62,TIP if mat is RED else m,lights,alpha)
    if not body: torso()
def eyes2(cv,hc,up,mat,face,p):
    fx,fy=-up[1],up[0]
    if fx*face<0: fx,fy=-fx,-fy
    r=HR; g=EY.get(id(mat),(150,80,255))
    for cx,sd in((.60,1),(.14,-1)):
        w,h=.34*r,.15*r; sl=.08*r*sd; loc=[(-w/2,-h*.1-sl),(w/2,-h*.55+sl),(w/2,h*.45),(-w/2,h*.5)]; pts=[(hc[0]+fx*(cx*r+x)+up[0]*(.12*r-y),hc[1]+fy*(cx*r+x)+up[1]*(.12*r-y)) for x,y in loc]
        mx,my=sum(v[0] for v in pts)/4,sum(v[1] for v in pts)/4; radial(cv,mx,my,.46*r,[C(g,170),C(g,0)],[0,1]); cv.drawPath(path_of(pts,True),fill((255,255,250)))
