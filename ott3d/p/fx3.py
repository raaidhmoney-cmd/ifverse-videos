def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('hook3.py',("al.energy=1.0+16*on","al.energy=1.0+8*on")); ed('cast.py',("(0,-.70,-1.25),(3.2,.12,1.5)","(0,-.70,-2.3),(3.6,.12,3.6)"),("s.al.energy=1+16*k","s.al.energy=1+9*k"))
ed('sh.py',("S_=[(ball((0,0,0),1,mat((92,86,104),0,rough=1),7651,(1,1,1),bump=.3,sub=4),i) for i in range(9)]","sm=[glow(c,.25)[0] for c in((112,106,126),(136,130,150),(94,88,108))]; S_=[(ball((0,0,0),1,sm[i%3],7650,(1,1,.92),bump=.10,sub=4),i) for i in range(26)]"),
 ("z=(q*1.5-i*.10); ok=0<z<1.6 and q>0","z=(q*1.7-i*.040); ok=0<z<1.6 and q>0"),("(max(.001,(.22+.62*z)*(1-z/1.7)) if ok else .001,)*3; o.location=(-s*.35+.35*math.sin(i*2.3)+s*.9*z,-1.5-.2*math.cos(i)+3.0*z,.2+.45*math.cos(i*1.7)+1.7*z)","(max(.001,(.13+.44*z)*(1-z/1.7)) if ok else .001,)*3; an=i*2.4; rr=1.15+.35*z; o.location=(rr*math.cos(an)*(.9 if math.sin(an)>0 else .5),-.35+.3*math.sin(i*1.7)+2.6*z,abs(rr*math.sin(an))+1.0*z)"),
 ("D.nd.at(rot=(0,-172,0)); order","D.nd.at(rot=(0,-14,0)); order"),
 ("enumerate((-1.95,-1.08,1.08,1.95))","enumerate((-1.02,-.02,.98))"),("if row==4 and c in(0,3): continue\n            i=row*4+c","i=row*3+c"),("range(5):\n        for c,x in","range(6):\n        for c,x in"),("y=.7+row*1.30","y=.7+row*1.22"),
 ("area((0,-2.4,2.6),(0,2,1.2),95,2.6)","area((-.6,-2.2,2.7),(0,1.5,1.2),150,2.6); area((0,3.5,2.9),(0,5,1),70,2.6)"),("(-6 if x>0 else 6)*(1 if i%3 else -1)","5*math.sin(i*2.1)"),(".7*(1 if x<0 else -1)*(i%2)*(1-ez(t,.5,.08))",".7*(1 if x<.3 else -1)*(i%2)*(1-ez(t,.5,.08))"),
 ("aim(cam,(0,-3.55+1.45*e,1.72-.12*e),(0,3,1.22),22)","aim(cam,(-.02,-3.05+.75*e,2.36-.10*e),(-.02,1.6,1.18),24)"))
