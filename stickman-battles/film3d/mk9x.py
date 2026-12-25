s=open("video9k.py").read().replace("/3.3))**2.2","/3.3))**6")
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
R("import duel9k as U9;","U9=__import__({'K':'duel9k','M':'duel9m'}.get(SHN[0],'duel9')) if SHN!='I0' else __import__('duel9');")
R("open('duel9k.pkl','rb')","open({'K':'duel9k.pkl','M':'duel9m.pkl'}.get(SHN[0],'duel9i.pkl' if SHN=='I0' else 'duel9.pkl'),'rb')")
R("'K6':300}","'K6':400,'M1':330,'M2':620,'M3':700,'M4':690,'M5':600,'I0':160}")
R("wave=(1,198,'hand'),final=(0,214.5,'hip'))","wave=(1,198,'hand'),final=(0,214.5,'hip'))\nif SHN[0]=='M': HP.update(miss=(0,312.6,'hd'),melt2=(0,317.6,'back'),quake=(0,331,'back'),slash=(1,350.2,'hand'),clang=(0,356,'wN'),gut=(1,363.6,'hip'),erupt=(0,377.6,'hip'),skid=(0,388,'aF'))")
R("RR=lambda s_:","if SHN[0]=='M': HPOS['quake'].z=.03; HPOS['erupt'].z=.1; HPOS['skid'].z=.03; HPOS['clang']=WP(0,356,'wN',40)+Vector((.02,-.05,-.12)); HPOS['gut']+=Vector((-.12,-.04,.26))\nRR=lambda s_:")
R("for d in (row if t<214.5 else row[1:]):","for d in (row if t<214.5 or t>=300 else row[1:]):")
R("if 66.6<=t<138:\n        g=min(1,(t-66.6)/11.)","if 66.6<=t<138 or t>=300:\n        g=min(1,(t-66.6)/11.)")
R("if t>=147:\n","if 147<=t<300:\n"); R("if t>=186:\n        g=","if 186<=t<300:\n        g="); R("if t>=197:\n","if 197<=t<300:\n"); R("if t>=214.5:\n        g=","if 214.5<=t<300:\n        g="); R("if t>=214.5: LX_","if 214.5<=t<300: LX_"); R("66<t<138 else (24 if t<24 else 12)","66<t<138 or t>300 else (24 if t<24 else 12)"); R("if t<138 and t>66 else WP(1,t,'hand')","if t<138 and t>66 or t>300 else WP(1,t,'hand')"); R("hot_=ip(t,[150,161,176,186,198,206],[1,.25,.25,.6,.6,0])","hot_=1. if t>=300 else ip(t,[150,161,176,186,198,206],[1,.25,.25,.6,.6,0])")
R("wave=.025,final=.12)","wave=.025,final=.12,miss=.02,melt2=.035,quake=.11,slash=.02,clang=.06,gut=.06,erupt=.07,skid=.02)")
# ---- a real sword of ice
R("def clear():","""def sword(base,ax,side,Ln,wd,th,seed=1,grip=True,mat='ibl'):
    ax=Vector(ax).normalized(); side=Vector(side); side=(side-ax*side.dot(ax)).normalized(); nn=ax.cross(side); base=Vector(base); V=[]; F=[]; q=random.Random(seed); N=16
    if Ln<.05: return
    for i in range(N+1):
        u=i/N; w_=wd*(1-.18*u) if u<.84 else wd*(1-.18*.84)*max(.015,(1-(u-.84)/.16))**.8; h_=th*(1-.35*u)*(1 if u<.84 else max(.05,(1-(u-.84)/.16))); j1,j2=(q.uniform(-.09,.05),q.uniform(-.09,.05)) if 0<i<N else (0,0); p=base+ax*Ln*u
        for a_,b_ in((1+j1,0),(.42,1),(-.42,1),(-1-j2,0),(-.42,-1),(.42,-1)): V.append(p+side*wd*0+side*w_*a_+nn*h_*b_)
    for i in range(N):
        for j in range(6): k=(j+1)%6; F.append((i*6+j,i*6+k,(i+1)*6+k,(i+1)*6+j))
    F+= [tuple(range(6))[::-1],tuple(N*6+j for j in range(6))]
    ACT.append(meshob(V,F,M[mat]))
    if not grip: return
    I2=Ice(); g=wd/.06
    for s_ in(1,-1): I2.add(base-ax*.01*g+side*s_*.02*g,(side*s_+ax*.28),.022*g,.20*g); I2.add(base-ax*.0*g+side*s_*.07*g,(side*s_*.6+ax*1.),.014*g,.10*g)
    I2.add(base+ax*.03*g,-ax,.020*g,.30*g); I2.add(base-ax*.22*g,-ax,.034*g,.085*g); I2.add(base-ax*.02*g,ax,.05*g,.22*g)
    I2.done(M['ic'])
FIRE=None
def firemat():
    global FIRE
    if FIRE: return FIRE
    m=bpy.data.materials.new('tongue'); m.use_nodes=True; n=m.node_tree.nodes; n.clear(); e=n.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.22,.02,1); e.inputs[1].default_value=4.2; o=n.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0],o.inputs[0]); FIRE=m; return m
def clear():""")
# great sword: replace the icicle
a=s.index("            S_.add((XA9,0,tipz+3.5)"); b=s.index("            for i in range(12): q=RR(800+i)"); s=s[:a]+"            top=Vector((XA9,0,tipz+3.3)); g2=min(1,g*1.02); sword(top,(0,0,-1),(1,0,0),3.3*g2,.30*g**.6,.075*g**.6,5)\n"+s[b:]
R("p=(XA9+q.choice","p=(XA9+q.choice") if "p=(XA9+q.choice" in s else 0
R("S_.add((XA9+q.choice((-1,1))*.26*(1-u_*.8)*g,0,tipz+3.45-3.0*u_*g),(q.choice((-1,1))*1.,q.uniform(-.3,.3),q.uniform(.2,.9)),.05*g,q.uniform(.16,.42)*g)","S_.add((XA9+q.choice((-1,1))*.05*g,q.choice((-1,1))*.05,tipz+3.1-.6*u_*g),(q.gauss(0,1),q.gauss(0,1),q.uniform(-1.,-.3)),.035*g,q.uniform(.12,.34)*g)")
# frozen shells: more of him, and the ice climbs over his face
a=s.index("        prt=[('aN','kN'"); b=s.index("    if 214.5<=t<300:\n        g="); s=s[:a]+"""        SHM=os.environ.get('SHM','ic'); hC=WP(0,t,'hd')
        prt=[('aN','aN',.125,.125,201,28,28),('aF','aF',.125,.125,201.4,-28,-28),('aN','kN',.095,.115,201,28,24),('aF','kF',.095,.115,201.4,-28,-24),('kN','kN',.135,.135,202.2,24,24),('kF','kF',.135,.135,202.4,-24,-24),('kN','hip',.115,.150,202.6,20,8),('kF','hip',.115,.150,202.8,-20,-8),('hip','hip',.215,.215,203.4,0,0),('hip','ch',.195,.205,203.8,0,0),('ch','sh',.205,.19,204.4,0,0),('sh','sh',.215,.215,204.7,40,40),('sh','sh',.215,.215,204.8,-40,-40),('sh','eN',.125,.105,204.8,36,40),('sh','eF',.125,.105,204.9,-36,-40),('eN','wN',.110,.105,205.4,42,34),('eF','wF',.110,.105,205.5,-40,-22),('wN','wN',.115,.115,205.9,34,34),('wF','wF',.115,.115,205.9,-22,-22)]
        for j_,(a,b,r1,r2,ts,z1,z2) in enumerate(prt):
            k=max(0,min(1,(t-ts)/1.3))
            if k<=0: continue
            p1,p2=WP(0,t,a,z1),WP(0,t,b,z2); p2=p1.lerp(p2,k) if a!=b else p1+Vector((.005,0,0)); kr=.55+.45*k if a==b else 1; V,Fc=capsule(np.array(p1),np.array(p2),r1*kr,r2*kr,24,8); cc=(p1+p2)/2; V=[Vector(v)+(Vector(v)-cc).normalized()*noise.noise(Vector(v)*11+Vector((j_,0,0)))*.026 for v in V]; ACT.append(meshob(V,Fc,M[SHM]))
            for i in range(5): q=RR(1100+j_*20+i); c0=p1.lerp(p2,q.random()); d_=Vector((q.gauss(0,1),q.gauss(0,1)-.2,q.gauss(0,.8)+.4)).normalized(); L=q.uniform(.06,.20)*k; I_.add(c0+d_*r1*.8,d_,L*.19,L)
        kh=(t-205.8)/3.7
        if kh>0:
            zc=hC.z-.30+.62*min(1.1,kh); V,Fc=capsule(np.array(hC),np.array(hC+Vector((.002,0,0))),.262,.262,64,26); W2=[]
            for v in V:
                v=Vector(v); d_=(v-hC); e_=(zc+.07*noise.noise(v*9)+.05*noise.noise(v*23)-v.z)/.03; e_=max(0,min(1,e_)); W2.append(hC+d_*(.80+.20*e_)+d_.normalized()*noise.noise(v*14)*.012*e_)
            ACT.append(meshob(W2,Fc,M[SHM]))
            for i in range(26):
                q=RR(1700+i); d_=Vector((q.gauss(0,1),q.gauss(0,1)-.35,q.gauss(0,1))).normalized(); zz=hC.z+d_.z*.25; k=max(0,min(1,(zc-zz)/.10)); L=q.uniform(.05,.17)*k; I_.add(hC+d_*.24,d_+Vector((0,0,.3)),L*.2,L)
"""+s[b:]
# a much bigger end
R("for i in range(300):\n            q=RR(1400+i)","for i in range(560):\n            q=RR(1400+i)"); R("sp=abs(q.gauss(0,1))*.10+.03; dv=","sp=abs(q.gauss(0,1))*.155+.035; dv="); R("if p.y<-2.6: continue\n            L=q.uniform(.04,.24)","if p.y<-3.0: continue\n            L=q.uniform(.07,.52)*(1 if i%6==0 else .66)")
R("for i in range(46): q=RR(1800+i); a=6.283*i/46+q.uniform(-.1,.1); rr=.35+q.uniform(0,.75)","for i in range(84): q=RR(1800+i); a=6.283*i/84+q.uniform(-.1,.1); rr=.40+q.uniform(0,1.15)"); R("L=q.uniform(.35,1.05)*(1.15-.4*rr)","L=q.uniform(.40,1.35)*(1.25-.45*rr)*(.5 if math.sin(a)<-.5 else 1)")
# ---- segment M
R("    # ---- the great sword\n","""    # ---- the second exchange
    if t>=300:
        for n_,(tr,tm_,key,tgt) in enumerate(((306.2,3.0,'back',Vector((WX(262),-.46,1.75))),(311.2,1.9,'hand',Vector((WX(395),-.16,1.40))),(316.6,1.0,'back',HPOS['melt2']))):
            if tr-3.4<t<tr+3.9:
                h0=WP(1,tr,key); hv=(tgt-h0)
                if t<tr: g=sm(min(1,(t-tr+3.4)/2.0)); p=WP(1,t,key)+Vector((0,-.03,.05)); d_=(hv.normalized()+Vector((0,0,.10*max(0,min(1,(tr-t)/2))))).normalized(); Ls=1.55*g
                else: p=h0+hv*((t-tr)/tm_); d_=hv.normalized(); Ls=1.55; g=1
                if n_==2 and t>317.6: continue
                if t>=tr or g>.05:
                    I_.add(p-d_*Ls*.45,d_,.085*g,Ls); sd=Vector((0,1,0)); up_=d_.cross(sd)
                    for i in range(9): q=RR(2000+n_*20+i); a=q.uniform(0,6.283); L=q.uniform(.16,.44)*g; o_=(sd*math.cos(a)+up_*math.sin(a)); I_.add(p+d_*q.uniform(-.40,.18)*g+o_*.02,d_*1.1+o_*.55,L*.16,L)
                    if t>=tr:
                        for i in range(16): q=RR(2100+n_*20+i); I_.add(p-d_*q.uniform(.5,1.9)+Vector((0,q.gauss(0,.07),q.gauss(0,.07))),(math.sin(i+t),math.cos(i*2+t),.3),.02,q.uniform(.03,.10))
        if 317.6<=t<325:
            for i in range(80): q=RR(2300+i); a,b=q.uniform(-1.5,1.5),q.uniform(-1.2,1.2); sp=q.uniform(.02,.12); g=t-317.6; k=(1-math.exp(-g*.35))/.35; p=HPOS['melt2']+Vector((math.cos(a)*sp*k,math.sin(b)*sp*k*.8,math.sin(a)*sp*k-.0045*g*g)); L=q.uniform(.04,.18); p.z>0 and I_.add(p,(math.sin(g*q.uniform(.2,.8)+i),math.cos(g*.5+i),q.gauss(0,1)),L*.28,L)
        # his fist breaks the floor: cracks full of fire, a ring that runs outward, stones in the air
        if 331<=t<372:
            g=t-331; q0=HPOS['quake']; cool=max(0,1-(g-9)/26); k=1-math.exp(-g/1.6); V=[]; F_=[]
            for i in range(26):
                q=RR(2400+i); a=6.283*i/26+q.uniform(-.1,.1); R_=q.uniform(.8,2.3)*k; p=Vector((q0.x,q0.y,0)); w_=q.uniform(.022,.050)*(cool**.6); n_=7
                for j in range(n_):
                    u1=j/n_; a+=q.uniform(-.30,.30); p2=p+Vector((math.cos(a),math.sin(a),0))*R_/n_; sd=Vector((-math.sin(a),math.cos(a),0)); w1,w2=w_*(1-u1),w_*(1-u1-1/n_); b_=len(V); V+=[p+sd*w1+Vector((0,0,.014)),p-sd*w1+Vector((0,0,.014)),p2-sd*w2+Vector((0,0,.014)),p2+sd*w2+Vector((0,0,.014))]; F_.append((b_,b_+1,b_+2,b_+3)); p=p2
            if cool>.03: ACT.append(meshob(V,F_,firemat()))
            St=Ice(); kk=(1-math.exp(-g*.12))/.12
            for i in range(110):
                q=RR(2500+i); a=q.uniform(0,6.283); sp=q.uniform(.03,.13); vz=q.uniform(.05,.21); z=vz*g-.0085*g*g; x_,y_=q0.x+math.cos(a)*(.2+sp*kk),q0.y+math.sin(a)*(.2+sp*kk)*.9
                if z<=0 or y_<-2.2: continue
                L=q.uniform(.04,.22); St.add((x_,y_,z),(math.sin(g*q.uniform(.1,.4)+i),math.cos(g*.2+i),q.gauss(0,1)),L*.62,L)
            for i in range(30):
                q=RR(2700+i); a=6.283*i/30+q.uniform(-.1,.1); rr=q.uniform(.40,.72); kz=min(1,g/1.0)*max(0,1-(g-7)/5); L=q.uniform(.16,.46)*kz*(.55 if math.sin(a)<-.4 else 1); L>.02 and St.add((q0.x+rr*math.cos(a),q0.y+rr*math.sin(a),-.05),(math.cos(a)*1.1,math.sin(a)*1.1,.8),L*.42,L)
            St.done(CRAG)
            if g<13:
                Rr=4.2*(1-math.exp(-g/4.2)); amp=min(1,g/.8)*max(0,1-(g-5)/8); V=[]; n_=96
                for i in range(n_): a=6.2832*i/n_; e_=.05*noise.noise((math.cos(a)*4,math.sin(a)*4,t*.3)); V+=[(q0.x+math.cos(a)*(Rr+e_),q0.y+math.sin(a)*(Rr+e_)*.9,.016),(q0.x+math.cos(a)*(Rr+e_-.11*amp),q0.y+math.sin(a)*(Rr+e_-.11*amp)*.9,.016)]
                if amp>.03: ACT.append(meshob(V,[(2*i,2*((i+1)%n_),2*((i+1)%n_)+1,2*i+1) for i in range(n_)],firemat()))
        # the ice blade
        if 339.6<t<363.6:
            g=sm(min(1,(t-339.6)/5.2)); fb=UP['P'][1]; sw=float(fb.at(t)[11]); hB=WP(1,t,'hand'); ax=Vector((-math.cos(sw),-.10,math.sin(sw))).normalized(); sword(hB+ax*.10,ax,Vector((math.sin(sw),0,math.cos(sw))),1.30*g,.074,.020,3)
            if g<1:
                for i in range(50): q=RR(3000+i); a=q.uniform(0,6.283)+t*.5; k=max(0,min(1,(t-338.5-q.uniform(0,3))/2.4)); rr=.9*(1-k)*q.uniform(.4,1); 0<k<1 and I_.add(hB+ax*q.uniform(0,1.2)*g+Vector((math.cos(a)*rr,math.sin(a)*rr*.7,q.uniform(-.2,.4)*(1-k))),(math.sin(t+i),math.cos(t+i),.3),.025,q.uniform(.04,.13))
        if 356<=t<364:
            g=t-356; k=(1-math.exp(-g*.3))/.3
            for i in range(70): q=RR(3100+i); a,b=q.uniform(0,6.283),q.uniform(-1,1); sp=q.uniform(.02,.12); p=HPOS['clang']+Vector((math.cos(a)*sp*k,-abs(math.sin(b))*sp*k*.6,math.sin(a)*sp*k-.0045*g*g)); L=q.uniform(.025,.11); I_.add(p,(math.sin(g*q.uniform(.2,.9)+i),math.cos(g*.5+i),q.gauss(0,1)),L*.3,L)
        if 363.6<=t<376:                                                               # the blade is broken by the blow
            g=t-363.6; k=(1-math.exp(-g*.16))/.16; h6=WP(1,363.5,'hand'); sw=float(UP['P'][1].at(363.5)[11]); ax=Vector((-math.cos(sw),-.1,math.sin(sw)))
            for i in range(70): q=RR(3200+i); u_=q.random(); p=h6+ax*(.1+1.27*u_)+Vector((q.uniform(-.02,.16),q.gauss(0,.05),q.uniform(-.02,.14)))*k-Vector((0,0,.0045*g*g)); p.z=max(.012,p.z); L=q.uniform(.05,.24); I_.add(p,ax+Vector((math.sin(g*q.uniform(-.4,.4)+i),math.cos(g*.3+i),q.gauss(0,1)))*min(1,g*.4),L*.24,L)
        # the ground answers him: a road of spikes
        if t>=377.4:
            x0,x1=WX(912)-.40,WX(590); fade=max(0,min(1,(t-385)/7)); 
            for i in range(170):
                q=RR(3300+i); u_=i/169.; x_=x0+(x1-x0)*u_; y_=q.gauss(0,.24+.12*u_); kz=max(0,min(1,(t-377.4-u_*1.6)/.9)); kz=1-(1-kz)**3; L=q.uniform(.28,.90)*(1+1.1*u_**2)*(1.1-.5*abs(y_))*(1-fade)
                if y_<-.35: L*=.6
                I_.add((x_,y_,-.05),(-.75+q.uniform(-.25,.25),y_*.5+q.uniform(-.2,.2),1),L*.15,L*kz)
            if fade>0:
                for i in range(90): q=RR(3500+i); u_=q.random(); g=(t-385); z=q.uniform(.1,.9)-.010*g*g*q.uniform(.6,1.2); L=q.uniform(.03,.13)*(1-fade*.7); I_.add((x0+(x1-x0)*u_+q.gauss(0,.1),q.gauss(0,.3),max(.012,z)),(math.sin(g*.3+i),math.cos(g*.3+i),q.gauss(0,1)),L*.3,L)
    # ---- the great sword
""")
# cameras
import re
for k in('K1','K2','K3','K4','K5','K6'): a=s.index(f"    if SHN=='{k}':"); b=s.index('\n',a)+1; s=s[:a]+s[b:]
R("    hA=WP(0,t,'hd'); hot_=","""    if SHN=='I0': MID0=(WP(0,0,'hip').x+WP(1,0,'hip').x)/2; v=ip(t,[0,.45,2.6],[0,.06,1]); v=v*v*(3-2*v); cam((MID0,0,ip(v,[0,1],[3.1,1.35])),ip(v,[0,1],[1,-2]),ip(v,[0,1],[3,1]),ip(v,[0,1],[8.6,7.4]),ip(v,[0,1],[16.5,34]),8.,ip(v,[0,1],[0,0]))
    if SHN=='M1': cam(Vector((WX(ip(t,[300.5,306,311,313.6,318.6],[560,540,535,535,600])),0,ip(t,[300.5,312,318.6],[1.35,1.25,1.30])))+J_,ip(t,[300.5,306,311.4,313.6,318.6],[50,36,12,2,-12]),ip(t,[300.5,308,318.6],[12,4,-2]),ip(t,[300.5,307,311.4,313.6,318.6],[6.1,6.2,5.4,5.0,4.7]),37,3.2,ip(t,[300.5,318.6],[5,-3]))
    if SHN=='M2': cam(Vector((WX(ip(t,[318.6,325,331,339],[600,620,640,690])),0,ip(t,[318.6,325,330,332.4,339],[1.4,1.9,1.15,1.2,1.25])))+J_,ip(t,[318.6,331,339],[-34,-22,2]),ip(t,[318.6,325,331,339],[-3,-8,8,9]),ip(t,[318.6,325,331,334,339],[5.4,6.0,5.2,6.3,7.0]),36,3.2,ip(t,[318.6,331,339],[-6,3,0]))
    if SHN=='M3': h=WP(1,t,'hand').lerp(WP(1,t,'hd'),.45); v=sm(ip(t,[343.5,348.6],[0,1])); g_=Vector((WX(622),0,1.45)); cam((h+Vector((-.12,0,.22))).lerp(g_,v)+J_,ip(t,[339,345,351.8],[-40,-24,2]),ip(t,[339,351.8],[-5,-2]),ip(v,[0,1],[3.1,6.1]),40,2.6,ip(t,[339,351.8],[-5,3]))
    if SHN=='M4': cam(Vector((WX(ip(t,[351.8,356,361,363.6,371],[640,622,665,735,780])),0,ip(t,[351.8,356.5,363.6,371],[1.45,1.62,1.35,1.25])))+J_,ip(t,[351.8,355.8,357.8,363.6,371],[46,38,-34,-16,-24]),ip(t,[351.8,357,363.6,371],[-2,-8,-3,1]),ip(t,[351.8,355.8,357.8,362,364,371],[5.9,4.6,4.3,5.6,4.7,5.7]),42,2.6,ip(t,[351.8,357,364,371],[2,-5,4,0]))
    if SHN=='M5': cam(Vector((WX(ip(t,[372,377.4,380.4,388,394],[820,790,700,590,580])),0,ip(t,[372,377.4,381,388,394],[1.45,1.10,1.65,1.25,1.25])))+J_,ip(t,[372,378,388,394],[-32,-20,0,5]),ip(t,[372,378,388],[1,-3,2]),ip(t,[372,377.4,381,388,394],[5.4,5.4,6.6,7.6,8.0]),36,3.4,ip(t,[372,380,394],[-4,4,0]))
    if SHN=='K1': cam((ip(u,[0,1],[-1.60,-1.15]),0,ip(u,[0,1],[.72,.95])),ip(u,[0,1],[-60,-46]),ip(u,[0,1],[11,7]),ip(u,[0,1],[6.0,6.4]),36,3.2,ip(u,[0,1],[-5,2]))
    if SHN=='K2': v=sm(ip(u,[.22,.95],[0,1])); cam((ip(v**1.25,[0,1],[XB9,-.42]),0,ip(v,[0,1],[1.75,2.9])),ip(v,[0,1],[34,-4]),ip(v,[0,1],[-13,-7]),ip(v**.62,[0,1],[4.0,10.2]),36,4.,ip(v,[0,1],[5,0]))
    if SHN=='K3': v=sm(ip(t,[198.6,202.3],[0,1])); cam(Vector((ip(v,[0,1],[XB9-.42,XA9+.10]),0,ip(v,[0,1],[1.05,1.0])))+J_,ip(u,[0,1],[-24,20]),ip(v,[0,1],[7,2]),ip(v,[0,.5,1],[5.0,5.4,4.0]),38,2.8,ip(u,[0,1],[-4,3]))
    if SHN=='K4': h=WP(0,t,'hd'); v=sm(u); cam(h+Vector((.03,0,-.05)),ip(v,[0,1],[46,30]),ip(v,[0,1],[-5,3]),ip(v,[0,1],[2.15,1.55]),44,2.2,ip(v,[0,1],[5,-1]))
    if SHN=='K5': cam(Vector((ip(t,[210.6,214.4,216.6,223],[XA9+.35,XA9+.35,XA9+.6,-.45]),0,ip(t,[210.6,214.4,217,223],[2.5,1.65,1.7,1.9])))+J_,ip(t,[210.6,214.4,216.6,223],[24,8,-6,-22]),ip(t,[210.6,214.4,223],[-5,-3,-2]),ip(t,[210.6,214.4,216.6,223],[8.4,6.3,7.0,9.6]),36,3.6,ip(t,[210.6,214.4,223],[-3,2,0]))
    if SHN=='K6': v=sm(u); cam((ip(v,[0,1],[.55,XB9-.12]),0,ip(v,[0,1],[1.55,1.50])),ip(v,[0,1],[34,-3]),ip(v,[0,1],[1,-6]),ip(v,[0,1],[7.8,4.4]),38,3.6,0)
    hA=WP(0,t,'hd'); hot_=""")
s=s.replace("info=dict(f=f,t=t,","XR=4.2*(1-math.exp(-(t-331)/4.2)) if 331<=t<344 else 0; info=dict(f=f,t=t,ring=[P2((HPOS['quake'].x+math.cos(6.2832*i/40)*XR,HPOS['quake'].y+math.sin(6.2832*i/40)*XR*.9,.05)) for i in range(40)] if XR else [],hipB=P2(WP(1,t,'hip')),swB=[P2(WP(1,t,'hand')+Vector((-math.cos(float(UP['P'][1].at(t)[11])),-.1,math.sin(float(UP['P'][1].at(t)[11]))))*l_) for l_ in(.1,.7,1.25)] if 339.6<t<363.6 else [],")
open('video9x.py','w').write(s)
