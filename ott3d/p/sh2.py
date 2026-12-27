# ============================================================== C  the secret weapon
def cream(): world((190,196,236),.85); sun((52,0,24),2.4,(255,228,190),.12); return Cockpit()
def behind(t,at,L0,T0,l0,L1,T1,l1,who=None,F_=None):
    """level camera: front view, then a quick leap into the holder's own eyes"""
    p=min(1,max(0,(t-at)/.26)); x=p-1; w=1+x*x*(2.2*x+1.2); pov=p>.45
    if who:
        keep=set()
        for q in who.hands: keep|=set(q.o.children_recursive)
        keep|={x.o for x in who.armL}
        for o in who.root.o.children_recursive:
            if pov and o not in keep: o.hide_render=True
    if F_: show(F_,pov)
    aim(cam,Vector(L0).lerp(Vector(L1),w)+Vector((0,0,.45*math.sin(math.pi*p)))+shake(t,.005),Vector(T0).lerp(Vector(T1),w),l0+(l1-l0)*w+1.6*ez(t,at+.3,.6))
def C1():
    K_=cream(); F_=windscreen(); pp=mat((253,250,240),0,rough=.7); rd=mat((214,54,52),.04,2,rough=.5); nv=mat((44,60,116),0,rough=.6); gy=mat((150,156,176),0,rough=.6); Bk=Rig(); L_=Rig(Bk); R_=Rig(Bk)
    for q,s in((L_,-1),(R_,1)): q.add(box((s*.21,.02,0),(.42,.02,.56),rd,bev=.01),box((s*.20,.0,0),(.38,.03,.51),pp,g=7800,bev=.01))
    text('NO',(-.20,-.018,.10),.15,nv,L_); text('ENGINES',(-.20,-.018,-.05),.072,nv,L_); q_=text('?',(.20,-.018,.0),.36,mat((236,60,48),0,rough=.5),R_); fp=Rig(Bk); fp.add(box((.19,.0,0),(.38,.006,.50),pp,g=7801))
    def f(t,u):
        tt=wt('this')-.15; k=ez(t,tt-.10,.22); K_.al.energy=22*max(0,math.sin(t*12)); K_.pose(t,.008*math.sin(t*37),0,False,(10-9*k,0,4-6*k),(8-4*k,0,26-22*k),(0,-.02,0)); Bk.at((0,-.74,.46+.008*math.sin(t*9)),(-50,0,180+2*math.sin(t*4)*(1-k)),1.05); L_.at(rot=(0,0,16)); R_.at(rot=(0,0,-16)); fl=(t*3.2)%1; fp.at((0,-.034,0),(0,0,-16-150*ez(fl))); [setattr(o,'hide_render',t>tt) for o in fp.o.children]
        bpy.context.view_layer.update(); M=Bk.o.matrix_world; K_.cap.limbs([M@Vector((.47,.02,-.10)),M@Vector((-.47,.02,-.10))],None,la=(.42,.42),pole=((-1,.1,-.6),(1,.1,-.6))); K_.cop.limbs([Vector((1.04,.34,.02)),Vector((1.48,.34,.02))],None,la=(.36,.36),pole=((-.6,-.5,-1),(1,.1,-.5)))
        K_.cap.face('scared','m' if t<tt else 'grit',look=((.5*math.sin(t*9))*(1-k),-.7*(1-k)),t=t,sweat=1,blink=B(t,tt-.05),up=16*k,big=1+.10*k); K_.cop.face('shock','wavy',look=(-.6*(1-k),-.4*(1-k)),t=t+.4,sweat=1,blink=B(t,.5),up=14*k); behind(t,tt-.12,(.02,-2.75,.98),(.16,0,.90),28,(0,-.15,1.60),(0,-.73,.45),26,K_.cap,F_)
    return f
def hills(par,seed=5,n=230):
    def h(x,y): return 7*noise.noise(Vector((x*.022,y*.022,seed)))+2.2*noise.noise(Vector((x*.07,y*.07,seed+3)))
    g=mat((116,190,78),.20,.05,rough=.95,stretch=(1,.4,1)); o=par.add(ground(520,g,0,h,150)); o.pass_index=7601; r=random.Random(seed)
    for i in range(n): x,y=r.uniform(-90,90),r.uniform(-120,220); s=r.uniform(2,4.6); par.add(ball((x,y,h(x,y)+s*.45),s*.62,mat(((70,150,74),(104,172,70),(54,130,86))[i%3],.2,1,rough=.9),None,(1,1,.95),bump=.32,sub=3))
    rf=mat((226,86,62),0,rough=.7); wl=mat((250,244,232),0,rough=.8)
    for i in range(9): x,y=r.uniform(-60,60),r.uniform(-60,180); z=h(x,y); par.add(box((x,y,z+1.2),(3.4,2.8,2.8),wl)); par.add(cyl((x,y,z+2.5),(x,y,z+4.6),2.9,rf,r2=.1,seg=4))
    return h
def C2():
    day(44,-36,4.2); H_=Rig(); H_.at((0,0,-34)); hills(H_); C=Rig(); clouds(3,40,190,9,3,80,(5,9),C); g=Rig(); wh=mat((252,252,254),0,rough=.25); rd=mat((236,74,52),0,rough=.3); dk=mat((60,58,78),0,rough=.7)
    P_=[(0,.02),(.12,.20),(.5,.42),(1.2,.60),(2.1,.70),(3.0,.68),(4.2,.46),(6,.22),(9.4,.13)]; Y=[a for a,b in P_]; fu=g.add(lathe([(y,r,0) for y,r in P_],None,64,mats=[wh,rd],keep=lambda a,i:(None if (1.0<(Y[i]+Y[i+1])/2<3.1 and (a<58 or a>302)) else (1 if 82<a<98 or 262<a<278 else 0)))); fu.modifiers.new('s','SOLIDIFY').thickness=.05; g.add(box((0,2.1,-.18),(.9,2.0,.10),dk))
    [g.add(slab([(s*.5,2.9,.34),(s*.5,4.1,.34),(s*9.5,3.9,.95),(s*9.5,3.4,.95)],(.16,.16,.05,.05),wh)) and g.add(slab([(s*7.6,3.42,.82),(s*7.6,4.0,.82),(s*9.6,3.9,.97),(s*9.6,3.4,.97)],(.10,.10,.07,.07),rd)) for s in(-1,1)]; g.add(slab([(0,8.4,.1),(0,9.5,.1),(0,9.9,1.7),(0,9.2,1.7)],(.0,)*4,rd)); g.add(box((0,9.35,.9),(.09,.8,1.7),rd,rot=(math.radians(-18),0,0),bev=.03),box((0,9.6,1.72),(2.6,.6,.06),wh,bev=.02)); p=captain(g,.52,.62,.40,.10); p.root.at((0,2.25,.06)); fl=area((-3.0,-2.5,2.2),(0,2.1,1.0),70,2.5)[1]; Gy=Rig(g); blk=mat((36,34,48),0,rough=.45); Gy.add(box((0,0,0),(.62,.09,.10),blk,bev=.03),cyl((0,.02,-.5),(0,0,0),.05,blk)); [Gy.add(cyl((sx*.37,-.02,-.10),(sx*.37,-.02,.24),.052,blk)) for sx in(-1,1)]; [fist(sx,p.sk,Gy) for sx in(-1,1)]; [setattr(o,'hide_render',True) for h in p.hands for o in h.o.children]
    def f(t,u):
        w=wt('weekends'); gl=wt('gliders'); b=16*math.sin(t*2.1-.3)+8; H_.at((-t*4,t*15-30,-34)); C.at((0,t*20-20,0)); g.at((-.2+.5*math.sin(t*1.8),.25*math.sin(t*2),.18*math.sin(t*2.6)),(-3+3*math.sin(t*1.7),b,-24+4*math.sin(t*1.3))); bpy.context.view_layer.update(); M=g.o.matrix_world; wv=math.sin(t*13)*.13; k=back(t,w-.1,.3)
        Gy.at((.03*math.sin(t*3),1.62,.55)); bpy.context.view_layer.update(); Y=Gy.o.matrix_world; p.limbs([Y@Vector((-.46,-.02,.03)),Y@Vector((.46,-.02,.03))],None,la=(.36,.36),pole=((-1,.1,-.4),(1,.1,-.4))); p.head((0+3*math.sin(t*4),4*math.sin(t*3),-26+4*math.sin(t*2)),(0,-.03,.01*math.sin(t*8)),1+.02*math.sin(t*9)); p.face('happy',mo(t),look=(-.05+G(t,2,.08)[0],.05),t=t,blink=B(t,.62,1.45),up=12*max(0,math.sin((t-gl)*9))*(t>gl)+4); e=ez(t,0,DUR); aim(cam,(-2.10+.35*e,-2.35+.45*e,1.50-.1*e),(.52,2.0,.98),27); fl.data.energy=150
    return f
def C3():
    K_=cream()
    def f(t,u):
        a=wt("we're"); g_=wt('glider'); n=wt('now'); k=ez(t,.05,.2)*(1-ez(t,g_-.05,.18)); q=ez(t,g_+.12,.18); K_.al.energy=22*max(0,math.sin(t*12)); K_.pose(t,.005*math.sin(t*37),4*math.sin(t*3),True,(2,0,38*k+3*math.sin(t*3)),(3-4*q,0,-44*(1-q)-2*q),(0,0,0)); K_.cap.face('happy' if t>a-.1 else 'calm',mo(t),look=(.45*k+G(t,2,.06)[0],0),t=t,blink=B(t,.24,g_+.02),up=9*max(0,math.sin((t-a)*11))*(t>a)); K_.cop.face('calm' if q<.1 else 'shock','m' if t<n else 'wavy',look=(-.55*(1-q),0),t=t+.2,sweat=q>.5,blink=B(t,g_+.16,n+.40),big=1+.12*q,pup=1-.25*q,up=18*q); K_.cop.limbs([Vector((1.04,.34,.02)),Vector((1.48,.34,.02))],None,la=(.36,.36)); e=ez(t,0,DUR); aim(cam,(.42+.06*e,-3.0+.30*e,1.04),(.56,.2,.95),25.5)
    return f
# ============================================================== D  the runway that isn't one
def D1():
    K_=cream(); F_=windscreen(); area((1.5,1.0,2.4),(1.12,-.1,.45),26); mp=mat((250,240,210),.05,3,rough=.8); gr=mat((150,204,110),0,rough=.8); wt_=mat((96,176,226),0,rough=.6); rn=mat((90,86,104),0,rough=.7); rd=mat((236,50,44),0,rough=.5); nv=mat((44,60,116),0,rough=.6); wl=mat((255,255,255),0); M_=Rig(); M_.add(box((0,.01,0),(1.02,.012,.80),mp,bev=.004),box((-.27,-.002,-.01),(.40,.012,.40),gr,g=7803,bev=.05),box((.32,-.002,-.24),(.28,.012,.22),wt_,g=7803,bev=.10)); M_.add(box((.06,-.012,-.06),(.46,.012,.085),rn,g=7804,rot=(0,math.radians(-24),0))); [M_.add(box((.06+q*.09*math.cos(math.radians(24)),-.022,-.06+q*.09*math.sin(math.radians(24))),(.045,.006,.013),wl,g=7804,rot=(0,math.radians(-24),0))) for q in(-2,-1,0,1,2)]; text('OLD AIR BASE',(.0,-.012,.29),.118,nv,M_); cr=M_.add(torus(.235,.018,rd,seg=48)); cr.rotation_euler=(0,0,math.radians(90)); cr.location=(.06,-.03,-.06); cr.pass_index=7805; [M_.add(box((x,-.001,0),(.004,.012,.78),mat((226,212,176),0),g=7800)) for x in(-.17,.17)]
    def f(t,u):
        k=back(t,.06,.34,1.2); ab=wt('air'); c=ez(t,ab-.15,.3); K_.al.energy=18*max(0,math.sin(t*12)); K_.pose(t,.006*math.sin(t*37),0,True,(4,0,42*ez(t,.35,.25)),(2+2*math.sin(t*4),0,-3+3*math.sin(t*3)),(0,0,0)); M_.at((1.10-.03*math.sin(t*3),-.10,-.08+.52*k-.17*ez(t,wt('perfect')-.2,.25)+.01*math.sin(t*8)),(-38,2*math.sin(t*3),180),.98); cr.scale=(1,)*3 if t>ab else (.001,)*3; pu=1+.35*math.exp(-max(0,t-ab)*8)*(t>=ab); cr.scale=(pu*(t>ab-.02)+.001,)*3
        bpy.context.view_layer.update(); Q=M_.o.matrix_world; K_.cop.limbs([Q@Vector((.50,-.02,-.12)),Q@Vector((-.50,-.02,-.12))],None,la=(.38,.38),pole=((-1,.2,-.8),(1,.2,-.8))); K_.cop.face('happy',mo(t,'smile') if False else ('e' if (t*5)%1<.5 and t<1.8 else 'smile'),look=(-.1+G(t,4,.1)[0],-.05),t=t,blink=B(t,.3,1.5),up=10*max(0,math.sin(t*7))); K_.cap.face('shock','o' if t<ab else 'smile',look=(.6,-.1),t=t+.3,sweat=1,blink=B(t,.9),up=10); behind(t,ab-.55,(.98,-2.75,1.06),(.96,.4,.92),27,(1.19,.54,1.70),(1.12,-.11,.47),24,K_.cop,F_)
    return f
def D1b():
    K_=cream()
    def f(t,u):
        k=back(t,.02,.18,2.); K_.pose(t,0,0,True,(-3,4*math.sin(t*16),0),(2,0,-14),(0,-.10*k,.02*k)); K_.cap.face('happy',mo(t),look=(0,0),t=t,big=1.05+.12*k,up=16*k,blink=0); K_.cop.face('happy','smile',look=(-.3,0),t=t); K_.cop.limbs([Vector((1.04,.34,.02)),Vector((1.6,.2,1.05+.05*math.sin(t*20)))],None,la=(.36,.36)); aim(cam,(-.02,-2.15+.12*u,.96),(.10,0,.96),30)
    return f
def D2():
    day(50,-40,3.6,(255,232,196)); gr=mat((150,182,88),.22,.4,rough=.95); o=ground(300,gr,-.02,None,2); o.pass_index=7601; box((0,40,.0),(9,120,.03),runway_mat(),g=7600); fm=mat((168,174,190),.10,2,rough=.5); r=random.Random(4)
    for s in(-1,1):
        cyl((s*4.4,6,0),(s*4.4,6,5.2),.18,fm)
        for q in range(12): cyl((s*(4.4+q*2.4),6,0),(s*(4.4+q*2.4),6,2.6),.06,fm);
        for z in(.2,1.0,1.8,2.55): cyl((s*4.4,6,z),(s*31,6,z),.03,fm)
        g=Rig().at((s*4.3,6,0),(0,0,-s*14)); [g.add(cyl((0,0,z),(-s*4.0,0,z),.05,fm)) for z in(.3,1.3,2.4)]; [g.add(cyl((-s*x,0,.3),(-s*x,0,2.4),.03,fm)) for x in np.arange(.4,4.1,.42)]
    bd=mat((44,72,128),.06,2,rough=.6); wh=mat((250,248,240),0,rough=.6); box((0,6,5.4),(9.2,.22,1.5),bd,bev=.05); text('AIR BASE',(0,5.87,5.38),1.05,wh); S_=Rig(); pk=mat((206,150,92),.16,3,rough=.8,stretch=(3,1,.4)); S_.add(box((0,0,0),(5.2,.12,1.15),pk,bev=.03)); text('CLOSED',(0,-.07,-.02),.98,mat((226,52,44),0,rough=.6),S_); [S_.add(cyl((x,0,.5),(x*.99,0,1.3),.03,mat((90,92,110),0))) for x in(-2.4,2.4)]; [S_.add(ball((x,-.07,.42),.05,mat((90,92,110),0),None,(1,.4,1))) for x in(-2.4,2.4)]
    hg=mat((190,150,124),.16,1,rough=.8)
    for x,y in((-15,34),(15,42),(-17,62)): c=cyl((x,y-7,0),(x,y+7,0),6,hg,seg=40); box((x,y-7.1,2.1),(7,.1,4.2),mat((96,84,96),.1,1))
    for i in range(780):
        if i%6==0: X_=r.choice((-1,1))*r.uniform(.9,9)+0; Y_=r.uniform(-4,14); K_=r.uniform(.22,.42)*(1.5 if abs(X_)>3.5 else 1.); C_=r.choice(((112,172,74),(132,186,80),(92,154,70)))
        x=X_+r.uniform(-.09,.09); y=Y_+r.uniform(-.09,.09); h=K_*r.uniform(.7,1.15); a=(i%6)/6*6.283+r.uniform(-.3,.3); slab([(x-.05*math.cos(a),y-.05*math.sin(a),0),(x+.05*math.cos(a),y+.05*math.sin(a),0),(x+.16*math.cos(a+1),y+.16*math.sin(a+1),h)],(.012,.012,.004),mat(C_,0,rough=.9),7603,0)
    [tree(x,y,0,h,(110,158,80)) for x,y,h in((-24,30,10),(-30,48,12),(26,26,9),(31,50,12),(0,110,13),(-10,118,12),(12,120,13))]; tw=Rig(); bs=mat((190,150,90),.2,4,rough=1); rq=random.Random(3)
    for q in range(0): o_=torus(rq.uniform(.34,.52),.014,bs,7600,28); o_.rotation_euler=(rq.uniform(0,3),rq.uniform(0,3),rq.uniform(0,3)); tw.add(o_)
    def f(t,u):
        c=wt('closed'); k=ez(t,c-.18,.16); sw=26*math.exp(-max(0,t-c)*3.2)*math.cos(max(0,t-c)*13)*(t>=c-.02); S_.at((0,5.7,3.6),(0,sw*.4,0)); tw.at((5-7.2*t/DUR*1.1,2.2,.5+.25*abs(math.sin(t*7))),(0,-t*420,0)); aim(cam,(-.4+.3*u,-9.6+2.4*ez(u),1.7),(0,6,3.1),25)
    return f
def rlean(p,k,t,i):
    """a kart driver holding the wheel"""
    bpy.context.view_layer.update(); M=k.o.matrix_world; p.limbs([M@Vector((-.15,-.22,.72)),M@Vector((.15,-.22,.72))],[M@Vector((-.20,-.62,.36)),M@Vector((.20,-.62,.36))],la=(.28,.28),ll=(.30,.30),pole=((-1,.2,-.3),(1,.2,-.3)),kpole=((-.4,0,1),(.4,0,1)))
def D2b():
    day(44,-34,4.2); A=airbase(-60,260); K=[]; r=random.Random(3)
    for i,(c,x) in enumerate((((236,64,60),-1.55),((60,150,230),1.6),((250,200,60),-.1),((110,196,100),3.6))): k=kart(c); p=Person(style='boy',shirt=c,stripe=(250,250,244),pants=(50,54,84),R=.36,bodyh=.55,bodyw=.25,hair=((206,96,40),(44,32,38),(214,160,80),(90,54,36))[i],skin=((250,204,168),(206,146,102),(255,222,190),(140,92,64))[i],capc=c,capb=(250,248,240),parent=k); p.root.at((0,.30,.42)); K.append((k,p,x,i))
    bn=Rig(); wh=mat((250,250,246),0,rough=.6); bk=mat((40,38,50),0,rough=.6); [bn.add(cyl((s*8,0,0),(s*8,0,6.4),.16,mat((206,212,224),0,rough=.3))) for s in(-1,1)]; [bn.add(box((-7.6+i*.8+.0,0,5.2+j*.8),(.8,.08,.8),(wh,bk)[(i+j)%2],g=7806)) for i in range(20) for j in range(2)]
    def f(t,u):
        A.at((0,(t*30)%12,0)); bn.at((0,24-t*6,0))
        for k,p,x,i in K:
            y=(4.6-3.0*u,7.4-9.6*u,11-9*u,15-12*u)[i]; k.at((x+.35*math.sin(t*3+i*2),y,.02*abs(math.sin(t*31+i))),(0,1.5*math.sin(t*23+i),5*math.sin(t*3.4+i*2)),1.45); [w.at(rot=(t*1700,0,0)) for w in k.w]; p.head((-6,3*math.sin(t*9+i),6*math.sin(t*3+i)),(0,-.02,.01*math.sin(t*29+i))); p.face('happy',('e','smile','grit','a')[i],look=(G(t,i,.2)[0],0),t=t+i*.3,blink=B(t,.3+.2*i),up=6); rlean(p,k,t,i)
        aim(cam,Vector((.35,-5.2,.95))+shake(t,.02),(.1,4,1.30),26)
    return f
def bunting(a,b,n,sag=.6,cols=((236,86,62),(250,200,66),(70,160,226),(110,196,110),(236,130,190))):
    a,b=Vector(a),Vector(b); P=[a.lerp(b,i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]; w=mat((250,250,246),0,rough=.7); [cyl(p,q,.015,w,seg=6) for p,q in zip(P,P[1:])]; [slab([tuple(p.lerp(q,.12)),tuple(p.lerp(q,.88)),tuple(p.lerp(q,.5)-Vector((0,0,.34)))],(.012,)*3,mat(cols[i%5],0,rough=.8),None,0) for i,(p,q) in enumerate(zip(P,P[1:]))]
def tent(x,y,c,s=1.):
    w=mat((250,248,240),0,rough=.7); m=mat(c,0,rough=.7); [cyl((x+a*s,y+b*s,0),(x+a*s,y+b*s,2.4*s),.05,w) for a in(-1.7,1.7) for b in(-1.7,1.7)]; cyl((x,y,2.3*s),(x,y,3.9*s),2.9*s,m,r2=.05,seg=4); box((x,y,.8*s),(2.6*s,.9*s,.08),w,bev=.02)
def grill():
    g=Rig(); dk=mat((60,56,72),0,rough=.5); rd=mat((236,74,60),0,rough=.3); g.add(cyl((0,0,.72),(0,0,1.02),.46,rd,r2=.52,seg=36),cyl((0,0,1.0),(0,0,1.03),.47,dk,seg=36)); [g.add(cyl((.3*math.cos(a),.3*math.sin(a),.74),(.45*math.cos(a),.45*math.sin(a),0),.03,dk)) for a in(.5,2.6,4.7)]; [g.add(ball((-.22+.15*i,-.05+.1*(i%2),1.07),.07,mat((196,96,52),.1,4,rough=.5),None,(.7,2.0,.7))) for i in range(4)]; return g
FAM=[dict(style='boy',shirt=(80,150,230),hair=(90,54,36),capc=(250,248,240),capb=(236,74,60),skin=(255,222,190)),dict(style='girl',shirt=(240,130,180),hair=(214,150,60),skin=(255,222,190)),dict(style='curly',shirt=(250,200,70),hair=(40,30,34),skin=(140,92,64)),dict(style='girl',shirt=(130,110,220),hair=(44,32,38),skin=(206,146,102))]
def D3():
    day(46,-34,4.2); A=airbase(-60,200); fm=mat((206,212,224),0,rough=.3); [cyl((s*3.6,3.2,0),(s*3.6,3.2,7.2),.10,fm) for s in(-1,1)]; bd=mat((250,248,240),0,rough=.7); box((0,3.2,6.45),(7.0,.10,1.35),bd,bev=.04); [text(c,(-2.95+i*.655,3.13,6.42),.86,mat(((236,74,60),(250,170,40),(60,150,230),(100,190,100),(226,100,180))[i%5],0,rough=.6)) for i,c in enumerate('FAMILY DAY')]; bunting((-3.6,3.1,7.0),(-9,-1,5.6),9); bunting((3.6,3.1,7.0),(9,-1,5.6),9); tent(-5.6,6.5,(236,86,62)); tent(5.8,7,(70,160,226)); g=grill(); g.at((.78,-1.35,0),None,1.10); P=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM]; P[0].fk.update(mous=(90,54,36)); fk=Rig(); fk.add(cyl((0,0,-.19),(0,0,.62),.024,fm),ball((0,0,-.19),.030,fm),ball((0,0,.70),.075,mat((196,96,52),.1,4,rough=.5),None,(.7,.7,1.7))); bl=[]; r=random.Random(2)
    for i in range(5): b=Rig(); m=mat(((236,64,60),(250,200,66),(70,160,236),(110,196,110),(240,130,190))[i],0,rough=.18); b.add(ball((0,0,0),.36,m,None,(1,1,1.18),sub=4),cyl((0,0,-.42),(0,0,-.47),.05,m,r2=.09)); s=Tube(mat((92,74,104),0,rough=.8),.007,7650); bl.append((b,s,i))
    def f(t,u):
        fa=wt('family'); j=lambda i:abs(math.sin(t*7+i))*.16
        stand(P[0],(-.25,-1.0,0),1.55,10+4*math.sin(t*3),arms=(((-.40,-.10,.05),),((.34,-.36,.42+.10*math.sin(t*8)),)),lean=2); h=P[0].hands[1].o.location; fk.at((h.x,h.y,h.z+.02),(12,10+8*math.sin(t*8),0),1.2); stand(P[1],(-1.62,-1.75,j(1)),1.12,14,arms=(((-.36,-.12,.55+.1*math.sin(t*9)),),((.42,-.12,.72),))); stand(P[2],(1.72,-1.9,j(2.2)),1.06,-16,arms=(((-.34,-.12,.62),),((.36,-.12,.58+.1*math.sin(t*9+1)),))); stand(P[3],(-6.5,3.6,j(3)),1.45,12,arms=(((-.36,-.12,.62),),((.34,-.12,.56),)))
        for i,p in enumerate(P): p.head((-2,5*math.sin(t*4+i),6*math.sin(t*2.4+i)),(0,-.02,.012*math.sin(t*8+i)),1+.02*math.sin(t*9+i)); p.face('happy',('smile','a','e','smile')[i],look=G(t,i+3,.15),t=t+i*.3,blink=B(t,.35+.27*i),up=6)
        bpy.context.view_layer.update(); H=P[1].hands[1].o.location
        for b,s,i in bl: bx,bz=((-.02,1.98),(-.52,1.72),(.46,1.66),(-.30,1.24),(.24,1.18))[i]; q=Vector((-2.22+bx*.62+.03*math.sin(t*1.9+i),-1.25+.10*i,2.02+bz*.78+.05*math.sin(t*3+i))); b.at(q,(6*math.sin(t*2+i),6*math.sin(t*2.6+i),0),.84); e_=q-Vector((0,0,.385)); l_=(e_-H).length*.503; s.set(H,e_,(1,0,0),l_,l_)
        e=ez(t,0,DUR); aim(cam,(.25-.2*e,-7.3+.55*e,1.75),(.0,0,2.32),23.5)
    return f
# ============================================================== E  the impossible move
def E1():
    gold(50,-30); A=airbase(-80,420); J=jet(); ps=crewjet(J); Rw=Rig(); [Rw.add(o) for o in []]; gm=mat((150,190,86),.24,.02,rough=.95); r=random.Random(9)
    for i in range(46): c=((104,172,74),(118,184,80),(94,160,72),(128,188,86))[i%4]; box((r.uniform(-230,230),r.uniform(20,620),-.045+.0009*i),(r.uniform(30,70),r.uniform(40,90),.02),mat(c,.10,.1,rough=1),g=7601)
    def f(t,u):
        J.at((1.6*math.sin(t*2),66-30*u,40-3.0*u),(6,5*math.sin(t*3),180+3*math.sin(t*2))); ps(t); A.at((0,-20,0)); aim(cam,Vector((6.5-1.0*u,-14-4*0,56-2.0*u))+shake(t,.03),(1.0,48,20-4*u),21)
    return f
def E1b():
    K_=cream()
    def f(t,u):
        s_=wt('second'); k=ez(t,s_-.1,.2); sh=.016*math.sin(t*37)+.008*math.sin(t*61); K_.al.energy=46*max(0,math.sin(t*14)); K_.pose(t,sh,10*math.sin(t*5),True,(6-3*k,3*math.sin(t*4),-4+8*k),(6,0,-10),(0,-.10*k,0)); K_.cap.face('scared',mo(t,'grit'),look=(G(t,3,.14)[0],-.15*(1-k)),t=t,sweat=1,blink=B(t,.42),big=1.02+.16*k,pup=1-.22*k,up=6+14*k+6*max(0,math.sin(t*12))); K_.cop.face('shock','grit',look=(-.5*k,-.3),t=t+.3,sweat=1,up=10,jaw=5*math.sin(t*41)); K_.cop.limbs([Vector((.90,-.02,.98)),Vector((1.60,-.02,.98))],None,la=(.36,.36),pole=((-1,.1,-.8),(1,.1,-.8))); aim(cam,(-.10+.12*u,-2.5+.45*ez(u),.94),(.12+.6*sh,0,.93+sh),29)
    return f
def E2():
    K_=cream()
    def f(t,u):
        nv=wt('never'); j=wt('jet'); k=ez(t,nv-.05,.3); w=ez(t,j-.05,.5); sh=.010*math.sin(t*37); K_.al.energy=30*max(0,math.sin(t*14)); K_.pose(t,sh,-8*math.sin(t*2)-62*w,True,(3+3*k,-7*w,4*math.sin(t*2.6)-10*w),(3,0,-16-26*k),(0,-.06*k,0)); K_.cap.face('angry' if t>j else 'calm',mo(t,'smile'),look=(G(t,5,.07)[0],0),t=t,sweat=1,blink=B(t,.34,j-.10),up=8*max(0,math.sin((t-nv)*11))*(t>nv)); K_.cop.face('calm' if k<.4 else 'shock','m' if t<j else 'o',look=(-.65,.05),t=t+.2,sweat=1,blink=B(t,.6,nv+.1),big=1+.14*k,pup=1-.2*k,up=20*k); K_.cop.limbs([Vector((.90,-.02,.60+.42*w)),Vector((1.60,-.02,.60+.42*w))],None,la=(.36,.36),pole=((-1,.1,-.8),(1,.1,-.8))); e=ez(t,0,DUR); aim(cam,(.10-.12*e,-2.75+.55*e,.96),(.26-.16*e,0,.93),28)
    return f
def E2b():
    gold(56,-34); A=airbase(-60,300); J=jet(); ps=crewjet(J)
    def f(t,u):
        s_=wt('sideways'); k=back(t,.10,s_+.12,1.0); y=44-37*ez(u*.96); J.at((7.0-6.0*u,y,13.5-6.6*u+.2*math.sin(t*9)),(7,-50*k+3*math.sin(t*6),34*k)); ps(t,dict(mood='shock',mo='grit'),dict(mood='scared',mo='grit'),4); A.at((0,(t*24)%12-6,0)); aim(cam,Vector((-2.2,-9.5,1.1))+shake(t,.03+.05*u),(1.8-1.3*u,y*.55,6.8-1.6*u),24)
    return f
# ============================================================== F  the landing
def leafs(sp):
    rl=random.Random(8); LV=[]
    for q in range(26): c=rl.choice(((236,150,54),(206,84,52),(150,176,70),(250,204,90))); LV.append((slab([(-.07,0,0),(0,-.035,.012),(.07,0,0),(0,.035,.012)],(.004,)*4,mat(c,0,rough=.7),7650,bev=0),rl.uniform(-4.5,4.5),rl.uniform(0,30),rl.uniform(.08,1.7),rl.uniform(0,6),rl.uniform(.8,1.5)))
    def f(t,y0):
        for o,x,y,z,p,k in LV: o.location=(x+.25*math.sin(t*5+p),y0+(y+t*sp*k)%30,z+.12*math.sin(t*9+p)); o.rotation_euler=(t*9+p,t*13*k+p,p)
    return f
def F1():
    gold(); A=airbase(-30,300); J=jet(); ps=crewjet(J); K=[(kid(i),Bike(((236,64,60),(250,206,70))[i])) for i in(0,1)]; lf=leafs(20); area((-1.2,-3.0,2.0),(0,0,1.2),120,3,(255,232,206))
    def f(t,u):
        up_=wt('up'); pd=wt('pedal'); k=ez(t,up_-.18,.18)*(1-ez(t,pd-.05,.16)); g=ez(t,pd-.05,.3); ph=2*math.pi*(1.7*t+ (max(0,t-pd)*3.3)); V=15; A.at((0,(t*V+max(0,t-pd)*10)%12-12,0)); J.at((.8-.5*u,9.4-4.6*u,6.9-2.5*u),(13,-16*(1-ez(u*1.1)),6*(1-u))); ps(t); lf(t,-2)
        for i,(p,b) in enumerate(K):
            q=ph+i*1.9; b.root.at(((-.52,.92)[i]+.07*math.sin(t*6+i)*(1+g),(0,1.35)[i],0),(0,(2.5+3.5*g)*math.sin(q),3*math.sin(t*3+i))); rider(p,b,q,lean=16+16*g,steer=6*math.sin(t*7+i)*(.5+g),stand=.9*g); s=(1,-1)[i]
            p.head((-10-26*k+(-12)*g,3*math.sin(q),s*(8+20*k)*(1-g)),(0,-.03,.014*math.cos(2*q)),1+.03*math.cos(2*q)); w=ez(t,up_,.12); p.face('scared' if t<up_ else 'shock','m' if t<up_-.1 else ('o' if t<pd-.05 else ('grit','a')[i] if (i==0 or (t*6)%1<.6) else 'wavy'),look=(s*.6*k+G(t,i+5,.08)[0],.75*k-.1),t=t+i*.3,sweat=1,blink=B(t,up_+.12+.1*i,1.55+.2*i),big=1+.16*w,pup=1-.22*w,up=22*k+10*g,jaw=5*math.sin(t*41+i)*g)
        aim(cam,Vector((.30-.35*u,-2.75+.25*u,.66+.12*g))+shake(t,.012+.012*g),(.10,1.0,1.90),25)
    return f
def sparks(n=70,seed=3):
    m,_=glow((255,206,90),7); m2,_=glow((255,140,50),6); r=random.Random(seed); S_=[(ball((0,0,0),1,(m,m2)[i%2],7650,(1,1,1),sub=1),r.random(),r.uniform(-1,1),r.uniform(.5,1.5),r.uniform(.6,1.4)) for i in range(n)]
    def f(t,P,amt,d=(0,1,0),sp=9.):
        for o,p,x,z,k in S_:
            a=(t*2.3*k+p)%1; T_=a*.55; q=Vector(P)+Vector((x*2.2*T_*2,0,(z*5.2*T_-9.8*T_*T_)*.9+.05))+Vector(d)*sp*T_*k; v=Vector((x*2.2,0,z*5-19*T_))+Vector(d)*sp*k; o.location=q if q.z>.02 else (q.x,q.y,.03); sz=.035*k*(1-a)*amt; o.scale=(max(.0005,sz),max(.0005,sz),max(.0005,sz*5)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=v.to_track_quat('Z','Y')
    return f
def dust(n=26,seed=5,c=(214,198,196),soft=None):
    m,_=glow(c,.25)
    if soft: next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Alpha'].default_value=soft   # see-through: no ink line round it
    r=random.Random(seed); S_=[(ball((0,0,0),1,m,7650,(1,1,.8),bump=.18,sub=3),i/n,r.uniform(-1,1),r.uniform(.6,1.4)) for i in range(n)]
    def f(t,P,amt,d=(0,1,0),sp=7.,sc=1.):
        for o,p,x,k in S_: a=(t*1.4+p)%1; o.location=Vector(P)+Vector((x*(.4+1.8*a)*sc,0,(.1+.9*a*k)*sc))+Vector(d)*sp*a*k; o.scale=(max(.001,(.16+.62*a)*k*(1-a)**.6*amt*sc),)*3
    return f
def F2():
    gold(54,-52); A=airbase(-120,200); J=jet(post=-1); ps=crewjet(J); sp=sparks(90); du=dust(30); d2=dust(22,8)
    def f(t,u):
        b=wt('bang'); q=max(0,t-b); drop=ez(t,b-.16,.18); jolt=math.exp(-q*5)*math.sin(q*34)*(q>0); A.at((0,-((t*30)%12)+6,0))
        J.at((0,-3.0,5.12-.0-2.55*drop+.22*jolt+.5*(1-ez(t,0,.12))),(8.6*drop+1.2*jolt,.8*jolt,180)); ps(t,dict(mood='shock',mo='grit'),dict(mood='scared',mo='grit'),4)
        sp(t,(0,-3.5,.12),1.35*(q>0),(0,-1,0),12); du(t,(0,-4.2,.1),0,(0,-1,0),10,1.3); d2(t,(3.6,-20.6,.1),0,(0,-1,0),9,1.0)   # round puffs read as balls: sparks only
        aim(cam,Vector((-8.4+1.6*ez(t,b,.7),6.8-1.4*ez(t,b,.7),1.35))+shake(t,.22*math.exp(-q*4.5)*(q>0)+.02),(-.2,-4.2,2.75-.45*drop),23)
    return f
def runaway(P,t,base):
    for i,(p,x,y,s) in enumerate(P):
        ph=t*17+i*1.7; w=walk(ph,.34,.26); stand(p,(x+(-1 if x<0 else 1)*t*1.3,y-t*3.0,.06*abs(math.sin(ph))),s,(-26 if x<0 else 26),arms=(((-.42,-.10,.62+.14*math.sin(ph)),),((.42,-.10,.62-.14*math.sin(ph)),)),feet=w,lean=10); p.head((-8,5*math.sin(ph),4*math.sin(t*5+i)),(0,-.03,0),1+.03*math.sin(ph*2)); p.face('shock',('grit','o','wavy','a')[i%4],look=G(t,i,.12),t=t+i*.3,sweat=1,blink=B(t,.4+.2*i),big=1.08,up=14)
def F3():
    gold(56,-30); A=airbase(-60,260); J=jet(); ps=crewjet(J); sp=sparks(110,4); du=dust(34,6); K=[(kid(i),Bike(((236,64,60),(250,206,70))[i])) for i in(0,1)]; area((-1.5,-5,2.2),(0,0,1.2),150,3,(255,232,206))
    def f(t,u):
        A.at((0,(t*17)%12-12,0)); y=12.5-6.8*ez(u*.98); J.at((.7+.25*math.sin(t*6),y,2.62+.06*math.sin(t*47)),(8.6,1.6*math.sin(t*8),3.5*math.sin(t*4))); ps(t,dict(mood='shock',mo='grit'),dict(mood='shock',mo='grit'),10); sp(t,(.7,y+.5,.10),1.5,(0,1,0),10); du(t,(.7,y+1.0,.1),0,(0,1,0),6,1.7)
        for i,(p,b) in enumerate(K): s=(-1,1)[i]; ph=t*2*math.pi*3.8+i; b.root.at((s*(.76+.08*u*u)+.04*math.sin(t*8+i),(.25,1.2)[i]-.45*u,0),(0,5*math.sin(ph),-s*(4+22*ez(u))*-1)); rider(p,b,ph,lean=30,steer=s*(4+14*u),stand=.9); p.head((-18,3*math.sin(ph),s*4),(0,-.03,.012*math.cos(2*ph)),1+.03*math.cos(2*ph)); p.face('shock',('grit','a')[i],look=G(t,i+2,.1),t=t+i*.3,sweat=1,blink=B(t,.7+.3*i),big=1.12,pup=.8,up=14,jaw=5*math.sin(t*41+i))
        aim(cam,Vector((0,-4.0+.2*u,.80))+shake(t,.035),(0,2.0,2.05),22)
    return f
def F3b():
    gold(54,-40); A=airbase(-90,220); J=jet(); ps=crewjet(J); sp=sparks(60,4); du=dust(34,6); g=grill(); P=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM[:3]]; P[0].fk.update(mous=(90,54,36)); fm=mat((206,212,224),0,rough=.3); fk=Rig(); fk.add(cyl((0,0,0),(0,0,.55),.018,fm)); sa=Rig(); sa.add(ball((0,0,0),.085,mat((196,96,52),.1,4,rough=.5),None,(.7,.7,1.7))); area((-2,-7,3),(0,-1.5,1.4),220,3,(255,232,206)); tent(-5.6,2.5,(70,160,226)); yl=mat((255,226,90),0,emit=.35); ms=Rig(); ms.add(box((0,0,.02),(.16,1,.02),yl,g=7807)); tx=text('30 STEPS',(0,0,.03),.78,yl,None,(90,0,0),7808,'CENTER',.05)
    def f(t,u):
        s_=.30; k=1-math.exp(-t*4.6); y=11.0+9.0*(1-k)/(1); v=math.exp(-t*4.6); J.at((1.7,y,2.62+.05*math.sin(t*47)*v),(8.6-1.0*v,.8*math.sin(t*30)*v,0)); ps(t,dict(mood='shock',mo='grit' if t<.9 else 'wavy'),dict(mood='shock',mo='grit'),10); sp(t,(1.7,y+.5,.10),1.5*(v>.10)*min(1,v*3),(0,-1,0),7); du(t,(1.7,y+.2,.1),0*t,(0,-1,0),3.2,1.8)
        n=wt('30') if False else wt('thirty'); m=ez(t,n-.05,.25); L_=max(.01,(y-1.2)*m-.4); ms.at((0,0,-9),None,.001); tx.location=(.98,3.2,.42); tx.scale=(max(.001,back(t,n+.02,.22)),)*3
        g.at((.12,-1.7,0),None,1.15); stand(P[0],(-.92,-1.3,0),1.50,150-125*ez(t,.62,.26),arms=(((-.40,-.10,.05),),((.36,-.34,.40),))); h=P[0].hands[1].o.location; fk.at((h.x,h.y,h.z+.02),(10,8,0),1.2); d=max(0,t-.62); sa.at((0,0,-9),None,.001)
        stand(P[1],(-1.72,-1.95,0),1.10,160-145*ez(t,.80,.26),arms=(((-.36,-.10,.30),),((.34,-.10,.30),))); stand(P[2],(1.98,-1.95,0),1.10,-160+145*ez(t,.72,.26),arms=(((-.34,-.12,.55),),((.36,-.12,.55),)))
        for i,p in enumerate(P): p.head((-2,0,3*math.sin(t*3+i)),(0,-.02,0)); p.face('shock',('o','wavy','grit')[i],look=G(t,i,.06),t=t+i*.3,sweat=1,blink=B(t,1.05+.12*i),big=1.15,pup=.74,up=20)
        e=ez(t,.3,.8); aim(cam,Vector((-.1+.1*e,-7.4+.8*e,2.75))+shake(t,.05*v),(.22,2,1.95),22)
    return f
# ============================================================== G  everyone lives
def G1():
    gold(54,-36); A=airbase(-60,220); J=jet(); J.at((3.2,8.0,2.62),(8.6,0,-14)); a,b=captain(),copilot(); K=[kid(0),kid(1)]; X=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM]; area((-2,-7,3),(0,-1.5,1.4),240,3,(255,232,206)); r=random.Random(5); cf=[(box((0,0,0),(.09,.012,.06),mat(((236,64,60),(250,206,70),(70,160,236),(110,196,110),(240,130,190))[i%5],0,rough=.6),g=7650),r.uniform(-3,3),r.uniform(0,3),r.uniform(0,5),r.uniform(0,6)) for i in range(90)]; pm=[mat((250,250,250),0)]
    sl=Rig(J); yl=mat((250,196,56),0,rough=.5); sl.add(slab([(-2.4,5.2,.3),(-2.4,6.6,.3),(-6.4,6.6,-2.55),(-6.4,5.2,-2.55)],(.18,)*4,yl,bev=.05),box((-2.52,5.9,.55),(.10,1.1,1.9),mat((60,58,78),0),bev=.05))
    def f(t,u):
        j=lambda i:abs(math.sin(t*8.5+i*1.3))*.22; up=lambda i:(((-.46,-.10,.86+.08*math.sin(t*17+i)),),((.46,-.10,.86-.08*math.sin(t*17+i)),))
        w=.09*math.sin(t*14); stand(a,(-.34,-1.6,j(0)*.5),1.6,6,arms=(((-.82-w,-.16,1.14),),((.56,-.14,.10),)),lean=3); stand(b,(1.22,-.9,j(1)),1.5,-12,arms=(((-.58,-.14,.30),),((.62,-.18,1.30+w),)),roll=-5); stand(K[0],(-1.18,-2.35,j(2)*1.8),1.30,14,arms=up(2),feet=((-.17,0,.10),(.17,0,.10))); stand(K[1],(.88,-2.45,j(3)*.6),1.28,-14,arms=(((-.45,-.32,.66),),((.45,-.32,.66),))); [stand(p,((-2.7,-1.9,2.3,3.2)[i],(.6,1.6,1.0,.2)[i],j(4+i)),1.5,(14,8,-10,-16)[i],arms=up(4+i)) for i,p in enumerate(X)]
        for i,p in enumerate([a,b]+K+X): p.head((-4,6*math.sin(t*6+i),6*math.sin(t*3+i)),(0,-.02,.012*math.sin(t*17+i)),1+.03*math.sin(t*17+i)); p.face('happy',mo(t) if i==0 else ('a','e','smile','a','e','smile','a')[i%7],look=G(t,i,.10),t=t+i*.3,blink=B(t,.95+.13*(i%5)),up=8)
        for o,x,y,z,p in cf: o.location=(x+.2*math.sin(t*4+p),y,(z-t*1.7)%5); o.rotation_euler=(t*7+p,t*9+p,p)
        aim(cam,(-.10,-7.9+.4*ez(u),1.90),(-.04,-.4,2.05),22.5)
    return f
def road():
    gr=mat((132,186,78),.22,.3,rough=.95); o=ground(500,gr,-.03,None,2); o.pass_index=7601; R=Rig(); R.add(box((0,80,0),(8,400,.04),runway_mat(),g=7600)); yl=mat((250,206,72),0,rough=.7); wh=mat((250,248,240),0,rough=.7); [R.add(box((0,y,.025),(.18,3.4,.012),yl,g=7602)) for y in np.arange(-90,220,6)]; [R.add(box((s*3.7,80,.025),(.14,400,.012),wh,g=7602)) for s in(-1,1)]; r=random.Random(7); [R.add(cyl((s*5.4,y,0),(s*5.4,y,1.1),.07,mat((196,140,90),.1,3))) for s in(-1,1) for y in np.arange(-88,200,4)]; [R.add(cyl((s*5.4,-88,z),(s*5.4,200,z),.03,mat((196,140,90),.1,3))) for s in(-1,1) for z in(.5,.95)]; n0=len(bpy.data.objects)
    for i in range(64): s=(-1,1)[i%2]; x=s*r.uniform(9,30); y=-80+i*4.6; h=r.uniform(6,10); R.add(cyl((x,y,0),(x,y,h*.5),h*.045,mat((120,80,56),.1,3),r2=h*.03)); g=grp(); m=mat(((96,166,72),(130,182,70),(70,146,80))[i%3],.22,2,rough=.85); [R.add(ball((x+a*h,y+b*h,q*h),k*h,m,g,bump=.4,sub=3)) for a,b,q,k in((0,0,.66,.27),(-.17,.05,.54,.2),(.17,-.05,.56,.2),(.02,.08,.86,.17))]
    return R
MEC=dict(shirt=(70,130,210),capc=(250,196,56),pants=(70,130,210))
def vantext(V):
    # taller cab so no head or cap is hidden: lift everything above the dashboard line, open the side windows
    bpy.context.view_layer.update(); inv=V.o.matrix_world.inverted()
    for o in V.o.children:
        if o.type!='MESH': continue
        M=inv@o.matrix_world; c=M@(sum((Vector(q) for q in o.bound_box),Vector())/8)
        if abs(abs(c.x)-1.055)<.02 and abs(c.z-1.78)<.05: o.hide_render=True; continue
        Mi=M.inverted()
        for v in o.data.vertices:
            w=M@v.co
            if w.z>1.95: w.z+=.44; v.co=Mi@w
        o.data.update()
    b=next(o for o in V.o.children if o.type=='MESH')
    for o in V.o.children:
        if o.type=='FONT': o.pass_index=b.pass_index
def wheelfist(sx,m,par,c):
    """hand closed around the steering wheel rim: palm outside, three fingers wrapped round the front, thumb over the top"""
    bm=bmesh.new()
    def cap(a,b,r0,r1,n=6):
        a,b=Vector(a),Vector(b)
        for i in range(n+1):
            g_=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r0+(r1-r0)*i/n); bmesh.ops.translate(bm,verts=g_['verts'],vec=a.lerp(b,i/n))
    cx,cy,cz=c
    for z in(-.062,-.012,.038):
        pts=[(cx+sx*.050*math.cos(q),cy-.052*math.sin(q),cz+z) for q in np.linspace(0,math.radians(170),6)]
        for p0,p1 in zip(pts,pts[1:]): cap(p0,p1,.027,.026,3)
    cap((cx+sx*.060,cy+.005,cz-.055),(cx+sx*.060,cy+.005,cz+.035),.044,.044)
    cap((cx+sx*.050,cy-.01,cz+.060),(cx-sx*.030,cy-.045,cz+.085),.032,.025)
    me=bpy.data.meshes.new('wheelfist'); bm.to_mesh(me); bm.free(); o=add(me,m,None,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.008; md.use_smooth_shade=True
    sm=o.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=3; par.add(o)
def G2():
    gold(52,-36); R=road(); V=van(); vantext(V); sw=mat((48,44,62),0,rough=.45); st=V.add(torus(.22,.032,sw,7815)); st.rotation_euler=(math.radians(-22),0,math.radians(90)); st.location=(.48,-.44,1.52); V.add(beam((.48,-.44,1.52),(.48,-.80,1.34),.05,sw,g=7815),beam((.27,-.44,1.52),(.69,-.44,1.52),.035,sw,g=7815)); p=worker(hair=(206,96,40),skin=(250,204,168),parent=V,**MEC); q=worker(skin=(206,146,102),parent=V,**MEC); p.root.at((.46,.25,1.22),None,.92); q.root.at((-.46,.25,1.22),None,.92); [wheelfist(sx,p.sk,V,(.48+sx*.215,-.44,1.53)) for sx in(-1,1)]; [setattr(o,'hide_render',True) for h in p.hands for o in [h.o,*h.o.children]]; [setattr(o,'hide_render',True) for o in V.o.children if o.type=='MESH' and abs(o.location.y+.70)<.02 and abs(o.location.z-1.80)<.05]; du=dust(20,3)
    fr=mat((250,250,246),0,rough=.35); lamp((0,-.9,2.1),(255,236,210),.3,V)[0].energy=24
    def f(t,u):
        pl=wt('plane'); R.at((0,(t*19)%6,0)); V.at((.10*math.sin(t*2),2.0-2.4*ez(u),.03*abs(math.sin(t*21))),(0,1.4*math.sin(t*9),3*math.sin(t*2.2))); [w.at(rot=(t*1500,0,0)) for w in V.wh]; du(t,(0,5,.1),0,(0,1,0),6,1.0); bpy.context.view_layer.update(); M=V.o.matrix_world
        p.limbs([M@Vector((.215,-.43,1.52)),M@Vector((.745,-.43,1.52))],None,la=(.30,.30)); q.limbs([M@Vector((-.93,-.55,1.98+.05*math.sin(t*16))),M@Vector((-.30,-.40,1.60))],None,la=(.30,.30))
        for i,k in enumerate((p,q)): k.head((0,7*math.sin(t*6+i),6*math.sin(t*2.6+i)),(0,-.02,.012*math.sin(t*12+i))); k.face('happy',('smile','a')[i] if (t*4+i)%1<.55 else ('e','smile')[i],look=G(t,i,.12),t=t+i*.3,blink=B(t,.4+.3*i,1.5+.1*i),up=8*max(0,math.sin(t*8+i)))
        sw_=min(1,max(0,(u-.35)/.33)); q.root.at((-.46+.09*(1-sw_*sw_*(3-2*sw_)),.25,1.22),None,.92); bpy.context.view_layer.update(); p.limbs([M@Vector((.215,-.43,1.52)),M@Vector((.745,-.43,1.52))],None,la=(.30,.30)); q.limbs([M@Vector((-.93-.05*(1-sw_),-.55,1.98+.05*math.sin(t*16))),M@Vector((-.30,-.40,1.60))],None,la=(.30,.30)); aim(cam,Vector((-2.3+.7*ez(u)+2.0*(1-sw_*sw_*(3-2*sw_)),-6.5+.7*u,1.65))+shake(t,.01),(-.05,.2,1.80),29)
    return f
def canhand(sx,m,par):
    """hand clamped on the side of the fuel can: palm on the side face, fingers round the front, thumb behind (can-local coords)"""
    bm=bmesh.new()
    def cap(a,b,r0,r1,n=7):
        a,b=Vector(a),Vector(b)
        for i in range(n+1):
            g_=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r0+(r1-r0)*i/n); bmesh.ops.translate(bm,verts=g_['verts'],vec=a.lerp(b,i/n))
    for z in(-.105,-.037,.031):
        cap((sx*.242,.04,z),(sx*.246,-.09,z),.036,.035); cap((sx*.246,-.09,z),(sx*.215,-.128,z),.035,.033,4); cap((sx*.215,-.128,z),(sx*.150,-.128,z),.033,.030)
    cap((sx*.248,.0,-.115),(sx*.248,.0,.025),.052,.052); cap((sx*.245,.03,.04),(sx*.17,.11,.10),.040,.033); cap((sx*.25,.02,-.07),(sx*.30,.04,-.09),.055,.058)
    me=bpy.data.meshes.new('canhand'); bm.to_mesh(me); bm.free(); o=add(me,m,None,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.009; md.use_smooth_shade=True
    sm=o.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=3; par.add(o)
def G2b():
    gold(56,-40); R=road(); V=van(); vantext(V); V.at((1.55,1.4,0),(0,0,-34)); p=worker(hair=(206,96,40),skin=(250,204,168),**MEC); q=worker(skin=(206,146,102),**MEC); cn=Rig(); rd=mat((236,64,52),0,rough=.35); cn.add(box((0,0,0),(.42,.20,.50),rd,bev=.05),cyl((-.12,0,.26),(-.26,0,.42),.045,mat((250,206,72),0,rough=.4)),box((.06,0,.31),(.24,.06,.06),rd,bev=.02)); tr_=Rig(cn.o); text('FUEL',(0,-.112,0),.13,mat((250,250,246),0),tr_); dp=ball((0,0,0),.055,mat((250,190,60),0,rough=.1,emit=.4),None,(1,1,1.4)); area((-2,-7,3),(0,-1.5,1.4),230,3,(255,232,206)); area((-.9,-4.2,1.1),(-.3,-1.6,1.1),45,1.2,(255,236,214),shadow=False); pf=dust(16,4,(150,146,166)); [canhand(sx,p.sk,cn) for sx in(-1,1)]; [setattr(o,'hide_render',True) for h in p.hands for o in [h.o,*h.o.children]]
    def f(t,u):
        o_=wt('out'); fu=wt('fuel'); k=ez(t,.18,.3); V.at((1.55,1.4,.05*math.exp(-t*6)*math.sin(t*40)),(0,0,-34)); pf(t,(.55,-.2,1.2),0,(0,0,1),1.6,.7); dp.hide_render=True
        stand(p,(-1.02,-1.9,0),1.62,12,arms=(((-.27,-.40,.30),),((.27,-.40,.30),)),lean=2*math.sin(t*3)); h=p.root.o.matrix_world@Vector((0,-.40,.30)); cn.at((h.x,h.y-.10,h.z+.12),(0,-20-80*k+4*math.sin(t*19)*(k>.9),12),1.12); tr_.at((0,0,0),(0,20+80*k,0)); bpy.context.view_layer.update(); W=[cn.o.matrix_world@Vector((sx*.30,.04,-.09)) for sx in(-1,1)]; la_=p.bh*.47*1.62*1.06; p.limbs(W,[Vector((-1.02+dx*1.62,-1.9,.095*1.62)) for dx in(-.13,.13)],pole=((-1,.2,-.5),(1,.2,-.5)),kpole=((-.2,-1,0),(.2,-1,0)),la=(la_,la_),ll=(p.bh*1.18*.545*1.62,)*2); bpy.context.view_layer.update(); m=cn.o.matrix_world@Vector((-.27,0,.44)); d=max(0,t-fu+.05); dp.location=(m.x,m.y-.02,max(.06,m.z-.05-4.9*d*d)); dp.scale=(min(1,max(.001,(t-.5)*2)),)*3 if t>.5 else (.001,)*3
        stand(q,(.62,-1.5,0),1.60,-14,arms=(((-.62,-.12,.34+.06*ez(t,o_,.2)),),((.62,-.12,.34+.06*ez(t,o_,.2)),)),hrot=((0,70,0),(0,-70,0))); b=ez(t,fu+.05,.18)
        p.head((14*(1-b)-2*b,0,(-8)*(1-b)+6*b),(0,-.04*(1-b),0)); p.face('shock' if b<.5 else 'sad','m' if b<.5 else 'wavy',look=(-.15*(1-b),-.75*(1-b)),t=t,sweat=1,blink=B(t,fu+.08,fu+.62),up=14*(1-b)); q.head((-2,4*math.sin(t*3),4*math.sin(t*2)-6*b),(0,-.02,0)); q.face('sad','m',look=((-.55)*(1-b),-.2*(1-b)),t=t+.4,blink=B(t,.42,fu+.30),up=6); aim(cam,(-.35+.15*ez(u),-7.6+1.0*ez(u),1.75),(-.02,0,1.95),24)
    return f

# ============================================================== X1  showcase: hands on the yoke, empty tank
def fist(sx,m,par):
    """hand closed around one yoke grip: three fingers wrap the front, thumb on top, palm outside"""
    bm=bmesh.new()
    def blob(c,rad):
        g_=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=rad); bmesh.ops.translate(bm,verts=g_['verts'],vec=c)
    def cap(a,b,r0,r1,n=7):
        a,b=Vector(a),Vector(b)
        for i in range(n+1): blob(a.lerp(b,i/n),r0+(r1-r0)*i/n)
    cx=sx*.37
    for z in(-.015,.052,.119):
        pts=[(cx+sx*.075*math.cos(q),-.02-.078*math.sin(q),z) for q in np.linspace(0,math.radians(165),6)]
        for p0,p1 in zip(pts,pts[1:]): cap(p0,p1,.034,.033,3)
    cap((cx+sx*.082,.0,-.01),(cx+sx*.082,.0,.115),.056,.056)
    cap((cx+sx*.07,-.03,.14),(cx-sx*.045,-.075,.175),.040,.032)
    me=bpy.data.meshes.new('fist'); bm.to_mesh(me); bm.free(); o=add(me,m,None,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.009; md.use_smooth_shade=True
    sm=o.modifiers.new('s','SMOOTH'); sm.factor=.5; sm.iterations=3; par.add(o)
def X1():
    K_=cream(); [fist(q,K_.cap.sk,K_.yo) for q in(-1,1)]; [setattr(o,'hide_render',True) for h in K_.cap.hands for o in h.o.children]; blk=mat((24,22,34),0,rough=.35); wh=mat((250,248,240),0,rough=.5); rd=mat((236,60,48),0,rough=.4); sil=mat((214,220,232),0,rough=.25,metal=.5); dk=mat((52,48,70),.08,3,rough=.6)
    sh_=Rig(); sh_.add(box((.05,-1.22,-.02),(3.0,.34,.34),dk,bev=.12)); sh_.add(box((.05,-1.34,.135),(3.0,.06,.035),sil,bev=.012))
    for x in np.arange(-1.3,1.45,.11): sh_.add(cyl((x,-1.392,.07),(x,-1.375,.07),.011,sil,seg=10))
    for i,x in enumerate((.26,.40,.54,.68)): sh_.add(cyl((x,-1.40,-.04),(x,-1.37,-.04),.045,sil,seg=24)); sh_.add(cyl((x,-1.425,-.04),(x,-1.40,-.04),.026,mat(((236,74,60),(250,196,70),(90,200,130),(236,236,244))[i],0,rough=.3),seg=20))
    g=Rig().at((-.17,-1.40,.17),(-8,0,0),.92); g.add(cyl((0,.07,0),(0,0,0),.215,sil,seg=56),cyl((0,.012,0),(0,-.012,0),.185,wh,g=7800,seg=56))
    for i in range(9): a=math.radians(210-i*30); g.add(beam((math.cos(a)*.125,-.018,math.sin(a)*.125),(math.cos(a)*.168,-.018,math.sin(a)*.168),.016 if i%4==0 else .009,(rd if i<2 else blk),g=7800,h=.008))
    nd=Rig(g); nd.add(beam((0,-.03,0),(-.140,-.03,-.028),.018,rd,h=.01)); g.add(cyl((0,-.015,0),(0,-.045,0),.026,blk)); text('FUEL',(0,-.016,-.092),.082,blk,g); text('E',(-.105,-.016,.012),.078,rd,g); text('F',(.105,-.016,.012),.078,blk,g)
    lm,lmp=glow((255,56,40),6.); g.add(cyl((.31,.03,-.05),(.31,0,-.05),.075,sil,seg=32),ball((.31,-.005,-.05),.056,lm,None,(1,.7,1),sub=4))
    red,_=area((2.4,-.6,1.5),(.3,0,1.0),70,.8,(255,70,52)); blue,_=area((-2.5,.2,1.9),(0,0,1.0),80,1.0,(120,170,255))
    [setattr(o,'hide_render',True) for o in sorted(K_.yo.o.children,key=lambda o:o.name)[:5]]
    ck=Rig(); ck.add(box((.3,1.55,2.30),(3.2,.18,.16),dk,bev=.04)); [ck.add(cyl((x,1.44,2.30),(x,1.46,2.30),.022,sil,seg=12)) for x in np.arange(-1.1,1.8,.2)]
    for x in(-.55,1.15): ck.add(cyl((x,1.45,2.10),(x,1.52,2.10),.115,sil,seg=32),ball((x,1.44,2.10),.085,glow((255,56,40),5.)[0],None,(1,.6,1),sub=4))
    for x in(-.14,.30,.74): ck.add(cyl((x,1.46,2.10),(x,1.54,2.10),.14,sil,seg=40),cyl((x,1.44,2.10),(x,1.47,2.10),.115,wh,g=7800,seg=40),beam((x,1.43,2.10),(x-.07,1.43,2.05),.016,rd,h=.008),cyl((x,1.40,2.10),(x,1.44,2.10),.02,blk))
    def f(t,u):
        K_.al.energy=40; K_.fl.energy=62; K_.pose(t,.006*math.sin(t*37),-7,True,(7,-5,4),(9,0,-30),(0,-.05,0))
        bpy.context.view_layer.update(); Y=K_.yo.o.matrix_world; K_.cap.limbs([Y@Vector((-.47,-.02,.03)),Y@Vector((.47,-.02,.03))],None,la=(.42,.42),pole=((-1,.1,-.25),(1,.1,-.25)))
        K_.cap.face('angry','grit',look=(-.15,.1),t=t,sweat=1,blink=0,big=1.12,up=4)
        K_.cop.face('shock','o',look=(-.75,-.55),t=t+.3,sweat=1,blink=0,big=1.08,pup=.8,up=16)
        K_.cop.limbs([Vector((.56,-.55,.70)),Vector((1.66,.10,.45))],None,la=(.40,.36),pole=((-.5,-.4,-1),(1,.1,-.4)))
        aim(cam,(.30,-3.50,.55),(.30,0,.93),31)
    return f

# ============================================================== X2  over the captain's shoulder: fuel empty, then the pull
def meter(g):
    """the one fuel gauge of this film (dark face), built facing +Y of rig g; returns (needle, lamp switch)"""
    face=mat((16,18,24),0,rough=.5); wh=mat((236,238,240),0,rough=.5,emit=.5); rd=mat((236,56,44),0,rough=.45,emit=.8); am=mat((250,176,40),0,rough=.45,emit=.8); sil=mat((150,156,170),0,rough=.28,metal=.8); blk=mat((10,10,14),0,rough=.3)
    g.add(cyl((0,-.07,0),(0,0,0),.33,sil,seg=72),cyl((0,-.01,0),(0,.010,0),.285,face,g=7800,seg=72))
    for q in range(4): a=math.radians(45+90*q); g.add(cyl((math.cos(a)*.31,0,math.sin(a)*.31),(math.cos(a)*.31,.016,math.sin(a)*.31),.018,sil,seg=12),beam((math.cos(a)*.31-.012,.018,math.sin(a)*.31),(math.cos(a)*.31+.012,.018,math.sin(a)*.31),.005,blk,h=.003))
    for i in range(41): a=math.radians(-35+i*6.25); L=(.19 if i%10==0 else .215 if i%5==0 else .232); g.add(beam((math.cos(a)*L,.013,math.sin(a)*L),(math.cos(a)*.252,.013,math.sin(a)*.252),(.014 if i%10==0 else .006),(rd if i<=6 else wh),g=7800,h=.006))
    for i in range(8): a=math.radians(-35+i*5.4); g.add(beam((math.cos(a)*.262,.014,math.sin(a)*.262),(math.cos(a+.094)*.262,.014,math.sin(a+.094)*.262),.022,rd,g=7800,h=.006))
    for s_,i in (('E',0),('1/4',10),('1/2',20),('3/4',30),('F',40)): a=math.radians(-35+i*6.25); o_=text(s_,(math.cos(a)*.145,.036,math.sin(a)*.145-.018),.052 if len(s_)>1 else .065,(rd if s_=='E' else wh),g,(90,0,180)); o_.visible_shadow=False
    o_=text('FUEL',(0,.038,.058),.058,wh,g,(90,0,180)); o_.visible_shadow=False; text('QUANTITY',(0,.014,-.115),.026,wh,g,(90,0,180))
    lm,lmp=glow((255,150,30),.4); g.add(box((0,.012,-.172),(.19,.012,.052),lm,bev=.008))
    nm=mat((255,120,20),0,rough=.4,emit=1.6); nd=Rig(g); o1=beam((0,.042,0),(.232,.042,0),.026,nm,h=.012); o2=beam((-.062,.042,0),(0,.042,0),.040,nm,h=.012); o1.visible_shadow=False; o2.visible_shadow=False; nd.add(o1,o2); g.add(cyl((0,.02,0),(0,.052,0),.034,blk,seg=32),ball((0,.052,0),.014,sil,None))
    return nd,lmp
def windscreen():
    """the front of the same cockpit (instrument panel + windows), only seen by cameras that look forward"""
    F_=Rig(); dk=mat((46,46,66),.05,2,rough=.6); tan=mat((214,196,166),.06,1.5,rough=.7); gl=mat((140,200,250),0,rough=.4,emit=1.0); am=mat((250,190,60),0,emit=1.5); gn=mat((90,230,120),0,emit=1.5)
    F_.add(box((0,-1.75,-.45),(4.3,.30,1.10),dk,bev=.06),box((0,-1.72,.14),(4.3,.42,.10),tan,bev=.04),box((0,-1.95,2.45),(4.3,.16,.60),tan,bev=.04))
    for x in(-2.1,-.7,.7,2.1): F_.add(box((x,-1.90,1.15),(.16,.14,2.2),tan,bev=.05))
    F_.add(box((0,-2.02,1.15),(4.2,.03,2.1),gl))
    for x in np.arange(-1.8,1.9,.45): F_.add(box((x,-1.59,-.35),(.36,.03,.32),dk,bev=.04),ball((x-.08,-1.55,-.28),.032,am,None),ball((x+.08,-1.55,-.28),.032,gn,None),beam((x-.11,-1.57,-.43),(x+.11,-1.57,-.43),.016,tan,h=.01))
    return F_
def show(rig,on):
    for o in rig.o.children_recursive: o.hide_render=not on
def X2():
    K_=cream(); OFF=Vector((-.20,0,.32)); F_=windscreen(); g=Rig(); nd,lmp=meter(g); g.add(box((0,-.14,-.03),(1.10,.06,.86),mat((62,62,86),0,rough=.6),bev=.05),box((0,-.09,.43),(1.16,.16,.09),mat((40,38,54),0,rough=.6),bev=.035),cyl((0,-.14,-.95),(0,-.14,-.40),.07,mat((40,38,54),0)))
    red,_=area((-1.3,-.2,1.6),(0,0,1.0),22,.7,(255,80,60))
    def pop(t,a0,d0): x=min(1,max(0,(t-a0)/d0))-1; return 1+x*x*(2.6*x+1.6)
    def f(t,u):
        k=ez(t,.15,.75); a=math.radians(-35+70*(1-k)); nd.at(rot=(0,-math.degrees(a)+(1.5*math.sin(t*40) if k>.98 else 0),0))
        lmp(5. if (t*3.4)%1<.6 and t>.7 else .25); K_.al.energy=22*max(0,math.sin(t*12))*(t>.7)
        pull=ez(t,1.55,.45); shk=.006*math.sin(t*47)*(t>1.6)
        K_.pose(t,shk,0,True,(7*(1-pull)-6*pull,0,-14*(1-pull)),(2,0,-20),(0,.02,0))
        K_.yo.at((shk,-.55+.17*pull,.30+.05*pull+shk)); bpy.context.view_layer.update(); Y=K_.yo.o.matrix_world
        K_.cap.limbs([Y@Vector((-.47,-.02,.03)),Y@Vector((.47,-.02,.03))],seat_feet(K_.cap),la=(.42,.42),pole=((-1,.1,-.5),(1,.1,-.5)),kpole=KNEE,ll=(.40,.46))
        K_.cap.face('angry' if pull>.4 else 'shock','grit' if pull>.4 else 'o',look=(.2,.4*(1-pull)),t=t,sweat=1,blink=B(t,1.1),big=1.10,up=8); K_.cop.face('shock','wavy',look=(-.6,-.3),t=t+.4,sweat=1,blink=B(t,.5),up=14)
        g.at((.93,-.90,-.06) if t<.80 else (30,0,0),(36,0,-8),.90)
        if t<.80: g.at(Vector((.93,-.90,.09))+OFF,(36,0,-8),.90)
        show(F_,t<.80)
        for o in K_.cop.root.o.children_recursive: o.hide_render=t<.80
        for o in [K_.cop.shl[0],K_.cop.shl[1]]+[c for r in K_.cop.hands+K_.cop.shoes for c in r.o.children_recursive]+[t_.o for t_ in K_.cop.armL+K_.cop.legs]: o.hide_render=t<.80
        sm=lambda p,q,a0,d0: (Vector(p).lerp(Vector(q),ez(t,a0,d0)))
        if t<.80: L=sm((1.50,1.42,2.24),(1.45,1.30,2.10),.0,.55); T=Vector((.82,-.90,.13)); ln=48
        elif t<1.75: w=.82+.18*pop(t,.80,.24); L=Vector((1.45,1.0,1.9)).lerp(Vector((1.05,-2.15,1.02)),w)+shake(t,.006); T=Vector((.82,-.9,.13)).lerp(Vector((.21,-.50,.33)),w); ln=33+2*ez(t,.82,.3)+2*ez(t,1.15,.55)
        else: w=pop(t,1.75,.24); L=Vector((1.05,-2.15,1.02)).lerp(sm((1.15,-2.25,1.12),(.95,-1.95,1.04),1.95,.75),w)+shake(t,.006); T=Vector((.21,-.50,.33)).lerp(Vector((.20,-.02,.68)),w); ln=41+(44-41)*w
        aim(cam,L+OFF,T+OFF,ln)
    return f

# ============================================================== X3  runway: the two boys on bikes look up, hands wrapped on the grips
def gripfist(sx,m,par):
    """hand wrapped round a level handlebar grip (grip axis along X at y=.09, z=.36 of the fork)"""
    bm=bmesh.new()
    def blob(c,rad):
        g_=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=rad); bmesh.ops.translate(bm,verts=g_['verts'],vec=c)
    def cap(a,b,r0,r1,n=6):
        a,b=Vector(a),Vector(b)
        for i in range(n+1): blob(a.lerp(b,i/n),r0+(r1-r0)*i/n)
    for x in(.200,.238,.276):
        pts=[(sx*x,.09+.047*math.cos(q),.36+.047*math.sin(q)) for q in np.linspace(math.radians(70),math.radians(285),8)]
        for p0,p1 in zip(pts,pts[1:]): cap(p0,p1,.0215,.021,3)
    for x in(.205,.238,.270): cap((sx*x,.106,.404),(sx*.238,.140,.415),.026,.034)
    cap((sx*.190,.11,.39),(sx*.175,.085,.318),.023,.020)
    me=bpy.data.meshes.new('grip'); bm.to_mesh(me); bm.free(); o=add(me,m,None,smooth=True)
    md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.005; md.use_smooth_shade=True
    sm=o.modifiers.new('s','SMOOTH'); sm.factor=.6; sm.iterations=4
    return par.add(o)
def X3():
    gold(); A=airbase(-30,300); J=jet(); ps=crewjet(J); K=[(kid(i),Bike(((236,64,60),(250,206,70))[i])) for i in(0,1)]; area((-1.2,-3.6,2.4),(0,0,1.2),130,3,(255,232,206))
    for p,b in K:
        for sx in(-1,1): gripfist(sx,p.sk,b.fork)
    def f(t,u):
        k=ez(t,.05,.35); ph=2*math.pi*2.3*t; A.at((0,(t*9)%12-12,0)); J.at((-.75,17-9*u,7.4-1.2*u),(8,4*math.sin(t*5),0)); ps(t,hz=.05)
        for i,(p,b) in enumerate(K):
            q=ph+i*1.9; st=2.5*math.sin(t*7+i); b.root.at(((-.55,.60)[i]+.03*math.sin(t*6+i),(-.10,.55)[i],0),(0,1.5*math.sin(q),0))
            feet,_=b.set(q,st); M=b.root.o; p.root.o.parent=M; p.root.o.location=(0,.22,.80+.012*math.cos(2*q)); p.root.o.rotation_euler=(math.radians(17),0,0); bpy.context.view_layer.update(); F_=b.fork.o.matrix_world
            p.limbs([F_@Vector((sx*.232,.135,.412)) for sx in(-1,1)],[v+Vector((0,0,.048)) for v in feet],pole=((-1,.4,-.6),(1,.4,-.6)),la=(.27,.27))
            for h in p.hands: [setattr(o,'hide_render',True) for o in h.o.children]
            p.head((-10-16*k,4*math.sin(t*9+i),(1,-1)[i]*5),(0,-.03,.012*math.cos(2*q))); p.face('scared' if i else 'shock','grit' if i else 'o',look=(.1,.55*k),t=t+i*.3,sweat=1,blink=B(t,1.0+.15*i),big=1.12,up=20*k)
        aim(cam,Vector((1.35-.35*ez(u),-3.9+.55*ez(u),1.45))+shake(t,.012),(-.02,.15,1.45),32)
    return f

# ---------------------------------------------------------------- shared fixes: hands really wrap what they hold
def dash_panel(D):
    """instrument housing behind the fuel gauge, so it never floats in front of the window"""
    D.C.add(box((.93,-1.27,-.16),(.80,.08,.70),mat((62,62,86),0,rough=.6),bev=.05),box((.93,-1.22,.215),(.86,.20,.07),mat((40,38,54),0,rough=.6),bev=.03))
KNEE=((-.12,-.35,1),(.12,-.35,1))
def seat_feet(p):
    bpy.context.view_layer.update(); o=p.root.o.matrix_world.translation; return [Vector((o.x+sx*.24,o.y-.42,-.795)) for sx in(-1,1)]
def legs_on(p):
    bpy.context.view_layer.update(); M=p.root.o.matrix_world; ft=seat_feet(p)
    for i,sx in enumerate((-1,1)):
        a=M@Vector((sx*p.bw*.46,0,.0)); k,b=p.legs[i].set(a,ft[i],KNEE[i],.40,.46); p.legs[i].o.hide_render=False; p.shoes[i].o.scale=(1.35,)*3; p.shoes[i].at(b+Vector((0,0,-.03)),(0,0,0))
_cp_pose=Cockpit.pose
def _cockpit_pose(s,t,q=0,steer=0,wheel=True,capr=(4,0,0),copr=(2,0,-14),cape=(0,0,0)):
    if not hasattr(s,'fists'):
        before=set(s.yo.o.children); [fist(sx,s.cap.sk,s.yo) for sx in(-1,1)]; s.fists=[o for o in s.yo.o.children if o not in before]
    _cp_pose(s,t,q,steer,wheel,capr,copr,cape)
    for o in s.fists: o.hide_render=not wheel
    for h in s.cap.hands:
        for o in h.o.children: o.hide_render=bool(wheel)
    if wheel:
        bpy.context.view_layer.update(); Y=s.yo.o.matrix_world; s.cap.limbs([Y@Vector((-.47,-.02,.03)),Y@Vector((.47,-.02,.03))],None,la=(.42,.42),pole=((-1,.1,-.5),(1,.1,-.5)))
    s.cap.seated=s.cop.seated=True; legs_on(s.cap); legs_on(s.cop)
Cockpit.pose=_cockpit_pose
_rider0=rider
def rider(P,B,ph,lean=16,bob=1.,steer=0,hrot=(0,0,0),stand=0):
    if not hasattr(P,'gripped'):
        [gripfist(sx,P.sk,B.fork) for sx in(-1,1)]; P.gripped=1
    _rider0(P,B,ph,lean,bob,steer,hrot,stand)
    for h in P.hands:
        for o in h.o.children: o.hide_render=True
    bpy.context.view_layer.update(); F_=B.fork.o.matrix_world; feet,_=B.set(ph,steer)
    P.limbs([F_@Vector((sx*.232,.135,.412)) for sx in(-1,1)],[v+Vector((0,0,.048)) for v in feet],pole=((-1,.4,-.6),(1,.4,-.6)),la=(.27,.27))
_hand0=hand
def hand(open_=False,s=1):
    """open panic hand as one smooth glove (no separate stick fingers)"""
    if not open_: return _hand0(open_,s)
    sk=mat((250,204,168),0,rough=.55); sl=mat((44,60,116),0,rough=.8); gd=mat((250,200,80),0,rough=.3,metal=.4); H=Rig(); bm=bmesh.new()
    def blob(c,r):
        g_=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r); bmesh.ops.translate(bm,verts=g_['verts'],vec=c)
    def cap(a,b,r0,r1,n=9):
        for i in range(n+1): blob(Vector(a).lerp(Vector(b),i/n),r0+(r1-r0)*i/n)
    for x,z in((-.05,.13),(0,.15),(.05,.13)): blob((x,z-.02,0),.085)
    for x,l in((-.078,.11),(-.027,.16),(.027,.17),(.078,.13)): cap((x,.07,0),(x*1.35,-l,.03),.040,.031)
    cap((s*.07,.15,.01),(s*.18,.03,.03),.046,.032)
    me=bpy.data.meshes.new('palm'); bm.to_mesh(me); bm.free(); o=add(me,sk,None,smooth=True); md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.008; md.use_smooth_shade=True; sm=o.modifiers.new('s','SMOOTH'); sm.factor=.6; sm.iterations=5; H.add(o)
    H.add(cyl((0,.22,0),(0,.95,-.18),.115,sl,r2=.15)); [H.add(cyl((0,.27+q*.055,-.012*q),(0,.295+q*.055,-.012*q),.121,gd)) for q in range(4)]; return H

# ---------------------------------------------------------------- camera: fast level leaps between angles (never rolled)
# per shot: (time s, degrees sideways, degrees up, distance factor, aim-height shift)
CAM={'A1':[(0,-9,5,1.08,0),(.45,0,0,.92,.10),(.90,7,-4,1.0,0)],
 'A3':[(0,12,8,1.08,0),(.75,-14,0,.80,0),(1.30,0,-6,.95,0)],
 'A4':[(0,16,2,1,0),(.45,-10,8,.88,0)],
 'B1':[(0,18,8,1.08,0),(.40,-6,-4,.82,0)],
 'C2':[(0,-20,10,1.1,0),(.65,8,-6,.84,0),(1.20,22,4,.92,0)],
 'C3':[(0,0,0,1,0),(.60,16,6,.80,.06),(1.30,-14,0,.88,0)],
 'D2':[(0,-14,0,1.12,0),(.55,0,-4,.78,0)],
 'D2b':[(0,18,4,1,0),(.55,-14,-4,.86,0)],
 'D3':[(0,0,10,1.16,0),(.45,-7,0,1.04,0),(.95,6,-3,1.06,0)],
 'E1b':[(0,0,0,1,0),(.60,15,-6,.82,.04),(1.10,-10,4,.92,0)],
 'E2':[(0,-12,4,1.05,0),(.70,14,-4,.84,.03),(1.45,0,0,.76,.08)],
 'E2b':[(0,14,6,1.08,0),(.55,-12,-4,.82,0)],
 'G1':[(0,0,12,1.12,0),(.50,-16,-2,.86,0)],
 'G2':[(0,-18,6,1.08,0),(.70,6,-2,.84,0),(1.35,18,0,.92,0)],
 'G2b':[(0,14,0,1,0),(.60,-12,6,.80,.05),(1.15,0,-4,.90,0)]}
NOW=['',0.]
import os as _os
def _dbg(f0):
    def g(cam,L,T,lens):
        d=_os.environ.get('DBG')
        if d: v=[float(x) for x in d.split(',')]; L=Vector(v[:3]); T=Vector(v[3:6]); lens=v[6]
        f0(cam,L,T,lens)
    return g
_aim0=_dbg(aim)
def aim(cam,L,T,lens):
    K_=CAM.get(NOW[0])
    if K_:
        t=NOW[1]; az,el,d,dz=K_[0][1:]
        for t0,a,e,m,z in K_[1:]:
            if t<=t0: break
            x=min(1,(t-t0)/.22)-1; w=1+x*x*(2.6*x+1.6); az+=(a-az)*w; el+=(e-el)*w; d+=(m-d)*w; dz+=(z-dz)*w
        T=Vector(T)+Vector((0,0,dz)); v=Vector(L)-T; r=v.length; h=math.atan2(v.x,-v.y)+math.radians(az); p=math.asin(max(-1,min(1,v.z/r)))+math.radians(el); r*=d
        L=T+Vector((r*math.cos(p)*math.sin(h),-r*math.cos(p)*math.cos(h),r*math.sin(p)))
    _aim0(cam,L,T,lens)
def _timed(n,fac):
    def make():
        g=fac()
        def f(t,u): NOW[0]=n; NOW[1]=t; g(t,u)
        return f
    return make
for _n in CAM:
    if _n in globals(): globals()[_n]=_timed(_n,globals()[_n])

_Dash0=Dash.__init__
def _dash_init(s,*a,**k):
    """the instrument panel shots carry the same dark gauge as the hook"""
    _Dash0(s,*a,**k)
    for o in list(s.g.o.children_recursive): o.hide_render=True; o.hide_viewport=True
    m=Rig(s.g); m.at((0,0,0),None,.92); nd,lmp=meter(m); s.nd=nd
Dash.__init__=_dash_init

def A5():
    """the same fuel screen as before: it said 22,300 KG, the truth is half"""
    day(44,150); D=Dash(); D.C.at((0,0,5.1)); apron(); b=Rig(); b.at((0,-70,0),(0,0,180)); box((0,-150,-.02),(400,200,.10),mat((126,184,84),.15,.3,rough=.95),g=7601); [tree(x+.7*math.sin(x),-58-3*math.sin(x*3),0,9+2.5*math.sin(x*1.7),((84,160,78),(112,180,80),(66,144,84))[int(abs(x))%3]) for x in np.arange(-46,47,5.2)]; D.al.energy=0; screens(D); P_=mat((22,58,110),0,emit=.9); fr=mat((58,54,72),0,rough=.5); w=mat((235,252,255),0,emit=2.2); gn=mat((130,255,150),0,emit=2.4); rd=mat((255,80,66),0,emit=2.2)
    D.g.at((.93,-.98,-9)); S_=Rig(D.C).at((.30,-.72,-.12),(20,0,0)); S_.add(box((0,-.05,0),(1.02,.10,.62),fr,bev=.05),box((0,.005,0),(.90,.02,.50),P_,g=7803,bev=.02)); title=text('FUEL',(0,.020,.155),.105,w,S_,(90,0,180)); old=text('22,300',(0,.020,-.02),.185,gn,S_,(90,0,180)); new=text('10,100',(0,.020,-.02),.185,rd,S_,(90,0,180)); half=text('HALF!',(0,.022,.150),.125,rd,S_,(90,0,180)); kg=text('KG',(0,.024,-.175),.125,w,S_,(90,0,180))
    def f(t,u):
        th=wt('half'); got=t>=max(th,.42); old.hide_render=got; title.hide_render=got; new.hide_render=not got; half.hide_render=not got; pu=1+.30*math.exp(-max(0,t-max(th,.42))*7)*got; new.scale=(pu,)*3; half.scale=(pu,)*3
        e=ez(t,0,DUR); aim(cam,(.40-.06*e,1.02-.30*e,5.34-.04*e),(.30,-.7,4.80),27+3*ez(t,.38,.2)); D.fl.energy=22
    return f
def B3():
    """screens go black: seen from the captain's seat, both fists tight on the yoke"""
    world((120,140,210),.55); sun((40,0,150),1.6,(200,214,255),.05); D=Dash(); dash_panel(D); D.C.at((0,0,60)); clouds(36,-150,-34,16,5,70,(9,18)); O=screens(D); m_=Rig(D.g); D.nd.at(rot=(0,33,0)); order=[0,3,5,2,6,1,7,4]; D.C.add(box((0,-.72,-5.4),(4.4,.10,7),mat((86,82,104),.05,2,rough=.6)))
    Y=Rig(); blk=mat((36,34,48),0,rough=.45); sk=mat((250,204,168),0,rough=.55); sl=mat((44,60,116),0,rough=.8); gd=mat((250,200,80),0,rough=.3,metal=.4)
    Y.add(cyl((0,.02,-.9),(0,0,-.02),.055,blk),box((0,-.02,0),(.42,.10,.15),blk,bev=.04))
    for sx in(-1,1):
        Y.add(cyl((sx*.20,-.02,-.02),(sx*.36,-.02,.02),.05,blk),cyl((sx*.36,-.02,-.10),(sx*.38,-.02,.24),.052,blk))
        h_=Rig(Y.o); fist(-sx,sk,h_); h_.at((0,-.04,0),(0,0,180))
        a=Vector((sx*.47,-.02,.03)); c=Vector((sx*.72,.62,-.42)); Y.add(cyl(a,c,.085,sl,r2=.13))
        for q in range(3): Y.add(cyl(a.lerp(c,.12+q*.07),a.lerp(c,.15+q*.07),.103+q*.006,gd))
    def f(t,u):
        ta=wt('screens')-.05; k=0; pull=ez(t,ta-.1,.3)
        Y.at((.48+.004*math.sin(t*47),.10+.10*pull,59.02+.06*pull+.004*math.sin(t*41)),(0,3.5*math.sin(t*11)*(t>ta),0),.92)
        for j,i in enumerate(order):
            off=ta+j*.085; on=t<off or (off+.03<t<off+.055); D.scr[i][0](.55 if on else 0,(18,46,92) if on else (12,12,20)); [setattr(o,'hide_render',not on) for o in O[i][1]]; k+=on
        D.alarm(t,t<ta+.75); D.fl.energy=6+18*k/8; e=ez(t,0,DUR); aim(cam,Vector((.52,1.12-.16*e,60+.36-.06*e))+shake(t,.012),(.52,-.75,60-.74),23.5)
    return f

_limbs0=Person.limbs
def _limbs(p,handsW,feetW,*a,**k):
    """a seated pilot never loses his legs when a shot moves only his arms"""
    if getattr(p,'lap',False):
        bpy.context.view_layer.update(); o=p.root.o.matrix_world.translation; Yc=p.yoke; Yc.at((o.x,o.y-.52,o.z+.40)); bpy.context.view_layer.update(); Y=Yc.o.matrix_world; handsW=[Y@Vector((sx*.47,-.02,.03)) for sx in(-1,1)]; a=(); k=dict(k,la=(.42,.42),pole=((-1,.1,-.5),(1,.1,-.5)))
        for h in p.hands:
            for m_ in h.o.children: m_.hide_render=True
    if feetW is None and getattr(p,'seated',False):
        _limbs0(p,handsW,feetW,*a,**k); legs_on(p); return
    _limbs0(p,handsW,feetW,*a,**k)
Person.limbs=_limbs
def C1():
    """nobody trained us: no book, just two frightened pilots gripping the yoke"""
    K_=cream()
    def f(t,u):
        k=ez(t,.45,.22); K_.al.energy=22*max(0,math.sin(t*12)); K_.pose(t,.007*math.sin(t*37),3*math.sin(t*9)*(1-k),True,(5-3*k,0,4*math.sin(t*5)*(1-k)),(3,0,-24+8*k),(0,-.05*k,0))
        K_.cap.face('scared','m' if t<.6 else 'grit',look=(.55*math.sin(t*7)*(1-k),-.1),t=t,sweat=1,blink=B(t,.62),up=15,big=1.0+.10*k); K_.cop.face('shock','wavy',look=(-.6,-.1),t=t+.4,sweat=1,blink=B(t,.3,1.3),up=14)
        K_.cop.limbs([Vector((1.04,.34,.02)),Vector((1.48,.34,.02))],None,la=(.36,.36))
        e=ez(t,0,DUR); p=ez(t,.75,.24); aim(cam,Vector((.62,-2.55+.2*e,1.20)).lerp(Vector((-.30,-1.95,.95)),p)+shake(t,.008),Vector((.30,0,.80)).lerp(Vector((.02,0,.98)),p),27+5*p)
    return f
def A5():
    """same fuel screen as before, now with a tank bar that falls to the middle: only half"""
    day(44,150); D=Dash(); D.C.at((0,0,5.1)); apron(); b=Rig(); b.at((0,-70,0),(0,0,180)); box((0,-150,-.02),(400,200,.10),mat((126,184,84),.15,.3,rough=.95),g=7601); [tree(x+.7*math.sin(x),-58-3*math.sin(x*3),0,9+2.5*math.sin(x*1.7),((84,160,78),(112,180,80),(66,144,84))[int(abs(x))%3]) for x in np.arange(-46,47,5.2)]; D.al.energy=0; screens(D); P_=mat((14,30,66),0,emit=.8); fr=mat((58,54,72),0,rough=.5); w=mat((235,252,255),0,emit=2.2); gn=mat((90,235,120),0,emit=1.6); rd=mat((255,70,56),0,emit=1.8); ln=mat((255,214,70),0,emit=1.8)
    D.g.at((.93,-.98,-9)); S_=Rig(D.C).at((.30,-.72,-.12),(20,0,0)); S_.add(box((0,-.05,0),(1.02,.10,.62),fr,bev=.05),box((0,.005,0),(.90,.02,.50),P_,g=7803,bev=.02)); text('FUEL TANK',(0,.020,.180),.080,w,S_,(90,0,180))
    for x,z,sx_,sz in((0,.115,.74,.012),(0,-.075,.74,.012),(.37,.02,.012,.20),(-.37,.02,.012,.20)): S_.add(box((x,.020,z),(sx_,.008,sz),w,g=7804))
    full=box((0,.022,.02),(.71,.008,.165),gn,g=7805); S_.add(full); S_.add(box((0,.032,.02),(.012,.006,.19),ln,g=7806)); lab=text('HALF!',(0,.022,-.180),.135,rd,S_,(90,0,180)); ok=text('FULL',(0,.022,-.180),.135,gn,S_,(90,0,180))
    def f(t,u):
        th=.30; q=ez(t,th,.28); W=.71*(1-.5*q); full.scale=(W/.71,1,1); full.location.x=(.71-W)/2; got=t>=th+.12; full.data.materials[0]=rd if got else gn; ok.hide_render=got; lab.hide_render=not got; lab.scale=(1+.35*math.exp(-max(0,t-th-.12)*7)*got,)*3
        e=ez(t,0,DUR); aim(cam,(.40-.06*e,1.02-.30*e,5.34-.04*e),(.30,-.7,4.80),27+3*ez(t,th,.3)); D.fl.energy=22
    return f

_cinit=Cockpit.__init__
def _cockpit_init(s,*a,**k):
    """seat cushions, so both pilots clearly sit instead of standing in front of the chairs"""
    _cinit(s,*a,**k); st=mat((150,78,58),.05,3,rough=.85)
    for x,y in((0,0),(1.28,.62)): box((x,y+.16,-.27),(.98,.74,.16),st,bev=.07); box((x,y+.30,-.62),(.20,.20,.56),mat((58,54,72),0,rough=.6),bev=.03)
Cockpit.__init__=_cockpit_init

# ---------------------------------------------------------------- one gauge for the whole film (no digital screens)
def fuel_dash():
    day(44,150); D=Dash(); D.C.at((0,0,5.1)); apron(); b=Rig(); b.at((0,-70,0),(0,0,180)); box((0,-150,-.02),(400,200,.10),mat((126,184,84),.15,.3,rough=.95),g=7601); [tree(x+.7*math.sin(x),-58-3*math.sin(x*3),0,9+2.5*math.sin(x*1.7),((84,160,78),(112,180,80),(66,144,84))[int(abs(x))%3]) for x in np.arange(-46,47,5.2)]; D.al.energy=0; screens(D); D.g.at((.93,-.98,-9))
    M_=Rig(D.C).at((.30,-.66,.02),(8,0,0),1.22); nd,lmp=meter(M_); M_.add(box((0,-.12,-.05),(.82,.05,.90),mat((62,62,86),0,rough=.6),bev=.06))
    P_=Rig(D.C).at((.30,-.60,-.46),(12,0,0)); P_.add(box((0,-.02,0),(.66,.04,.17),mat((16,18,24),0,rough=.5),bev=.025))
    return D,nd,lmp,P_
def A2():
    D,nd,lmp,P_=fuel_dash(); n=text('22,300 KG',(0,.012,-.040),.115,mat((110,255,140),0,emit=1.8),P_,(90,0,180))
    def f(t,u):
        k=ez(t,.08,.62); tk=wt('kilograms'); nd.at(rot=(0,-(-35+250*k),0)); lmp(.25); on=t>=min(tk,.75)-.05; n.scale=((1+.3*math.exp(-max(0,t-min(tk,.75))*7)) if on else .001,)*3
        e=ez(t,0,DUR); aim(cam,(.42-.14*e,1.10-.36*e,5.36-.05*e),(.30,-.66,4.90),27+2*e); D.fl.energy=22
    return f
def A5():
    D,nd,lmp,P_=fuel_dash(); n=text('HALF!',(0,.012,-.020),.140,mat((255,76,60),0,emit=2.0),P_,(90,0,180))
    def f(t,u):
        q=ez(t,.14,.40); got=t>=.52; nd.at(rot=(0,-(215-125*q+(2.2*math.sin(t*38)*math.exp(-max(0,t-.54)*6) if t>.54 else 0)),0)); lmp(5. if got and (t*3.4)%1<.6 else .25); n.scale=((1+.35*math.exp(-max(0,t-.52)*7)) if got else .001,)*3
        e=ez(t,0,DUR); aim(cam,(.14+.10*e,.86-.12*e,5.24),(.30,-.66,4.90),29+3*ez(t,.5,.2)); D.fl.energy=22
    return f
def D1():
    """the old air base seen from the sky: no paper map"""
    day(44,-34,4.2); A=airbase(-300,70,11,False); J=jet(); [setattr(o,'hide_render',True) for o in J.gear]; ps=crewjet(J); C=Rig(); clouds(16,-260,-150,7,8,110,(7,13),C)
    lb=Rig(); lb.add(box((0,-60,.06),(20,9,.05),mat((52,48,70),0,rough=.8))); text('AIR BASE',(0,-60,.22),6.2,mat((255,236,90),0,emit=.6),lb,(0,0,180))
    def f(t,u):
        e=ez(u); J.at((-.4+.8*e,0-12*u,14-1.5*u),(-4,4*math.sin(t*2.1),0)); ps(t,dict(mood='calm',mo='smile',sweat=0,look=(0,.1)),dict(mood='happy',mo='smile',sweat=0,look=(0,.1)),4)
        aim(cam,Vector((9-6.5*e,48-8*e,46-5*e))+shake(t,.02),(0,-30,0),31+4*e)
    return f

def belts(p,lap=False):
    """shoulder harness and lap belt that follow the shape of the uniform"""
    bpy.context.view_layer.update(); R=p.root.o; skip=set(p.neck.o.children_recursive)|{p.neck.o}
    for q in list(p.armL)+list(p.legs)+list(p.hands)+list(p.shoes): skip|={q.o}|set(q.o.children_recursive)
    skip|=set(p.shl); body=[o for o in R.children_recursive if o.type=='MESH' and o not in skip]; inv=R.matrix_world.inverted()
    dg=bpy.context.evaluated_depsgraph_get()
    def surf(x,z):
        best=None
        for o in body:
            M=inv@o.matrix_world; Mi=M.inverted(); a=Mi@Vector((x,-3,z)); d=(Mi@Vector((x,3,z))-a); h,loc,_,_=o.ray_cast(a,d.normalized(),depsgraph=dg)
            if h:
                y=(M@loc).y; best=y if best is None else min(best,y)
        return best
    st=mat((240,166,36),0,rough=.6); met=mat((200,206,216),0,rough=.25,metal=.7); P=Rig(p.root)
    def strap(a,b,w):
        pts=[]
        for i in range(13):
            x=a[0]+(b[0]-a[0])*i/12; z=a[1]+(b[1]-a[1])*i/12; y=surf(x,z)
            if y is not None: pts.append(Vector((x,y-.016,z)))
        V=[]; n=len(pts)
        if n<2: return
        for dy in(-.008,.008):
            for i,q in enumerate(pts):
                t=(pts[min(i+1,n-1)]-pts[max(i-1,0)]); sd=Vector((-t.z,0,t.x)).normalized()*w*.5
                V+=[q+sd+Vector((0,dy,0)),q-sd+Vector((0,dy,0))]
        F_=[]; m=2*n
        for i in range(n-1):
            a0,a1,b0,b1=2*i,2*i+1,2*i+2,2*i+3
            F_+=[(a0,b0,b1,a1),(m+a0,m+a1,m+b1,m+b0),(a0,m+a0,m+b0,b0),(a1,b1,m+b1,m+a1)]
        F_+=[(0,1,m+1,m),(m-2,2*m-2,2*m-1,m-1)]
        me=bpy.data.meshes.new('strap'); me.from_pydata(V,[],F_); me.update(); P.add(add(me,st,None,bev=.004))
    H=p.bh; W=p.bw
    if lap:
        z=H*.24
        for sx in(-1,1):
            strap((sx*W*1.05,z),(0,z),.135)
            y=surf(sx*W*.80,z)
            if y is not None: P.add(beam(Vector((sx*W*.80,y-.016,z)),Vector((sx*W*1.25,.02,z-.06)),.095,st,h=.016))
        y=surf(0,z)
        if y is not None: P.add(box((0,y-.040,z),(.115,.045,.11),met,bev=.022),box((0,y-.068,z),(.05,.018,.045),mat((220,50,44),0,rough=.35),bev=.01))
        return
    for sx in(-1,1):
        strap((sx*W*.54,H*.93),(sx*.05,H*.20),.105); strap((sx*W*.92,H*.16),(sx*.05,H*.17),.115)
        y=surf(sx*W*.54,H*.93)
        if y is not None:
            a=Vector((sx*W*.54,y-.016,H*.93)); b_=Vector((sx*W*.62,y+.10,H*1.07)); c=Vector((sx*W*.62,.44,H*1.10)); P.add(beam(a,b_,.105,st,h=.02),beam(b_,c,.105,st,h=.02))
    y=surf(0,H*.18)
    if y is not None: P.add(box((0,y-.040,H*.18),(.21,.05,.17),met,bev=.028),box((0,y-.072,H*.18),(.09,.02,.07),mat((220,50,44),0,rough=.35),bev=.012))
_cpose2=Cockpit.pose
def _cockpit_belted(s,*a,**k):
    _cpose2(s,*a,**k)
    if not getattr(s,'belted',False):
        belts(s.cap); belts(s.cop); s.belted=True; s.cop.lap=True; Yc=s.cop.yoke=Rig(); blk=mat((36,34,48),0,rough=.45); Yc.add(cyl((0,.02,-1.25),(0,0,-.02),.055,blk),box((0,-.02,0),(.42,.10,.15),blk,bev=.04))
        for sx in(-1,1): Yc.add(cyl((sx*.20,-.02,-.02),(sx*.36,-.02,.02),.05,blk),cyl((sx*.36,-.02,-.10),(sx*.38,-.02,.24),.052,blk)); fist(sx,s.cop.sk,Yc)
        dk=mat((34,32,46),0,rough=.45)
        for r in list(s.cap.shoes)+list(s.cop.shoes):
            for o in [r.o]+list(r.o.children_recursive):
                if getattr(o.data,'materials',None): o.data.materials[0]=dk
    s.cop.limbs([Vector(),Vector()],None)
Cockpit.pose=_cockpit_belted

def C2():
    """on weekends I fly gliders: both pilots stay together in the same cockpit, the captain calm and sure"""
    K_=cream()
    def f(t,u):
        w=wt('weekends'); gl=wt('gliders'); k=ez(t,.05,.3); K_.al.energy=18*max(0,math.sin(t*12)); K_.pose(t,.004*math.sin(t*30),2.5*math.sin(t*2.4),True,(0,3*math.sin(t*2),14*k+3*math.sin(t*2.2)),(2,0,-30*k),(0,0,0))
        K_.cap.face('happy',mo(t),look=(.35*ez(t,gl-.1,.2)+G(t,2,.05)[0],0),t=t,blink=B(t,.4,1.3),up=14*max(0,math.sin((t-gl)*9))*(t>gl)+6); K_.cop.face('shock' if t>gl else 'scared','o' if t>gl else 'wavy',look=(-.6,0),t=t+.3,sweat=1,blink=B(t,.9),up=14,big=1+.10*ez(t,gl,.15))
        e=ez(t,0,DUR); p=ez(t,gl-.12,.24); aim(cam,Vector((-.85+.15*e,-2.35,1.20)).lerp(Vector((.50,-2.75+.2*e,.92)),p),Vector((.22,0,.90)).lerp(Vector((.52,.1,.92)),p),29-2*p)
    return f
