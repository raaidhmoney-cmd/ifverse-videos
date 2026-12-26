def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('cast.py',("leg=p.bh*1.18; hip=leg*.93","leg=p.bh*1.18; hip=leg*1.10"),("ll=leg*.55*s","ll=leg*.545*s"))
ed('world.py',("seed=2,sunp=None):","seed=2,sunp=None,lo=(236,168,160),hi=(255,246,230)):"),("hi=(255,246,230),lo=(236,168,160),glow","hi=hi,lo=lo,glow"))
ed('sky.py',("_c[k]=sky(c,hor=h,","_c[k]=sky(c,hor=h,**({} if c in(GOLD,G3) else dict(lo=(158,190,236),hi=(255,255,255))),"))
ed('sh.py',("J.at((3.2,3.5,5.12),(0,0,-24)); crewjet(J);","J.at((3.2,3.5,5.12),(0,0,-24));"),("def terminal(y=78):","def terminal(y=78,trees=True):"),("    r=random.Random(3); [tree(","    r=random.Random(3); trees and [tree("),("terminal(-70)","terminal(-70,False)"),
 ("S_=Rig(D.C).at((.30,-.60,-.30),(-26,0,0))","D.g.at((.93,-.98,-9)); S_=Rig(D.C).at((.30,-.72,-.12),(-24,0,0))"),("H.at((-.42+.30*q+.55*(1-k),.62-.62*k","H.at((-.30+.42*q-.45*(1-k),.70-.62*k"),("4.62-.35*(1-k)","4.80-.45*(1-k)"),("(-6,0,-22)); e=ez","(-6,0,-26)); e=ez"),
 ("((.27,-.44,.30+.10*q),)","((.36,-.44,.20+.04*q),)"),("Cb.at((h.x-.40+.05*(1-q),h.y-.12,h.z+.20+","Cb.at((h.x-.52+.05*(1-q),h.y-.12,h.z-.10+"),("1.0+.10*q); lb","1.02+.08*q); lb"))
