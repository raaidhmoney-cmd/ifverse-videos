def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('sh2.py',("Bk.at((.13,-.66-.10*k,.50+.02*k+","Bk.at((.10,-.66-.10*k,.44-.06*k+"),
 ("(0,-.03,.01*math.sin(t*8)),1+.02*math.sin(t*9)); p.face('happy',mo(t),look=(-.1+","(0,-.03,.01*math.sin(t*8)),1+.02*math.sin(t*9)); p.face('happy',mo(t),look=(-.05+"),("18+4*math.sin(t*2)),(0,-.03","-26+4*math.sin(t*2)),(0,-.03"),("aim(cam,(-2.9+.5*e,-4.6+.7*e,1.75-.1*e),(.35,2.0,.62),25)","aim(cam,(-2.35+.35*e,-2.75+.45*e,1.55-.1*e),(.10,2.0,.86),24); fl.data.energy=70"),
 ("p=captain(g,.52,.62,.40,.10); p.root.at((0,2.25,.06))","p=captain(g,.52,.62,.40,.10); p.root.at((0,2.25,.06)); fl=area((-3.0,-2.5,2.2),(0,2.1,1.0),70,2.5)[1]"),("def hills(par,seed=5,n=70)","def hills(par,seed=5,n=230)"),("s=r.uniform(3,6); par.add(ball","s=r.uniform(2,4.6); par.add(ball"),
 (".10+.52*k+.01*math.sin(t*8)),(-9","-.08+.52*k+.01*math.sin(t*8)),(-9"),("(.0,-.012,.315),.098","(.0,-.012,.335),.100"),("torus(.30,.020,rd","torus(.255,.018,rd"),("aim(cam,(.98-.05*e,-2.75+.40*e,1.02),(.98,.4,.86),27)","aim(cam,(.98-.05*e,-2.75+.40*e,1.06),(.96,.4,.92),27)"),
 ("tw.add(ball((0,0,0),.55,bs,None,bump=.5,sub=3))","rq=random.Random(3)\n    for q in range(16): o_=torus(rq.uniform(.34,.52),.014,bs,7600,28); o_.rotation_euler=(rq.uniform(0,3),rq.uniform(0,3),rq.uniform(0,3)); tw.add(o_)"),
 ("[S_.add(ball((x,-.07,.42)","[S_.add(cyl((x,0,.5),(x*.99,0,1.3),.03,mat((90,92,110),0))) for x in(-2.4,2.4)]; [S_.add(ball((x,-.07,.42)"),
 ("(7.5-6.5*u,10.5-11.0*u,16-9*u,21-13*u)","(4.6-5.2*u,7.4-9.6*u,11-9*u,15-12*u)"),("(.1,4,1.35),24)\n    return f\ndef bunting","(.1,4,1.30),26)\n    return f\ndef bunting"))
