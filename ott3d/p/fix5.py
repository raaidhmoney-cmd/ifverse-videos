import re
f=open('face2d.py').read()
i=f.index("    A=s.toarray("); j=f.index("    return s.toarray("); f=f[:i]+f[j:]
f=f.replace("u=(t*1.15+o)%1; yy=y+120*u*u; al=int(255*min(1,(1-u)*4,u*8)*sweat); z=1.0;","u=(t*1.15+o)%1; yy=y+120*u*u; al=255; z=min(1,(1-u)*5,u*7);\n            if z<.12: continue\n            ").replace("q=path((x,yy-52*z),(x+6,yy-14,x+34*z","q=path((x,yy-52*z),(x+6*z,yy-14*z,x+34*z").replace("x-6,yy-14,x,yy-52*z","x-6*z,yy-14*z,x,yy-52*z").replace("cv.drawCircle(x-10,yy+26,8,","cv.drawCircle(x-10*z,yy+26*z,8*z,"); open('face2d.py','w').write(f)
s=open('world.py').read(); s=s.replace("if style in('boy','girl') else None)\n","if style in('boy','girl') else None)\n        if style=='cap': s.fk['hy']=30\n",1); open('world.py','w').write(s)
g=open('hook2.py').read(); g=g.replace("box((0,-b*.965,p.bh*.50),(.10,.035,.40)","box((0,-b*1.03,p.bh*.52),(.11,.05,.36)").replace("math.radians(-10),0,0); p.root","math.radians(-4),0,0); p.root").replace("ball((0,-b*.80,p.bh*.84),.062","ball((0,-b*.90,p.bh*.83),.066"); open('hook2.py','w').write(g)
h=open('hook3.py').read()
h=h.replace("g=Rig(C).at((0,-.66,-.80))","g=Rig(C).at((1.02,-.92,-.16),(-32,0,-14)); C.add(box((1.02,-1.02,-.34),(.42,.22,.30),dk,bev=.05))")
h=h.replace("C.add(box((0,-.78,-.95),(3.2,.12,.86),pn,bev=.03))","C.add(box((0,-.70,-1.25),(3.2,.12,1.5),pn,bev=.03))")
h=h.replace("for x in(-.93,.93):\n    for z in(-.76,-1.14):","for x in(.98,.50,.0):\n    for z in(-.76,-1.14):").replace("-.71,z),(.40","-.63,z),(.40").replace("-.69,z),(.34","-.61,z),(.34")
h=h.replace("for x in(-.46,.46): C.add(cyl((x,-.70,-.66),(x,-.66,-.66),.075,sil,seg=32)); C.add(ball((x,-.66,-.66),.055,lampm,None,(1,.5,1)))","for x in(.62,.40): C.add(cyl((x,-.98,-.45),(x,-.98,-.415),.085,sil,seg=32)); C.add(ball((x,-.98,-.41),.066,lampm,None,(1,1,.7)))")
h=h.replace("ao.location=(0,-.3,-.45)","ao.location=(.5,-.7,-.05)").replace("((.80,-.85)[i]","((.98,-.02)[i]").replace("d=17-11.2*u**.9","d=19-11.0*u**.9")
h=h.replace("L=Vector((X*1.0,.78-.18*u,Z+.10)); T=Vector((X*.6,-2.2,Z-.62-.10*u))","L=Vector((.62+X,.30-.12*u,Z+.50)); T=Vector((.62+X*.6,-2.2,Z-.30-.10*u))").replace("lens=25\n","lens=24\n")
h=h.replace("math.radians(-14+2","-14+2"); open('hook3.py','w').write(h)
