s=open('world.py').read()
s=s.replace("    # dark cockpit tub","    J.add(ball((0,.10,-.82),.30,wh,f.pass_index,(1.1,.42,1),sub=4))\n    # dark cockpit tub").replace("cl=((230,420,120),(900,250,140),(640,640,70))","cl=((210,400,120),(900,250,140),(985,760,60))"); open('world.py','w').write(s)
g=open('hook2.py').read()
g=g.replace("tie=mat((26,30,54)","tie=mat((206,44,52)").replace("fl.energy=74","fl.energy=92").replace("world((168,176,236),.55)","world((196,196,236),.95)").replace("yo=Rig();","[setattr(h.o,'scale',(.80,)*3) for p in(cap,cop) for h in p.hands]\nyo=Rig();")
g=g.replace("return 'wavy' if not HV else 'e'","return 'grit'"); open('hook2.py','w').write(g)
h=open('hook3.py').read()
h=h.replace("at((1.02,-.92,-.16),(-32,0,-14)); C.add(box((1.02,-1.02,-.34),(.42,.22,.30),dk,bev=.05))","at((.88,-.98,-.12),(-34,0,-8),.92); C.add(box((.88,-1.12,-.36),(.30,.16,.30),dk,bev=.05))").replace("for x in(.62,.40): C.add(cyl","for x in(.42,.22): C.add(cyl")
h=h.replace("((.98,-.02)[i]","((1.02,-.36)[i]").replace("d=19-11.0*u**.9","d=19-12.0*u**.9").replace(",4*math.sin(t*4+i)),1.3)",",4*math.sin(t*4+i)),1.45)"); open('hook3.py','w').write(h)
import json; W=json.load(open('/home/claude/qt/s10/k0_9.json')); LEAD=.06; V=[]
M=dict(a='a',e='e',i='e',o='o',u='u',y='e',w='u',m='m',b='m',p='m',f='f',v='f',l='l',s='s',k='e',d='l',n='l',g='e',r='r',h='e',t='s',z='s')
for w,a,b,_ in W:
    c=[M[x] for x in w.lower() if x in M]; c=[x for i,x in enumerate(c) if i==0 or x!=c[i-1]]; n=max(1,min(len(c),int((b-a)/.055))); c=[c[int(i*len(c)/n)] for i in range(n)]; V+=[(x,a+LEAD+(b-a)*i/n,a+LEAD+(b-a)*(i+1)/n) for i,x in enumerate(c)]
json.dump(V,open('hookvis.json','w')); print(V[8:20])
