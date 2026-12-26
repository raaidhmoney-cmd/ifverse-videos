def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('sh.py',("        for o,i in S_:\n","        for o,i in ():\n"),("sm=[glow(c,.25)[0] for c in((112,106,126),(136,130,150),(94,88,108))]; S_=[(ball((0,0,0),1,sm[i%3],7650,(1,1,.92),bump=.10,sub=4),i) for i in range(26)]","pass"),("high(); clouds(-26,10,150,26,4+side","high(); clouds(-58,30,230,40,4+side"),
 ("[Vector((x-.30,y-.42,.86+q)),Vector((x+.30,y-.42,.86+q))],None,la=(.29,.29))","[Vector((x-.20,y-.40,.70+q)),Vector((x+.20,y-.40,.70+q))],[Vector((x-.14,y-.62,.10)),Vector((x+.14,y-.62,.10))],la=(.27,.27),ll=(.36,.36),kpole=((0,-1,.6),(0,-1,.6)))"))
