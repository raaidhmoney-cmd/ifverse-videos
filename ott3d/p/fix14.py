def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('world.py',("fl=((i1>=7600)&(i1<7700)&(i2>=7600)&(i2<7700))","fl=((i1>=7600)&(i1<7700)&(i2>=7600)&(i2<7700))|(i1==7650)|(i2==7650)"),
 ("ball((0,-.05,0),.085,M(shoe),None,(.86,1.65,.75))","ball((0,-.05,0),.085,M(shoe),None,(.86,1.65,.75),sub=5)"),("ball((0,-.128,-.012),.066,M((252,250,244)),None,(.98,.95,.72))","ball((0,-.128,-.012),.066,M((252,250,244)),None,(.98,.95,.72),sub=5)"),
 ("s.fk['hy']=30","s.fk['hy']=46"),("for i in range(16): A.add(box((rn.uniform(-W+2","for i in range(0): A.add(box((rn.uniform(-W+2"))
for fn in('hook1.py','hook3.py'): ed(fn,(".7),7603,bev=0)",".7),7650,bev=0)"))
ed('hook2.py',("up=(20*max(0,","up=(11*max(0,"),("else -8),tw=7","else -5),tw=6"))
ed('hook3.py',("((1.02,-.36)[i]","((1.04,-.52)[i]"))
ed('join.py',("(ID<=7603)","(ID<=7603)|(ID==7650)") if False else ("((ID>=7600)&(ID<=7603))","(((ID>=7600)&(ID<=7603))|(ID==7650))"),("for i in range(9): k=1+amt*(i/8-.5)","for i in range(33): k=1+amt*(i/32-.5)"),("wt/2)","wt/7)"),("np.maximum(wt,.05)","np.maximum(wt,.2)"),
 ("for i in range(7):\n        dx,dy=g.uniform(-120,150),g.uniform(-90,90)","for i in range(6):\n        dx,dy=(-150,-60,20,70,140,175)[i],(20,-70,40,-110,-20,-85)[i]"),("s=g.uniform(13,22)","s=g.uniform(10,17)"),("(.55+.75*fl)","(.62+.42*fl)"),("max(2,int(s*.22))","max(2,int(s*.17))"))
