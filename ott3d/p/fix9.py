s=open('world.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b,1)
R("class Person:","FACES=[]\nclass Person:"); R("fc.visible_shadow=False","fc.visible_shadow=False; FACES.append(fc)")
R("r.filepath=path+'_l.exr'; bpy.ops.render.render(write_still=True)","r.filepath=path+'_l.exr'; [setattr(o,'hide_render',True) for o in FACES]; bpy.ops.render.render(write_still=True); [setattr(o,'hide_render',False) for o in FACES]")
i=s.index("        J.add(beam((sx*.10,.86,.62)"); j=s.index("    # dark cockpit tub"); s=s[:i]+s[j:]; s=s.replace("    for sx in(-1,1):\n    # dark cockpit tub","    # dark cockpit tub")
R("so=f.modifiers.new","f.pass_index=7700; so=f.modifiers.new"); R("e=np.maximum(e,np.clip((1-np.sum(sh(N)*N,2))*1.4-.5,0,1)*.5*~fl)","e=np.maximum(e,np.clip((1-np.sum(sh(N)*N,2))*1.4-.5,0,1)*.5*~fl*((ID!=7700)|(sh(ID)!=7700)))")
open('world.py','w').write(s)
for fn in('hook1.py','hook3.py'):
    h=open(fn).read(); i=h.index("; SC=(("); j=h.index("\ndef flutter"); h=h[:i]+h[j:]; i=h.index("    bpy.context.view_layer.update(); F=b.fork"); j=h.index("    for sx,o in getattr"); h=h[:i]+h[j:]; open(fn,'w').write(h)
