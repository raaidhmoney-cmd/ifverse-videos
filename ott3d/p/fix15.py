import re
f=open('face2d.py').read()
i=f.index("    for i,sx in enumerate((-1,1)):\n        x,y=500+sx*ex+sh,500; a,b=E[0]*big"); j=f.index("    cv.drawPath(path((474,602)")
new='''    for i,sx in enumerate((-1,1)):
        x,y=500+sx*ex+sh,500; a,b=E[0]*big,E[1]*big; q=oval(x,y,a,b); bl=min(1.,max(0.,blink)); lidc=dk(skin,.90); lash=(46,28,34)
        # a relaxed eye always wears a little lid; fear pulls it away
        rest={'calm':.16,'happy':.12,'sad':.22,'angry':.10,'scared':.05,'shock':.0}[mood]; L=rest+(1-rest)*bl; wide_=1+.10*math.sin(math.pi*bl); a2=a*wide_
        cv.drawPath(q,P((255,255,255))) if L<.93 else None
        if L<.93:
            cv.save(); cv.clipPath(q,doAntiAlias=True)
            cv.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-b),skia.Point(0,y+b)],[skia.Color(150,150,190,150),skia.Color(255,255,255,0),skia.Color(255,226,216,70)],[0,.42,1])))
            px,py=x+look[0]*a*.55,y+look[1]*b*.50+b*.10*bl; r=a*E[2]*pup; R_=r*1.42; hi=tuple(min(255,int(v*1.55+30)) for v in iris)
            cv.drawCircle(px,py,R_,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(px,py+R_*.45),R_*1.5,[skia.Color(*hi),skia.Color(*iris),skia.Color(*dk(iris,.55))],[0,.55,1])))
            for m in range(18): an=m*2*math.pi/18+.1; cv.drawLine(px+math.cos(an)*r*.95,py+math.sin(an)*r*.95,px+math.cos(an)*R_*.93,py+math.sin(an)*R_*.93,P(dk(iris,.62),3.2,130))
            cv.drawCircle(px,py,R_,P(dk(iris,.42),7)); cv.drawCircle(px,py,r*.88,P(INK)); g1=2.2*math.sin(t*13+i); cv.drawOval(skia.Rect.MakeXYWH(px-r*.98+g1*.4,py-r*1.02,r*.92,r*.80),P((255,255,255))); cv.drawCircle(px+r*.52,py+r*.56,r*.21,P((255,255,255),0,215)); cv.drawPath(path((px-r*.55,py+R_*.70),(px,py+R_*.98,px+r*.55,py+R_*.70)),P((255,255,255),4,90))
            cv.drawOval(skia.Rect.MakeLTRB(x-a*1.05,y-b*1.25,x+a*1.05,y-b*.62),P((60,40,90),0,46))
            if mood=='angry': cv.drawPath(path((x-sx*a*1.4,y-b*.05),(x+sx*a*1.4,y-b*1.0,0),(x+sx*a*1.4,y-b*2,0),(x-sx*a*1.4,y-b*2,0)),P(skin))
            cv.restore()
        yl=y-b+2*b*L; bow=b*(.30-.62*L)                                     # curved lid: arches when open, cups when closed
        lid=skia.Path(); lid.moveTo(x-a2*1.0,yl+bow*.45); lid.quadTo(x,yl-bow*1.1,x+a2*1.0,yl+bow*.45)
        if L>.02:
            k_=skia.Path(lid); k_.lineTo(x+a*1.3,y-b*1.5); k_.lineTo(x-a*1.3,y-b*1.5); k_.close(); cv.save(); cv.clipPath(q,doAntiAlias=True); cv.drawPath(k_,P(lidc)); cv.drawPath(path((x-a*.9,yl+bow*.45-b*.20),(x,yl-bow*1.1-b*.24,x+a*.9,yl+bow*.45-b*.20)),P(dk(skin,.76),6,int(150*min(1,L*2.4)))); cv.restore()
        if L<.93:                                                            # outline: heavy lashes on top, thin below
            top_=max(y-b,yl-b*.10); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x-a*1.5,top_ if L>rest+.03 else y-b*1.3,x+a*1.5,y+b*1.4)); cv.drawPath(q,P(lash,11)); cv.restore()
        if L<=rest+.03:
            top=skia.Path(); top.addArc(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b),198,144); cv.drawPath(top,P(lash,17))
        if L>.06 or L>rest+.03: cv.save(); L<.93 and cv.clipPath(oval(x,y,a+7,b+7),doAntiAlias=True); cv.drawPath(lid,P(lash,17)); cv.restore()
        n_=3 if lashes else 1                                                # lashes follow the lid
        for m in range(n_):
            u=.62+.30*(m/(max(1,n_-1)) if n_>1 else 1); xs=x+sx*a*u*.98
            if L<=rest+.03: ys=y-b*math.sqrt(max(0,1-(u*.98)**2)); d=(sx*(9+17*u),-19+13*u)
            else: ys=yl+bow*.45*u*u-bow*.35*(1-u*u); w_=1-2*L; d=(sx*(11+16*u),-17*w_+5)
            cv.drawPath(path((xs,ys),(xs+d[0]*.55,ys+d[1]*.35,xs+d[0],ys+d[1])),P(lash,8.5))
        cv.drawPath(path((x-a*1.02,y-b*1.02-9*(1-bl)+b*.35*bl),(x-a*.1,y-b*1.30-10*(1-bl)+b*.50*bl,x+a*1.02,y-b*1.02-9*(1-bl)+b*.35*bl)),P(dk(skin,.72),7,150))      # crease
        cv.drawPath(path((x-a*.62,y+b*1.13),(x,y+b*1.30,x+a*.62,y+b*1.13)),P(dk(skin,.76),6,120))                       # lower lid
        if glasses: cv.drawPath(oval(x,y+4,104,104),P(INK,24)); cv.drawPath(oval(x,y+4,104,104),P(glasses,11)); cv.drawPath(path((x-58,y-40),(x-40,y-66,x-14,y-78)),P((255,255,255),9,170))
    if glasses: cv.drawPath(path((478,488),(500,470,522,488)),P(INK,24)); cv.drawPath(path((478,488),(500,470,522,488)),P(glasses,11)); [cv.drawLine(500+q*232,490,500+q*420,470,P(INK,22)) for q in(-1,1)]; [cv.drawLine(500+q*232,490,500+q*420,470,P(glasses,10)) for q in(-1,1)]
    if freckles: [cv.drawCircle(500+q*dx,dy,6.5,P(dk(skin,.72),0,190)) for q in(-1,1) for dx,dy in((232,592),(268,582),(300,600),(250,618),(286,626))]
'''
f=f[:i]+new+f[j:]
f=f.replace("jaw=0.,wide=None)","jaw=0.,lashes=False,glasses=None,freckles=False,wide=None)")
f=f.replace("def draw(skin","""def gaze(t,seed=0,amp=.10):
    \"\"\"quick natural eye jumps with tiny drift between them\"\"\"
    import random; s=0.; k=0; g=random.Random(seed); p=(0,0); c=(0,0)
    while True:
        d=g.uniform(.22,.62); n=(g.uniform(-1,1)*amp,g.uniform(-1,1)*amp*.7)
        if s+d>t: u=min(1,(t-s)/.05); u=u*u*(3-2*u); return (p[0]+(c[0]-p[0])*u+.012*math.sin(t*7+seed),p[1]+(c[1]-p[1])*u+.010*math.sin(t*9+seed))
        s+=d; p=c; c=n
def blinkat(t,*at):
    \"\"\"fast close, short hold, slower open\"\"\"
    v=0.
    for a in at:
        d=t-a
        if -.07<d<0: v=max(v,((d+.07)/.07)**1.6)
        elif 0<=d<.035: v=1.
        elif .035<=d<.17: v=max(v,(1-(d-.035)/.135)**1.8)
    return v
def draw(skin""",1)
open('face2d.py','w').write(f)
s=open('world.py').read()
def R(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)
R("(1 if stripe and i in(2,4) else 0)","(1 if stripe and i in band else 0)"); R("capb=(238,120,40)):","capb=(238,120,40),band=(3,),fx={}):"); R("if style in('boy','girl') else None)\n        if style=='cap'","if style in('boy','girl') else None); s.fk.update(fx)\n        if style=='cap'")
R("        if style=='cap':\n","""        if style=='curly':
            H.add(ball((0,R*.22,R*.12),R*1.00,hr,None,(1.02,.94,.98),sub=5)); gc=grp(); rc=random.Random(4)
            for q in range(34):
                th=rc.uniform(-.55,3.7); ph=rc.uniform(.05,1.12); d=(math.cos(th)*math.sin(ph),math.sin(th)*math.sin(ph),math.cos(ph))
                if d[1]<-.30 and d[2]<.72: continue
                H.add(ball((d[0]*R*1.02,d[1]*R*.98+R*.06,d[2]*R*1.02+R*.05),R*rc.uniform(.20,.29),hr,gc,bump=.12,sub=3))
            for q in range(6): a=math.radians(-50+20*q); H.add(ball((math.sin(a)*R*.72,-R*.58*math.cos(a)-R*.05,R*(.72+.06*math.cos(a*2))),R*.21,hr,gc,bump=.12,sub=3))
        if style=='cap':
""") if s.count("        if style=='cap':\n")==1 else print('cap count',s.count("        if style=='cap':\n"))
open('world.py','w').write(s)
A="Person(style='boy',shirt=(255,146,44),stripe=(255,244,224),pants=(44,66,132),shoe=(226,62,54),hair=(206,96,40),capc=(48,120,226),capb=(250,248,240),band=(3,),fx=dict(freckles=True))"
B="Person(style='curly',shirt=(70,186,120),pants=(208,150,62),shoe=(70,90,170),hair=(44,32,38),skin=(206,146,102),fx=dict(glasses=(226,64,60)))"
for fn in('hook1.py','hook3.py'):
    h=open(fn).read(); h=re.sub(r"Person\(style='boy'.*?\),Bike\(\(255,196,56\)\)",lambda m:A+",Bike((236,64,60))",h); h=re.sub(r"Person\(style='girl'.*?\),Bike\(\(240,110,170\)\)",lambda m:B+",Bike((250,206,70))",h); assert "curly" in h and "255,146,44" in h; open(fn,'w').write(h)
h=open('hook1.py').read()
def H(a,b):
    global h
    assert a in h,a[:70]; h=h.replace(a,b)
H("bl=max(0,1-abs(t-.60)/.085)","g_=face2d.gaze(t,3,.09); bl=face2d.blinkat(t,.55,1.22)"); H("look=(.85*(1-lk),-.5*(1-lk)-.05)","look=(.85*(1-lk)+g_[0],-.5*(1-lk)-.05+g_[1])")
H("look=(-.7,-.4),blink=max(0,1-abs(t-.95)/.08)","look=(-.7+face2d.gaze(t,8,.12)[0],-.4+face2d.gaze(t,8,.12)[1]),blink=face2d.blinkat(t,.30,.95)")
H("from world import *;" if "from world import *;" in h else "from world import *","from world import *; import face2d;" if "from world import *;" in h else "from world import *; import face2d")
H("jy=5.6-1.9*u-.8*u*u; jz=5.0-.72*u","sw_=math.exp(-t*7.5); jy=5.6-1.9*u-.8*u*u+2.6*sw_; jz=5.0-.72*u+1.15*sw_-.10*math.exp(-t*5)*math.sin(t*16)")
H("cap.face('shock','a',look=(.05,.5),t=t,sweat=1)","cap.face('shock','a',look=(.05+face2d.gaze(t,1,.2)[0],.5),t=t,sweat=1,blink=face2d.blinkat(t,.8))"); H("look=(-.2,.5),t=t+.6,sweat=1","look=(-.2+face2d.gaze(t,2,.2)[0],.5),t=t+.6,sweat=1,blink=face2d.blinkat(t,.42,1.2)"); open('hook1.py','w').write(h)
h=open('hook2.py').read(); H("import json;","import json,face2d;"); H("look=(.06*math.sin(t*3),.02)","look=(face2d.gaze(t,5,.10)[0],face2d.gaze(t,5,.10)[1])"); H("blink=max(0,1-abs(t-.12)/.075)","blink=face2d.blinkat(t,.10,.74)"); H("t=t+.6,sweat=1,up=8","t=t+.6,sweat=1,blink=face2d.blinkat(t,.31),up=8"); open('hook2.py','w').write(h)
h=open('hook3.py').read(); H("from world import *","from world import *; import face2d"); H("look=(-s*.35*lk,-.35*lk)","look=(-s*.35*lk+face2d.gaze(t,6+i,.08)[0],-.35*lk+face2d.gaze(t,6+i,.08)[1])"); H("blink=max(0,1-abs(t-.68)/.08)","blink=face2d.blinkat(t,.62+.13*i,1.28-.2*i)"); open('hook3.py','w').write(h)
import importlib,face2d,cv2,numpy as np
o=[]
for kw in(dict(freckles=True),dict(freckles=True,blink=.35),dict(freckles=True,blink=.7),dict(freckles=True,blink=1),dict(mood='shock',mo='a',mous=(234,234,240),brow=(206,206,216),hy=37,big=1.14,pup=.76),dict(glasses=(226,64,60),mo='wavy',skin=(206,146,102),look=(-.7,-.4)),dict(mood='calm',mo='smile'),dict(lashes=True,mood='calm',mo='m',blink=.4)):
    sk=kw.get('skin',(250,204,168)); a=face2d.draw(t=.4,**kw).astype(np.float32); al=a[...,3:]/255; o.append((np.zeros((1000,1000,3))+sk)*(1-al)+a[...,:3]*al)
c=[x[180:880,80:920] for x in o]; cv2.imwrite('r/f.png',cv2.resize(np.vstack([np.hstack(c[:4]),np.hstack(c[4:])])[...,::-1].astype(np.uint8),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
