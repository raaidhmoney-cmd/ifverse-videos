# shots for voice lines 2-10.  T = seconds inside the shot, D = its length
D=float(os.environ.get('D','3'))
def sm(a_,b_): u=min(1,max(0,(T-a_)/(b_-a_))); return u*u*(3-2*u)
def lerp(x,y,k): return tuple(np.array(x,float)*(1-k)+np.array(y,float)*k)
K=sm(0,D); br=.012*math.sin(T*5.2); OVER=[]; F2=[]                                  # OVER: 2D items drawn after the render
def bl(*at_): return max([0]+[1-abs(T-a_)/.085 for a_ in at_])
def fire3(x,y,z,s_,pw=60):
    F2.append((Vector((x,y,z-.30*s_)),s_,len(F2)*1.7)); lamp((x,y-.6,z),(255,140,40),.3)[0].energy=pw
def man(shirt,pants,skin=(232,176,132),hair=(70,46,36),style='boy',capc=(52,60,80),capb=(200,200,210),**k):
    return Person(style=style,shirt=shirt,pants=pants,skin=skin,hair=hair,capc=capc,capb=capb,R=.35,**k)
def banner(txt,pos,size=.55,col=(214,40,44)):
    x,y,z=pos; wd=mat((150,96,54),0,rough=.6); w_=size*.62*len(txt)+.3
    box((x,y,z),(w_,.08,size*1.35),mat((250,246,232),0,rough=.6),bev=.06); [cyl((x+q*w_*.42,y+.02,0),(x+q*w_*.42,y+.02,z),.04,wd) for q in(-1,1)]
    text(txt,(x,y-.06,z-size*.02),size,mat(col,0,rough=.5),None,(90,0,0))
if NM=='sburn':                                    # "people keep trying to burn it": close on the goat's face, flames climbing
    town(); goat((.6,9.0,0),1.0,22)
    W_=mid((.6,9.0,0),1.0,22)
    for i,(dx,dz,a0) in enumerate(((-.3,-.9,0),(.9,-.8,.3),(-1.3,-.5,.7),(1.8,-.6,1.0))):
        g_=sm(a0,a0+.8)
        if g_>0: fire3(W_.x+dx,W_.y-1.45,W_.z+dz+.9*g_,.6+.8*g_,40)
    aim(cam,(-.6+.2*K,-1.6+1.4*K,2.2+.6*K),(-.9+.2*K,8.0,5.2+.5*K),34)
elif NM=='sbuild':                                 # 1966: the goat grows while two builders look up
    town(); g_=sm(.2,D*.82); goat((.5,11.0,0),.12+.93*g_,16)
    for i,(x,sh_,pt) in enumerate((((-1.45),(60,110,190),0),(1.55,(70,150,90),1))):
        p=man(sh_,(52,58,84),capc=(250,190,40),capb=(250,190,40)); stand(p,(x,.9,abs(math.sin(T*6+i))*.05*(g_>=1)),1.05,(34,-34)[i],arms=(((-.40,-.20,.30+.30*g_),),((.40,-.20,.30+.30*g_),)),lean=-4)
        p.head((-14*g_,0,(8,-8)[i]),(0,0,br)); p.face('happy' if g_>.75 else 'calm','e' if g_>.75 else 'm',look=((.4,-.5)[i],.5*g_),t=T,blink=bl(.8+i*.4,2.6),up=8*g_)
    banner('1966',(0,3.2,.55+.0),.62)
    aim(cam,(0,-4.6-.5*K,1.6+.5*K),(0,.6,2.25+.55*K),28)
elif NM=='sash':                                   # the first goat does not survive: charred frame, smoke of sparks
    town(); goat((.5,10.5,0),1.05,16,burnt=True)
    for i,(dx,dz) in enumerate(((-1.4,3.6),(.6,4.3),(2.0,3.9),(-.2,2.2),(1.4,1.2))):
        k_=1-sm(1.0+i*.25,D-.2)
        if k_>.04: fire3(.5+dx,9.3,dz,1.9*k_+.2,30)
    p=man((60,110,190),(52,58,84),capc=(250,190,40),capb=(250,190,40)); stand(p,(-1.15,.7,0),1.12,38,arms=(((-.36,-.06,-.05),),((.34,-.06,-.05),)),lean=5*sm(.6,1.6))
    p.head((10*sm(.6,1.6),0,-6),(0,0,br-.02*sm(.6,1.6))); p.face('sad','wavy',look=(.6,-.2),t=T,blink=bl(1.2,2.9))
    banner('NEW YEAR',(-.35,1.5,.35),.22,(52,60,120))
    aim(cam,(.3-.5*K,-4.2-1.0*K,1.7),(.1,.6,2.5),28)
elif NM=='sagain':                                 # "so they build another. and another."
    town()
    for i,(x,y,s_,a0) in enumerate((((-4.3),14.0,.62,-1.0),(3.9,13.5,.66,.55),(-.3,10.0,.80,1.05))):
        u=min(1,max(0,(T-a0)/.35)); pop=u*(1+.35*math.sin(u*math.pi))
        if pop>0: goat((x,y,0),s_*pop,(10,24,16)[i])
    aim(cam,(0,-5.2+.9*K,3.0),(0,1.0,2.55),30)
elif NM=='stour':                                  # 2001: a tourist with a lighter, sure that it is allowed
    town(); goat((1.3,8.6,0),.92,24)
    p=man((250,120,60),(70,120,170),skin=(244,190,150),hair=(196,140,70),capc=(40,150,140),capb=(250,246,232)); reach=sm(1.0,2.0)
    stand(p,(-.55+.30*reach,.55,0),1.14,62,arms=(((-.34,-.10,-.02),),(lerp((.30,-.34,.20),(.22,-.62,.34),reach),)),lean=-6*reach)
    p.head(lerp((-6,0,-30),(-2,0,4),sm(.7,1.4)),(0,0,br)); p.face('happy','smile' if T<2.2 else 'e',look=(.55,.1),t=T,blink=bl(.5,2.4),up=10)
    bpy.context.view_layer.update(); h=p.hands[1].o.matrix_world.translation
    box((h.x+.07,h.y-.05,h.z+.02),(.07,.05,.16),mat((200,208,220),0,rough=.25,metal=.6),bev=.012)
    if T>1.7: FIRE.append((Vector((h.x+.07,h.y-.08,h.z+.28)),Vector((h.x+.07,h.y-.08,h.z+.10)),.04)); lamp((h.x,h.y-.35,h.z+.3),(255,150,50),.15)[0].energy=14
    for i,(dx) in enumerate((0,.17)): box((-.62+.30*reach+dx-.1,.86,1.05),(.13,.1,.3),mat((200,60,60),0),bev=.03)
    banner('2001',(1.0,1.6,.45),.34)
    aim(cam,(-.1,-3.9+.5*K,1.55),(0,.6,1.95),29)
elif NM=='sjail':                                  # 18 days in jail
    sun((52,0,-28),.9,(255,214,180),.05); wl=mat((150,156,190),.12,2.5,rough=.9); box((0,3.2,3),(12,.2,9),wl); box((0,1,-.1),(12,8,.2),mat((110,108,140),.08,3,rough=.9))
    for j in range(6):
        for i in range(-4,5): box((i*1.1+(j%2)*.55,3.07,.4+j*.55),(1.04,.04,.50),mat((168,172,206),.14,3,rough=.9),bev=.03)
    n=int(min(18,1+17*sm(.2,D-.8)*1.0))
    ink_=mat((255,250,235),0,rough=.6)
    for k in range(n):
        g5=k//5; j=k%5; bx=-1.05+g5*.62; bz=3.35
        if j<4: beam((bx+j*.11,2.98,bz-.22),(bx+j*.11+.02,2.98,bz+.22),.035,ink_)
        else: beam((bx-.08,2.95,bz-.14),(bx+.41,2.95,bz+.16),.035,ink_)
    text('DAY %d'%n,(0,2.95,4.15),.46,mat((255,214,90),0,emit=.6),None,(90,0,0))
    p=man((250,130,50),(250,130,50),skin=(244,190,150),hair=(196,140,70),style='bald'); stand(p,(0,.9,0),1.16,0,arms=(((-.27,-.36,.34),),((.27,-.36,.34),)))
    p.head((6,4*math.sin(T*1.6),0),(0,0,br)); p.face('sad','wavy' if T>1 else 'm',look=(.0,-.1),t=T,blink=bl(.6,2.0,3.0))
    iron=mat((74,78,100),0,rough=.35,metal=.6)
    for x in np.arange(-2.4,2.45,.62): cyl((x+.13,.36,0),(x+.13,.36,3.0),.036,iron,7870)
    for z in(.12,2.95): cyl((-2.6,.36,z),(2.6,.36,z),.05,iron,7870)
    area((-1.4,-2.2,2.8),(0,.8,1.4),85,2.0); lamp((0,1.8,3.6),(255,220,170),.3)[0].energy=45
    aim(cam,(0,-3.4+.35*K,1.75),(0,.9,2.05),30)
elif NM=='ssanta':                                 # 2005: Santa and the gingerbread man, flaming arrow
    town(); goat((1.75,8.0,0),.86,20); lamps(-4.2,8)
    S_=santa(); bw=mat((140,86,44),0,rough=.5); rel=3.6
    aim(cam,(-.02,-4.45+.45*sm(0,rel),1.35),(-.02+.25*sm(rel,D),.3,2.18+.1*sm(rel,D)),29)
    KW=dict(lean=-5,pole=((-1,.4,.15),(.3,.2,-1))); PL=((-.58,.10,0),1.12,62); dr=sm(.6,2.2)
    stand(S_,*PL,arms=(((-.06,-.45,.66),),((.34,-.60,.70),)),**KW); bpy.context.view_layer.update(); M=S_.root.o.matrix_world.copy()
    D0=M@Vector((-.14,-.50,.53)); C=mid((1.75,8.0,0),.86,20); pd,pc=scr0(D0),scr0(C)
    for i in range(1,400):
        B=at(*(pd+(pc-pd)*(i/1000)),D0.y+.0006*i)
        if (B-D0).length>=.56: break
    d=(B-D0).normalized(); Dp=B.lerp(D0,.35+.65*dr) if T<rel else D0.lerp(B-d*.30,0)
    stand(S_,*PL,arms=((tuple(M.inverted()@Dp),),(tuple(M.inverted()@(B-d*.02)),)),**KW); cuffs(S_,(250,250,252))
    bpy.context.view_layer.update(); up=Vector((0,0,1)); up=(up-d*up.dot(d)).normalized(); c=B+d*.05; bend=.14+.10*(dr if T<rel else 0)
    lim=[c+up*(z*.60)-d*(bend*z*z) for z in [i/8 for i in range(-8,9)]]
    for a_,b_ in zip(lim,lim[1:]): cyl(a_,b_,.032,bw,7850); ball(b_,.032,bw,7850,sub=2)
    stg=mat((90,70,60),0); nock=Dp if T<rel else (lim[0]+lim[-1])/2; cyl(lim[0],nock,.008,stg,7851); cyl(lim[-1],nock,.008,stg,7851)
    if T<rel: arrow(B+d*.95,Dp-d*.06,1.0,power=26,fl=(.24,.09))
    else:
        u=min(1,(T-rel)/.55); tp=(B+d*.95).lerp(C+Vector((-.2,-1.3,0)),u); arrow(tp,tp-d*.9,1.0,power=30,fl=(.34,.10))
        if u>=1:
            for dx,dz,r0 in((0,0,0),(.8,-.2,.25),(-.7,.1,.45)):
                g_=sm(rel+.5+r0,rel+1.2+r0)
                if g_>0: fire3(C.x+dx-.2,C.y-1.4,C.z+dz+.7*g_,.5+1.0*g_,35)
    S_.head((-6,8,-26),(0,-.02,.01)); S_.face('angry' if T<rel+.5 else 'happy','smile' if T<rel+.5 else 'e',look=(.65,.45),t=T,blink=bl(.4,2.8))
    g=ginger(); ch=sm(rel+.6,rel+.9); hop=ch*abs(math.sin((T-rel)*7))*.14
    stand(g,(1.02,.30,hop),.90,-98,arms=((lerp((-.30,-.52,.82),(-.38,-.20,1.0),ch),),(lerp((.36,-.20,.20),(.38,-.20,1.0),ch),))); cuffs(g,(255,252,244))
    g.head((-12,-4,34),(0,-.02,.02),1.04); g.face('happy','e',look=(-.6,.4),t=T,up=12,blink=bl(1.5,3.3))
    banner('2005',(.25,2.6,.3),.30)
    area((-1.6,-4,3.2),(0,0,1.4),85,2.0)
elif NM=='smoney':                                 # 2010: money offered to a guard to walk away
    town(); goat((.2,11.5,0),1.0,14)
    th=man((60,56,72),(46,44,60),hair=(40,30,30),capc=(36,34,46),capb=(36,34,46)); off=sm(.5,1.4)
    stand(th,(-.85,.35,0),1.10,58,arms=(((-.34,-.10,-.02),),(lerp((.30,-.20,.05),(.20,-.62,.36),off),)),lean=-5*off)
    th.head((-3,0,6),(0,0,br)); th.face('happy','smile',look=(.65,.05),t=T,blink=bl(1.9),up=6*off)
    no=sm(1.9,2.3); g=guard(); stand(g,(.82,.35,0),1.12,-52,arms=(((-.36,-.06,-.04),),(lerp((.36,-.06,-.04),(.16,-.40,.40),no),)))
    g.head((0,0,-6+no*16*math.sin((T-1.9)*9)*(1-sm(2.9,3.3))),(0,0,br)); g.face('angry' if no>.5 else 'calm','m',look=(-.6,.0 if T<1.2 else -.25),t=T,blink=bl(.9,3.0))
    bpy.context.view_layer.update(); hh=g.hands[1].o; q_=Matrix(((-1,0,0),(0,-1,0),(0,0,1))).to_quaternion(); hh.rotation_euler=hh.rotation_euler.to_quaternion().slerp(q_,no).to_euler('XYZ'); bpy.context.view_layer.update(); h=th.hands[1].o.matrix_world.translation
    for k in range(5): box((h.x+.10+.012*k,h.y-.07-.004*k,h.z+.05+.028*k),(.30,.012,.15),mat((110,200,120),.08,6,rough=.6),rot=(0,math.radians(-14+7*k),0),bev=.004)
    text('$',(h.x+.14,h.y-.11,h.z+.13),.11,mat((30,110,60),0),None,(90,0,0))
    banner('2010',(0,3.6,.5),.42)
    aim(cam,(0,-4.0+.55*K,1.55),(0,.6,1.95),29)
elif NM=='sheli':                                  # the helicopter plan: it arrives, the goat stays, it leaves
    town(); goat((.3,11.0,0),.90,16)
    inn=sm(0,D*.38); out=sm(D*.66,D); hx=-9+9.3*inn+10*out; hz=7.5+.2*math.sin(T*3)-.5*sm(D*.38,D*.55)+1.4*out; hy=8.8
    bd=mat((64,70,92),0,rough=.35); gl=mat((150,210,245),0,rough=.1); dk=mat((34,34,48),0,rough=.5); n0=set(bpy.context.scene.collection.objects)
    H_=Rig(); H_.add(ball((0,0,0),1.0,bd,7880,(1.5,.9,.85),sub=5),ball((-.92,-.25,.05),.62,gl,7881,(1,.85,.9),sub=5),cyl((1.2,0,.15),(3.5,0,.45),.22,bd,7880,r2=.10),box((3.55,0,.75),(.12,.06,.75),mat((214,40,44),0),bev=.02))
    H_.add(cyl((0,0,.8),(0,0,1.15),.09,dk,7882)); rot=Rig(H_.o); [rot.add(box((math.cos(a)*1.35,math.sin(a)*1.35,0),(2.7,.22,.04),dk,rot=(0,0,a),bev=.01)) for a in(0,math.pi)]; rot.at((0,0,1.18),(0,0,(T*1130)%360))
    for q in(-1,1): H_.add(cyl((-.9,q*.55,-1.05),(.9,q*.55,-1.05),.06,dk,7883),cyl((-.5,q*.4,-.6),(-.5,q*.55,-1.05),.04,dk,7883),cyl((.5,q*.4,-.6),(.5,q*.55,-1.05),.04,dk,7883))
    tr=Rig(H_.o); tr.add(box((0,0,0),(.06,.05,.9),dk,bev=.01)); tr.at((3.55,-.14,.55),(0,(T*1500)%360,0))
    H_.at((hx,hy,hz),(0,4*math.sin(T*2)-6*out,0),1.3)
    sw=.3*math.sin(T*2.4)*(1-.4*inn); hk=Vector((hx+sw,hy-.6,hz-2.6-.3*sm(D*.38,D*.55)+.4*out)); rp=mat((120,90,60),0); cyl((hx,hy-.6,hz-1.0),hk,.06,rp,7884); torus_=Rig().at(tuple(hk)); torus_.add(torus(.34,.09,mat((200,208,220),0,metal=.5)))
    a=guard(); stand(a,(-1.0,.6,0),1.08,20,arms=((lerp((-.34,-.06,-.05),(-.42,-.20,.62),sm(D*.3,D*.42)),),(lerp((.34,-.06,-.05),(.30,-.25,.30),sm(D*.3,D*.42)),)))
    look_=(min(1,max(-1,hx/3)),.7); a.head((-18,0,min(30,max(-30,hx*7))),(0,0,br)); a.face('shock' if T<D*.75 else 'happy','o' if T<D*.75 else 'e',look=look_,t=T,sweat=1 if T<D*.7 else 0,blink=bl(2.2,4.4))
    aim(cam,(0,-5.0+.6*K,1.7),(0,1.0,3.35),27)
elif NM=='sguard':                                 # fences, cameras, guards
    town(); goat((.3,10.5,0),.98,14); wd=mat((150,156,176),0,rough=.35,metal=.5)
    for x in np.arange(-6,6.3,.42): cyl((x,4.6,0),(x,4.6,1.05),.028,wd,7860); ball((x,4.6,1.08),.045,wd,7860,sub=2)
    for z in(.32,.92): cyl((-6.2,4.6,z),(6.4,4.6,z),.032,wd,7860)
    dk=mat((44,44,66),0,rough=.5); wh=mat((240,242,248),0,rough=.4); cyl((2.05,2.6,0),(2.05,2.6,3.9),.07,dk,7861); C=Rig().at((1.90,2.45,3.95),(10,0,-58+40*K)); C.add(box((0,0,0),(.34,.62,.30),wh,bev=.07),cyl((0,-.30,0),(0,-.42,0),.11,dk,7862),ball((0,-.425,0),.07,mat((70,120,190),0,rough=.05),7863,(1,.5,1)),ball((.11,-.32,.10),.028,mat((255,40,30),0,emit=5 if int(T*4)%2 else .3),7864))
    a=guard(); stand(a,(-.60,.20,0),1.16,-38+46*sm(.9,1.6),arms=(((-.36,-.08,.02),),((.30,-.46,.50),)))
    b=guard(skin=(190,128,90),hair=(34,26,30)); stand(b,(.66,.55,0),1.08,42-70*sm(1.3,2.0),arms=(((-.34,-.06,0),),((.34,-.06,0),)))
    fl=mat((60,64,84),0,rough=.3); bpy.context.view_layer.update(); h=a.hands[1].o.matrix_world.translation; V_=Vector; dv=Matrix.Rotation(math.radians(46*sm(.9,1.6)),3,'Z')@V_((-1,-.2,.12)).normalized()
    cyl(h-dv*.08,h+dv*.28,.052,fl,7865); cyl(h+dv*.28,h+dv*.38,.085,fl,7865,r2=.095); ball(h+dv*.385,.072,mat((255,240,170),0,emit=4),7866,sub=3)
    a.head((2,3,-10+18*sm(.9,1.6)),(0,-.02,br)); a.face('angry','m',look=(-.6+1.1*sm(.9,1.6),.05),t=T,up=4,blink=bl(.5,1.9))
    b.head((0,-5,10-18*sm(1.3,2.0)),(0,-.02,br)); b.face('scared','wavy',look=(.65-1.2*sm(1.3,2.0),0),t=T,sweat=1,up=12,blink=bl(.8))
    area((-2,-4,3.2),(0,0,1.4),100,2.2)
    aim(cam,(-.5+1.0*K,-4.3,1.75),(0,.6,2.45),28)
elif NM=='sthirty':                                # it has still burned thirty times
    town(); goat((.3,10.5,0),.98,16,burnt=True)
    for dx,dz,s_ in((-1.3,3.4,1.5),(.8,4.0,1.9),(1.9,3.2,1.2),(0,1.6,1.1)): fire3(.3+dx,9.2,dz,s_*(.85+.15*math.sin(T*9+dx)),32)
    n=int(1+29*sm(.1,D*.62)); OVER.append(('big',str(n)))
    aim(cam,(0,-4.9+.8*K,1.8),(0,1.0,3.0),29)
elif NM=='stoday':                                 # this year's goat is still standing
    town(); goat((.5,10.5,0),1.02,16)
    g=guard(); stand(g,(-.85,.55,0),1.10,30-20*sm(1.6,2.2),arms=(((-.34,-.06,-.05),),(lerp((.34,-.06,-.05),(.30,-.34,.72),sm(.5,1.1)*(1-sm(1.6,2.1))),)))
    g.head((-8*(1-sm(1.6,2.2)),0,lerp((8,),(-6,),sm(1.6,2.2))[0]),(0,0,br)); g.face('happy' if T<1.9 else 'scared','smile' if T<1.9 else 'wavy',look=lerp((.6,.4),(0,0),sm(1.6,2.0)),t=T,blink=bl(.9,2.4),sweat=sm(2.0,2.6))
    u=sm(2.2,D)
    if u>0: tp=Vector((-6+4.6*u,6,4.4-.3*u)); arrow(tp,tp+Vector((-.9,0,.12)),1.1,power=40,fl=(.5,.13))
    aim(cam,(0,-5.0+1.0*K,1.6+.4*K),(.1,.8,2.5+.35*K),29)
