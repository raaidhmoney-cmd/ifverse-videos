def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
# the channel's signature: one teal eye, one orange eye, and shoes to match
ed('face2d.py',("iris=(94,58,38)","iris=((22,150,158),(232,122,26))"),("        x,y=500+sx*ex+sh,500; a,b=E[0]*big,E[1]*big; q=oval(x,y,a,b); bl=","        iris=iris2[i]; x,y=500+sx*ex+sh,500; a,b=E[0]*big,E[1]*big; q=oval(x,y,a,b); bl="),("    s=skia.Surface(S,S); cv=s.getCanvas()","    iris2=iris if isinstance(iris[0],tuple) else (iris,iris); s=skia.Surface(S,S); cv=s.getCanvas()"),("hi=tuple(min(255,int(v*1.55+30)) for v in iris)","hi=tuple(min(255,int(v*1.35+46)) for v in iris)"),
 ("R_=r*1.42;","R_=r*1.56;"))
ed('world.py',("M(shoe),None,(.86,1.65,.75),sub=5)","M(((34,164,172),(240,130,34))[i]),None,(.86,1.65,.75),sub=5)"))
