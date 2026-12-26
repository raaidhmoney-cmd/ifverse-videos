def ed(fn,*P):
    s=open(fn).read()
    for a,b in P: assert a in s,(fn,a[:70]); s=s.replace(a,b)
    open(fn,'w').write(s)
ed('sh.py',
 ("(-1.02,-2.2,-1.5+1.5*k)","(-1.02,-2.2,.42*(1-ez(t,0,.13))+.05*math.sin(math.pi*min(1,max(0,(t-.13)/.16))))"),
 ("y=62-76*k","y=48-62*k"),
 # A2
 ("terminal(-70,False); D.nd","box((0,-150,-.02),(400,200,.10),mat((126,184,84),.15,.3,rough=.95),g=7601); [tree(x+.7*math.sin(x),-58-3*math.sin(x*3),0,9+2.5*math.sin(x*1.7),((84,160,78),(112,180,80),(66,144,84))[int(abs(x))%3]) for x in np.arange(-46,47,5.2)]; D.al.energy=0; D.nd"),
 ("aim(cam,(.42-.06*e,1.62-.42*e,5.42-.02*e),(.30,-.7,4.86),26); D.fl.energy=26","aim(cam,(.40-.06*e,1.02-.30*e,5.34-.04*e),(.30,-.7,4.80),26); D.fl.energy=22"),
)
s=open('sh.py').read()
# the pointing hand becomes a part that other shots can use
i=s.index("    H=Rig(); g_=grp(); H.add(ball((0,.14,0)"); j=s.index("\n",i); line=s[i+4:j]
s=s[:i]+"    H=hand()\n"+s[j+1:]
s=s.replace("def A2():","def hand():\n    sk=mat((250,204,168),0,rough=.55); sl=mat((44,60,116),0,rough=.8); gd=mat((250,200,80),0,rough=.3,metal=.4)\n    "+line+"; return H\ndef A2():")
# engines
a=s.index("def eng(side,w0):"); b=s.index("def B2a():")
s=s[:a]+'''def eng(side,w0):
    from bpy_extras.object_utils import world_to_camera_view as wv
    high(); clouds(-58,30,230,40,4+side,70,(8,17)); e=Engine(); wg=mat((176,186,206),.05,1,rough=.35); s=side; e.r.add(slab([(-s*6,2.4,2.0),(-s*6,9,2.0),(s*12,14,3.2),(s*12,11.6,3.2)],(.7,.5,.16,.16),wg))
    hb=e.fan.add(ball((0,-.20,0),.40,mat((58,64,100),0,rough=.3),None,(1,1.2,1))); wm=mat((252,250,246),0,rough=.5); sw=Tube(wm,.034) if False else None
    for q in range(26): a=q/25*2*math.pi*1.25; r_=.05+.30*q/25; e.fan.add(ball((r_*math.cos(a),-.20-.48*math.sqrt(max(0,1-(r_/.40)**2)),r_*math.sin(a)),.030+.022*q/25,wm,None,(1,.5,1)))
    fire,_f=glow((255,150,50),3.); core=e.r.add(cyl((0,.90,0),(0,.93,0),1.06,fire,seg=64)); L=lamp((0,.2,.1),(255,160,70),.5,e.r)[0]; D_=NM
    def f(t,u):
        t1=w0; ph=lambda x:1000*min(x,t1)+(0 if x<t1 else 1000/3.4*(1-math.exp(-(x-t1)*3.4))); a=ph(t); e.fan.at(rot=(0,-s*a,0)); q=max(0,t-t1); cg=(q>0)*math.exp(-q*4.5)
        e.r.at((.05*math.sin(t*50)*(.5 if t<t1 else 0)+.16*cg*math.sin(q*44),0,.16*cg*math.sin(q*33)),(0,5*s*math.sin(q*24)*cg,-s*20)); fl=1. if t<t1 else (1.9 if q<.05 else .15 if q<.10 else 1.3 if q<.15 else .05 if q<.21 else .5 if q<.25 else 0.); _f(2.6*fl+.0,(255,150,50) if fl>.02 else (30,28,44)); L.energy=70*fl
        aim(cam,Vector((-s*1.7,-5.6+.8*u,.35))+shake(t,.07*cg),(s*.13,0,.20),27); bpy.context.view_layer.update(); c=wv(sc,cam,e.fan.o.matrix_world@Vector((0,0,0))); d=wv(sc,cam,e.fan.o.matrix_world@Vector((1.12,0,0))) ; R0=math.hypot((d.x-c.x)*1080,(d.y-c.y)*1920); json.dump([c.x*1080,(1-c.y)*1920,R0,ph(t+1/60)-ph(t-1/60)],open(f'r/{D_}{int(round(t*30)):03d}.json','w'))
    return f
'''+s[b:]
# dead screens: two hands tapping them
s=s.replace("order=[0,3,5,2,6,1,7,4]\n    def f(t,u):","order=[0,3,5,2,6,1,7,4]; D.C.add(box((0,-.72,-5.4),(4.4,.10,7),mat((86,82,104),.05,2,rough=.6))); H1=hand(); H2=hand()\n    def f(t,u):\n        tp=lambda p:.10*abs(math.sin(t*13+p)); en=ez(t,.18,.3); H1.at((.98+.03*math.sin(t*4),-.30+tp(0)+.9*(1-en),60-1.22-.6*(1-en)),(-30,0,14)); H2.at((-.02+.03*math.sin(t*5),-.30+tp(1.6)+.9*(1-en),60-1.24-.6*(1-en)),(-30,0,-14))")
s=s.replace("aim(cam,Vector((.52,1.02-.34*e,60+.36-.10*e))+shake(t,.012),(.44,-.75,60-.80),25)","aim(cam,Vector((.52,1.12-.16*e,60+.36-.06*e))+shake(t,.012),(.52,-.75,60-.74),23.5)")
s=s.replace("e=ez(t,0,DUR*1.05); aim(cam,(-.02,-3.05+.75*e,2.36-.10*e),(-.02,1.6,1.18),24)","""dd=wt('dead')-.08; e=ez(t,0,dd*1.3)
        if t<dd: aim(cam,(-.02,-3.05+.55*e,2.30-.10*e),(-.02,1.6,1.14),24)
        else:
            v=t-dd; p=P[1][0]; p.face('shock','m' if v<.72 or v>.86 else 'wavy',look=(-.75*ez(v,.14,.07)+1.5*ez(v,.52,.08),.02),t=t,sweat=1,blink=B(v,.44,.98),big=1.12,pup=.8,up=12); p.head((1+3*max(0,math.sin(min(1,max(0,(v-.70)/.22))*math.pi)),0,2*math.sin(t*2)),(0,-.03,0)); e=ez(v,0,1.0); aim(cam,(-.02,-1.42+.22*e,1.72),(-.02,.68,1.42),27)""")
open('sh.py','w').write(s)
