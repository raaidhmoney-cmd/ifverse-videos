s=open('world.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,1)
# people: collar, shoes with toe cap, sole and laces
R("        s.neck=Rig(s.root).at(","        cr=s.root.add(torus(bodyw*.40,.024*bodyw/.24,M(stripe or tuple(min(255,int(v*1.25+18)) for v in shirt),rough=.8))); cr.rotation_euler=(0,math.radians(90),0); cr.location=(0,0,bodyh*.955)\n        s.neck=Rig(s.root).at(")
R("            s.shoes[i].add(ball((0,-.05,0),.085,M(shoe),None,(.86,1.65,.75)))","            s.shoes[i].add(ball((0,-.05,0),.085,M(shoe),None,(.86,1.65,.75))); s.shoes[i].add(ball((0,-.128,-.012),.066,M((252,250,244)),None,(.98,.95,.72))); [s.shoes[i].add(box((0,-.045-.028*q,.062-.007*q),(.075,.012,.012),M((252,250,244)),rot=(math.radians(16),0,math.radians(14*(1 if q%2 else -1))),bev=.004)) for q in range(3)]")
# bike: mudguards, chain, cables, reflector
R("        s.cr=Rig(s.root).at(BB);","""        def arc(par,c,r0,a0,a1,m,w=.05):
            V=[];F_=[]; n_=14
            for i in range(n_+1): a=math.radians(a0+(a1-a0)*i/n_); V+=[(-w,c[1]+r0*math.cos(a),c[2]+r0*math.sin(a)),(0,c[1]+(r0+.02)*math.cos(a),c[2]+(r0+.02)*math.sin(a)),(w,c[1]+r0*math.cos(a),c[2]+r0*math.sin(a))]
            for i in range(n_): F_+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
            me=bpy.data.meshes.new('mg'); me.from_pydata(V,[],F_); me.update(); return par.add(add(me,m,None,smooth=True))
        arc(s.root,(0,.50,.31),s.r+.03,10,150,fr); arc(s.fork,(0,-.12,-.31),s.r+.03,20,120,fr); s.root.add(box((0,.86,.44),(.07,.02,.05),M((236,40,40),0,emit=.5),bev=.01))
        g=grp(); s.root.add(beam((.055,.10,.375),(.055,.50,.355),.012,blk,g),beam((.055,.10,.235),(.055,.50,.265),.012,blk,g),cyl((.045,.50,.31),(.06,.50,.31),.045,ch))
        s.cr=Rig(s.root).at(BB);""")
# runway: tyre marks, patches
R("    # tyre stacks + cones","""    sk=mat((86,80,98),.12,2,rough=.95); pt=mat((96,90,108),.10,1.5,rough=.9)
    for i in range(44):
        x0=rn.choice((-3.6,3.6,-1.6,1.9,-6,6.4))+rn.uniform(-.5,.5); y=rn.uniform(y0,y1-20); w=rn.uniform(.16,.30); n_=8; Lk=rn.uniform(6,17); bend=rn.uniform(-.7,.7); V=[]; [V.extend([(x0+bend*(q/n_)**2-w/2*(1-abs(2*q/n_-1)**6),y+Lk*q/n_,.0025),(x0+bend*(q/n_)**2+w/2*(1-abs(2*q/n_-1)**6),y+Lk*q/n_,.0025)]) for q in range(n_+1)]
        me=bpy.data.meshes.new('sk'); me.from_pydata(V,[],[(2*q,2*q+1,2*q+3,2*q+2) for q in range(n_)]); me.update(); A.add(add(me,sk,7602))
    for i in range(16): A.add(box((rn.uniform(-W+2,W-2),rn.uniform(y0,y1),.0005),(rn.uniform(1.2,3),rn.uniform(1.4,4),.004),pt,g=7602))
    # tyre stacks + cones""")
# spectators: eyes, open mouths, arms thrown up
R("ball((x,y+.05,1.72*q),.37,rn.choice(hm),None,(1,1,.9),sub=2))","ball((x+sx*.05,y+.03,1.72*q),.37,rn.choice(hm),None,(1,1,.9),sub=2)); fx=-sx; ek=mat((34,24,34),0,rough=.4); wk=mat((255,255,255),0,rough=.4); [A.add(ball((x+fx*.315,y+dy,1.66*q),.085,wk,None,(.45,1,1.1),sub=2),ball((x+fx*.352,y+dy,1.66*q),.042,ek,None,(.5,1,1),sub=1)) for dy in(-.13,.13)]; A.add(ball((x+fx*.335,y,1.45*q),.06,mat((110,30,46),0),None,(.4,.9,1.1),sub=2)); up=rn.random()<.6; sk_=A.o.children[-1]; hd=rn.choice(HM); [A.add(cyl((x,y+dy*.30,1.0*q),(x+fx*.12,y+dy*(.62 if up else .46),(1.75 if up else .55)*q),.065,hd,g,seg=10)) for dy in(-1,1)]")
open('world.py','w').write(s)
g=open('hook2.py').read()
def G(a,b):
    global g
    assert a in g,a[:70]; g=g.replace(a,b,1)
G("t.rotation_euler=(math.radians(-4),0,0);","t.rotation_euler=(math.radians(-4),0,0); [p.root.add(box((sx*b*.20,-b*.86,p.bh*.90),(b*.30,.035,b*.20),wh,rot=(math.radians(-38),math.radians(sx*24),math.radians(-sx*14)),bev=.012)) for sx in(-1,1)]; [p.root.add(ball((sx*b*.52,-b*.88,p.bh*(.34-.0*sx)),.030,gd,None,(1,.6,1))) for sx in(-1,1)]; p.root.add(ball((b*.56,-b*.80,p.bh*.62),.030,gd,None,(1,.6,1)),ball((b*.40,-b*.90,p.bh*.62),.05,gd,None,(1.5,.3,.45)),ball((b*.68,-b*.70,p.bh*.62),.05,gd,None,(1.5,.3,.45))) if False else 0;")
G("yo.add(cyl((0,.02,-.85)","pp=mat((252,248,234),0,rough=.7); lk_=mat((120,130,160),0); yo.add(box((0,-.085,.06),(.25,.012,.20),pp,rot=(math.radians(-14),0,0),bev=.006)); [yo.add(box((-.02+.02*(q%2),-.098+.010*(q-1.5)*-.9+.0,.115-.036*q),(.17-.04*(q%2),.006,.011),lk_,rot=(math.radians(-14),0,0),g=7801)) for q in range(4)]; yo.add(cyl((0,.02,-.85)")
g=g.replace("retry","retry"); open('hook2.py','w').write(g)
for fn,sp in(('hook1.py',17.),('hook3.py',26.)):
    h=open(fn).read(); a="def flutter("; assert a in h
    h=h.replace(a,"LV=[]; rl=random.Random(8)\nfor q in range(26):\n    c=rl.choice(((236,150,54),(206,84,52),(150,176,70),(250,204,90))); o=slab([(-.07,0,0),(0,-.035,.012),(.07,0,0),(0,.035,.012)],(.004,)*4,mat(c,0,rough=.7),7603,bev=0); LV.append((o,rl.uniform(-4.5,4.5),rl.uniform(0,30),rl.uniform(.08,1.7),rl.uniform(0,6),rl.uniform(.8,1.5)))\ndef leaves(t,y0,x0=0):\n    for o,x,y,z,p,k in LV: o.location=(x0+x+.25*math.sin(t*5+p),y0+(y+t*%s*k)%%30,z+.12*math.sin(t*9+p)); o.rotation_euler=(t*9+p,t*13*k+p,p)\n"%sp+a,1)
    if fn=='hook1.py': h=h.replace("    ct=t*14; bpy","    leaves(t,-2.0)\n    ct=t*14; bpy",1); h=h.replace("shoe=(250,250,250)","shoe=(250,250,250)")
    else: h=h.replace("    nd.at(rot","    leaves(t,-31,.6)\n    nd.at(rot",1)
    h=h.replace("pants=(58,92,168),","pants=(58,92,168),shoe=(226,62,54),").replace("pants=(120,82,170),","pants=(120,82,170),shoe=(250,190,60),"); open(fn,'w').write(h)
j=open('join.py').read()
j=j.replace("im,z,ID=ink(f'r/{k}{f:03d}',SK[k],","im,z,ID=ink(f'r/{k}{f:03d}',birds(SK[k],k,f/30),")
j=j.replace("def frame(n):","""def birds(bg,k,t):
    if k=='hook2': return bg
    b=(np.clip(bg,0,1)*255).astype(np.uint8).copy(); g=random.Random(5); X0,Y0=(840,560) if k=='hook1' else (300,300)
    for i in range(7):
        dx,dy=g.uniform(-120,150),g.uniform(-90,90); sp=g.uniform(150,260); x=X0+dx+sp*t*(1 if k=='hook1' else -.7); y=Y0+dy-sp*.55*t+8*math.sin(t*6+i); s=g.uniform(13,22)*(1-.12*t); fl=math.sin(t*19+i*1.7); P=[]
        for u in np.linspace(-1,1,13): P.append((x+u*s*1.9,y-s*(abs(u)**.7)*(.55+.75*fl)*(1.15-.35*abs(u))+s*.25*abs(u)))
        cv2.polylines(b,[(np.array(P)*16).astype(np.int32)],False,(58,42,78),max(2,int(s*.22)),cv2.LINE_AA,4); cv2.ellipse(b,(int(x*16),int((y+2)*16)),(int(s*.42*16),int(s*.20*16)),-15,0,360,(58,42,78),-1,cv2.LINE_AA,4)
    return b.astype(F32)/255
def frame(n):""",1); open('join.py','w').write(j)
