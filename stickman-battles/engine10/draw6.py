from fxlib import *
GRA=(58,58,66); 
def circ(x,y,r,n=26,a0=0,a1=6.2832,ry=None): return [(x+math.cos(a0+(a1-a0)*i/n)*r,y+math.sin(a0+(a1-a0)*i/n)*(ry or r)) for i in range(n+1)]
def rrect(x0,y0,x1,y1,r): o=[]; [o.extend([(cx+math.cos(a+i*.314)*r,cy+math.sin(a+i*.314)*r) for i in range(6)]) for cx,cy,a in((x1-r,y0+r,-math.pi/2),(x1-r,y1-r,0),(x0+r,y1-r,math.pi/2),(x0+r,y0+r,math.pi))]; return o+[o[0]]
def dens(p,st=26):
    o=[p[0]]
    for a,b in zip(p,p[1:]): n=max(1,int(math.dist(a,b)/st)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(1,n+1)]
    return o
_D={}
def obj(w,key,items,u=1.,k=0.,seed=0,sc=1.):
    """items: (points, colour or None, line width).  u: how much is sketched, k: 0 = pencil sketch, 1 = real"""
    if key not in _D: _D[key]=[dens(p) for p,_,_ in items]
    D_=_D[key]; tot=sum(len(p) for p in D_); left=int(tot*clamp(u)); end=None
    for idx,(p,(pp,col,lw)) in enumerate(zip(D_,items)):
        if left<=0: break
        n=min(len(p),left); left-=len(p); q=p[:n]; r=rnd(seed*97+idx)
        if k>0 and col is not None:
            pa=path_of(p,True); w.drawPath(pa,fill(col,255*min(1,k)))
            w.save(); w.clipPath(pa,True); xs=[a for a,_ in p]; ys=[b for _,b in p]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); H_=y1-y0
            w.drawPath(path_of([(x0-9,y0+H_*.58),(x1+9,y0+H_*.74),(x1+9,y1+9),(x0-9,y1+9)],True),fill((20,14,40),46*k)); w.drawPath(path_of([(x0-9,y0-9),(x1+9,y0-9),(x1+9,y0+H_*.10),(x0-9,y0+H_*.20)],True),fill((255,255,255),105*k)); w.restore()
        if n>1:
            if k<1:
                for j in range(2): r2=rnd(seed*31+idx*7+j); jt=[(a+r2.uniform(-2.6,2.6),b+r2.uniform(-2.6,2.6)) for a,b in q]; w.drawPath(path_of(jt),stroke(GRA,(4.6 if j==0 else 2.6)*sc,(235 if j==0 else 150)*(1-k)))
            if k>0: w.drawPath(path_of(q),stroke(INK,lw*sc,255*k))
            end=q[-1]
    return end
def wipe(w,fn,paths,W_=120,seed=0):      # draw fn, then rub it out along the paths
    w.saveLayer(None,None); fn(); q=stroke((0,0,0),W_); q.setBlendMode(skia.BlendMode.kDstOut); q.setPathEffect(skia.DiscretePathEffect.Make(16,9,seed))
    for p in paths:
        if len(p)>1: w.drawPath(path_of(p),q)
        elif p: q2=skia.Paint(AntiAlias=True); q2.setBlendMode(skia.BlendMode.kDstOut); w.drawCircle(*p[0],W_/2,q2)
    w.restore()
def crumbs(w,p,d,seed,n,sp=420,life=1.3,up=300,dirx=0,gr=.25):
    if d<0 or d>life: return
    r=rnd(seed)
    for i in range(n):
        an=r.uniform(0,6.283); v=sp*r.uniform(.15,1); vx,vy=math.cos(an)*v+dirx*r.uniform(.3,1),math.sin(an)*v-r.uniform(0,up); L=r.uniform(7,24); wd=r.uniform(4,9); c=(116,112,122) if r.random()<gr else mix((255,120,150),(255,190,206),r.random()); X=p[0]+vx*(1-math.exp(-2*d))/2; Y=min(-4,p[1]+vy*d+1300*d*d); al=255*(1-smooth(life*.6,life,d)); w.save(); w.translate(X,Y); w.rotate(r.uniform(0,360)+(r.uniform(-500,500)*d if Y<-4 else 0)); pa=skia.Path(); pa.moveTo(-L/2,0); pa.quadTo(0,-L*.45,L/2,0); w.drawPath(pa,stroke((150,40,70) if c[0]>200 else (60,58,66),wd+3,al)); w.drawPath(pa,stroke(c,wd,al)); w.restore()
def poof(w,p,d,seed,R=120,life=.4,n=9):
    if d<0 or d>life: return
    u=d/life; r=rnd(seed)
    for i in range(n): an=i*6.283/n+r.uniform(-.2,.2); q=R*(.80+.60*(1-(1-u)**3)); x,y=p[0]+math.cos(an)*q,p[1]+math.sin(an)*q; s=R*.22*(1-u)*r.uniform(.7,1.2)+1; w.drawCircle(x,y,s,fill((255,255,255),255*(1-u))); w.drawCircle(x,y,s,stroke(INK,5*(1-u)+1,255*(1-u)))
    for i in range(12): an=i*math.pi/6+.2; a,b=R*(.7+.9*u),R*(.95+1.25*u); w.drawLine(p[0]+math.cos(an)*a,p[1]+math.sin(an)*a,p[0]+math.cos(an)*b,p[1]+math.sin(an)*b,stroke((255,180,20),9*(1-u)+1,255*(1-u)))
# ---- things he draws (local coordinates)
HAMMER=[([(-30,-13),(225,-13),(225,13),(-30,13),(-30,-13)],(176,116,60),7),(rrect(205,-112,335,112,22),(150,160,182),9),(rrect(196,-124,344,-78,12),(232,58,48),8),(rrect(196,78,344,124,12),(232,58,48),8)]
CANNON=[(rrect(-70,-122,120,-38,34),(74,78,96),9),(rrect(96,-134,142,-26,12),(98,104,126),9),(circ(-10,-46,46),(186,120,58),9),(circ(-10,-46,14),(250,200,70),7),([(-56,-46),(36,-46)],None,6),([(-10,-92),(-10,0)],None,6)]
BALL=[(circ(0,0,36),(64,66,82),8),(circ(-10,-11,9),(210,216,230),0.1)]
ROCKET=[([(-150,-34),(-205,-92),(-120,-60),(-150,-34)],(232,58,48),8),([(-150,34),(-205,92),(-120,60),(-150,34)],(232,58,48),8),([(-160,-44),(40,-56),(110,-40),(165,0),(110,40),(40,56),(-160,44),(-160,-44)],(238,242,250),9),([(84,-47),(110,-40),(165,0),(110,40),(84,47),(84,-47)],(232,58,48),8),(circ(30,0,24),(90,190,240),8),([(-160,-30),(-184,-24),(-184,24),(-160,30),(-160,-30)],(90,96,116),8)]
def door_(w_,h_): return [(-w_/2,0)]+[(-w_/2,-h_+w_/2)]+[(math.cos(math.pi+i*math.pi/14)*w_/2,-h_+w_/2+math.sin(math.pi+i*math.pi/14)*w_/2) for i in range(1,14)]+[(w_/2,-h_+w_/2),(w_/2,0)]
Wp=150.
BIGP=[([(-34,-78),(34,-78),(0,0),(-34,-78)],(52,52,62),11),([(-Wp,-345),(-100,-318),(-50,-345),(0,-318),(50,-345),(100,-318),(Wp,-345),(34,-78),(-34,-78),(-Wp,-345)],(240,196,132),11),([(-Wp,-345),(-100,-318),(-56,-345),(-56,-2700),(-Wp,-2700),(-Wp,-345)],(255,176,10),11),([(-56,-345),(0,-318),(56,-345),(56,-2700),(-56,-2700),(-56,-345)],(255,208,40),11),([(56,-345),(100,-318),(Wp,-345),(Wp,-2700),(56,-2700),(56,-345)],(226,140,0),11)]
JAR=[(rrect(-62,-118,62,0,22),None,8),(rrect(-50,-142,50,-112,8),(232,58,48),8),([(-42,-96),(-42,-34)],None,6)]
def clone(w,p,u,k,seed,al=1.):
    q=lambda n:(float(p[J[n],0]),float(p[J[n],1])); hp,nk,hd=q('hip'),q('neck'),q('head'); L=math.dist(nk,hd) or 1; hc=(nk[0]+(hd[0]-nk[0])/L*56,nk[1]+(hd[1]-nk[1])/L*56); limbs=[[hp,nk]]+[[q('neck'),q('el'+s),q('ha'+s)] for s in'LR']+[[hp,q('kn'+s),q('ft'+s),q('to'+s)] for s in'LR']
    if k>0:
        for wd,c in((38,INK),(26,(255,255,255))):
            for l in limbs: st=stroke(c,wd,255*al); st.setStrokeJoin(skia.Paint.kRound_Join); w.drawPath(path_of(l),st)
            w.drawCircle(*hc,48+(wd-26)/2,fill(c,255*al))
        r=rnd(5)
        for i in range(8): a=-.9+i*.24; w.drawLine(hc[0]+math.cos(a)*18,hc[1]+math.sin(a)*40,hc[0]+math.cos(a)*40,hc[1]+math.sin(a)*40+14,stroke(GRA,3,150*al))
        for dx in(12,32): w.drawLine(hc[0]+dx-8,hc[1]-10,hc[0]+dx+6,hc[1]-2,stroke(INK,6,255*al))
    if k<1:
        n=int(u*6+.999)
        for i,l in enumerate(limbs[:n]):
            f=clamp(u*6-i); D_=dens(l,14); D_=D_[:max(2,int(len(D_)*f))]
            for j in range(3): r=rnd(seed*13+i*3+j); w.drawPath(path_of([(a+r.uniform(-9,9),b+r.uniform(-4,4)) for a,b in D_]),stroke(GRA,3.4,200*(1-k)))
        if u>.8: r=rnd(seed); w.drawPath(path_of([(a+r.uniform(-3,3),b+r.uniform(-3,3)) for a,b in circ(*hc,48,30,0,6.6*clamp((u-.8)/.2))]),stroke(GRA,4.4,230*(1-k)))
