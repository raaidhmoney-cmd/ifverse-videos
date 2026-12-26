s=open('world.py').read()
def R(a,b):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
R("""s.mouth=Rig(H).at((0,-R*.885,-R*.45),(18,0,0))""","""s.mouth=Rig(H).at((0,-R*.845,-R*.47),(27,0,0))""")
R("1.12,inkm,None,(1,.16,1),sub=4)","1.0,inkm,None,(1.13,.20,1.13),sub=4)"); R("s.mouth.add(ball((0,-.035*R,0),1,dark,None,(1,.18,1),sub=4))","s.mouth.add(ball((0,-.05,0),1,dark,None,(1,.20,1),sub=4))")
R("ball((0,-.075*R,-.52),.62,M((236,100,108)),None,(1,.2,.6),sub=4)","ball((0,-.10,-.50),.60,M((236,100,108)),None,(1,.18,.62),sub=4)"); R("box((0,-.10*R,.62),(1.18,.12,.34),W,bev=.06)","box((0,-.20,.62),(1.15,.10,.34),W,bev=.06)")
R("scream=(.33,.40,1,1)","scream=(.25,.32,0,0)"); R("wide=(.40,.30,1,1)","wide=(.21,.25,0,0)"); R("s.mouth.o.scale=(R*w,R*.5,R*h)","s.mouth.o.scale=(R*w,R*.34,R*h)")
a=s.index("            for i,a in enumerate(np.linspace(-62,62,7))"); b=s.index("            if style=='girl'")
s=s[:a]+"""            for x,rr,tl in((-.52,.34,28),(-.10,.40,10),(.38,.36,-22)): o=H.add(ball((x*R,-R*.62,R*(.66-.16*abs(x))),R*rr,hr,None,(1.15,.55,.62),sub=4)); o.rotation_euler=(math.radians(30),math.radians(tl),math.radians(x*40))
            if style=='boy':
                cc=M(s.capc,rough=.6); H.add(ball((0,R*.10,R*.34),R*1.06,cc,None,(1.02,1.0,.86),sub=5)); H.add(lathe([(0,R*1.075,0),(R*.13,R*1.075,0)],M(s.capb,rough=.6),44)); c=H.o.children[-1]; c.rotation_euler=(math.radians(90-10),0,0); c.location=(0,R*.06,R*.44); H.add(ball((0,R*.10,R*1.26),R*.11,M(s.capb),None))
"""+s[b:]
R("limb=.062,brow=None):","limb=.062,brow=None,capc=(255,200,58),capb=(238,120,40)):\n        s.capc=capc; s.capb=capb")
R("            if feetW: a=","            s.shoes[i].o.scale=(1,)*3 if feetW else (.0001,)*3; s.legs[i].o.hide_render=not feetW\n            if feetW: a=")
a=s.index("    R=2.5; prof=[]"); b=s.index("    Y=[p[0] for p in prof]")
s=s[:a]+"""    R=2.5; prof=[]; from scipy.interpolate import PchipInterpolator as PI
    top=PI([0,.08,.3,.7,1.0,2.0,2.7,4.2,26,40],[-.80,-.42,-.02,.50,.80,2.02,2.34,2.5,2.5,2.9]); bot=PI([0,.08,.3,.7,1.5,2.7,4.2,26,40],[-.84,-1.22,-1.52,-1.80,-2.12,-2.38,-2.5,-2.5,1.9])
    for y in np.concatenate([np.linspace(0,1,8)**2*.95,np.linspace(1.0,2.0,15),np.linspace(2.1,4.4,12),np.linspace(5.4,26,14),np.linspace(28,40,8)]): t,b_=float(top(y)),float(bot(y)); prof.append((float(y),(t-b_)/2,(t+b_)/2))
"""+s[b:]
R("1.42<y<2.95 and 3.0<abs(aa)<56","1.0<y<2.0 and 3.4<abs(aa)<62"); R("if y>1.0 else 0","if y>.62 else 0")
R("J.add(box((0,1.75,.38),(2.6,.5,.35),dk_,bev=.08))","J.add(box((0,1.45,.42),(2.4,.45,.30),dk_,bev=.08))"); R("(0,3.2,.12),(4.0,3.0,.1)","(0,3.0,.12),(3.8,2.6,.1)"); R("(0,4.6,.9),(4.2,.1,3.4)","(0,4.2,.7),(4.2,.1,3.2)")
open('world.py','w').write(s)
h=open('hook1.py').read()
for a,b in [("cap.root.at((-.86,2.95,.42))","cap.root.at((-.76,2.62,-.02))"),("cop.root.at((.90,3.0,.42))","cop.root.at((.80,2.68,-.02))"),("jy=8.6-3.2*u-1.0*u*u; jz=5.75-.75*u","jy=6.6-2.6*u-.9*u*u; jz=4.55-.45*u"),("(-2.5+1.2*u,1.6*","(-13+2*u,1.4*"),("(0,-.25,.28+","(0,-.10,.0+"),("(0,-.25,.26)","(0,-.10,.0)"),("Vector((-1.62,2.15,1.25","Vector((-1.35,1.72,.72"),("Vector((-.22,2.15,1.2","Vector((-.20,1.72,.68"),("(.30,2.3,1.75)","(.24,1.95,1.5)"),("(1.62,2.3,1.75)","(1.36,2.0,1.35)"),("lo.location=(0,.1,3.4)","lo.location=(0,-.6,2.2)"),("math.radians(-58)","math.radians(62)"),("T=Vector((.02,1.0,1.72+.10*u))","T=Vector((.02,1.0,1.98+.10*u))")]:
    assert a in h,a; h=h.replace(a,b)
open('hook1.py','w').write(h)
