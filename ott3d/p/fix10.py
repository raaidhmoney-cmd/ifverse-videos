s=open('world.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,1)
R("s.body.rotation_euler=(math.radians(90),0,0);","sb=s.body.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=2; s.body.rotation_euler=(math.radians(90),0,0);")
R("rim*.62","rim*rk"); R("lift=1.):","lift=1.,rk=.62):"); open('world.py','w').write(s)
g=open('hook2.py').read(); i=g.index("    for sx in(-1,1): [p.root.add(box((sx*(b*.62"); j=g.index("[setattr(h.o,'scale'"); g=g[:i]+g[j:]; open('hook2.py','w').write(g)
h=open('hook3.py').read()
a="cyl((0,-.02,0),(0,.012,0),.265,wh,seg=48)"; assert a in h; h=h.replace(a,"cyl((0,-.02,0),(0,.012,0),.265,wh,g=7800,seg=48)")
a="(rd if i<2 else blk),h=.012)"; assert a in h; h=h.replace(a,"(rd if i<2 else blk),g=7800,h=.012)")
a="o.pass_index=grp(); par.add(o)"; assert a in h; h=h.replace(a,"o.pass_index=7800; par.add(o)")
h=h.replace("c.extrude=.004","c.extrude=.0015").replace("(-34,0,-8),.92)","(-34,0,-8),.84)").replace("at((.88,-.98,-.07)","at((.93,-.98,-.10)").replace("box((.88,-1.16","box((.93,-1.16").replace("text('FUEL',(0,.02,-.12),.115","text('FUEL',(0,.016,-.125),.125").replace("(.13,.02,-.045),.075","(.15,.016,-.05),.085").replace("(-.13,.02,-.045),.075","(-.15,.016,-.05),.085"); open('hook3.py','w').write(h)
j=open('join.py').read(); j=j.replace("30,260,.55))\n    if k=='hook1'","30,260,.55),rk=.25 if k=='hook2' else .62)\n    if k=='hook1'"); assert 'rk=' in j; open('join.py','w').write(j)
w=open('/home/claude/ott3d/p/world.py').read()
