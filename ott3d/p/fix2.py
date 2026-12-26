import re
s=open('world.py').read()
a=s.index("        s.eye=[];s.pup=[]"); b=s.index("        # hair / hats")
s=s[:a]+"""        # hand-drawn face on a patch that hugs the head
        V=[];F_=[];nu,nv_=48,48; RR=R*1.006
        for j in range(nv_+1):
            for i in range(nu+1):
                x=(-1+2*i/nu); z=(-1+2*j/nv_); k=max(1e-6,math.hypot(x,z)); m_=max(abs(x),abs(z)); x,z=x*m_/k*.985,z*m_/k*.985; V.append((x*RR,-math.sqrt(max(0,1-x*x-z*z))*RR*.96,z*RR*.95))
        F_=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv_) for i in range(nu)]; me=bpy.data.meshes.new('face'); me.from_pydata(V,[],F_); me.update(); uv=me.uv_layers.new(name='u'); 
        for lp in me.loops: v=V[lp.vertex_index]; uv.data[lp.index].uv=(.5+.43*v[0]/RR,.5+.43*v[2]/(RR*.95))
        s.img=bpy.data.images.new('face',1000,1000,alpha=True); s.img.alpha_mode='STRAIGHT'; fm=bpy.data.materials.new('face'); fm.use_nodes=True; n=fm.node_tree.nodes; l=fm.node_tree.links; bs=next(x for x in n if x.type=='BSDF_PRINCIPLED'); tx=n.new('ShaderNodeTexImage'); tx.image=s.img; tx.interpolation='Cubic'; tx.extension='CLIP'; l.new(tx.outputs[0],bs.inputs['Base Color']); l.new(tx.outputs[1],bs.inputs['Alpha']); l.new(tx.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.16; bs.inputs['Roughness'].default_value=.6; fc=H.add(add(me,fm,gh,smooth=True)); fc.visible_shadow=False
        s.fk=dict(skin=skin,brow=brow or tuple(int(v*.72) for v in hair),fringe=(hair,style) if style in('boy','girl') else None)
"""+s[b:]
# simple hair shells, no loose tufts
a=s.index("            H.add(ball((0,R*.10,R*.16),R*1.04,hr"); b=s.index("            if style=='boy':")
s=s[:a]+"""            H.add(ball((0,R*.20,R*.10),R*1.03,hr,None,(1.03,.96,1.0),sub=5))
"""+s[b:]
s=s.replace("H.add(ball((0,R*.10,R*.34),R*1.06,cc,None,(1.02,1.0,.86),sub=5))","H.add(ball((0,R*.16,R*.42),R*1.06,cc,None,(1.02,1.0,.80),sub=5))").replace("c.rotation_euler=(math.radians(90-10),0,0); c.location=(0,R*.06,R*.44)","c.rotation_euler=(math.radians(90),0,0); c.location=(0,R*.14,R*.44)").replace("H.add(lathe([(0,R*1.075,0),(R*.13,R*1.075,0)]","H.add(lathe([(0,R*1.085,0),(R*.13,R*1.085,0)]").replace("ball((0,R*.10,R*1.26),R*.11","ball((0,R*.16,R*1.27),R*.11")
a=s.index("    def face(s,expr='panic'"); b=s.index("    def head(s,rot=")
s=s[:a]+"""    def face(s,mood='scared',mo='grit',**k):
        import face2d; a=face2d.draw(mood=mood,mo=mo,**{**s.fk,**k}); s.img.pixels.foreach_set((a[::-1].astype(F32)/255).ravel()); s.img.update()
"""+s[b:]
open('world.py','w').write(s)
f=open('face2d.py').read()   # eyebrows on top of the fringe
i=f.index("        by=y-b-E[3]"); j=f.index("    cv.drawPath(path((474,602)"); br=f[i:j]; f=f[:i]+f[j:]
k=f.index("    return s.toarray("); f=f[:k]+"    for i,sx in enumerate((-1,1)):\n        x,y=500+sx*ex+sh,500; b=E[1]*big\n"+br+f[k:]; open('face2d.py','w').write(f)
h=open('hook1.py').read()
i=h.index("H=cap.neck; R=.66;"); j=h.index("cop=Person("); h=h[:i]+"cap.fk.update(mous=(234,234,240),brow=(206,206,216))\n"+h[j:]
h=re.sub(r"p\.face\('panic',\(-\.75.*?\)\)\n","p.face('scared','grit',look=(-.8*(1-lk),-.45*(1-lk)),t=t,sweat=1)\n",h); h=re.sub(r"p\.face\('panic',\(-\.25.*?\)\)\n","p.face('scared','wavy',look=(-.55,-.25),t=t+.3,sweat=1)\n",h)
h=re.sub(r"cap\.face\('panic'.*?\); cap\.limbs","cap.face('shock','a',look=(.05,.5),t=t,sweat=1); cap.limbs",h); h=re.sub(r"cop\.face\('panic'.*?\); cop\.limbs","cop.face('scared','grit',look=(-.2,.5),t=t+.6,sweat=1); cop.limbs",h)
h=h.replace("(-13+2*u,","(13-2*u,").replace("jz=4.55-.45*u","jz=4.0-.55*u").replace("jy=6.6-2.6*u-.9*u*u","jy=6.4-2.2*u-.8*u*u")
open('hook1.py','w').write(h)
