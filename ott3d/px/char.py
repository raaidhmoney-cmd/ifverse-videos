from cap import *
GOLD=None
def captain_head(rn,expr='smile',blink=0.,mo=(.23,.095,.028),brow=0.,look=0.):
    H=empty(); head(par=H,mouth=mo,up=34,lo=34,brow=(0,0),blink=blink,look=(look,0)); teeth(H,mo[0],mo[1],mo[2]); wh=M((240,238,234),rough=.55,sss=.1,spec=.4)
    for s in(-1,1):
        bushy([(s*.015,-1.00,-.305),(s*.16,-1.04,-.325),(s*.34,-.97,-.385),(s*.52,-.83,-.375),(s*.65,-.70,-.25)],[.064,.095,.092,.056,.012],520,wh,H,rn,fuzz=.12)
        bushy([(s*.11,-.98,.44+brow*.7),(s*.29,-.99,.51+brow),(s*.47,-.89,.49+brow*.8),(s*.63,-.70,.39+brow*.4)],[.040,.062,.050,.010],260,wh,H,rn,r=.0072,ln=(.3,.5))
        P=[(s*.86,-.12,.58),(s*.905,-.10,.30),(s*.88,-.10,.02)]; bushy(P,[.10,.085,.02],200,wh,H,rn,fuzz=.1)
    cap(H,z0=.635); return H
def body(rn):
    E=empty(); shirt=M((244,247,252),rough=.72,sheen=.4,bump=('weave',30,.10)); navy=M((26,36,84),rough=.62,sheen=.4,bump=('weave',44,.2)); gold=M((255,190,60),rough=.24,metal=1.); black=M((18,18,26),rough=.45,coat=.3)
    g=D.G((-1.75,-.95,-4.1),(1.75,1.15,-1.15),.018); x,y,z=g.x,g.y,g.z
    d=D.ell(g,(0,.15,-2.45),(1.10,.66,1.10)); d=U(d,D.cap(g,(-.82,.17,-1.92),(.82,.17,-1.92),.43),.40); d=U(d,D.ell(g,(0,.15,-3.35),(.95,.62,.95)),.40); d=U(d,D.cap(g,(0,.14,-1.75),(0,.13,-1.30),.43,.40),.20)
    fold=.010*(np.sin(z*13+x*5)*np.exp(-((np.abs(x)-.55)/.22)**2)*np.exp(-((z+3.0)/.5)**2)); d=d+fold
    v,f=g.mesh(d); obj('torso',v,f,shirt,None,E)
    front=np.maximum(y-.1,-9); X=np.abs(x)
    def piece(q,t,m,name,base=d):
        k=I(D.patch(base,q,t,.012),y-.0,.01); v,f=g.mesh(k); obj(name,v,f,m,None,E)
    piece(I(np.abs(x)-.085,I(z+1.75,-(z+4.0))),.028,shirt,'placket')
    tie=D.poly(x,z,[(-.10,-1.60),(.10,-1.60),(.14,-1.74),(.075,-1.84),(.20,-3.05),(0,-3.27),(-.20,-3.05),(-.075,-1.84),(-.14,-1.74)]); piece(tie,.07,navy,'tie')
    piece(D.poly(x,z,[(-.10,-1.60),(.10,-1.60),(.14,-1.74),(.075,-1.84),(-.075,-1.84),(-.14,-1.74)]),.11,navy,'knot')
    piece(I(np.abs(z+2.60)-.024,np.abs(x)-.155),.10,gold,'clip')
    collar=D.poly(X,z,[(.085,-1.62),(.13,-1.36),(.44,-1.30),(.66,-1.50),(.36,-1.98)]); piece(collar,.085,shirt,'collar')
    piece(np.abs(collar+.035)-.006,.096,M((205,212,228),rough=.7),'stitch')
    pk=D.poly(X,z,[(.30,-2.36),(.80,-2.36),(.80,-2.82),(.55,-2.90),(.30,-2.82)]); piece(pk,.030,shirt,'pocket'); piece(np.abs(pk+.03)-.005,.038,M((205,212,228),rough=.7),'pkst')
    piece(D.poly(X,z,[(.28,-2.22),(.82,-2.22),(.82,-2.38),(.55,-2.47),(.28,-2.38)]),.062,shirt,'flap')
    def surf(px_,pz):
        i=int(round((px_-g.lo[0])/g.h)); k=int(round((pz-g.lo[2])/g.h)); col=np.broadcast_to(d,(g.x.shape[0],g.y.shape[1],g.z.shape[2]))[i,:,k]; j=int(np.argmax(col<0)); return float(g.y[0,j,0])
    for s in(-1,1): ball_((s*.55,surf(s*.55,-2.34)-.075,-2.34),.045,gold,E,(1,.5,1))
    for zz in(): ball_((0,surf(0,zz)-(.085 if zz>-3.2 else .04),zz),.038,M((235,235,240),rough=.3,coat=.6),E,(1,.5,1))
    # pilot wings over the pocket
    w_=D.poly(X*1.0,z,[(.30,-2.03),(.34,-1.99),(.52,-2.01),(.56,-2.05),(.52,-2.09),(.34,-2.11),(.30,-2.07)])
    piece(D.poly(x,z,[(-.86,-2.00),(-.66,-2.05),(-.56,-1.98),(-.46,-2.05),(-.26,-2.00),(-.34,-2.09),(-.48,-2.12),(-.56,-2.16),(-.64,-2.12),(-.78,-2.09)]),.05,gold,'pin')
    # epaulettes with four stripes
    for s in(-1,1):
        ge=D.G((s*.82-.55,-.45,-1.75),(s*.82+.55,.7,-1.20),.012); rot=D.eul(0,s*17,0); c=(s*.80,.05,-1.475)
        base=D.rbox(ge,c,(.33,.36,.045),.035,rot); v,f=ge.mesh(base); obj('epa',v,f,black,None,E)
        xr=rot[0][0]*(ge.x-c[0])+rot[1][0]*(ge.y-c[1])+rot[2][0]*(ge.z-c[2])
        for q in range(4):
            bar=I(D.rbox(ge,c,(.335,.368,.053),.035,rot),np.abs(xr-s*(-.20+.13*q))-.033,.008); v,f=ge.mesh(bar); obj('bar',v,f,gold,None,E)
    return E
def arm_and_hand(E,s,G0,rn,grip=1.):
    """s side, G0 centre of the yoke grip that the hand holds"""
    shirt=M((244,247,252),rough=.72,sheen=.4,bump=('weave',30,.10)); navy=M((26,36,84),rough=.62,sheen=.4); gold=M((255,190,60),rough=.24,metal=1.)
    skin=M((244,188,150),rough=.48,sss=.3,srad=(1,.32,.16),sscale=.08,bump=('noise',34,.12),var=.04)
    gx,gy,gz=G0; O=np.array(G0,float)
    wr=np.array((gx+s*.34,gy+.20,gz-.06)); el=np.array((s*1.42,-.15,-2.95)); sh=np.array((s*1.00,.15,-1.92))
    g=D.G(np.minimum(np.minimum(wr,el),sh)-.45,np.maximum(np.maximum(wr,el),sh)+.45,.018)
    a,ta=D.cap(g,tuple(sh),tuple(el),.34,.27,True); b,tb=D.cap(g,tuple(el),tuple(wr),.265,.17,True)
    a=a+.014*np.sin(ta*34)*smooth(.6,.95,ta); b=b+.014*np.sin(tb*30)*(1-smooth(.05,.5,tb)); d=U(a,b,.10); v,f=g.mesh(d); obj('sleeve',v,f,shirt,None,E)
    dirw=(wr-el)/np.linalg.norm(wr-el); c0=wr-dirw*.14; c1=wr+dirw*.02
    g2=D.G(wr-.45,wr+.45,.01); v,f=g2.mesh(D.cap(g2,tuple(c0),tuple(c1),.20,.19)); obj('cuff',v,f,shirt,None,E); v,f=g2.mesh(D.cap(g2,tuple(c1-dirw*.045),tuple(c1-dirw*.015),.203,.203)); obj('cuffline',v,f,M((200,208,228),rough=.6),None,E)
    # the hand: palm on the outer side, four fingers curl round the front of the grip
    h=D.G(O-.62,O+.62,.008); R0=.118
    def pt(phi,r,z):
        if phi>5: r=r+(1-grip)*.20*min(1,(phi-5)/120); phi=5+(phi-5)*(.22+.78*grip)
        p=math.radians(phi); return (gx+s*r*math.cos(p),gy-r*math.sin(p),z)
    d=D.chain(h,[tuple(wr+dirw*.0),pt(-18,.21,gz)],[.135,.15],.05)
    d=U(d,D.chain(h,[pt(-12,.20,gz+.17),pt(8,.20,gz+.15),pt(28,.195,gz+.13)],[.10,.10,.08],.05),.08)
    d=U(d,D.chain(h,[pt(-12,.20,gz-.15),pt(8,.20,gz-.14),pt(28,.195,gz-.12)],[.10,.095,.07],.05),.08)
    fingers=None; nails=[]
    for j,(dz,rad,end) in enumerate(((.183,.064,168),(.062,.068,182),(-.062,.065,176),(-.175,.055,160))):
        z=gz+dz; rr=R0+rad*.92
        fk=D.chain(h,[pt(5,rr+.035,z),pt(48,rr+.014,z+.004),pt(98,rr+.006,z),pt(142,rr,z-.004),pt(end,rr-.004,z-.008)],[rad*1.08,rad,rad*1.04,rad*.90,rad*.80],.012)
        for ph in(52,102): fk=S(fk,D.chain(h,[pt(ph,rr+rad*1.28,z-rad*.6),pt(ph,rr+rad*1.34,z+rad*.6)],[.006,.006]),.014)
        fingers=fk if fingers is None else U(fingers,fk,.004)
    d=U(d,fingers,.035)
    th=D.chain(h,[pt(-25,.24,gz+.14),pt(-55,.215,gz+.27),pt(-115,.17,gz+.33),pt(-165,.15,gz+.31)],[.11,.085,.070,.058],.02); d=U(d,th,.045)
    v,f=h.mesh(d); obj('hand',v,f,skin,None,E)
