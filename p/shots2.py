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
    text(txt,(x,y-.06,z-size*.02),size,mat(col,0,rough=.5),None,(90,0,0)); SIGNS.append([(x+q*w_/2,y-.07,z+u*size*.66) for q in(-1,1) for u in(-1,1)])
if NM=='sburn':                                    # "people keep trying to burn it": close on the goat's face, flames climbing
    town(); goat((.6,9.0,0),1.0,22)
    W_=mid((.6,9.0,0),1.0,22)
    for i,(dx,dz,a0) in enumerate(((-.3,-.9,0),(.9,-.8,.3),(-1.3,-.5,.7),(1.8,-.6,1.0))):
        g_=sm(a0,a0+.8)
        if g_>0: fire3(W_.x+dx,W_.y-1.45,W_.z+dz+.9*g_,.6+.8*g_,40)
    aim(cam,(-.6+.2*K,-1.6+1.4*K,2.2+.6*K),(-.9+.2*K,8.0,5.2+.5*K),34)
elif NM=='sbuild':                                 # 1966: the goat grows while two builders look up
    town(); g_=sm(.2,D*.82); goat((.5,11.0,0),.12+.93*g_,16)
    k=sm(D*.66,D*.82); hop=abs(math.sin(T*9))*.10*k; up_=lambda u,v:lerp(u,v,k)
    A=man((60,110,190),(52,58,84),capc=(250,190,40),capb=(250,190,40))
    stand(A,(-1.45,.9,hop),1.08,34,arms=((up_((-.28,-.10,.08),(-.42,-.18,.82)),),(up_((.30,-.34,.62+.10*g_+.04*math.sin(T*8)),(.42,-.18,.82)),)),lean=-5-3*g_)
    A.head((-16*g_,0,8-16*k),(0,0,br)); A.face('happy' if k>.5 else 'calm','e' if k>.5 else 'o',look=(.5,.25+.45*g_),t=T,blink=bl(.8,2.6),up=10*g_)
    B=Person(style='curly',shirt=(70,150,90),pants=(150,110,70),hair=(34,26,30),skin=(196,136,96),R=.34,bodyh=.60,bodyw=.27,fx=dict(glasses=(60,60,80),mous=(40,28,28)))
    cl=.05+.09*abs(math.sin(T*12))
    stand(B,(1.55,.9,abs(math.sin(T*9+1.4))*.05*k),1.02,-34,arms=((up_((-.30,-.10,.06),(-cl,-.40,.46)),),(up_((.06,-.34,.56),(cl,-.40,.46)),)),lean=-3+7*k*math.sin(T*6))
    B.head((-12*g_+4*math.sin(T*3)*(1-k),7*math.sin(T*2.2),-8),(0,0,br)); B.face('shock' if (k<=.5 and g_>.3) else 'happy','o' if (k<=.5 and g_>.3) else 'smile',look=(-.5,.55*g_),t=T,blink=bl(1.6,3.1),up=8)
    banner('1966',(0,3.2,.55+.0),.62)
    aim(cam,(0,-4.6-.5*K,1.6+.5*K),(0,.6,2.25+.55*K),28)
elif NM=='sash':                                   # the first goat does not survive: charred frame, smoke of sparks
    town(); goat((.5,10.5,0),1.05,16,burnt=True)
    for i,loc in enumerate(((-1.5,-1.35,4.3),(.5,-1.35,5.0),(2.1,-1.2,4.4),(-1.9,-1.1,2.2),(1.85,-1.1,1.4))):
        k_=1-sm(1.0+i*.25,D-.2); q_=onto((.5,10.5,0),1.05,16,loc)
        if k_>.04: fire3(q_.x,q_.y,q_.z,(1.7,2.0,1.4,.9,.8)[i]*k_+.2,30)
    p=man((60,110,190),(52,58,84),capc=(250,190,40),capb=(250,190,40)); stand(p,(-1.15,.7,0),1.12,38,arms=(((-.36,-.06,-.05),),((.34,-.06,-.05),)),lean=5*sm(.6,1.6))
    p.head((10*sm(.6,1.6),0,-6),(0,0,br-.02*sm(.6,1.6))); p.face('sad','wavy',look=(.6,-.2),t=T,blink=bl(1.2,2.9))
    banner('NEW YEAR',(.42,.9,.42),.30,(52,60,120))
    aim(cam,(.3-.5*K,-4.2-1.0*K,1.7),(.1,.6,2.5),28)
elif NM=='sagain':                                 # "so they build another. and another."
    town()
    for i,(x,y,s_,a0) in enumerate((((-4.3),14.0,.62,-1.0),(3.9,13.5,.66,.55),(-.3,10.0,.80,1.05))):
        u=min(1,max(0,(T-a0)/.35)); pop=u*(1+.35*math.sin(u*math.pi))
        if pop>0: goat((x,y,0),s_*pop,(10,24,16)[i])
    aim(cam,(0,-5.2+.9*K,3.0),(0,1.0,2.55),30)
elif NM=='stour':                                  # 2001: a tourist with a lighter, sure that it is allowed
    town(); goat((1.3,8.6,0),.92,24)
    p=man((250,120,60),(70,120,170),skin=(244,190,150),hair=(196,140,70),capc=(40,150,140),capb=(250,246,232))
    wk=sm(0,1.0); reach=sm(1.0,1.9); oh=sm(2.45,2.8)
    stand(p,(-1.05+.50*wk+.30*reach-.22*oh,.55,.08*math.sin(math.pi*sm(2.45,2.85))),1.14,62,feet=walk(wk*9.4,.17,.09) if wk<1 else ((-.15,0,0),(.13,0,0)),arms=((lerp((-.34,-.10,-.02+.06*math.sin(T*9)*(1-wk)),(-.46,-.22,.52),oh),),(lerp((.30,-.34,.20),(.22,-.58,.34),reach),)),lean=-6*reach+14*oh)
    p.head(lerp((-6,0,-38),(-3,0,-22),sm(.8,1.5)),(0,0,br)); p.face('shock' if oh>.3 else 'happy','o' if oh>.3 else ('smile' if T<1.9 else 'e'),look=(.55,.1+.3*oh),t=T,blink=bl(.5,2.0),up=10+8*oh)
    bpy.context.view_layer.update(); h=p.hands[1].o.matrix_world.translation.copy(); p.hands[1].o.scale=(.001,)*3
    fw=Vector((.86,-.50,0)); c_=h+fw*.07
    box(tuple(c_+Vector((0,0,.02))),(.085,.085,.22),mat((60,130,230),0,rough=.25),bev=.02); box(tuple(c_+Vector((0,0,.15))),(.075,.07,.05),mat((205,212,224),0,rough=.25,metal=.6),bev=.008)
    grip(c_+Vector((0,0,-.005)),(0,0,1),-fw,.052,(244,190,150),7891)
    if T>1.6: FIRE.append((c_+Vector((0,0,.40)),c_+Vector((0,0,.19)),.052)); lamp((c_.x,c_.y-.35,c_.z+.3),(255,150,50),.15)[0].energy=16
    for i,loc in enumerate(((-.5,-1.35,3.9),(1.1,-1.35,4.6))):
        g_=sm(2.15+.25*i,3.0+.2*i)
        if g_>0: q_=onto((1.3,8.6,0),.92,24,loc); fire3(q_.x,q_.y,q_.z,(.5+.9*g_)*(1-.2*i),35)
    for i,(dx) in enumerate((0,.17)): box((-1.12+.50*wk+.30*reach-.22*oh+dx-.1,.86,1.05+.08*math.sin(math.pi*sm(2.45,2.85))),(.13,.1,.3),mat((200,60,60),0),bev=.03)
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
    p=man((250,130,50),(250,130,50),skin=(244,190,150),hair=(196,140,70),style='bald'); R_=p.R; hm=mat((196,140,70),0,rough=.7)
    p.neck.add(ball((0,R_*.20,R_*.10),R_*1.03,hm,None,(1.03,.96,1.0),sub=5))
    p.fk['fringe']=((196,140,70),'boy')
    sway=.035*math.sin(T*2.1); stand(p,(sway,.82,0),1.16,0,arms=((((-.52-sway)/1.16,-.33,.30),),(((.52-sway)/1.16,-.33,.30),)))
    p.head((5+5*sm(1.5,2.6),7*math.sin(T*1.7),4*math.sin(T*1.1)),(0,0,br)); p.face('sad','wavy' if T>1 else 'm',look=(.5*math.sin(T*1.3),-.15),t=T,blink=bl(.6,2.0,3.0))
    bpy.context.view_layer.update(); iron=mat((74,78,100),0,rough=.35,metal=.6)
    for i,sx in enumerate((-1,1)):
        z_=p.hands[i].o.matrix_world.translation.z; p.hands[i].o.scale=(.001,)*3
        grip((sx*.50,.36,z_),(0,0,1),(sx*.25,1,0) ,.040,(244,190,150),7892+i)
        for k in range(4): x=sx*(.50+.62*k); cyl((x,.36,0),(x,.36,3.0),.036,iron,7870)
    for z in(.12,2.95): cyl((-2.6,.36,z),(2.6,.36,z),.05,iron,7870)
    area((-1.4,-2.2,2.8),(0,.8,1.4),85,2.0); lamp((0,1.8,3.6),(255,220,170),.3)[0].energy=45
    aim(cam,(0,-3.4+.35*K,1.75),(0,.9,2.05),30)
elif NM=='ssanta':                                 # 2005: draw, aim close, release, follow the arrow, the straw catches
    town(); goat((1.75,8.0,0),.86,20); lamps(-4.2,8)
    S_=santa(); bw=mat((140,86,44),0,rough=.5); REL=3.2; HITT=4.15
    KW=dict(lean=-5,pole=((-1,.4,.15),(.3,.2,-1))); PL=((-.58,.10,0),1.12,62); dr=sm(.35,2.4)
    aim(cam,(-.02,-4.45+.55*sm(0,1.9),1.35),(-.02,.3,2.18),29)
    stand(S_,*PL,arms=(((-.06,-.45,.66),),((.34,-.60,.70),)),**KW); bpy.context.view_layer.update(); M=S_.root.o.matrix_world.copy()
    D0=M@Vector((-.14,-.50,.53)); C=mid((1.75,8.0,0),.86,20); pd,pc=scr0(D0),scr0(C)
    for i in range(1,400):
        B=at(*(pd+(pc-pd)*(i/1000)),D0.y+.0006*i)
        if (B-D0).length>=.56: break
    d=(B-D0).normalized(); trem=.008*math.sin(T*47)*sm(2.2,2.6) if T<REL else 0
    Dp=B.lerp(D0,.30+.80*dr)+Vector((0,0,trem)) if T<REL else D0.lerp(B-d*.30,0)+Vector((-.06,0,.06))*sm(REL,REL+.15)
    cheer=sm(HITT+.12,HITT+.45)
    stand(S_,*PL,arms=((tuple(M.inverted()@Dp),),(tuple(M.inverted()@(B-d*.02)),)),**KW); cuffs(S_,(250,250,252))
    bpy.context.view_layer.update(); up=Vector((0,0,1)); up=(up-d*up.dot(d)).normalized(); c=B+d*.05
    bend=.14+.14*dr if T<REL else .14+.05*math.sin((T-REL)*60)*math.exp(-(T-REL)*9)
    lim=[c+up*(z*.60)-d*(bend*z*z) for z in [i/8 for i in range(-8,9)]]
    for a_,b_ in zip(lim,lim[1:]): cyl(a_,b_,.032,bw,7850); ball(b_,.032,bw,7850,sub=2)
    stg=mat((90,70,60),0); nock=Dp if T<REL else (lim[0]+lim[-1])/2; cyl(lim[0],nock,.008,stg,7851); cyl(lim[-1],nock,.008,stg,7851)
    Q1=C+Vector((-.2,-1.3,.1)); P0=B+d*.95
    def path(u): return P0.lerp(Q1,u)+Vector((0,0,.55*math.sin(math.pi*u)))
    grow=sm(.2,.9)
    if T<REL:
        if T>.2: arrow(B+d*.95,Dp-d*.06,1.0,power=16+14*grow,fl=(.10+.20*grow,.05+.055*grow))
        else: arrow(B+d*.95,Dp-d*.06,1.0,fire=False)
    S_.head((-6,8,-26),(0,-.02,.01))
    S_.face('angry' if T<HITT else 'happy','smile' if T<HITT else 'e',look=(.65,.45),t=T,blink=bl(.5,1.4) if T<REL else 0)
    g=ginger(); ch=sm(HITT,HITT+.25); hop=ch*abs(math.sin((T-HITT)*9))*.16; urge=sm(1.9,2.3)*(1-ch)
    stand(g,(1.02,.30,hop+urge*abs(math.sin(T*8))*.05),.90,-98,arms=((lerp((-.30,-.52,.82),(-.05-.14*abs(math.sin(T*11)),-.50,.46),max(ch,urge)),),(lerp((.36,-.20,.20),(.05+.14*abs(math.sin(T*11)),-.50,.46),max(ch,urge)),))); cuffs(g,(255,252,244))
    g.head((-12,-4,34),(0,-.02,.02),1.04); g.face('happy','e',look=(-.6,.4),t=T,up=12,blink=bl(1.0,2.8))
    banner('2005',(.22,2.3,.42),.44)
    bpy.context.view_layer.update()
    if 1.9<=T<REL:                                    # close on Santa's eye line and the burning tip
        H_=S_.neck.o.matrix_world.translation.copy(); k_=sm(1.9,REL); mx=H_.lerp(B+d*.95,.55)
        aim(cam,tuple(mx+Vector((.10+.10*k_,-4.0+.45*k_,-.05))),tuple(mx+Vector((0,0,.02))),48)
    if T>=REL:                                        # ride behind the arrow to the goat
        x_=min(1,(T-REL)/(HITT-REL)); u=x_**1.15; tp=path(u); tg=(path(min(1,u+.02))-path(max(0,u-.02))).normalized()
        arrow(tp,tp-tg*.95,1.35 if u<1 else 1.0,power=34,fl=(.55,.15) if u<1 else (.30,.10))
        end=Q1+Vector((-.25,-4.3,.15)); w_=sm(REL,HITT)
        cpos=(tp+Vector((-.45,-2.7,.30))).lerp(end,w_**2); look_=(tp+tg*.25).lerp(C+Vector((0,-.6,.15)),sm(REL+.35,HITT))
        push=sm(HITT,D); cpos=cpos.lerp(cpos.lerp(look_,.18),push)
        aim(cam,tuple(cpos),tuple(look_),36)
        if u>=1:
            bpy.context.view_layer.update(); HIT=(scr0(Q1),(T-HITT)*2.0); FK=1.9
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
    for loc,s_ in(((-1.5,-1.35,4.2),1.5),((.6,-1.35,5.0),1.9),((2.0,-1.2,4.2),1.2),((-1.9,-1.1,2.0),.85)):
        q_=onto((.3,10.5,0),.98,16,loc); fire3(q_.x,q_.y,q_.z,s_*(.85+.15*math.sin(T*9+loc[0])),32)
    n=int(1+29*sm(.1,D*.62)); OVER.append(('big',str(n)))
    aim(cam,(0,-4.9+.8*K,1.8),(0,1.0,3.0),29)
elif NM=='stoday':                                 # this year's goat is still standing
    town(); goat((.5,10.5,0),1.02,16)
    g=guard(); stand(g,(-.85,.55,0),1.10,30-20*sm(1.6,2.2),arms=(((-.34,-.06,-.05),),(lerp((.34,-.06,-.05),(.30,-.34,.72),sm(.5,1.1)*(1-sm(1.6,2.1))),)))
    g.head((-8*(1-sm(1.6,2.2)),0,lerp((8,),(-6,),sm(1.6,2.2))[0]),(0,0,br)); g.face('happy' if T<1.9 else 'scared','smile' if T<1.9 else 'wavy',look=lerp((.6,.4),(0,0),sm(1.6,2.0)),t=T,blink=bl(.9,2.4),sweat=sm(2.0,2.6))
    u=sm(2.2,D)
    if u>0: tp=Vector((-6+4.6*u,6,4.4-.3*u)); arrow(tp,tp+Vector((-.9,0,.12)),1.1,power=40,fl=(.5,.13))
    aim(cam,(0,-5.0+1.0*K,1.6+.4*K),(.1,.8,2.5+.35*K),29)
