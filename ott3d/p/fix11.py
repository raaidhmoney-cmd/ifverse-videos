f=open('face2d.py').read()
def R(a,b):
    global f
    assert a in f,a[:60]; f=f.replace(a,b,1)
R("big=1.,wide=None)","big=1.,pup=1.,up=0.,tw=0.,jaw=0.,wide=None)"); R("r=a*E[2];","r=a*E[2]*pup;"); R("by=y-b-E[3]; tl=E[4]","by=y-b-E[3]-up-(tw*sx); tl=E[4]*(1+up/60)")
R("    my=712","    my=712+jaw"); open('face2d.py','w').write(f)
h=open('hook1.py').read()
def H(a,b):
    global h
    assert a in h,a[:60]; h=h.replace(a,b,1)
H("p.face('scared','grit',look=(.85*(1-lk),-.5*(1-lk)-.05),t=t,sweat=1)","""
        if i==0:
            w=ez(min(1,max(0,(t-.72)/.12))); w0=ez(min(1,t/.12)); bl=max(0,1-abs(t-.60)/.085); po=1+.10*math.sin(min(1,max(0,(t-.72)/.25))*math.pi)
            p.face('scared','grit',look=(.85*(1-lk),-.5*(1-lk)-.05),t=t,sweat=1,blink=min(1,bl),big=(1.06+.16*w)*po,pup=1-.26*w,up=6*math.sin(t*9)*(1-w)+26*w,tw=3*math.sin(t*23),jaw=5*math.sin(t*41)*(.5+w))""")
H("look=(-.7,-.4),","look=(-.7,-.4),blink=max(0,1-abs(t-.95)/.08),big=1.05+.12*ez(min(1,max(0,(t-1.0)/.12))),pup=1-.2*ez(min(1,max(0,(t-1.0)/.12))),up=8+6*math.sin(t*7),jaw=3*math.sin(t*37),"); open('hook1.py','w').write(h)
h=open('hook2.py').read()
H("look=(.06*math.sin(t*3),.02),t=t,sweat=1,blink=bl","look=(.06*math.sin(t*3),.02),t=t,sweat=1,blink=max(0,1-abs(t-.12)/.075),big=1.0+.14*min(1,max(0,(t-.18)/.09))+.05*math.sin(t*15),pup=1-.24*min(1,max(0,(t-.18)/.09)),up=(20*max(0,math.sin((t-.18)*13)) if t>.18 else -8),tw=7*math.sin(t*10)")
h=h.replace("look=(-.35,.25),t=t+.6,sweat=1","look=(-.35+.75*min(1,max(0,(t-.35)/.1)),.25),t=t+.6,sweat=1,up=8*math.sin(t*12),jaw=5*math.sin(t*43)"); h=h.replace("bl=1 if f in(25,26) else 0","bl=0"); open('hook2.py','w').write(h)
h=open('hook3.py').read()
H("p.face('shock',('grit','wavy')[i],look=(-s*.35*lk,-.35*lk),t=t+i*.3,sweat=1)","w=min(1,max(0,(t-.75)/.12)); p.face('shock',('grit','wavy')[i] if (w<.5 or i==0) else 'o',look=(-s*.35*lk,-.35*lk),t=t+i*.3,sweat=1,big=1+.12*w,pup=1-.2*w,up=20*w,jaw=5*math.sin(t*41+i),blink=max(0,1-abs(t-.68)/.08))"); open('hook3.py','w').write(h)
