def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:60]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('hook3.py',("(-34,0,-8),.84)","(36,0,-8),.84)")); ed('cast.py',("(-34,0,-8),.84)","(36,0,-8),.84)"),("glow((255,250,246),.22)","glow((250,250,255),.06)"))
s=open('world.py').read(); i=s.index("    return J\n# ----"); s=s[:i]+"    bpy.context.view_layer.update(); J.gear=[o for o in J.o.children if 16.5<o.location.y<18.5 and o.location.z<-2]\n"+s[i:]; open('world.py','w').write(s)
ed('sh.py',("(-24,0,0)); S_.add","(20,0,0)); S_.add"),("    high(); J=jet(); ps=crewjet(J); C=Rig()","    high(); J=jet(); [setattr(o,'hide_render',True) for o in J.gear]; ps=crewjet(J); C=Rig()"))
