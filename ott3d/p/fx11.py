import re
def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:70]); s=s.replace(a,b)
    open(fn,'w').write(s)
s=open('world.py').read(); i=s.index("; OLD.append(o)\n"); j=s.index("\n",i+20); s=s[:i]+"   # never free the old one: a new face on the same address makes the renderer mix two people up (jobs restart every 24 frames)"+s[j:]; open('world.py','w').write(s)
ed('sh.py',
 ("def B2a(): return eng(1,wt('dies')-.02)","def B2a(): return eng(1,wt('dies')-.16)"),("def B2b(): return eng(-1,wt('other')-.02)","def B2b(): return eng(-1,wt('other')-.17)"),
 ("            q=.006*math.sin(t*2.6+i); p.root.at((x,","            x+=(6*(1 if x>0 else -1) if t>=wt('dead')-.08 and i in(0,2) else 0); q=.006*math.sin(t*2.6+i); p.root.at((x,"))
ed('sh2.py',
 ("fp.at((0,-.02,0),","fp.at((0,-.034,0),"),
 ("aim(cam,(.42+.10*e,-2.95+.35*e,1.04),(.60,.2,.95),27)","aim(cam,(.42+.06*e,-3.0+.30*e,1.04),(.56,.2,.95),25.5)"),
 ("3.6+3.6*(1-k)**1)","3.6+7.5*(1-k))"),
 ("for i in range(420): x=r.uniform(-9,9); y=r.uniform(-4,14); h=r.uniform(.25,.8)*(1.3 if abs(x)>3.5 else .7); a=r.uniform(0,6.28); slab(","for i in range(780):\n        if i%6==0: X_=r.choice((-1,1))*r.uniform(.9,9)+0; Y_=r.uniform(-4,14); K_=r.uniform(.22,.42)*(1.5 if abs(X_)>3.5 else 1.); C_=r.choice(((112,172,74),(132,186,80),(92,154,70)))\n        x=X_+r.uniform(-.09,.09); y=Y_+r.uniform(-.09,.09); h=K_*r.uniform(.7,1.15); a=(i%6)/6*6.283+r.uniform(-.3,.3); slab("),
 ("mat(((150,190,80),(196,196,96),(120,170,74))[i%3],0,rough=.9),7603,0)","mat(C_,0,rough=.9),7603,0)"),
 ("stand(P[2],(1.98,-2.0,j(2.2)),1.10","stand(P[2],(1.72,-1.9,j(2.2)),1.06"),("g.at((.95,-1.2,0),None,1.25)","g.at((.78,-1.35,0),None,1.10)"),
 ("(.25-.3*e,-7.3+1.0*e,1.75),(.0,0,2.32),23.5","(.25-.2*e,-7.3+.55*e,1.75),(.0,0,2.32),23.5"))
