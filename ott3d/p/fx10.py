def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:70]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('sh2.py',
 ("Bk.at((.05,-.66-.16*k,.44-.04*k+","Bk.at((.08,-.68-.10*k,.45-.03*k+"),
 ("Vector((-.43,-.02,-.10)),M@Vector((.43,-.02,-.10))","Vector((-.49,.02,-.10)),M@Vector((.49,.02,-.10))"),
 ("(.08,2.0,.98),28)","(.52,2.0,.98),27)"),
 ("-.08+.52*k+.01*math.sin(t*8)","-.08+.52*k-.17*ez(t,wt('perfect')-.2,.25)+.01*math.sin(t*8)"))
ed('hook1.py',("blinkat(t,.55,1.22)","blinkat(t,.55)"),("blinkat(t,.30,.95)","blinkat(t,.62)"))
