"""every shot after the hook.  sh.py NAME OUT SAMPLES SCALE frame...   (frames count from the start of the shot)"""
import sys; from cast import *
NM,OUT,SP,PC=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); FR=[int(x) for a in sys.argv[5:] for x in (range(*map(int,a.split(':'))) if ':' in a else (a,))]
T={n:(a,b) for n,a,b in json.load(open('shots.json'))}; FA,FB=T[NM]; T0=FA/30; DUR=(FB-FA)/30; WD=json.load(open('words.json')); HV=json.load(open('hookvis.json'))
def wt(w,k=0):
    """time of a spoken word, counted from the start of this shot"""
    c=[a for q,a,b in WD if q.lower().strip('.,!?')==w and a>=T0-.35]; return c[k]-T0
def mo(t,rest='smile'):
    for v,a,b in HV:
        if a<=T0+t<b: return v
    return rest
G=face2d.gaze; B=face2d.blinkat
reset(1080,1920); sc=bpy.context.scene; cam=camera((0,-3,1),(0,0,1),28)
def day(rx=48,rz=-34,e=4.0,c=(255,240,212),w=(166,196,244),we=.85): sun((rx,0,rz),e,c,.03); world(w,we)
def gold(rx=58,rz=-38,e=4.4): sun((rx,0,rz),e,(255,214,160),.03); world((168,170,236),.75)
def high(): sun((52,0,-30),4.2,(255,236,206),.03); world((150,178,246),.95)
def apron(cr=(176,176,190)):
    box((0,60,-.06),(260,260,.12),mat(cr,.10,.35,rough=.85),g=7600); ln=mat((250,206,72),0,rough=.7); [box((0,y,.004),(.34,4.6,.012),ln,g=7602) for y in np.arange(-40,60,7)]; jn=mat((140,140,156),0,rough=.9); [box((0,y,.002),(200,.05,.006),jn,g=7602) for y in np.arange(-30,80,9)]; [box((x,20,.002),(.05,160,.006),jn,g=7602) for x in np.arange(-54,55,9)]
def terminal(y=78,trees=True):
    wl=mat((236,232,226),.05,.5,rough=.7); gl=mat((86,150,206),.05,.6,rough=.12); rd=mat((236,86,62),0,rough=.6); box((0,y,5),(150,14,10),wl); box((0,y-7.05,5.2),(146,.2,5.2),gl); [box((x,y-7.2,5.2),(.35,.2,5.4),wl) for x in np.arange(-72,73,4.5)]; box((0,y-7.3,10.2),(152,1.6,.7),rd); cyl((-34,y+4,0),(-34,y+4,24),2.2,wl,r2=1.7); cyl((-34,y+4,24),(-34,y+4,28.5),3.4,gl,r2=4.6); cyl((-34,y+4,28.5),(-34,y+4,29.6),5.0,rd,r2=4.4)
    r=random.Random(3); trees and [tree(x,y+24+r.uniform(-5,8),0,r.uniform(8,13),(84,160,78)) for x in np.arange(-80,81,8.5)]
def cone(x,y): og=mat((255,128,40),0,rough=.5); wt_=mat((250,248,240),0,rough=.6); cyl((x,y,0),(x,y,.75),.24,og,r2=.04); cyl((x,y,.32),(x,y,.47),.165,wt_,r2=.12); box((x,y,.02),(.55,.55,.05),og,bev=.01)
def clouds(z,y0,y1,n,seed=1,w=60,s=(5,11),par=None):
    r=random.Random(seed); [puff((r.uniform(-w,w),r.uniform(y0,y1),z+r.uniform(-2,2)),r.uniform(*s),6,seed*100+i,par) for i in range(n)]
def crewjet(J):
    """the two pilots inside the flying jet's windscreen"""
    a=captain(J,.56,.55,.52,.13,False); a.root.at((-.66,2.02,.14)); b=copilot(J,.53,.55,.5,.13,False); b.root.at((.68,2.06,.14)); area((0,-.6,2.2),(0,2,1),190,2.2,(255,236,214),J,False)
    if NM in ('B1','E2b'): a.root.at((-.60,2.30,-.16)); b.root.at((.82,2.22,-.14))   # side views: keep caps inside the window
    def pose(t,fa=dict(mood='shock',mo='grit'),fb=dict(mood='scared',mo='grit'),up=14,hz=.05):
        bpy.context.view_layer.update(); M=J.o.matrix_world
        for p,x,f,q in((a,-.66,fa,0),(b,.68,fb,1)): p.head((up,2*math.sin(t*7+q),4*math.sin(t*4+q)),(0,-.10,.02*math.sin(t*9+q))); p.face(**{**dict(t=t+q*.4,sweat=1,look=(G(t,q+1,.2)[0],.4),blink=B(t,.5+q*.3)),**f}); hz_=.16; yy=1.25; p.limbs([M@Vector((x-.30,yy,hz_)),M@Vector((x+.30,yy,hz_))] if NM in ('B1','E2b') else [M@Vector((x-.45,1.45,hz)),M@Vector((x+.45,1.45,hz))],None,la=(.6,.6))
    return pose
# ============================================================== A  the mistake
def A1():
    day(46,-6,2.7); apron(); terminal(); J=jet(); J.at((6.6,6.0,5.12),(0,0,-24)); [cone(x,y) for x,y in((-6,2),(-7.5,9),(12,-3))]; p=captain(); ch=mat((206,212,224),0,rough=.2,metal=.6); nl=Rig(J); nl.add(cyl((0,3.2,-2.2),(0,3.2,-4.7),.13,ch)); [nl.add(cyl((s*.12,3.2,-4.72),(s*.36,3.2,-4.72),.40,mat((44,40,50),0,rough=.8),seg=28)) for s in(-1,1)]; area((-3,-6,3),(-1,-2,1.6),70,3)
    tr=truck(); tr.at((-13,26,0),(0,0,60))
    def f(t,u):
        k=back(t,.02,.30); jj=wt('jet'); th=ez(t,jj-.1,.2); wv=math.sin(t*9)*.05
        stand(p,(-1.02,-2.2,.42*(1-ez(t,0,.13))+.05*math.sin(math.pi*min(1,max(0,(t-.13)/.16)))),1.75,-6+5*math.sin(t*2.4),arms=(((-.50,-.18,.04+.02*math.sin(t*4)),),((.52,-.20,.02+.02*math.sin(t*5)),)),lean=2+2*math.sin(t*3),hrot=((0,-30*th,0),(0,0,0)))
        p.head((-2+3*math.sin(t*5),5*math.sin(t*3.2),4*math.sin(t*2.3)-8*th),(0,-.02,.012*math.sin(t*7)),1+.02*math.sin(t*10)); p.face('happy' if t>.25 else 'calm',mo(t),look=(-.45*th+G(t,2,.1)[0],.25*th),t=t,blink=B(t,.30,1.02),up=10*max(0,math.sin(t*8)))
        e=out3(t,0,1.3); aim(cam,(-2.5+.7*e,-8.9+1.9*e,1.55+.10*e),(-.15,0,2.55),24)
    return f
def screens(D,lit=True):
    """what the instruments show when they have power"""
    cy=mat((120,240,255),0,emit=1.6); gn=mat((130,255,150),0,emit=1.8); or_=mat((255,190,80),0,emit=1.8); O=[]
    for i,(f,(x,y,z)) in enumerate(D.scr):
        f(.55,(18,46,92)); k=i%4
        if k==0: O.append((i,[D.C.add(box((x,y,z+.03),(.26,.004,.07),mat((70,150,240),0,emit=1.1),g=7802)),D.C.add(box((x,y,z-.05),(.26,.004,.09),mat((170,110,60),0,emit=.8),g=7802)),D.C.add(box((x,y+.003,z),(.16,.004,.010),or_,g=7802))]))
        elif k==1: O.append((i,[D.C.add(box((x-.10+.05*q,y,z-.06+.02*((q*3)%4)),(.026,.004,.05+.04*((q*3)%4)),(gn,cy)[q%2],g=7802)) for q in range(5)]))
        elif k==2: O.append((i,[D.C.add(torus(.075,.006,cy)),D.C.add(beam((x,y,z),(x+.04,y,z+.055),.010,gn,g=7802,h=.004))])); o=O[-1][1][0]; o.rotation_euler=(0,0,math.radians(90)); o.location=(x,y,z); o.pass_index=7802
        else: O.append((i,[D.C.add(box((x-.02,y,z+.07-.045*q),(.20-.05*(q%2),.004,.014),(cy,gn,or_,cy)[q],g=7802)) for q in range(4)]))
    return O
def hand(open_=False,s=1):
    """a pilot's hand and sleeve seen from behind: pointing, or open to slap a panel; s=-1 is the left hand"""
    sk=mat((250,204,168),0,rough=.55); sl=mat((44,60,116),0,rough=.8); gd=mat((250,200,80),0,rough=.3,metal=.4); H=Rig(); g_=grp(); H.add(ball((0,.14,0),.105,sk,g_,(1.05,1.1,.85)))
    if open_:
        for x,l in((-.085,.15),(-.030,.20),(.030,.21),(.085,.17)): H.add(cyl((x,.08,.0),(x*1.75,-l+.02,.04),.034,sk,g_),ball((x*1.75,-l+.02,.04),.034,sk,g_))
        H.add(cyl((s*.07,.14,.02),(s*.20,.03,.03),.034,sk,g_),ball((s*.20,.03,.03),.034,sk,g_))
    else:
        H.add(cyl((s*.058,.05,.02),(s*.066,-.15,.05),.038,sk,g_),ball((s*.066,-.15,.05),.038,sk,g_)); [H.add(ball((-s*q,.045,-.02),.046,sk,None,(.85,1.2,1))) for q in(.0,.055,.105)]; H.add(ball((s*.125,.12,.02),.040,sk,None,(.9,1.6,.9)))
    H.add(cyl((0,.22,0),(0,.95,-.18),.115,sl,r2=.15)); [H.add(cyl((0,.27+q*.055,-.012*q),(0,.295+q*.055,-.012*q),.121,gd)) for q in range(4)]; return H
def A2():
    day(44,150); D=Dash(); D.C.at((0,0,5.1)); apron(); b=Rig(); b.at((0,-70,0),(0,0,180)); box((0,-150,-.02),(400,200,.10),mat((126,184,84),.15,.3,rough=.95),g=7601); [tree(x+.7*math.sin(x),-58-3*math.sin(x*3),0,9+2.5*math.sin(x*1.7),((84,160,78),(112,180,80),(66,144,84))[int(abs(x))%3]) for x in np.arange(-46,47,5.2)]; D.al.energy=0; D.nd.at(rot=(0,170,0)); screens(D); P_=mat((22,58,110),0,emit=.9); fr=mat((58,54,72),0,rough=.5); w=mat((235,252,255),0,emit=2.2); gn=mat((130,255,150),0,emit=2.4)
    D.g.at((.93,-.98,-9)); S_=Rig(D.C).at((.30,-.72,-.12),(20,0,0)); S_.add(box((0,-.05,0),(1.02,.10,.62),fr,bev=.05),box((0,.005,0),(.90,.02,.50),P_,g=7803,bev=.02)); text('FUEL',(0,.020,.155),.105,w,S_,(90,0,180)); n_=[text(q,(.0,.020,-.02),.185,gn,S_,(90,0,180)) for q in('0','7,400','14,800','22,300')]; kg=text('KG',(0,.024,-.175),.125,w,S_,(90,0,180)); sk=mat((250,204,168),0,rough=.55); sl=mat((44,60,116),0,rough=.8); gd=mat((250,200,80),0,rough=.3,metal=.4)
    H=hand()
    def f(t,u):
        k=ez(t,.10,.45); i=min(3,int(t/.14)); [setattr(o,'hide_render',j!=i) for j,o in enumerate(n_)]; tk=wt('kilograms'); q=ez(t,tk-.12,.12); pu=1+.35*math.exp(-max(0,t-tk)*7)*(t>=tk); kg.scale=(pu,)*3
        H.at((-.30+.42*q-.45*(1-k),.70-.62*k-.18*q*(1-.25*math.sin(min(1,max(0,(t-tk)/.2))*math.pi)),4.80-.45*(1-k)+.05*math.sin(t*6)),(-6,0,-26)); e=ez(t,0,DUR); aim(cam,(.40-.06*e,1.02-.30*e,5.34-.04*e),(.30,-.7,4.80),26); D.fl.energy=22
    return f
def A3():
    day(46,-32); apron(); terminal(60); J=jet(False); J.at((7.4,-8.5,5.12),(0,0,0)); tr=truck(); tr.at((-4.6,3.4,0),(0,0,-58)); [cone(x,y) for x,y in((-3.4,-1.0),(3.6,3.2))]; p=worker(); p.fk.update(mous=(74,50,40)); wd=mat((196,140,82),.08,5,rough=.7); pp=mat((253,250,240),0,rough=.7); ik=mat((206,44,52),0,rough=.6); bl=mat((44,60,116),0,rough=.6); ch=mat((206,212,224),0,rough=.2,metal=.6)
    Cb=Rig(); Cb.add(box((0,.02,0),(.74,.04,.92),wd,bev=.03),box((0,-.008,-.03),(.64,.02,.78),pp,g=7800,bev=.01),box((0,-.02,.44),(.26,.05,.08),ch,bev=.02)); text('FUEL',(0,-.022,.24),.15,bl,Cb); text('22,300',(0,-.022,.03),.175,ik,Cb); lb=text('LB',(0,-.024,-.23),.26,ik,Cb)
    St=Rig(); 0 and St.add(cyl((0,0,-.55),(0,0,1.75),.028,mat((250,206,72),0,rough=.4))); area((-2.5,-6,3),(0,-1.5,1.6),220,3)
    hs=Tube(mat((52,50,66),0,rough=.6),.07); Po=Rig(); FH=Rig()
    def f(t,u):
        k=out3(t,.02,.30); tp=wt('pounds'); s=1.75; q=back(t,tp-.16,.22,2.2); wr=(t<tp-.15); x=.0
        stand(p,(x+.62,-1.6,0),1.6,-8+3*math.sin(t*3),arms=(((-.46,-.10,.02),),((.46,-.10,.02),)),lean=-1+1.5*math.sin(t*4),hrot=((0,0,0),(0,0,0)),pole=((-1,.3,-.4),(1,.3,-.4)))
        Cb.at((-.72,-2.05,1.95),(-4,0,0),1.30+.08*q); lb.scale=(1+.4*math.exp(-max(0,t-tp)*7)*(t>=tp),)*3; [setattr(o,'hide_render',True) for o in St.o.children]; [setattr(o,'hide_render',True) for o in FH.o.children]
        if not Po.o.children: Po.add(cyl((-.72,-2.0,0),(-.72,-2.0,1.45),.05,mat((60,58,78),0,rough=.6)),box((-.72,-2.0,.03),(.55,.40,.06),mat((60,58,78),0,rough=.6),bev=.02))
        p.head((4+5*math.sin(t*5.5),6*math.sin(t*3.3),(12*(1-q)-6*q)),(0,-.02,.014*math.sin(t*9)),1+.02*math.sin(t*11)); p.face('happy','smile' if q<.5 else 'e',look=(.55*(1-q)+G(t,4,.1)[0],-.45*(1-q)),t=t,blink=B(t,.36,1.36),up=16*q)
        hs.set((-3.4,2.2,1.0),(4.4,.4,3.1),(0,-.3,-1),4.2,4.3); e=ez(t,0,DUR); aim(cam,(.55-.35*e,-7.3+1.15*e,1.75),(.12,0,2.08),25)
    return f
def A4():
    day(42,-30); A=airbase(-60,300,11,False); J=jet(); ps=crewjet(J); LV=[ball((0,0,0),.5,mat((250,240,226),0,rough=1),7650,(1,1,.6)) for _ in range(0)]
    def f(t,u):
        k=t/DUR; y=48-62*k; z=5.0+13*ez(k)**1.25; J.at((3.2-1.2*k,y,z),(-13*ez(t,.05,.45),2*math.sin(t*3),0)); ps(t,dict(mood='happy',mo='smile',sweat=0,look=(0,.2)),dict(mood='happy',mo='smile',sweat=0,look=(0,.2)),6); A.at((0,(t*20)%12-6,0)); aim(cam,Vector((-3.4,-19,1.15))+shake(t,.05*max(0,1-abs(t-.55)*2)),(1.0-1.0*k,y*.45,3.2+8.0*ez(k)),23)
    return f
def A5():
    day(44,150); D=Dash(); dash_panel(D); D.C.at((0,0,60)); screens(D); clouds(38,-150,-34,16,5,70,(9,18)); hf=mat((236,60,48),0,emit=.8); D.g.add(box((0,.022,-.100),(.21,.004,.085),mat((16,18,24),0),bev=.002)); sh=text('HALF',(0,.030,-.109),.085,hf,D.g,(90,0,180))
    def f(t,u):
        th=wt('half'); q=ez(t,.05,th-.02); a=8+(90-8)*q; a=180-a; w=2.5*math.sin(t*34)*math.exp(-max(0,t-th)*6)*(t>th); D.nd.at(rot=(0,-(180-(a-90))+w if False else -(90+ (90-8)*(1-q))+w+0,0)); sh.scale=(max(.001,back(t,th-.02,.18,2.4)),)*3; D.alarm(t,0); e=ez(t,0,DUR); g=Vector((.93,-.98,60-.10)); aim(cam,g+Vector((-.10+.06*e,.98-.22*e,.92-.18*e)),g+Vector((-.05,0,-.02)),34); D.fl.energy=30
    return f
# ============================================================== B  everything goes quiet
def B1():
    high(); J=jet(); [setattr(o,'hide_render',True) for o in J.gear]; ps=crewjet(J); C=Rig(); clouds(-34,-60,170,46,2,90,(9,20),C); C2=Rig(); clouds(-12,-20,140,9,9,70,(3,6),C2)
    def f(t,u):
        C.at((0,t*26-20,0)); C2.at((0,t*46-20,0)); J.at((0,3-1.0*u,1.0+.25*math.sin(t*2.2)),(2.5,3*math.sin(t*1.7)-3,-16)); ps(t,dict(mood='calm',mo='smile',sweat=0,look=(0,.1)),dict(mood='calm',mo='smile',sweat=0,look=(0,.1)),4); aim(cam,(-13.5+2.0*u,-15.5+2.2*u,4.6-.6*u),(2.2,11,.6),25)
    return f
def B1b():
    world((176,186,236),.75); sun((52,0,24),2.2,(255,232,200),.12); K_=Cockpit()
    def f(t,u):
        k=ez(t,.05,.10); K_.al.energy=130*(1 if t<.30 else .3); K_.pose(t,.03*math.sin(t*44)*math.exp(-t*8),0,True,(10*k,0,0),(6*k,0,-14),(0,-.06*k,0)); K_.cap.face('shock','o' if t>.08 else 'm',look=(0,-.55*k),t=t,big=.9+.28*k,pup=1.1-.35*k,up=16*k); K_.cop.face('shock','m',look=(-.5*k,-.3*k),t=t+.3,big=.9+.2*k,up=10*k); K_.cop.limbs([Vector((.9,.25,.35)),Vector((1.6,.3,.35))],None,la=(.36,.36)); aim(cam,(-.06,-2.35+.20*k,.94),(.13,0,.93),30)
    return f
def eng(side,w0):
    from bpy_extras.object_utils import world_to_camera_view as wv
    high(); clouds(-58,30,230,40,4+side,70,(8,17)); e=Engine(); wg=mat((176,186,206),.05,1,rough=.35); s=side; e.r.add(slab([(-s*6,2.4,2.0),(-s*6,9,2.0),(s*12,14,3.2),(s*12,11.6,3.2)],(.7,.5,.16,.16),wg))
    hb=e.fan.add(ball((0,-.20,0),.40,mat((58,64,100),0,rough=.3),None,(1,1.2,1))); wm=mat((252,250,246),0,rough=.5); sw=Tube(wm,.034) if False else None
    for q in range(26): a=q/25*2*math.pi*1.25; r_=.05+.30*q/25; e.fan.add(ball((r_*math.cos(a),-.20-.48*math.sqrt(max(0,1-(r_/.40)**2)),r_*math.sin(a)),.030+.022*q/25,wm,None,(1,.5,1)))
    fire,_f=glow((255,150,50),3.); core=e.r.add(cyl((0,.90,0),(0,.93,0),1.06,fire,seg=64)); L=lamp((0,.2,.1),(255,160,70),.5,e.r)[0]; D_=NM
    def f(t,u):
        t1=w0; ph=lambda x:1000*min(x,t1)+(0 if x<t1 else 1000/3.4*(1-math.exp(-(x-t1)*3.4))); a=ph(t); e.fan.at(rot=(0,-s*a,0)); q=max(0,t-t1); cg=(q>0)*math.exp(-q*4.5)
        e.r.at((.05*math.sin(t*50)*(.5 if t<t1 else 0)+.16*cg*math.sin(q*44),0,.16*cg*math.sin(q*33)),(0,5*s*math.sin(q*24)*cg,-s*20)); fl=1. if t<t1 else (1.9 if q<.05 else .15 if q<.10 else 1.3 if q<.15 else .05 if q<.21 else .5 if q<.25 else 0.); _f(2.6*fl+.0,(255,150,50) if fl>.02 else (30,28,44)); L.energy=70*fl
        aim(cam,Vector((-s*1.7,-5.6+.8*u,.35))+shake(t,.07*cg),(s*.13,0,.20),27); bpy.context.view_layer.update(); c=wv(sc,cam,e.fan.o.matrix_world@Vector((0,0,0))); d=wv(sc,cam,e.fan.o.matrix_world@Vector((1.12,0,0))) ; R0=math.hypot((d.x-c.x)*1080,(d.y-c.y)*1920); json.dump([c.x*1080,(1-c.y)*1920,R0,ph(t+1/60)-ph(t-1/60)],open(f'r/{D_}{int(round(t*30)):03d}.json','w'))
    return f
def B2a(): return eng(1,wt('dies')-.16)
def B2b(): return eng(-1,wt('other')-.17)
def B3():
    world((120,140,210),.55); sun((40,0,150),1.6,(200,214,255),.05); D=Dash(); dash_panel(D); D.C.at((0,0,60)); clouds(36,-150,-34,16,5,70,(9,18)); O=screens(D); D.nd.at(rot=(0,-14,0)); order=[0,3,5,2,6,1,7,4]; D.C.add(box((0,-.72,-5.4),(4.4,.10,7),mat((86,82,104),.05,2,rough=.6))); H1=hand(True,-1); H2=hand(True,1)
    def f(t,u):
        tp=lambda p:.10*abs(math.sin(t*13+p)); en=ez(t,.18,.3); H1.at((.98+.03*math.sin(t*4),-.30+tp(0)+.9*(1-en),60-1.22-.6*(1-en)),(-30,0,14)); H2.at((-.02+.03*math.sin(t*5),-.30+tp(1.6)+.9*(1-en),60-1.24-.6*(1-en)),(-30,0,-14))
        ta=wt('screens')-.05; k=0
        for j,i in enumerate(order):
            off=ta+j*.085; on=t<off or (off+.03<t<off+.055); D.scr[i][0](.55 if on else 0,(18,46,92) if on else (12,12,20)); [setattr(o,'hide_render',not on) for o in O[i][1]]; k+=on
        D.alarm(t,t<ta+.75); D.fl.energy=6+18*k/8; e=ez(t,0,DUR); aim(cam,Vector((.52,1.12-.16*e,60+.36-.06*e))+shake(t,.012),(.52,-.75,60-.74),23.5)
    return f
def B4():
    world((168,176,226),.62); wl=mat((232,226,218),.03,.8,rough=.7); bl=mat((58,84,150),.05,2,rough=.85); fl_=mat((86,82,110),.08,2,rough=.95); bn=mat((246,242,236),.02,.8,rough=.5); sk,_=glow((255,206,150),1.5); wt_=mat((250,250,250),0,rough=.8)
    box((0,6,-.05),(5.2,18,.1),fl_); [box((s*2.55,6,1.6),(.1,18,3.3),wl) for s in(-1,1)]; box((0,6,3.15),(5.2,18,.1),wl); [box((s*1.75,6,2.45),(1.5,18,.62),bn,bev=.12) for s in(-1,1)]; box((0,14.6,1.5),(5.2,.1,3.3),wl); [box((s*2.49,y,1.45),(.03,.46,.62),sk,bev=.10) for s in(-1,1) for y in np.arange(.2,14,1.25)]; [box((0,y,3.08),(.5,.9,.03),mat((255,246,226),0,emit=1.0),bev=.02) for y in np.arange(1,14,2.4)]
    C_=((236,86,62),(80,170,220),(250,196,70),(120,190,110),(200,110,190),(240,140,60),(90,110,200),(230,230,226)); SK=((250,204,168),(200,142,100),(140,92,64),(255,222,190),(226,168,124)); HR=((90,54,36),(40,30,34),(214,160,80),(180,84,44),(206,206,214)); P=[]; r=random.Random(6)
    for row in range(6):
        for c,x in enumerate((-1.02,-.02,.98)):
            y=.7+row*1.22; box((x,y+.34,1.0),(.76,.18,1.25),bl,bev=.09); box((x,y+.22,1.66),(.52,.10,.30),wt_,bev=.05); box((x,y,.42),(.76,.66,.22),bl,bev=.08)
            i=row*3+c; st=('curly','curly','girl','curly','girl','curly')[(i*5+1)%6]; p=Person(style=st,shirt=C_[(i*3)%8],pants=(60,70,110),skin=SK[(i*2+row)%5],hair=HR[(i*3+1)%5],R=.36,bodyh=.60,bodyw=.27,capc=C_[(i*3+4)%8],capb=(250,248,240),fx=dict(glasses=(60,60,80)) if i%7==3 else (dict(mous=HR[(i*3+1)%5]) if i%6==1 else {}),limb=.066); p.root.at((x,y-.02,.62)); belts(p,True); P.append((p,x,y,i))
    area((-.6,-2.2,2.7),(0,1.5,1.2),150,2.6); area((0,3.5,2.9),(0,5,1),70,2.6)
    def f(t,u):
        for p,x,y,i in P:
            x+=(6*(1 if x>0 else -1) if t>=wt('dead')-.08 and i in(0,2) else 0); q=.006*math.sin(t*2.6+i); p.root.at((x,y-.02,.62+q)); d=ez(t,wt('dead')-.1,.12) if i in(2,5) else 0; p.head((2,1.5*math.sin(t*1.3+i),5*math.sin(i*2.1)+3*math.sin(t*.9+i)),(0,-.03,0)); p.face('shock',('m','wavy','m','grit','o','wavy')[i%6],look=(.7*(1 if x<.3 else -1)*(i%2)*(1-ez(t,.5,.08))+G(t*.7,i,.10)[0],G(t*.7,i,.1)[1]),t=t+i*.37,sweat=1 if i%3==0 else 0,blink=B(t,.35+(i*.61)%1.7),up=8); p.limbs([Vector((x-.25,y-.36,.60+q)),Vector((x+.25,y-.36,.60+q))],[Vector((x-.14,y-.62,.10)),Vector((x+.14,y-.62,.10))],la=(.27,.27),ll=(.36,.36),kpole=((0,-1,.6),(0,-1,.6)))
        dd=wt('dead')-.08; e=ez(t,0,dd*1.3)
        if t<dd: aim(cam,(-.02,-3.05+.55*e,2.30-.10*e),(-.02,1.6,1.14),24)
        else:
            v=t-dd; p=P[1][0]; p.face('shock','m' if v<.72 or v>.86 else 'wavy',look=(-.75*ez(v,.14,.07)+1.5*ez(v,.52,.08),.02),t=t,sweat=1,blink=B(v,.44,.98),big=1.12,pup=.8,up=12); p.head((1+3*max(0,math.sin(min(1,max(0,(v-.70)/.22))*math.pi)),0,2*math.sin(t*2)),(0,-.03,0)); e=ez(v,0,1.0); aim(cam,(-.02,-1.42+.22*e,1.72),(-.02,.68,1.42),27)
    return f
S={k:v for k,v in list(globals().items()) if callable(v)}
import os
if os.path.exists('sh2.py'): exec(open('sh2.py').read()); S.update({k:v for k,v in list(globals().items()) if callable(v)})
f=S[NM]()
for n in FR: f(n/30,n/max(1,FB-FA)); shoot(f'{OUT}{n:03d}',SP,PC); print('F',n,flush=True)
