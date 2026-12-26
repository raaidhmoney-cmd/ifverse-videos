# ============================================================== C  the secret weapon
def cream(): world((190,196,236),.85); sun((52,0,24),2.4,(255,228,190),.12); return Cockpit()
def C1():
    K_=cream(); pp=mat((253,250,240),0,rough=.7); rd=mat((214,54,52),.04,2,rough=.5); nv=mat((44,60,116),0,rough=.6); gy=mat((150,156,176),0,rough=.6); Bk=Rig(); L_=Rig(Bk); R_=Rig(Bk)
    for q,s in((L_,-1),(R_,1)): q.add(box((s*.21,.02,0),(.42,.02,.56),rd,bev=.01),box((s*.20,.0,0),(.38,.03,.51),pp,g=7800,bev=.01))
    text('NO',(-.20,-.018,.10),.15,nv,L_); text('ENGINES',(-.20,-.018,-.05),.072,nv,L_); q_=text('?',(.20,-.018,.0),.36,mat((236,60,48),0,rough=.5),R_); fp=Rig(Bk); fp.add(box((.19,.0,0),(.38,.006,.50),pp,g=7801))
    def f(t,u):
        tt=wt('this')-.15; k=ez(t,tt-.10,.22); K_.al.energy=22*max(0,math.sin(t*12)); K_.pose(t,.008*math.sin(t*37),0,False,(10-9*k,0,4-6*k),(8-4*k,0,26-22*k),(0,-.02,0)); Bk.at((.08,-.68-.10*k,.45-.03*k+.01*math.sin(t*9)),(-52+46*k,0,3*math.sin(t*4)*(1-k)),1.0+.18*k); L_.at(rot=(0,0,16)); R_.at(rot=(0,0,-16)); fl=(t*3.2)%1; fp.at((0,-.034,0),(0,0,-16-150*ez(fl))); [setattr(o,'hide_render',t>tt) for o in fp.o.children]
        bpy.context.view_layer.update(); M=Bk.o.matrix_world; K_.cap.limbs([M@Vector((-.49,.02,-.10)),M@Vector((.49,.02,-.10))],None,la=(.42,.42),pole=((-1,.1,-.6),(1,.1,-.6))); K_.cop.limbs([Vector((.88,.2,.42+.04*math.sin(t*6))),Vector((1.62,.30,.40))],None,la=(.36,.36),pole=((-.6,-.5,-1),(1,.1,-.5)))
        K_.cap.face('scared','m' if t<tt else 'grit',look=((.5*math.sin(t*9))*(1-k),-.7*(1-k)),t=t,sweat=1,blink=B(t,tt-.05),up=16*k,big=1+.10*k); K_.cop.face('shock','wavy',look=(-.6*(1-k),-.4*(1-k)),t=t+.4,sweat=1,blink=B(t,.5),up=14*k); e=ez(t,0,DUR); aim(cam,Vector((.02,-2.75+.28*e,.98))+shake(t,.006),(.16,0,.90),28)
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
    [g.add(slab([(s*.5,2.9,.34),(s*.5,4.1,.34),(s*9.5,3.9,.95),(s*9.5,3.4,.95)],(.16,.16,.05,.05),wh)) and g.add(slab([(s*7.6,3.42,.82),(s*7.6,4.0,.82),(s*9.6,3.9,.97),(s*9.6,3.4,.97)],(.10,.10,.07,.07),rd)) for s in(-1,1)]; g.add(slab([(0,8.4,.1),(0,9.5,.1),(0,9.9,1.7),(0,9.2,1.7)],(.0,)*4,rd)); g.add(box((0,9.35,.9),(.09,.8,1.7),rd,rot=(math.radians(-18),0,0),bev=.03),box((0,9.6,1.72),(2.6,.6,.06),wh,bev=.02)); p=captain(g,.52,.62,.40,.10); p.root.at((0,2.25,.06)); fl=area((-3.0,-2.5,2.2),(0,2.1,1.0),70,2.5)[1]
    def f(t,u):
        w=wt('weekends'); gl=wt('gliders'); b=16*math.sin(t*2.1-.3)+8; H_.at((-t*4,t*15-30,-34)); C.at((0,t*20-20,0)); g.at((-.2+.5*math.sin(t*1.8),.25*math.sin(t*2),.18*math.sin(t*2.6)),(-3+3*math.sin(t*1.7),b,-24+4*math.sin(t*1.3))); bpy.context.view_layer.update(); M=g.o.matrix_world; wv=math.sin(t*13)*.13; k=back(t,w-.1,.3)
        p.limbs([M@Vector((-.42,1.72,.36)),M@Vector((.44+.18*k+wv*k,1.95-.10*k,.40+1.02*k))],None,la=(.36,.38),pole=((-1,.1,-.4),(1,.2,-.3))); p.head((0+3*math.sin(t*4),4*math.sin(t*3),-26+4*math.sin(t*2)),(0,-.03,.01*math.sin(t*8)),1+.02*math.sin(t*9)); p.face('happy',mo(t),look=(-.05+G(t,2,.08)[0],.05),t=t,blink=B(t,.62,1.45),up=12*max(0,math.sin((t-gl)*9))*(t>gl)+4); e=ez(t,0,DUR); aim(cam,(-2.10+.35*e,-2.35+.45*e,1.50-.1*e),(.52,2.0,.98),27); fl.data.energy=150
    return f
def C3():
    K_=cream()
    def f(t,u):
        a=wt("we're"); g_=wt('glider'); n=wt('now'); k=ez(t,.05,.2)*(1-ez(t,g_-.05,.18)); q=ez(t,g_+.12,.18); K_.al.energy=22*max(0,math.sin(t*12)); K_.pose(t,.005*math.sin(t*37),4*math.sin(t*3),True,(2,0,38*k+3*math.sin(t*3)),(3-4*q,0,-44*(1-q)-2*q),(0,0,0)); K_.cap.face('happy' if t>a-.1 else 'calm',mo(t),look=(.45*k+G(t,2,.06)[0],0),t=t,blink=B(t,.24,g_+.02),up=9*max(0,math.sin((t-a)*11))*(t>a)); K_.cop.face('calm' if q<.1 else 'shock','m' if t<n else 'wavy',look=(-.55*(1-q),0),t=t+.2,sweat=q>.5,blink=B(t,g_+.16,n+.40),big=1+.12*q,pup=1-.25*q,up=18*q); K_.cop.limbs([Vector((.88,.2,.36)),Vector((1.62,.3,.36))],None,la=(.36,.36)); e=ez(t,0,DUR); aim(cam,(.42+.06*e,-3.0+.30*e,1.04),(.56,.2,.95),25.5)
    return f
# ============================================================== D  the runway that isn't one
def D1():
    K_=cream(); mp=mat((250,240,210),.05,3,rough=.8); gr=mat((150,204,110),0,rough=.8); wt_=mat((96,176,226),0,rough=.6); rn=mat((90,86,104),0,rough=.7); rd=mat((236,50,44),0,rough=.5); nv=mat((44,60,116),0,rough=.6); wl=mat((255,255,255),0); M_=Rig(); M_.add(box((0,.01,0),(1.02,.012,.80),mp,bev=.004),box((-.27,-.002,-.01),(.40,.012,.40),gr,g=7803,bev=.05),box((.32,-.002,-.24),(.28,.012,.22),wt_,g=7803,bev=.10)); M_.add(box((.06,-.012,-.06),(.46,.012,.085),rn,g=7804,rot=(0,math.radians(-24),0))); [M_.add(box((.06+q*.09*math.cos(math.radians(24)),-.022,-.06+q*.09*math.sin(math.radians(24))),(.045,.006,.013),wl,g=7804,rot=(0,math.radians(-24),0))) for q in(-2,-1,0,1,2)]; text('OLD AIR BASE',(.0,-.012,.29),.118,nv,M_); cr=M_.add(torus(.235,.018,rd,seg=48)); cr.rotation_euler=(0,0,math.radians(90)); cr.location=(.06,-.03,-.06); cr.pass_index=7805; [M_.add(box((x,-.001,0),(.004,.012,.78),mat((226,212,176),0),g=7800)) for x in(-.17,.17)]
    def f(t,u):
        k=back(t,.06,.34,1.2); ab=wt('air'); c=ez(t,ab-.15,.3); K_.al.energy=18*max(0,math.sin(t*12)); K_.pose(t,.006*math.sin(t*37),0,True,(4,0,42*ez(t,.35,.25)),(2+2*math.sin(t*4),0,-3+3*math.sin(t*3)),(0,0,0)); M_.at((1.10-.03*math.sin(t*3),-.10,-.08+.52*k-.17*ez(t,wt('perfect')-.2,.25)+.01*math.sin(t*8)),(-9,2*math.sin(t*3),-3),.98); cr.scale=(1,)*3 if t>ab else (.001,)*3; pu=1+.35*math.exp(-max(0,t-ab)*8)*(t>=ab); cr.scale=(pu*(t>ab-.02)+.001,)*3
        bpy.context.view_layer.update(); Q=M_.o.matrix_world; K_.cop.limbs([Q@Vector((-.50,-.02,-.12)),Q@Vector((.50,-.02,-.12))],None,la=(.38,.38),pole=((-1,.2,-.8),(1,.2,-.8))); K_.cop.face('happy',mo(t,'smile') if False else ('e' if (t*5)%1<.5 and t<1.8 else 'smile'),look=(-.1+G(t,4,.1)[0],-.05),t=t,blink=B(t,.3,1.5),up=10*max(0,math.sin(t*7))); K_.cap.face('shock','o' if t<ab else 'smile',look=(.6,-.1),t=t+.3,sweat=1,blink=B(t,.9),up=10); e=ez(t,0,DUR); aim(cam,(.98-.05*e,-2.75+.40*e,1.06),(.96,.4,.92),27)
    return f
def D1b():
    K_=cream()
    def f(t,u):
        k=back(t,.02,.18,2.); K_.pose(t,0,0,True,(-3,4*math.sin(t*16),0),(2,0,-14),(0,-.10*k,.02*k)); K_.cap.face('happy',mo(t),look=(0,0),t=t,big=1.05+.12*k,up=16*k,blink=0); K_.cop.face('happy','smile',look=(-.3,0),t=t); K_.cop.limbs([Vector((.9,.2,.40)),Vector((1.6,.2,1.05+.05*math.sin(t*20)))],None,la=(.36,.36)); aim(cam,(-.02,-2.15+.12*u,.96),(.10,0,.96),30)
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
    for q in range(16): o_=torus(rq.uniform(.34,.52),.014,bs,7600,28); o_.rotation_euler=(rq.uniform(0,3),rq.uniform(0,3),rq.uniform(0,3)); tw.add(o_)
    def f(t,u):
        c=wt('closed'); k=ez(t,c-.18,.16); sw=26*math.exp(-max(0,t-c)*3.2)*math.cos(max(0,t-c)*13)*(t>=c-.02); S_.at((0,5.7,3.6+7.5*(1-k)),(0,sw*.4+(1-k)*20,0)); tw.at((5-7.2*t/DUR*1.1,2.2,.5+.25*abs(math.sin(t*7))),(0,-t*420,0)); aim(cam,(-.4+.3*u,-9.6+2.4*ez(u),1.7),(0,6,3.1),25)
    return f
def rlean(p,k,t,i):
    """a kart driver holding the wheel"""
    bpy.context.view_layer.update(); M=k.o.matrix_world; p.limbs([M@Vector((-.15,-.22,.72)),M@Vector((.15,-.22,.72))],[M@Vector((-.20,-.62,.36)),M@Vector((.20,-.62,.36))],la=(.28,.28),ll=(.30,.30),pole=((-1,.2,-.3),(1,.2,-.3)),kpole=((-.4,0,1),(.4,0,1)))
def D2b():
    day(44,-34,4.2); A=airbase(-60,260); K=[]; r=random.Random(3)
    for i,(c,x) in enumerate((((236,64,60),-1.9),((60,150,230),1.6),((250,200,60),-.1),((110,196,100),3.6))): k=kart(c); p=Person(style='boy',shirt=c,stripe=(250,250,244),pants=(50,54,84),R=.36,bodyh=.55,bodyw=.25,hair=((206,96,40),(44,32,38),(214,160,80),(90,54,36))[i],skin=((250,204,168),(206,146,102),(255,222,190),(140,92,64))[i],capc=c,capb=(250,248,240),parent=k); p.root.at((0,.30,.42)); K.append((k,p,x,i))
    bn=Rig(); wh=mat((250,250,246),0,rough=.6); bk=mat((40,38,50),0,rough=.6); [bn.add(cyl((s*8,0,0),(s*8,0,6.4),.16,mat((206,212,224),0,rough=.3))) for s in(-1,1)]; [bn.add(box((-7.6+i*.8+.0,0,5.2+j*.8),(.8,.08,.8),(wh,bk)[(i+j)%2],g=7806)) for i in range(20) for j in range(2)]
    def f(t,u):
        A.at((0,(t*30)%12,0)); bn.at((0,24-t*6,0))
        for k,p,x,i in K:
            y=(4.6-5.2*u,7.4-9.6*u,11-9*u,15-12*u)[i]; k.at((x+.35*math.sin(t*3+i*2),y,.02*abs(math.sin(t*31+i))),(0,1.5*math.sin(t*23+i),5*math.sin(t*3.4+i*2)),1.45); [w.at(rot=(t*1700,0,0)) for w in k.w]; p.head((-6,3*math.sin(t*9+i),6*math.sin(t*3+i)),(0,-.02,.01*math.sin(t*29+i))); p.face('happy',('e','smile','grit','a')[i],look=(G(t,i,.2)[0],0),t=t+i*.3,blink=B(t,.3+.2*i),up=6); rlean(p,k,t,i)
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
    day(46,-34,4.2); A=airbase(-60,200); fm=mat((206,212,224),0,rough=.3); [cyl((s*3.6,3.2,0),(s*3.6,3.2,7.2),.10,fm) for s in(-1,1)]; bd=mat((250,248,240),0,rough=.7); box((0,3.2,6.45),(7.0,.10,1.35),bd,bev=.04); [text(c,(-2.95+i*.655,3.13,6.42),.86,mat(((236,74,60),(250,170,40),(60,150,230),(100,190,100),(226,100,180))[i%5],0,rough=.6)) for i,c in enumerate('FAMILY DAY')]; bunting((-3.6,3.1,7.0),(-9,-1,5.6),9); bunting((3.6,3.1,7.0),(9,-1,5.6),9); tent(-5.6,6.5,(236,86,62)); tent(5.8,7,(70,160,226)); g=grill(); g.at((.78,-1.35,0),None,1.10); P=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM]; P[0].fk.update(mous=(90,54,36)); fk=Rig(); fk.add(cyl((0,0,0),(0,-.0,.62),.018,fm),ball((0,0,.70),.075,mat((196,96,52),.1,4,rough=.5),None,(.7,.7,1.7))); bl=[]; r=random.Random(2)
    for i in range(5): b=Rig(); m=mat(((236,64,60),(250,200,66),(70,160,236),(110,196,110),(240,130,190))[i],0,rough=.18); b.add(ball((0,0,0),.36,m,None,(1,1,1.18),sub=4),cyl((0,0,-.42),(0,0,-.47),.05,m,r2=.09)); s=Tube(mat((92,74,104),0,rough=.8),.007,7650); bl.append((b,s,i))
    def f(t,u):
        fa=wt('family'); j=lambda i:abs(math.sin(t*7+i))*.16
        stand(P[0],(-.25,-1.0,0),1.55,10+4*math.sin(t*3),arms=(((-.40,-.10,.05),),((.34,-.36,.42+.10*math.sin(t*8)),)),lean=2); h=P[0].hands[1].o.location; fk.at((h.x,h.y-.02,h.z+.02),(12,10+8*math.sin(t*8),0),1.2); stand(P[1],(-1.62,-1.75,j(1)),1.12,14,arms=(((-.36,-.12,.55+.1*math.sin(t*9)),),((.42,-.12,.72),))); stand(P[2],(1.72,-1.9,j(2.2)),1.06,-16,arms=(((-.34,-.12,.62),),((.36,-.12,.58+.1*math.sin(t*9+1)),))); stand(P[3],(-6.5,3.6,j(3)),1.45,12,arms=(((-.36,-.12,.62),),((.34,-.12,.56),)))
        for i,p in enumerate(P): p.head((-2,5*math.sin(t*4+i),6*math.sin(t*2.4+i)),(0,-.02,.012*math.sin(t*8+i)),1+.02*math.sin(t*9+i)); p.face('happy',('smile','a','e','smile')[i],look=G(t,i+3,.15),t=t+i*.3,blink=B(t,.35+.27*i),up=6)
        bpy.context.view_layer.update(); H=P[1].hands[1].o.location
        for b,s,i in bl: bx,bz=((-.02,1.98),(-.52,1.72),(.46,1.66),(-.30,1.24),(.24,1.18))[i]; q=Vector((-1.84+bx*.62+.03*math.sin(t*1.9+i),-1.25+.10*i,2.62+bz*.78+.05*math.sin(t*3+i))); b.at(q,(6*math.sin(t*2+i),6*math.sin(t*2.6+i),0),.84); e_=q-Vector((0,0,.385)); l_=(e_-H).length*.503; s.set(H,e_,(1,0,0),l_,l_)
        e=ez(t,0,DUR); aim(cam,(.25-.2*e,-7.3+.55*e,1.75),(.0,0,2.32),23.5)
    return f
# ============================================================== E  the impossible move
def E1():
    gold(50,-30); A=airbase(-80,420); J=jet(); ps=crewjet(J); Rw=Rig(); [Rw.add(o) for o in []]; gm=mat((150,190,86),.24,.02,rough=.95); r=random.Random(9)
    for i in range(46): c=((170,196,90),(214,196,104),(120,176,84),(196,170,92))[i%4]; box((r.uniform(-230,230),r.uniform(20,620),-.045+.0009*i),(r.uniform(30,70),r.uniform(40,90),.02),mat(c,.10,.1,rough=1),g=7601)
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
def dust(n=26,seed=5,c=(214,198,196)):
    m,_=glow(c,.25); r=random.Random(seed); S_=[(ball((0,0,0),1,m,7650,(1,1,.8),bump=.18,sub=3),i/n,r.uniform(-1,1),r.uniform(.6,1.4)) for i in range(n)]
    def f(t,P,amt,d=(0,1,0),sp=7.,sc=1.):
        for o,p,x,k in S_: a=(t*1.4+p)%1; o.location=Vector(P)+Vector((x*(.4+1.8*a)*sc,0,(.1+.9*a*k)*sc))+Vector(d)*sp*a*k; o.scale=(max(.001,(.16+.62*a)*k*(1-a)**.6*amt*sc),)*3
    return f
def F2():
    gold(54,-52); A=airbase(-120,200); J=jet(); ps=crewjet(J); sp=sparks(90); du=dust(30); d2=dust(22,8)
    def f(t,u):
        b=wt('bang'); q=max(0,t-b); drop=ez(t,b-.16,.18); jolt=math.exp(-q*5)*math.sin(q*34)*(q>0); A.at((0,-((t*30)%12)+6,0))
        J.at((0,-3.0,5.12-.0-2.55*drop+.22*jolt+.5*(1-ez(t,0,.12))),(8.6*drop+1.2*jolt,.8*jolt,180)); ps(t,dict(mood='shock',mo='grit'),dict(mood='scared',mo='grit'),4)
        sp(t,(0,-3.5,.12),1.35*(q>0),(0,-1,0),12); du(t,(0,-4.2,.1),1.0*(q>0),(0,-1,0),10,1.5); d2(t,(3.6,-20.6,.1),1.0,(0,-1,0),9,1.2)
        aim(cam,Vector((-8.4+1.6*ez(t,b,.7),6.8-1.4*ez(t,b,.7),1.35))+shake(t,.22*math.exp(-q*4.5)*(q>0)+.02),(-.2,-4.2,2.75-.45*drop),23)
    return f
def runaway(P,t,base):
    for i,(p,x,y,s) in enumerate(P):
        ph=t*17+i*1.7; w=walk(ph,.34,.26); stand(p,(x+(-1 if x<0 else 1)*t*1.3,y-t*3.0,.06*abs(math.sin(ph))),s,(-26 if x<0 else 26),arms=(((-.42,-.10,.62+.14*math.sin(ph)),),((.42,-.10,.62-.14*math.sin(ph)),)),feet=w,lean=10); p.head((-8,5*math.sin(ph),4*math.sin(t*5+i)),(0,-.03,0),1+.03*math.sin(ph*2)); p.face('shock',('grit','o','wavy','a')[i%4],look=G(t,i,.12),t=t+i*.3,sweat=1,blink=B(t,.4+.2*i),big=1.08,up=14)
def F3():
    gold(56,-30); A=airbase(-60,260); J=jet(); ps=crewjet(J); sp=sparks(110,4); du=dust(34,6); K=[(kid(i),Bike(((236,64,60),(250,206,70))[i])) for i in(0,1)]; area((-1.5,-5,2.2),(0,0,1.2),150,3,(255,232,206))
    def f(t,u):
        A.at((0,(t*17)%12-12,0)); y=12.5-6.8*ez(u*.98); J.at((.7+.25*math.sin(t*6),y,2.62+.06*math.sin(t*47)),(8.6,1.6*math.sin(t*8),3.5*math.sin(t*4))); ps(t,dict(mood='shock',mo='grit'),dict(mood='shock',mo='grit'),10); sp(t,(.7,y+.5,.10),1.5,(0,1,0),10); du(t,(.7,y+1.0,.1),1.1,(0,1,0),6,1.7)
        for i,(p,b) in enumerate(K): s=(-1,1)[i]; ph=t*2*math.pi*3.8+i; b.root.at((s*(.85+1.5*u*u)+.06*math.sin(t*8+i),(.2,1.2)[i]-1.0*u,0),(0,5*math.sin(ph),-s*(4+22*ez(u))*-1)); rider(p,b,ph,lean=30,steer=s*(4+14*u),stand=.9); p.head((-18,3*math.sin(ph),s*4),(0,-.03,.012*math.cos(2*ph)),1+.03*math.cos(2*ph)); p.face('shock',('grit','a')[i],look=G(t,i+2,.1),t=t+i*.3,sweat=1,blink=B(t,.7+.3*i),big=1.12,pup=.8,up=14,jaw=5*math.sin(t*41+i))
        aim(cam,Vector((0,-4.0+.2*u,.80))+shake(t,.035),(.10,2.0,2.05),23)
    return f
def F3b():
    gold(54,-40); A=airbase(-90,220); J=jet(); ps=crewjet(J); sp=sparks(60,4); du=dust(34,6); g=grill(); P=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM[:3]]; P[0].fk.update(mous=(90,54,36)); fm=mat((206,212,224),0,rough=.3); fk=Rig(); fk.add(cyl((0,0,0),(0,0,.55),.018,fm)); sa=Rig(); sa.add(ball((0,0,0),.085,mat((196,96,52),.1,4,rough=.5),None,(.7,.7,1.7))); area((-2,-7,3),(0,-1.5,1.4),220,3,(255,232,206)); tent(-5.6,2.5,(70,160,226)); yl=mat((255,226,90),0,emit=.35); ms=Rig(); ms.add(box((0,0,.02),(.16,1,.02),yl,g=7807)); tx=text('30 STEPS',(0,0,.03),.78,yl,None,(90,0,0),7808,'CENTER',.05)
    def f(t,u):
        s_=.30; k=1-math.exp(-t*4.6); y=11.0+9.0*(1-k)/(1); v=math.exp(-t*4.6); J.at((1.7,y,2.62+.05*math.sin(t*47)*v),(8.6-1.0*v,.8*math.sin(t*30)*v,0)); ps(t,dict(mood='shock',mo='grit' if t<.9 else 'wavy'),dict(mood='shock',mo='grit'),10); sp(t,(1.7,y+.5,.10),1.5*(v>.10)*min(1,v*3),(0,-1,0),7); du(t,(1.7,y+.2,.1),1.2*max(.0,1-t*.55),(0,-1,0),3.2,1.8)
        n=wt('30') if False else wt('thirty'); m=ez(t,n-.05,.25); L_=max(.01,(y-1.2)*m-.4); ms.at((2.35,1.0+L_/2,0),None,(1,L_,1)); tx.location=(.98,3.2,.42); tx.scale=(max(.001,back(t,n+.02,.22)),)*3
        g.at((.12,-1.7,0),None,1.15); stand(P[0],(-.92,-1.3,0),1.50,150-125*ez(t,.62,.26),arms=(((-.40,-.10,.05),),((.36,-.34,.40),))); h=P[0].hands[1].o.location; fk.at((h.x,h.y,h.z+.02),(10,8,0),1.2); d=max(0,t-.62); sa.at((h.x+.10,h.y-.10,max(.10,h.z+.72-4.9*d*d)),(0,200*d,0),1.2)
        stand(P[1],(-1.95,-2.0,0),1.10,160-145*ez(t,.80,.26),arms=(((-.36,-.10,.30),),((.34,-.10,.30),))); stand(P[2],(2.25,-2.1,0),1.10,-160+145*ez(t,.72,.26),arms=(((-.34,-.12,.55),),((.36,-.12,.55),)))
        for i,p in enumerate(P): p.head((-2,0,3*math.sin(t*3+i)),(0,-.02,0)); p.face('shock',('o','wavy','grit')[i],look=G(t,i,.06),t=t+i*.3,sweat=1,blink=B(t,1.05+.12*i),big=1.15,pup=.74,up=20)
        e=ez(t,.3,.8); aim(cam,Vector((-.1+.1*e,-7.4+.8*e,2.75))+shake(t,.05*v),(.30,2,1.95),23)
    return f
# ============================================================== G  everyone lives
def G1():
    gold(54,-36); A=airbase(-60,220); J=jet(); J.at((3.2,8.0,2.62),(8.6,0,-14)); a,b=captain(),copilot(); K=[kid(0),kid(1)]; X=[Person(pants=(60,70,110),R=.36,bodyh=.58,bodyw=.26,**k) for k in FAM]; area((-2,-7,3),(0,-1.5,1.4),240,3,(255,232,206)); r=random.Random(5); cf=[(box((0,0,0),(.09,.012,.06),mat(((236,64,60),(250,206,70),(70,160,236),(110,196,110),(240,130,190))[i%5],0,rough=.6),g=7650),r.uniform(-3,3),r.uniform(-4,2),r.uniform(0,5),r.uniform(0,6)) for i in range(90)]; pm=[mat((250,250,250),0)]
    sl=Rig(J); yl=mat((250,196,56),0,rough=.5); sl.add(slab([(-2.4,5.2,.3),(-2.4,6.6,.3),(-6.4,6.6,-2.55),(-6.4,5.2,-2.55)],(.18,)*4,yl,bev=.05),box((-2.52,5.9,.55),(.10,1.1,1.9),mat((60,58,78),0),bev=.05))
    def f(t,u):
        j=lambda i:abs(math.sin(t*8.5+i*1.3))*.22; up=lambda i:(((-.46,-.10,.86+.08*math.sin(t*17+i)),),((.46,-.10,.86-.08*math.sin(t*17+i)),))
        stand(a,(-.42,-1.5,j(0)),1.55,4,arms=(((-.66,-.14,.98+.08*math.sin(t*17)),),((.66,-.14,.98-.08*math.sin(t*17)),))); stand(b,(1.08,-.9,j(1)),1.5,-8,arms=(((-.62,-.14,.95),),((.62,-.14,.95),))); stand(K[0],(-1.62,-2.3,j(2)),1.25,12,arms=up(2)); stand(K[1],(1.42,-2.5,j(3)),1.22,-14,arms=up(3)); [stand(p,((-2.9,-1.7,2.5,3.4)[i],(.6,1.6,1.0,.2)[i],j(4+i)),1.5,(14,8,-10,-16)[i],arms=up(4+i)) for i,p in enumerate(X)]
        for i,p in enumerate([a,b]+K+X): p.head((-4,6*math.sin(t*6+i),6*math.sin(t*3+i)),(0,-.02,.012*math.sin(t*17+i)),1+.03*math.sin(t*17+i)); p.face('happy',mo(t) if i==0 else ('a','e','smile','a','e','smile','a')[i%7],look=G(t,i,.10),t=t+i*.3,blink=B(t,.3+.13*(i%5)),up=8)
        for o,x,y,z,p in cf: o.location=(x+.2*math.sin(t*4+p),y,(z-t*1.7)%5); o.rotation_euler=(t*7+p,t*9+p,p)
        aim(cam,(-.10,-8.2+.7*ez(u),1.85),(0,0,2.25),23)
    return f
def road():
    gr=mat((132,186,78),.22,.3,rough=.95); o=ground(500,gr,-.03,None,2); o.pass_index=7601; R=Rig(); R.add(box((0,80,0),(8,400,.04),runway_mat(),g=7600)); yl=mat((250,206,72),0,rough=.7); wh=mat((250,248,240),0,rough=.7); [R.add(box((0,y,.025),(.18,3.4,.012),yl,g=7602)) for y in np.arange(-90,220,6)]; [R.add(box((s*3.7,80,.025),(.14,400,.012),wh,g=7602)) for s in(-1,1)]; r=random.Random(7); [R.add(cyl((s*5.4,y,0),(s*5.4,y,1.1),.07,mat((196,140,90),.1,3))) for s in(-1,1) for y in np.arange(-88,200,4)]; [R.add(cyl((s*5.4,-88,z),(s*5.4,200,z),.03,mat((196,140,90),.1,3))) for s in(-1,1) for z in(.5,.95)]; n0=len(bpy.data.objects)
    for i in range(64): s=(-1,1)[i%2]; x=s*r.uniform(9,30); y=-80+i*4.6; h=r.uniform(6,10); R.add(cyl((x,y,0),(x,y,h*.5),h*.045,mat((120,80,56),.1,3),r2=h*.03)); g=grp(); m=mat(((96,166,72),(130,182,70),(70,146,80))[i%3],.22,2,rough=.85); [R.add(ball((x+a*h,y+b*h,q*h),k*h,m,g,bump=.4,sub=3)) for a,b,q,k in((0,0,.66,.27),(-.17,.05,.54,.2),(.17,-.05,.56,.2),(.02,.08,.86,.17))]
    return R
MEC=dict(shirt=(70,130,210),capc=(250,196,56),pants=(70,130,210))
def G2():
    gold(52,-36); R=road(); V=van(); p=worker(hair=(206,96,40),skin=(250,204,168),parent=V,**MEC); q=worker(skin=(206,146,102),parent=V,**MEC); p.root.at((.46,.25,1.22),None,.92); q.root.at((-.46,.25,1.22),None,.92); [setattr(o,'hide_render',True) for o in V.o.children if o.type=='MESH' and abs(o.location.y+.70)<.02 and abs(o.location.z-1.80)<.05]; du=dust(20,3)
    fr=mat((250,250,246),0,rough=.35); lamp((0,-.9,2.1),(255,236,210),.3,V)[0].energy=24
    def f(t,u):
        pl=wt('plane'); R.at((0,(t*19)%6,0)); V.at((.10*math.sin(t*2),2.0-2.4*ez(u),.03*abs(math.sin(t*21))),(0,1.4*math.sin(t*9),3*math.sin(t*2.2))); [w.at(rot=(t*1500,0,0)) for w in V.wh]; du(t,(0,5,.1),.8,(0,1,0),6,1.0); bpy.context.view_layer.update(); M=V.o.matrix_world
        p.limbs([M@Vector((.26,-.42,1.62)),M@Vector((.70,-.42,1.62))],None,la=(.30,.30)); q.limbs([M@Vector((-.76,-.40,1.60)),M@Vector((-.30,-.55,2.02+.05*math.sin(t*16)))],None,la=(.30,.30))
        for i,k in enumerate((p,q)): k.head((0,7*math.sin(t*6+i),6*math.sin(t*2.6+i)),(0,-.02,.012*math.sin(t*12+i))); k.face('happy',('smile','a')[i] if (t*4+i)%1<.55 else ('e','smile')[i],look=G(t,i,.12),t=t+i*.3,blink=B(t,.4+.3*i,1.5+.1*i),up=8*max(0,math.sin(t*8+i)))
        aim(cam,Vector((-2.3+.7*ez(u),-6.5+.7*u,1.65))+shake(t,.01),(-.05,.2,1.80),29)
    return f
def G2b():
    gold(56,-40); R=road(); V=van(); V.at((1.55,1.4,0),(0,0,-34)); p=worker(hair=(206,96,40),skin=(250,204,168),**MEC); q=worker(skin=(206,146,102),**MEC); cn=Rig(); rd=mat((236,64,52),0,rough=.35); cn.add(box((0,0,0),(.42,.20,.50),rd,bev=.05),cyl((-.12,0,.26),(-.26,0,.42),.045,mat((250,206,72),0,rough=.4)),box((.06,0,.31),(.24,.06,.06),rd,bev=.02)); text('FUEL',(0,-.105,0),.13,mat((250,250,246),0),cn); dp=ball((0,0,0),.055,mat((250,190,60),0,rough=.1,emit=.4),None,(1,1,1.4)); area((-2,-7,3),(0,-1.5,1.4),230,3,(255,232,206)); pf=dust(16,4,(150,146,166))
    def f(t,u):
        o_=wt('out'); fu=wt('fuel'); k=ez(t,.18,.3); V.at((1.55,1.4,.05*math.exp(-t*6)*math.sin(t*40)),(0,0,-34)); pf(t,(.55,-.2,1.2),.7*max(0,1-t),(0,0,1),1.6,.7)
        stand(p,(-1.02,-1.9,0),1.62,12,arms=(((-.42,-.36,.27),),((.40,-.40,.30),)),lean=2*math.sin(t*3)); h=(p.hands[0].o.location+p.hands[1].o.location)/2; cn.at((h.x,h.y-.10,h.z+.12),(0,-20-138*k+5*math.sin(t*19)*(k>.9),12),1.12); bpy.context.view_layer.update(); m=cn.o.matrix_world@Vector((-.27,0,.44)); d=max(0,t-fu+.05); dp.location=(m.x,m.y-.02,max(.06,m.z-.05-4.9*d*d)); dp.scale=(min(1,max(.001,(t-.5)*2)),)*3 if t>.5 else (.001,)*3
        stand(q,(.62,-1.5,0),1.60,-14,arms=(((-.62,-.12,.34+.06*ez(t,o_,.2)),),((.62,-.12,.34+.06*ez(t,o_,.2)),)),hrot=((0,70,0),(0,-70,0))); b=ez(t,fu+.05,.18)
        p.head((14*(1-b)-2*b,0,(-8)*(1-b)+6*b),(0,-.04*(1-b),0)); p.face('shock' if b<.5 else 'sad','m' if b<.5 else 'wavy',look=(-.15*(1-b),-.75*(1-b)),t=t,sweat=1,blink=B(t,fu+.08,fu+.62),up=14*(1-b)); q.head((-2,4*math.sin(t*3),4*math.sin(t*2)-6*b),(0,-.02,0)); q.face('sad','m',look=((-.55)*(1-b),-.2*(1-b)),t=t+.4,blink=B(t,.42,fu+.30),up=6); aim(cam,(-.35+.15*ez(u),-7.6+1.0*ez(u),1.75),(-.02,0,1.95),24)
    return f
