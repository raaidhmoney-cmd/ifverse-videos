import re
exec(open('/home/claude/studio/usb8/fxlib.py').read().replace('from met6 import *','from met8 import *')); exec(open('/home/claude/studio/usb8/draw6.py').read().replace('from fxlib import *','').split('def crumbs')[0])
exec(open('/home/claude/studio/usb8/power8.py').read())
N=int(round(TOT*FPS)); SS=int(os.environ.get('SS','2'))
def wp(M_,s,u): g,a=M_.wpn(s); a=math.radians(a); return (g[0]+math.cos(a)*u,g[1]+math.sin(a)*u)
def jt(M_,s,n): p=M_.at(s)[J[n]]; return (float(p[0]),float(p[1]))
def hip(M_,s): return jt(M_,s,'hip')
mid=lambda a,b,u=.5:(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
def cross(s): return mid(wp(V,s,150),wp(K_,s,170))
# every blow: time, where, strength, whose power (I ice, F fire, B both)
HITS=[(.30,cross(.30),2.0,'B'),(2.52,(wp(V,2.55,190)[0],-10),1.9,'I'),(2.92,cross(2.92),1.5,'B'),(3.96,cross(3.96),1.1,'F'),(4.28,cross(4.28),1.2,'F'),(4.62,cross(4.62),1.2,'F'),(4.96,jt(V,4.97,'chest'),1.7,'F'),(5.40,(1125,-14),.9,'I'),
 (8.52,mid(jt(K_,8.52,'chest'),jt(K_,8.52,'neck')),1.7,'I'),(8.80,jt(K_,8.80,'chest'),1.7,'I'),(9.44,jt(K_,9.44,'chest'),1.2,'I'),(9.70,jt(K_,9.70,'chest'),1.2,'I'),(9.98,jt(K_,9.98,'chest'),1.2,'I'),(10.26,jt(K_,10.26,'chest'),1.4,'I'),(10.98,jt(K_,10.99,'chest'),2.2,'I'),(11.27,(1450,-8),2.8,'I'),
 (13.41,jt(V,13.42,'chest'),1.4,'F'),(13.75,jt(V,13.75,'chest'),1.4,'F'),(14.09,jt(V,14.09,'chest'),1.5,'F'),(14.72,jt(V,14.72,'chest'),2.2,'F'),(15.04,(1580,-10),1.4,'F'),
 (17.66,(912,-300),2.2,'F'),(19.36,cross(19.36),2.0,'B'),(20.98,cross(20.98),1.3,'B'),(21.18,cross(21.18),1.3,'B'),(21.38,cross(21.38),1.3,'B'),(21.58,cross(21.58),1.8,'B'),(25.86,cross(25.88),3.0,'B'),(27.62,jt(K_,27.62,'head'),1.9,'I'),(30.86,cross(30.86),3.4,'B')]
NEG=(10.98,30.86)
# ---------- the axe in the air
_t0=V.wpn(THROW)[0]; _t1=V.wpn(CATCH)[0]; AXP=[(THROW,_t0[0]-60,_t0[1]-30),(7.08,1130,-330),(7.52,420,-420),(7.80,180,-560),(8.05,420,-560),(8.30,980,-420),(8.52,1385,-400),(8.74,1530,-470),(CATCH,_t1[0],_t1[1])]
def axfly(s):
    ts=[a[0] for a in AXP]; i=max(1,min(len(ts)-1,int(np.searchsorted(ts,s)))); 
    from scipy.interpolate import PchipInterpolator as PI
    if not hasattr(axfly,'f'): axfly.f=(PI(ts,[a[1] for a in AXP]),PI(ts,[a[2] for a in AXP]))
    a0=V.wpn(THROW)[1]; a1=V.wpn(CATCH)[1]; tot=-360*9+((a1-a0)%360); u=(s-THROW)/(CATCH-THROW); return (float(axfly.f[0](s)),float(axfly.f[1](s))),a0+tot*u
def axst(s): return axfly(s) if THROW<=s<CATCH else V.wpn(s)
# ---------- camera (in fight time)
_g=np.arange(0,TEND+.1,1/60.); _c=[]
def box(s,w='VK',pad=150):
    P_=[]
    for ch in w: p=(V if ch=='V' else K_).at(s); P_+=[(p[:,0].min()-pad,p[:,1].min()-pad-40),(p[:,0].max()+pad,p[:,1].max()+pad*.55)]
    a=np.array(P_); return a[:,0].min(),a[:,0].max(),a[:,1].min(),a[:,1].max()
def frm(b,mn=640,up=0): w=max(mn,b[1]-b[0]); h=max(mn*1.3,b[3]-b[2]); z=min(1080/w,1330/h); return (b[0]+b[1])/2,(b[2]+b[3])/2-up/z,z
for s in _g:
    if s<1.0: q=frm(box(s,pad=175),860)
    elif s<1.44: q=frm(box(s,'K',170),700)
    elif s<1.80: q=frm(box(s,'V',170),700)
    elif s<2.55: q=frm(box(s,pad=110),900)
    elif s<5.0: q=frm(box(s,pad=120),780)
    elif s<5.95: q=frm(box(s,'V',210),760)
    elif s<6.75: q=frm(box(s,pad=120),900)
    elif s<7.5: a=axfly(max(s,THROW))[0]; b=box(s,'K',150); q=frm((min(b[0],a[0]-160) if s<7.25 else b[0],b[1],min(b[2],a[1]-150) if s<7.25 else b[2],b[3]),700)
    elif s<8.2: q=frm(box(s,pad=140),760)
    elif s<9.2: q=frm(box(s,pad=140),720)
    elif s<11.05: q=frm(box(s,pad=130),700)
    elif s<11.42: q=frm(box(s,'K',230),1000)
    elif s<12.7: q=frm(box(s,pad=140),760)
    elif s<14.75: q=frm(box(s,pad=130),900)
    elif s<15.7: q=frm(box(s,'V',220),820)
    elif s<16.36: q=frm(box(s,'V',200),760)
    elif s<16.75: q=frm(box(s,pad=90),900)
    elif s<17.75: q=frm(box(s,'K',190),660)
    elif s<18.1: q=frm(box(s,pad=100),900)
    elif s<20.7: q=frm(box(s,pad=170),900)
    elif s<21.8: q=frm(box(s,pad=130),760)
    elif s<22.6: q=frm(box(s,pad=120),900)
    elif s<23.62: b=box(s,'K',150); q=(1990,-520,.66)
    elif s<24.1: q=frm(box(s,'V',160),640)
    elif s<25.12: q=(680,-520,.66)
    elif s<25.95: q=(1330,-430,.56 if s<25.6 else .66)
    elif s<27.30: q=(1465,-330,lerp(.80,.98,(s-25.95)/1.35))
    elif s<27.66: q=frm(box(s,pad=110),700)
    elif s<28.8: q=frm(box(s,'VK' if s>28.3 else 'K',150),900)
    elif s<29.35: q=frm(box(s,'K',250),900,230)
    elif s<30.12: b=box(s,'V',250); q=frm((b[0]-190,b[1],b[2],b[3]),900,230)
    elif s<31.0: q=frm(box(s,pad=260),900,110)
    else: q=frm(box(s,pad=95),760)
    x,y,z=q; z=min(1.62,z); 
    y=min(y,-(1370-960)/z)          # never look under the floor
    _c.append((x,y,math.log(z)))
_c=np.array(_c); from scipy.ndimage import gaussian_filter1d as _gf
CUTS=[1.0,1.44,1.80,5.95,7.5,11.05,11.42,15.72,16.36,16.75,17.75,22.6,23.62,24.1,28.8,29.35,30.12]          # hard changes of the picture
_e=np.searchsorted(_g,[0]+CUTS+[_g[-1]+1]); 
for a_,b_ in zip(_e,_e[1:]): 
    for j,sg in((0,4.2),(1,4.2),(2,6.)): _c[a_:b_,j]=_gf(_c[a_:b_,j],sg,mode='nearest')
def camp(s): i=min(len(_g)-2,int(s*60)); 
def _ci(s):
    i=min(len(_g)-2,max(0,int(s*60))); u=s*60-i; 
    if any(_g[i]<c<=_g[i+1]+1e-9 for c in CUTS): u=0. if s<next(c for c in CUTS if _g[i]<c<=_g[i+1]+1e-9) else 1.
    q=_c[i]*(1-u)+_c[i+1]*u; return q[0],q[1],math.exp(q[2])
CLOSE=[(6.93,7.05,7.24,7.36,2.2,lambda s:(lambda a,b:(b[0]+20,b[1]-70))(axfly(s)[0],jt(K_,s,'head')),-6),(8.46,8.54,8.60,8.74,1.35,lambda s:jt(K_,s,'chest'),4),(8.74,8.80,8.88,8.98,1.45,lambda s:jt(K_,s,'chest'),-5),(10.72,10.92,11.02,11.12,1.5,lambda s:mid(jt(V,s,'neck'),jt(K_,s,'neck')),-8),(12.42,12.62,12.74,12.86,2.0,lambda s:jt(K_,s,'head'),3),(14.50,14.62,14.80,14.92,1.35,lambda s:mid(jt(V,s,'neck'),jt(K_,s,'neck')),7),(17.0,17.3,17.56,17.66,1.9,lambda s:jt(K_,s,'head'),-3),(27.28,27.42,27.72,27.86,2.0,lambda s:mid(jt(V,s,'head'),jt(K_,s,'head')),-6),(23.72,23.86,24.0,24.1,1.5,lambda s:jt(V,s,'head'),3),(30.60,30.72,30.9,31.05,.98,lambda s:mid(hip(V,s),hip(K_,s)),0),(32.6,33.0,33.2,33.5,1.0,None,0)]
def cam(t,s):
    x,y,z=_ci(s); ro=1.4*math.sin(t*1.1)+.6*math.sin(t*2.7); sx=sy=0.
    for a0,a1,b0,b1,zz,fn,rr in CLOSE:
        q=smooth(a0,a1,s)*(1-smooth(b0,b1,s))
        if q>0 and fn: p=fn(s); x=lerp(x,p[0],q); y=lerp(y,p[1],q); z=math.exp(lerp(math.log(z),math.log(zz),q)); ro+=rr*q
    for th,_,st_,_ in HITS:
        d=t-VTH[th]
        if 0<=d<.6: e=26*st_*math.exp(-d/.11); sx+=e*math.sin(d*97+th); sy+=e*math.cos(d*85+th); ro+=e*.04*math.sin(d*72); z*=1+.0013*e
    for a_,b_,g_ in((12.8,13.2,9),(16.3,16.6,10),(17.92,18.5,14),(23.0,23.6,7),(24.25,25.0,8),(26.0,27.5,3.5),(25.2,25.86,9),(28.9,30.1,5)):
        if a_<s<b_: sx+=g_*math.sin(t*131); sy+=g_*math.cos(t*113)
    return x,y,z,sx,sy,ro
VTH={h[0]:vt(h[0])+.0005 for h in HITS}; VF=lambda th:int(math.ceil(vt(th)*60-1e-6))
def focus(cv,cx,cy,k,seed,col=(20,18,30),n=54):
    if k<=.02: return
    r=rnd(seed)
    for i in range(n): an=r.uniform(0,6.283); r0=r.uniform(600,880)*(1.25-.35*k); wd=r.uniform(.006,.022)*k; cv.drawPath(path_of([(cx+math.cos(an)*r0,cy+math.sin(an)*r0),(cx+math.cos(an-wd)*1900,cy+math.sin(an-wd)*1900),(cx+math.cos(an+wd)*1900,cy+math.sin(an+wd)*1900)],True),fill(col,200*k))
def hud(cv,s):
    def lev(ks_):
        v=g=1.
        for tm,dv in ks_:
            if s>=tm: v-=dv; g-=dv*smooth(tm+.2,tm+.5,s)
        return v,g
    a,ag=lev([(.30,.03),(4.62,.04),(4.96,.10),(13.41,.07),(13.75,.07),(14.09,.08),(14.72,.16),(19.36,.03),(21.58,.06),(25.86,.06),(30.86,.22)]); b,bg=lev([(.30,.03),(2.92,.04),(8.52,.08),(8.80,.08),(9.44,.05),(9.70,.05),(9.98,.05),(10.26,.06),(10.98,.10),(16.62,.04),(21.58,.06),(25.86,.06),(27.62,.08),(30.86,.14)])
    bar(cv,40,490,170,a,ag,(24,160,220),False,0); bar(cv,590,1040,170,b,bg,(226,24,50),True,0); text(cv,'VIKING',122,232,40,(16,130,196),(255,255,255)); text(cv,'KNIGHT',952,232,40,(206,16,42),(255,255,255))
AV=[(0,.9),(.3,1.),(.7,.3),(1.5,.5),(2.4,1.),(3.0,.4),(4.9,.35),(6.6,.5),(8.7,.9),(9.4,1.),(11.,1.),(12.,.6),(13.4,.4),(14.8,.2),(16.1,.8),(16.6,.6),(17.9,1.),(19.3,1.),(21.6,1.),(22.6,.5),(24.0,.6),(24.3,1.3),(25.8,1.2),(27.6,1.),(28.6,.7),(29.4,1.4),(30.86,1.5),(31.2,.7),(32.6,.15),(34,.05)]
AK=[(0,.9),(.3,1.),(.7,.3),(2.,.4),(2.9,1.),(3.9,.7),(5.,.8),(6.,.35),(8.4,.4),(8.6,.1),(12.1,0),(12.5,.7),(12.8,1.6),(14.7,1.4),(15.5,.6),(16.5,.4),(16.7,0),(17.2,.5),(17.66,1.5),(18.2,.7),(19.3,1.),(21.6,1.),(22.5,.5),(22.8,1.3),(25.8,1.2),(27.6,.7),(28.7,.7),(28.9,1.4),(30.86,1.5),(31.2,.7),(32.6,.15),(34,.05)]
def cape(M_,s,f,m,n=7,cols=3):
    P0=[]; 
    for c_ in range(cols):
        nk=jt(M_,s,'neck'); pr=(nk[0]-f*14,nk[1]+14); y_=[]
        for i in range(n):
            q=jt(M_,max(0,s-.026*(i+1)),'neck'); w_=math.sin(s*7-i*.9+c_)*(4+i*2.2); tx,ty=q[0]-f*(16+(i+1)*(9+c_*7))+w_,q[1]+20+(i+1)*(36-c_*2); dx,dy=tx-pr[0],ty-pr[1]; L=math.hypot(dx,dy) or 1; g=min(L,46)/L; nx=(pr[0]+dx*g,pr[1]+dy*g)
            y_.append(((*pr,-30.-c_*5),(*nx,-31.-c_*5),16+i*1.1,17+i*1.1,m)); pr=nx
        P0+=y_
    return P0
TALK=json.load(open('talk8.json')) if os.path.exists('talk8.json') else {}
def speak(w,t):
    for k_,v_ in TALK.items():
        if k_[0]==w and v_[1]<=t<v_[1]+v_[5]: return .35+.65*abs(math.sin(t*19))*nz1(t*11,3)+.15
    return 0.
def wind(cv,s,x,y,z,vx,vy,f):         # dashes that hang in the air: the speed of the camera made visible
    sp=math.hypot(vx,vy)*z
    if sp<500: return
    k=min(1,(sp-500)/1800); ux,uy=vx/(sp/z),vy/(sp/z); L=min(520,sp*.085)/z; C0=430/z*1.0; g=430.
    i0,i1=int((x-900/z)//g),int((x+900/z)//g)+1; j0,j1=int((y-1200/z)//g),int((y+1200/z)//g)+1
    if (i1-i0)*(j1-j0)>700: return
    for i in range(i0,i1):
        for j in range(j0,j1):
            r=rnd(i*7919+j*104729); X=(i+r.random())*g; Y=(j+r.random())*g
            if Y>-10: continue
            l=L*r.uniform(.4,1.2); cv.drawLine(X,Y,X-ux*l,Y-uy*l,stroke((120,130,150),r.uniform(3,8)/z,130*k))
def sweep(w,fa,s,u0,u1,C_,n=20,st=.0050,al=1.):        # the sheet a blade cuts, thick and bright
    q=[fa(max(0,s-i*st)) for i in range(n)]; pt=lambda k,u:(k[0][0]+math.cos(math.radians(k[1]))*u,k[0][1]+math.sin(math.radians(k[1]))*u); L=sum(math.dist(pt(a,u1),pt(b,u1)) for a,b in zip(q,q[1:])); k=clamp((L-150)/330)*al
    if k<=0: return
    for c,a0,b0,o in((C_[0],u0,u1+16,150),(C_[1],u0+10,u1+6,225),(C_[2],lerp(u0,u1,.35),u1,235),(C_[3],lerp(u0,u1,.72),u1-4,245)):
        for i in range(n-1):
            v0,v1=i/(n-1),(i+1)/(n-1); a_=lerp(a0,b0,v0*.72); b_=lerp(a0,b0,v1*.72); w.drawPath(path_of([pt(q[i],a_),pt(q[i],b0),pt(q[i+1],b0),pt(q[i+1],b_)],True),fill(c,o*k*(1-v0)**1.1))
def lionp(s):
    if 22.8<s<25.90: 
        if s<25.12: k=smooth(22.8,23.35,s); return (2110,-560+(1-k)*500),1.02*(.35+.65*k),max(.15,smooth(23.05,23.35,s)*(1-smooth(24.0,24.4,s))),k,.25
        u=(s-25.12)/.74; return (lerp(2110,1640,u**1.4),-560-170*math.sin(3.14*u)),1.02,1.,1.,1.
def wolfp(s):
    if 24.2<s<25.90:
        if s<25.12: k=smooth(24.2,24.62,s); return (560,-570+(1-k)*500),1.10*(.35+.65*k),max(.15,smooth(24.35,24.6,s)),k,.25
        u=(s-25.12)/.74; return (lerp(560,1010,u**1.4),-570-170*math.sin(3.14*u)),1.10,1.,1.,1.
def giant(w,M_,s,k,ice,t):          # the last weapons
    if k<=.02: return
    g,an=M_.wpn(s); a=math.radians(an); f=lambda u,v:(g[0]+math.cos(a)*u-math.sin(a)*v,g[1]+math.sin(a)*u+math.cos(a)*v); C_=LC if ice else FC; glow(w,f(330*k,0),420*k,C_[1],130*k)
    if ice:
        for c,o in((C_[0],1.14),(C_[1],1.),(C_[2],.74),(C_[3],.42)):
            for sg in(1,-1): pts=[f((250+dx*o)*k+70*k*0,sg*(26+dy*o)*k*(1. if sg>0 else .8)) for dx,dy in((0,0),(-60,70),(-190,220),(-60,262),(90,268),(230,210),(90,80))]; w.drawPath(path_of(pts,True),fill(c,235))
            w.drawPath(path_of([f(150*k,-26*o),f(150*k,26*o),f((430+60*o)*k,0)],True),fill(c,240))
        for i in range(9): u=(i-4)*.9; shard(w,f((250+45*u)*k,(1 if i%2 else -.8)*210*k),a+(1.57 if i%2 else -1.57)+.2*u,(170+60*nz1(i+t*5,1))*k,62*k)
    else:
        Ls=760*k
        for c,o in((C_[0],1.25),(C_[1],1.),(C_[2],.62),(C_[3],.30)): W_=62*o*k+4; pts=[f(40,-W_*.6),f(110,-W_),f(Ls*.82,-W_*.9),f(Ls*(.96+.06*o),0),f(Ls*.82,W_*.9),f(110,W_),f(40,W_*.6)]; w.drawPath(path_of(pts,True),fill(c,240))
        grp()
        for i in range(16): u=(i+.5)/16; tongue(w,f(90+u*Ls*.85,(1 if i%2 else -1)*46*k),a+(1.0 if i%2 else -1.0),(130+120*nz1(i+t*6,2))*k,74*k,i,t,FC,.95)
        flush(w)
def back8(w,s,t,f):
    for i,(x,h_,t0) in enumerate(PIL):
        if t0<s<CUT+2.2:
            h=ptop(i,s); d=s-CUT-.05*abs(i-1.5)-.02
            if d<=0: column(w,x,h,196,t,i+3)
            else:        # cut clean through, the top slides off and falls
                hc=h*(.42+.08*(i%2)); 
                if d<1.3: column(w,x,hc*(1-smooth(.9,1.3,d)),196,t,i+3); w.drawPath(path_of([(x-100,-hc+16),(x+100,-hc-24),(x+100,-hc-6),(x-100,-hc+30)],True),fill(FC[1],255*(1-smooth(.1,.5,d))))
                hh=h-hc
                for q in range(3): r=rnd(i*9+q); yy=-hc-hh*(q+.5)/3-120*d+1500*d*d; X=x+(i-1.5)*60*d+r.uniform(-130,130)*d; 
                for q in range(3):
                    r=rnd(i*9+q); yy=-hc-hh*(q+.5)/3-90*d+1250*d*d; X=x+(i-1.5)*70*d+r.uniform(-150,150)*d; an=r.uniform(-160,160)*d
                    if yy<-20:
                        w.save(); w.translate(X,yy); w.rotate(an); hh3=hh/6+8; pts=[(-94,-hh3),(-30,-hh3-14),(40,-hh3+6),(96,-hh3-8),(92,hh3),(20,hh3+14),(-50,hh3-8),(-98,hh3+6)]; pa=path_of(pts,True); st=stroke(LC[0],10); st.setStrokeJoin(skia.Paint.kMiter_Join); w.drawPath(pa,st); w.drawPath(pa,fill((112,210,244))); w.drawPath(path_of([(-94,-hh3),(-30,-hh3-14),(-20,hh3),(-50,hh3-8),(-98,hh3+6)],True),fill((214,247,255))); w.drawPath(path_of([(50,-hh3+4),(96,-hh3-8),(92,hh3),(44,hh3+8)],True),fill((44,158,218))); w.restore()
                    else: d2=max(0,d-math.sqrt(max(0,(hc+hh*(q+.5)/3))/1250)); iceblast(w,(X,-20),d2,120,i*7+q)
            if s-t0<.6: puffs(w,(x,-6),s-t0,50+i,14,110,0,.8,(206,226,240),260,190)
    if 11.0<s<11.4:      # a meteor
        k=smooth(11.0,11.12,s)*(1-smooth(11.27,11.4,s)); p=hip(K_,s); [tongue(w,(p[0]+(i-4)*34,p[1]+60-abs(i-4)*16),-1.57+(i-4)*.05,(520+260*nz1(i+t*7,3))*k,120*k,i,t,LC,.9) for i in range(9)]
        w.drawPath(path_of([(p[0]-150,p[1]-10),(p[0],p[1]+150),(p[0]+150,p[1]-10)]),stroke((255,255,255),16*k,255*k))
    if 14.76<s<15.08: p=hip(V,s); q=hip(V,s-.05); an=math.atan2(q[1]-p[1],q[0]-p[0]); [tongue(w,(p[0]-math.sin(an)*(i-4)*30,p[1]+math.cos(an)*(i-4)*30),an+(i-4)*.05,500+220*nz1(i+t*7,3),110,i,t,FC,.85) for i in range(9)]
    aura(w,V,s,ks(s,AV),LC,47,1.35); aura(w,K_,s,ks(s,AK),FC,11,1.35)
    q=lionp(s); [beast(w,q[0],q[1],t,'lion',-1,q[2],q[3],q[4]) if q else None]; q=wolfp(s); [beast(w,q[0],q[1],t,'wolf',1,q[2],q[3],q[4]) if q else None]
    if 13.26<s<14.95: ghosts8(w,K_,s,FC,6,.020,.75)
    if 11.42<s<11.8 or 9.52<s<9.64 or 10.5<s<10.8 or 2.05<s<2.55: ghosts8(w,V,s,LC,4,.022,.45)
    if 2.3<s<2.95 or 30.5<s<30.9: ghosts8(w,K_,s,FC,4,.022,.45)
    if 30.5<s<30.9: ghosts8(w,V,s,LC,4,.022,.45)
    if 30.9<s<31.5:
        for M_,C_ in((V,LC),(K_,FC)): ghosts8(w,M_,s,C_,7,.022,.8*(1-smooth(31.2,31.5,s)))
    if 10.98<s<11.34: ghosts8(w,K_,s,LC,5,.02,.6)
    if 12.5<s<13.25: beam(w,(1435,-60),smooth(12.74,12.84,s)*(1-smooth(13.05,13.25,s)),t,300)
    if 12.3<s<13.2: ground(w,1435,s,smooth(12.3,12.8,s),FC,5)
    if 28.9<s<30.1: ground(w,2150,s,smooth(28.9,29.2,s),FC,6); ground(w,690,s,smooth(28.9,29.6,s),LC,7)
def crater(w,x,d,R,sd,hold=1.4):
    if d<0 or d>hold+.6: return
    r=rnd(sd); a_=1-smooth(hold,hold+.6,d); g=min(1,d/.05); w.drawOval(skia.Rect.MakeLTRB(x-R*g,-10,x+R*g,24),fill((120,124,138),200*a_)); w.drawOval(skia.Rect.MakeLTRB(x-R*.8*g,-4,x+R*.8*g,18),fill((60,62,76),230*a_))
    for i in range(13):
        s0=r.choice((-1,1)); X=x+s0*R*.6; pth=[(X,4)]
        for q in range(5): X+=s0*r.uniform(40,120)*g*R/170; pth.append((X,r.uniform(3,30)*(1 if q%2 else .3)))
        w.drawPath(path_of(pth),stroke(INK,6-i*.3,235*a_))
    for i in range(16):          # slabs thrown up by the blow
        a=-1.57+r.uniform(-1.15,1.15); v=r.uniform(500,1500)*(R/220)**.5; X=x+math.cos(a)*v*d; Y=-20+math.sin(a)*v*d+1500*d*d; z_=r.uniform(12,40)*(R/220)**.5
        if Y<4 or d<.1: w.save(); w.translate(X,min(-4,Y)); w.rotate(r.uniform(-500,500)*d); pa=path_of([(-z_,-z_*.5),(z_*.5,-z_*.8),(z_,z_*.4),(-z_*.3,z_*.7)],True); w.drawPath(pa,stroke(INK,7)); w.drawPath(pa,fill((168,172,186))); w.drawPath(path_of([(-z_,-z_*.5),(z_*.5,-z_*.8),(z_*.2,-z_*.1)],True),fill((224,228,238))); w.restore()
def front8(w,s,t,f):
    # sheets of air, and the powers on the blades
    if not(11.4<s<12.6) and s<31.3: sweep(w,axst,s,60,265,LC,26 if THROW<s<CATCH else 20,.0050)
    if not(8.55<s<12.6) and s<31.3: sweep(w,K_.wpn,s,60,288,FC)
    ka,kk=ks(s,AV),ks(s,AK)
    if s<31.6:
        g,a=axst(s); r=math.radians(a); q=lambda u,v=0:(g[0]+math.cos(r)*u-math.sin(r)*v,g[1]+math.sin(r)*u+math.cos(r)*v)
        for i in range(5): v=(i-2)*34; shard(w,q(196+8*(i%2),v),r+(.9 if v>0 else -.9)+(nz1(i+t*3,2)-.5)*.6,(46+38*nz1(i+t*4,1))*min(1.2,.4+ka),20) if ka>.3 else None
        if kk>.2 and not 8.6<s<12.4: g,a=K_.wpn(s); r=math.radians(a); blaze(w,(g[0]+math.cos(r)*60,g[1]+math.sin(r)*60),(g[0]+math.cos(r)*280,g[1]+math.sin(r)*280),18+24*min(1.3,kk),21,t,9,FC,min(1,.35+kk))
    # beat 2: the slam and the row of ice
    spikes(w,470,1500,2.53,s,270,3,.40,.9); crater(w,wp(V,2.55,190)[0],s-2.52,190,31,.9)
    for x_,t_,R_,sd in((1125,5.40,130,41),(1130,11.74,170,47),(1450,11.27,330,43),(1580,15.04,170,44),(2150,16.30,150,45),(2110,17.92,170,46)): crater(w,x_,s-t_,R_,sd,.9 if R_<300 else 1.3)
    # light speed: long red cuts that stay in the air
    for t_,p0,p1 in((13.42,(1500,-250),(330,-210)),(13.76,(420,-120),(1520,-900)),(14.10,(1480,-960),(420,-160))):
        d=s-t_
        if -.06<d<.42:
            g=clamp((d+.06)/.09); e=(lerp(p0[0],p1[0],g),lerp(p0[1],p1[1],g)); k=(1-clamp(d/.42))**.7; L=math.dist(p0,p1); nx,ny=-(p1[1]-p0[1])/L,(p1[0]-p0[0])/L; m=mid(p0,e)
            for c,wd in((FC[0],54),(FC[1],38),(FC[2],20),((255,255,255),9)): w.drawPath(path_of([p0,(m[0]+nx*wd*k,m[1]+ny*wd*k),e,(m[0]-nx*wd*k,m[1]-ny*wd*k)],True),fill(c))
    # frozen solid
    if 16.34<s<16.70: spikes(w,2060,980,16.33,s,190,9,.28,.5)
    if FRZ-.06<s<BRK:
        k=min(1,(s-FRZ+.06)/.09); hd=hip(K_,s); w.save(); pts=[(-170,8),(-206,-150),(-176,-360),(-120,-500),(-20,-560),(96,-520),(176,-400),(200,-190),(172,8)]; pts=[(912+a*k,b*k) for a,b in pts]; sh_=smooth(17.1,17.66,s); jx=math.sin(t*120)*7*sh_; w.translate(jx,0); pa=path_of(pts,True); st=stroke(LC[0],12); st.setStrokeJoin(skia.Paint.kMiter_Join); w.drawPath(pa,st); w.drawPath(pa,fill((150,226,250),118)); w.drawPath(path_of([pts[1],pts[2],pts[3],(860,-420*k),(820,-120*k)],True),fill((255,255,255),130)); w.drawPath(path_of([pts[5],pts[6],pts[7],pts[8],(1010,-10),(1030,-300*k)],True),fill((40,150,214),110))
        w.drawLine(800,-330*k,770,-150*k,stroke((255,255,255),12,235)); glow(w,(912,-300),330,FC[1],210*sh_); r=rnd(4)
        for i in range(int(12*sh_)): a_=r.uniform(0,6.283); L=r.uniform(60,190); c0=(912+r.uniform(-60,60),-300+r.uniform(-90,90)); m=(c0[0]+math.cos(a_)*L*.5+14,c0[1]+math.sin(a_)*L*.5); e=(c0[0]+math.cos(a_)*L,c0[1]+math.sin(a_)*L*1.2); w.drawPath(path_of([c0,m,e]),stroke(FC[1],9)); w.drawPath(path_of([c0,m,e]),stroke((255,255,255),4))
        for i in range(6): shard(w,(912+(i-2.5)*66,8),-1.57+(i-2.5)*.22,130*k,60)
        w.restore()
    if s>BRK:
        d=s-BRK; r=rnd(8)
        if d<.9:
            for i in range(34): a=r.uniform(-3.3,.2); v=r.uniform(500,1700); shard(w,(912+math.cos(a)*v*d,min(-4,-280+math.sin(a)*v*d+1500*d*d)),a+r.uniform(-8,8)*d,r.uniform(50,150)*(1-d/.9),r.uniform(26,60)*(1-d/.9))
    # the wide cut that fells the pillars
    d=s-CUT
    if 0<=d<.5: u=d/.5; k=(1-u)**.6; X0,X1=1700-0*u,1700-1300*min(1,d/.10); y=lambda x:-260-(x-960)*.05; [w.drawPath(path_of([(X0,y(X0)),((X0+X1)/2,y((X0+X1)/2)-wd*k),(X1,y(X1)),((X0+X1)/2,y((X0+X1)/2)+wd*k)],True),fill(c)) for c,wd in((FC[0],70),(FC[1],50),(FC[2],26),((255,255,255),11))]
    if s>31.1:      # what is left of the two powers comes down slowly
        q=rnd(77); X0=1420
        for i in range(54):
            x_,y_,v_,ph=X0+q.uniform(-620,620),q.uniform(-1500,300),q.uniform(110,260),q.uniform(0,6.28); Y=y_-500+v_*(s-31.1)*1.6+300*(1-math.exp(-(s-31.1)*2)); X=x_+26*math.sin(s*2.2+ph); k=smooth(31.1,31.5,s)
            if Y<-6: (shard(w,(X,Y),ph+s*2.4,24+16*math.sin(ph)**2,12,k) if i%2 else tongue(w,(X,Y),-1.57+.5*math.sin(s*3+ph),34,18,i,t,FC,k))
        for i in range(7): pth=[(X0+(i-3)*26,3)]; q2=rnd(i+90); [pth.append((pth[-1][0]+(i-3)*q2.uniform(10,34)+q2.uniform(-14,14),q2.uniform(4,34))) for _ in range(5)]; w.drawPath(path_of(pth),stroke(INK,6,230))
    # blades locked
    if 25.95<s<27.6:
        p=cross(s); k=.75+.25*math.sin(t*60); glow(w,p,300,FC[1],150); glow(w,p,210,LC[2],190)
        for i in range(9): an=-1.57+(i-4)*.34; (tongue(w,p,an,(190+120*nz1(i+t*7,1)),66,i,t,FC,.95) if i>4 else shard(w,p,an+(nz1(i+t*8,2)-.5)*.3,180+120*nz1(i+t*7,1),54))
        w.drawCircle(*p,46*k,fill((255,255,255)))
        for i in range(int((s-25.95)/.04)+1): t0=25.95+i*.04; sparks(w,p,s-t0,900+i,5,[(255,236,190),(255,120,100),(200,246,255),(255,255,255)],1100,.30,1700,-90,60,6)
    kg=smooth(28.95,29.4,s)*(1-smooth(30.9,31.05,s)); giant(w,K_,s,kg,False,t); kg=smooth(29.45,29.9,s)*(1-smooth(30.9,31.05,s)); giant(w,V,s,kg,True,t)
    # blows
    for i,(th,p,S_,pw) in enumerate(HITS):
        d=s-th; dv=t-VTH[th]
        if d<-1e-6 or d>1.3: continue
        R=105*S_
        if th in NEG or S_>=2.8: wave(w,p,d,R*3.6,FC if pw!='I' else LC,.55,1.,70); wave(w,p,d-.08,R*2.6,LC,.5,1.,40)
        if pw=='F': blast(w,p,d,R,300+i,FC,.5); wave(w,p,d,R*2.2,FC,.36,1.,26)
        elif pw=='I': iceblast(w,p,d,R,300+i,.55); wave(w,p,d,R*2.2,LC,.36,1.,26)
        else: blast(w,(p[0]+R*.35,p[1]+R*.1),d,R*.95,300+i,FC,.5); iceblast(w,(p[0]-R*.35,p[1]-R*.1),d,R*.95,340+i,.55); wave(w,p,d,R*2.4,FC,.36,1.,26); wave(w,p,d-.05,R*1.9,LC,.36,1.,20)
        sparks(w,p,d,int(th*100),int(24*S_),[(255,236,190),(255,255,255),(255,120,100) if pw!='I' else (150,230,255)],1500*S_**.6,.42,1900,None,180,6.5*S_**.5) if p[1]<-6 else None
        n_=dv*60
        if n_<6: r=rnd(int(th*50)+int(n_)//2); sc_=S_*(.55+.2*min(1,n_/2)); burst(w,r,p,30,88,11,r.uniform(0,36),sc_); impact_lines(w,r,p,110,13,r.uniform(0,28),sc_)
    # dust under feet that slide, land and push off
    for M_,t_,n_,dx in((V,.95,8,150),(K_,.98,8,-150),(V,2.0,6,-60),(K_,2.16,6,60),(K_,3.44,8,120),(V,5.98,9,-190),(K_,6.92,14,-160),(V,9.12,8,60),(K_,14.22,6,120),(K_,15.14,7,60),(V,15.54,9,-190),(K_,18.24,3,0),(V,18.30,6,60),(V,22.02,9,170),(K_,22.04,9,-170),(K_,28.30,9,-170),(V,28.40,9,170),(V,30.46,6,-60),(K_,30.46,6,60),(V,31.24,14,-200),(K_,31.24,14,200),(K_,33.42,6,0),(V,33.50,6,0),(V,26.15,9,-120),(K_,26.15,9,120),(V,26.8,9,120),(K_,26.8,9,-120),(V,1.4,8,-90),(K_,1.5,8,90),(V,25.2,9,-90),(K_,25.2,9,90),(K_,13.28,5,80),(V,12.84,9,120)):
        for q in range(n_):
            t0=t_+q*.045
            if t0<s<t0+.75: p_=M_.at(t0); y_=max(p_[J['ftL'],1],p_[J['ftR'],1]); X=float(p_[J['ftL' if q%2 else 'ftR'],0]); puffs(w,(X,-5),s-t0,int(t0*100)+q,3,52,dx,.7,(190,192,204)) if y_>-60 else None
def frame(surf,f):
    t=f/60.; s=min(TEND-.001,tau(t)); cv=surf.getCanvas(); x,y,z,sx,sy,ro=cam(t,s); neg=any(VF(k)<=f<VF(k)+4 for k in NEG); rr=math.radians(ro); Yz=y*z; ox,oy=540+sx+Yz*math.sin(rr),960+sy-Yz*math.cos(rr); tr=(ox,oy,rr,z,x); FY=oy
    cv.clear(skia.ColorWHITE if not neg else C((16,8,22)))
    if not neg:
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(540,800),1250,[C((255,255,255)),C((253,253,255)),C((236,239,246))],[0,.60,1])); cv.drawRect(skia.Rect.MakeWH(W,H),p)
        if FY<2300: cv.save(); cv.translate(ox,oy); cv.rotate(ro); p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,600)],[C((222,226,235)),C((252,252,254))])); cv.drawRect(skia.Rect.MakeLTRB(-2600,0,2600,2600),p); cv.restore()
    def world(c): c.translate(ox,oy); c.rotate(ro); c.scale(z,z); c.translate(-x,0)
    x2,y2,z2=_ci(max(0,s-.02))[:3]; vx,vy=(x-x2)/.02,(y-y2)/.02
    La=[]; 
    for th,p_,S_,pw in HITS:
        d=s-th
        if 0<=d<.25: e=1.4*S_*math.exp(-d/.07); c_=(1.2,.35,.35) if pw=='F' else (.3,.85,1.2) if pw=='I' else (1.,.9,.95); La.append((p_[0],p_[1],110,c_[0]*e,c_[1]*e,c_[2]*e,130*S_**.5))
    a,b=V.at(s),K_.at(s); ka,kk=ks(s,AV),ks(s,AK); La.append((float(a[1,0])-130,float(a[1,1])-60,170,.12*ka,.6*ka,.95*ka,150)); La.append((float(b[1,0])+130,float(b[1,1])-60,170,1.1*kk,.12*kk,.2*kk,150))
    Lm=skia.Surface(W,H); c_=Lm.getCanvas(); c_.clear(0)
    def lay(P_,tint=None):
        r_=render(P_,tr,La[:12],SS)
        if r_ is None: return
        M_=r_[0]
        if neg: l=M_[...,:3].max(2); M_=M_.copy(); a_=M_[...,3]; hi=np.where(l>95,255,np.where(l>40,200,20)).astype(np.uint8); M_[...,0]=np.minimum(hi,a_); M_[...,1]=np.minimum((hi*.95).astype(np.uint8),a_); M_[...,2]=np.minimum((hi*.95).astype(np.uint8),a_)
        c_.drawImage(img(M_),r_[1],r_[2])
    fV,fK=V.st(s)['f'],K_.st(s)['f']
    BV=body8(a,'V',fV,cape(V,s,fV,'fur'),speak('v',t)); BK=body8(b,'K',fK,cape(K_,s,fK,'tab')); on=18.2<s<20.7
    if not on: floor_clip(BV); floor_clip(BK)
    (gA,aA),(gS,aS)=axst(s),K_.wpn(s); AX=axe(gA,aA,58. if THROW<s<CATCH else 40.); SW=lsword(gS,aS,40.)
    if not on and hip(K_,s)[1]>-90: floor_clip(SW)
    fly=THROW<s<CATCH
    if 7.6<s<11.4 or 14.<s<15.3: lay(BK+SW); lay(BV+([] if fly else AX)); lay(AX) if fly else None
    else: lay(BV+([] if fly else AX)); lay(BK+SW); lay(AX) if fly else None
    met_=Lm.makeImageSnapshot()
    R1_=skia.PictureRecorder(); w=R1_.beginRecording(skia.Rect.MakeLTRB(-9000,-6000,12000,3500))
    if not neg: back8(w,s,t,f)
    back=R1_.finishRecordingAsPicture(); R2_=skia.PictureRecorder(); w=R2_.beginRecording(skia.Rect.MakeLTRB(-9000,-6000,12000,3500))
    if not neg: front8(w,s,t,f)
    front=R2_.finishRecordingAsPicture()
    if not neg and FY<2100:
        ly=skia.Paint(); ly.setAlphaf(.26); ly.setImageFilter(skia.ImageFilters.Blur(1.6,3.2)); cv.saveLayer(None,ly); cv.save(); cv.translate(ox,oy); cv.rotate(ro); cv.scale(1,-1); cv.rotate(-ro); cv.translate(-ox,-oy); cv.drawImage(met_,0,0); cv.restore()
        q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([skia.Point(0,FY),skia.Point(0,FY+330)],[C((0,0,0),255),C((0,0,0),0)])); cv.drawRect(skia.Rect.MakeWH(W,H),q); cv.restore()
    if neg:
        HC=next(p for th,p,_,_ in HITS if th in NEG and VF(th)<=f<VF(th)+4); r=rnd(4+f); X=(HC[0]-x)*z; Y=HC[1]*z; cc=(ox+X*math.cos(rr)-Y*math.sin(rr),oy+X*math.sin(rr)+Y*math.cos(rr))
        for i in range(46): an=r.uniform(0,6.283); r0=r.uniform(330,520); q=(cc[0]+math.cos(an)*r0,cc[1]+math.sin(an)*r0); wd=r.uniform(.008,.03); cv.drawPath(path_of([q,(cc[0]+math.cos(an-wd)*2100,cc[1]+math.sin(an-wd)*2100),(cc[0]+math.cos(an+wd)*2100,cc[1]+math.sin(an+wd)*2100)],True),fill((255,255,255)))
    cv.save(); world(cv)
    if not neg: wind(cv,s,x,y,z,vx,vy,f)
    cv.drawLine(-9000,1,12000,1,stroke((150,154,166) if not neg else (255,255,255),2.5))
    for M_,q in((V,a),(K_,b)):
        up=clamp(1+(float(q[:,1].max()))/700)*(0 if on else 1); cv.save(); cv.translate(float(q[0,0]),5); cv.scale(1,.11); radial(cv,0,0,190,[C((0,0,0),(115 if not neg else 0)*up),C((0,0,0),0)],[0,1]); cv.restore()
    cv.drawPicture(back); cv.restore(); cv.drawImage(met_,0,0); cv.save(); world(cv); cv.drawPicture(front); cv.restore()
    S=lambda p:(ox+(p[0]-x)*z*math.cos(rr)-p[1]*z*math.sin(rr),oy+(p[0]-x)*z*math.sin(rr)+p[1]*z*math.cos(rr))
    if not neg:
        for th in NEG:
            n_=f-VF(th)-4
            if 0<=n_<(8 if th<20 else 16): cv.drawRect(skia.Rect.MakeWH(W,H),fill((255,255,255),(150 if th<20 else 235)*(1-n_/(8 if th<20 else 16))))
        for th,p_,S_,pw in HITS:
            n_=(t-VTH[th])*60
            if S_>=1.4 and 0<=n_<10: focus(cv,*S(p_),1-n_/10,f//2+7)
        if s<.30: focus(cv,*S(HITS[0][1]),.85,f//3+3,(30,26,40),50)
        for a_,b_,fn in((4.98,5.36,lambda:hip(V,s)),(6.98,7.26,lambda:jt(K_,s,'head')),(10.7,10.96,lambda:hip(K_,s)),(11.02,11.26,lambda:hip(K_,s)),(14.52,14.7,lambda:hip(V,s)),(1.46,1.80,lambda:hip(V,s)),(25.2,25.84,lambda:(1330,-430)),(30.15,30.84,lambda:mid(hip(V,s),hip(K_,s))),(12.55,12.8,lambda:hip(K_,s))):
            if a_<s<b_: focus(cv,*S(fn()),.75,f//2,(40,40,70),46)
        hud(cv,s)
if __name__=='__main__':
    surf=skia.Surface(W,H); print('N',N,TOT)
    if sys.argv[1] in('s','S'):         # S: list given in fight time
        import cv2,time; v=[float(q) for q in sys.argv[2].split(',')]; fs=[min(N-1,int(round((vt(q) if sys.argv[1]=='S' else q)*60))) for q in v]; ims=[]; q0=time.time(); w_=int(sys.argv[3]) if len(sys.argv)>3 else 360; cols=int(sys.argv[4]) if len(sys.argv)>4 else 7
        for f in fs: frame(surf,f); im=cv2.resize(surf.toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3],(w_,w_*16//9),interpolation=3); cv2.putText(im,f'{tau(f/60):.2f}/{f/60:.2f}',(6,w_//22+8),0,w_/800+.1,(0,0,255),1); ims.append(im[:int(w_*1.6)])
        print('s/frame',round((time.time()-q0)/len(fs),2))
        while len(ims)%cols: ims.append(ims[0]*0)
        cv2.imwrite('/tmp/ref/d.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,90])
    else:
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p {sys.argv[2]}',shell=True,stdin=subprocess.PIPE)
        a_,b_=int(sys.argv[3]),min(N,int(sys.argv[4]))
        for f in range(a_,b_): frame(surf,f); p.stdin.write(surf.toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait(); print('done')
