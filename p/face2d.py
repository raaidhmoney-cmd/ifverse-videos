"""hand-drawn faces that sit on the 3D heads. canvas 1000x1000, head radius = 430 px, centre 500,500 (y down)"""
import skia,math,numpy as np
S=1000; INK=(34,22,38)
def P(c,w=0,a=255):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*c,a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def path(*a):
    q=skia.Path()
    for x in a:
        if len(x)==2: q.moveTo(*x)
        elif len(x)==4: q.quadTo(*x)
        elif len(x)==6: q.cubicTo(*x)
        elif len(x)==3: q.lineTo(x[0],x[1])
    return q
def oval(x,y,a,b): q=skia.Path(); q.addOval(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b)); return q
def fill(cv,q,c,ink=15): cv.drawPath(q,P(c)); ink and cv.drawPath(q,P(INK,ink))
dk=lambda c,f=.75:tuple(int(v*f) for v in c)
def mouth(cv,kind,x,y,k,t,skin):
    w=k
    if kind=='grit':                                   # clenched teeth, corners pulled down
        W_,H_=128*w,46*w; j=4*math.sin(t*47); q=path((x-W_,y+H_*.75+j),(x-W_*.96,y-H_*.75,x-W_*.42,y-H_*.82,x,y-H_*.82),(x+W_*.42,y-H_*.82,x+W_*.96,y-H_*.75,x+W_,y+H_*.75+j),(x+W_*.94,y+H_*1.15,x+W_*.4,y+H_*.78,x,y+H_*.74),(x-W_*.4,y+H_*.78,x-W_*.94,y+H_*1.15,x-W_,y+H_*.75+j)); q.close()
        cv.drawPath(q,P((255,255,255))); cv.save(); cv.clipPath(q,doAntiAlias=True); cv.drawPath(path((x-W_,y+H_*.5),(x,y-H_*.22,x+W_,y+H_*.5)),P(INK,8)); [cv.drawLine(x+i*W_*.30,y-H_*1.1,x+i*W_*.33,y+H_*1.3,P(INK,8)) for i in(-2.45,-1.5,-.5,.5,1.5,2.45)]; cv.restore(); cv.drawPath(q,P(INK,15))
    elif kind=='wavy':
        q=skia.Path(); n=40
        for i in range(n+1): u=i/n; X=x-92*w+184*w*u; Y=y+13*w*math.sin(u*4*math.pi+t*16)+10*(2*u-1)**2; (q.moveTo if i==0 else q.lineTo)(X,Y)
        cv.drawPath(q,P(INK,17))
    elif kind=='scream':                               # wide open, corners dragged down: fear, never a grin
        W_,H_=104*w,(98+9*math.sin(t*29))*w; X_=x+3*math.sin(t*51)
        q=path((X_-W_,y+H_*.72),(X_-W_*.82,y-H_*.35,X_-W_*.45,y-H_*.66,X_,y-H_*.66),(X_+W_*.45,y-H_*.66,X_+W_*.82,y-H_*.35,X_+W_,y+H_*.72),(X_+W_*.96,y+H_*1.06,X_+W_*.55,y+H_*.90,X_,y+H_*.90),(X_-W_*.55,y+H_*.90,X_-W_*.96,y+H_*1.06,X_-W_,y+H_*.72)); q.close()
        cv.drawPath(q,P((86,18,38))); cv.save(); cv.clipPath(q,doAntiAlias=True)
        cv.drawRect(skia.Rect.MakeLTRB(X_-W_,y-H_,X_+W_,y-H_*.36),P((255,255,255)))
        cv.restore(); cv.drawPath(q,P(INK,15))
    elif kind=='smile': cv.drawPath(path((x-70*w,y-8),(x,y+44*w,x+70*w,y-8)),P(INK,16))
    elif kind=='m': cv.drawPath(path((x-58*w,y+8),(x,y-10,x+58*w,y+8)),P(INK,16))
    else:                                              # speaking shapes: small, flat on top, teeth and tongue inside
        W_,H_,te={'yell':(112,128,1),'a':(82,84,1),'e':(100,52,1),'o':(56,72,0),'u':(38,42,0),'l':(80,58,1),'s':(94,34,2),'f':(78,26,1),'r':(56,44,0),'wow':(96,72,2)}[kind]; W_*=w; H_*=w; y0=y-H_*.45
        q=path((x-W_,y0+10*w),(x-W_*.7,y0-8*w,x+W_*.7,y0-8*w,x+W_,y0+10*w),(x+W_*1.02,y0+H_*.9,x+W_*.5,y0+H_*1.25,x,y0+H_*1.25),(x-W_*.5,y0+H_*1.25,x-W_*1.02,y0+H_*.9,x-W_,y0+10*w)); q.close(); cv.drawPath(q,P((96,24,42))); cv.save(); cv.clipPath(q,doAntiAlias=True)
        if te!=2:                                        # a clear tongue: raised pink mound with a centre groove
            cv.drawPath(oval(x,y0+H_*1.20,W_*.70,H_*.60),P((242,112,124))); cv.drawPath(oval(x,y0+H_*1.20,W_*.70,H_*.60),P((168,48,68),6)); cv.drawPath(path((x,y0+H_*.72),(x+3*w,y0+H_*.92,x,y0+H_*1.14)),P((184,58,80),7))
        if te: cv.drawRect(skia.Rect.MakeLTRB(x-W_,y0-20,x+W_,y0+max(12,H_*.30)),P((255,255,255)))
        if te==2: cv.drawRect(skia.Rect.MakeLTRB(x-W_,y0+H_*.72,x+W_,y0+H_*1.4),P((255,255,255)))
        cv.restore(); cv.drawPath(q,P(INK,14))
def gaze(t,seed=0,amp=.10):
    """quick natural eye jumps with tiny drift between them"""
    import random; s=0.; k=0; g=random.Random(seed); p=(0,0); c=(0,0)
    while True:
        d=g.uniform(.22,.62); n=(g.uniform(-1,1)*amp,g.uniform(-1,1)*amp*.7)
        if s+d>t: u=min(1,(t-s)/.05); u=u*u*(3-2*u); return (p[0]+(c[0]-p[0])*u+.012*math.sin(t*7+seed),p[1]+(c[1]-p[1])*u+.010*math.sin(t*9+seed))
        s+=d; p=c; c=n
def blinkat(t,*at):
    """fast close, short hold, slower open"""
    v=0.
    for a in at:
        d=t-a
        if -.07<d<0: v=max(v,((d+.07)/.07)**1.6)
        elif 0<=d<.035: v=1.
        elif .035<=d<.17: v=max(v,(1-(d-.035)/.135)**1.8)
    return v
def draw(skin=(250,204,168),brow=(110,64,40),iris=(92,56,34),mood='scared',mo='grit',look=(0,0),blink=0.,t=0.,fringe=None,mous=None,sweat=0.,hy=0,big=1.,pup=1.,up=0.,tw=0.,jaw=0.,lashes=False,glasses=None,freckles=False,wide=None):
    iris2=iris if isinstance(iris[0],tuple) else (iris,iris); s=skia.Surface(S,S); cv=s.getCanvas(); cv.clear(0); cv.translate(0,hy)
    iris2=((2,6,20),)*2
    E=dict(scared=(74,84,.40,58,24,1),calm=(62,70,.62,26,0,1),angry=(66,58,.55,8,-24,1),sad=(66,72,.58,34,20,1),happy=(64,72,.64,34,4,1),shock=(80,92,.34,66,10,1),terror=(78,90,.24,26,46,1))[mood]
    sh=(4.0 if mood=='terror' else 1.3)*math.sin(t*51) if mood in('scared','shock','terror') else 0
    for sx in(-1,1): cv.drawPath(oval(500+sx*262,622,52,32),P((255,120,110),0,105))
    ex=128
    for i,sx in enumerate((-1,1)):
        iris=iris2[i]; x,y=500+sx*ex+sh,500; a,b=E[0]*big,E[1]*big; q=oval(x,y,a,b); bl=min(1.,max(0.,blink)); lidc=dk(skin,.955); lash=(46,28,34)
        # a relaxed eye always wears a little lid; fear pulls it away
        rest={'calm':.16,'happy':.12,'sad':.22,'angry':.10,'scared':.05,'shock':.0,'terror':.0}[mood]; L=rest+(1-rest)*bl; wide_=1+.10*math.sin(math.pi*bl); a2=a*wide_
        cv.drawPath(q,P((255,255,255))) if (L<.93 and bl<=.05) else None
        if L<.93:
            cv.save(); cv.clipPath(q,doAntiAlias=True)
            if bl>.05:   # blinking: show only what is below the lid, no painted lid patch (it showed as ghost circles)
                yy_=y-b+2*b*(rest+(.55-rest)*bl); bw_=b*(.30-.62*L); m_=skia.Path(); m_.moveTo(x-a2*1.3,yy_+bw_*.45); m_.lineTo(x-a2,yy_+bw_*.45); m_.quadTo(x,yy_-bw_*1.1,x+a2,yy_+bw_*.45); m_.lineTo(x+a2*1.3,yy_+bw_*.45); m_.lineTo(x+a*1.3,y+b*1.6); m_.lineTo(x-a*1.3,y+b*1.6); m_.close(); cv.clipPath(m_,doAntiAlias=True)
            cv.drawPath(q,P((255,255,255))) if bl>.05 else None
            cv.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(0,y-b),skia.Point(0,y+b)],[skia.Color(150,150,190,150),skia.Color(255,255,255,0),skia.Color(255,226,216,70)],[0,.42,1])))
            px,py=x+look[0]*a*.55,y+look[1]*b*.50+b*.10*bl; r=a*min(E[2]*pup,.41); R_=r*1.56; hi=tuple(int(v*1.3+8) for v in iris)
            cv.drawCircle(px,py,R_,P(iris))
            for m in range(18): an=m*2*math.pi/18+.1; cv.drawLine(px+math.cos(an)*r*.95,py+math.sin(an)*r*.95,px+math.cos(an)*R_*.93,py+math.sin(an)*R_*.93,P(dk(iris,.62),3.2,130))
            cv.drawCircle(px,py,R_,P(dk(iris,.42),7)); cv.drawCircle(px,py,R_,P((0,4,14))); g1=2.2*math.sin(t*13+i); cv.drawOval(skia.Rect.MakeXYWH(px-r*.98+g1*.4,py-r*1.02,r*.92,r*.80),P((255,255,255))); cv.drawCircle(px+r*.52,py+r*.56,r*.21,P((255,255,255),0,215)); cv.drawPath(path((px-r*.55,py+R_*.70),(px,py+R_*.98,px+r*.55,py+R_*.70)),P((255,255,255),4,90))
            cv.drawOval(skia.Rect.MakeLTRB(x-a*1.05,y-b*1.25,x+a*1.05,y-b*.62),P((60,40,90),0,46))
            if mood=='angry': cv.drawPath(path((x-sx*a*1.4,y-b*.05),(x+sx*a*1.4,y-b*1.0,0),(x+sx*a*1.4,y-b*2,0),(x-sx*a*1.4,y-b*2,0)),P(skin))
            cv.restore()
        yl=y-b+2*b*(rest+(.55-rest)*bl if bl>.05 else L); bow=b*(.30-.62*L)                                     # curved lid: arches when open, cups when closed
        lid=skia.Path(); lid.moveTo(x-a2*1.0,yl+bow*.45); lid.quadTo(x,yl-bow*1.1,x+a2*1.0,yl+bow*.45)
        if L>.02 and bl<=.05:
            k_=skia.Path(lid); k_.lineTo(x+a*1.3,y-b*1.5); k_.lineTo(x-a*1.3,y-b*1.5); k_.close(); cv.save(); cv.clipPath(q,doAntiAlias=True); cv.drawPath(k_,P(lidc)); cv.drawPath(path((x-a*.9,yl+bow*.45-b*.20),(x,yl-bow*1.1-b*.24,x+a*.9,yl+bow*.45-b*.20)),P(dk(skin,.76),6,int(150*min(1,L*2.4)))); cv.restore()
        if L<.93:                                                            # outline: heavy lashes on top, thin below
            top_=max(y-b,(yl+bow*.45-5) if bl>.05 else yl-b*.10); cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x-a*1.5,top_ if L>rest+.03 else y-b*1.3,x+a*1.5,y+b*1.4)); cv.drawPath(q,P(lash,11)); cv.restore()
        if L<=rest+.03:
            top=skia.Path(); top.addArc(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b),198,144); cv.drawPath(top,P(lash,17))
        if L>.06 or L>rest+.03: cv.save(); L<.93 and cv.clipPath(oval(x,y,a+(5.5 if bl>.05 else 7),b+(5.5 if bl>.05 else 7)),doAntiAlias=True); cv.drawPath(lid,P(lash,17)); cv.restore()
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
    cv.drawPath(path((474,602),(500,634,526,602)),P(dk(skin,.52),13))
    my=712+jaw
    if mous:
        mouth(cv,mo,500,my+58,.80 if mo!='grit' else .74,t,skin)
        q=path((500,646),(462,612,384,626,344,694),(396,704,452,712,500,684),(548,712,604,704,656,694),(616,626,538,612,500,646)); q.close(); fill(cv,q,mous,14); cv.drawPath(path((500,650),(500,676,0)),P(dk(mous,.7),8))
    else: mouth(cv,mo,500,my,1.,t,skin)
    if mood=='terror': sweat=1
    for (x,y,o) in ((806,392,0.),(176,430,.5)):
        if sweat>0:
            u=(t*1.15+o)%1; yy=y+120*u*u; al=255; z=min(1,(1-u)*5,u*7);
            if z<.4: continue
            q=path((x,yy-52*z),(x+6*z,yy-14*z,x+34*z,yy+2,x+30*z,yy+28*z),(x+26*z,yy+58*z,x-26*z,yy+58*z,x-30*z,yy+28*z),(x-34*z,yy+2,x-6*z,yy-14*z,x,yy-52*z)); q.close(); cv.drawPath(q,P((126,208,255),0,al)); cv.drawPath(q,P(INK,11*z,al)); cv.drawCircle(x-10*z,yy+26*z,8*z,P((255,255,255),0,al))
    if fringe:
        c,kind=fringe
        if kind=='boy': pts=path((40,330),(120,-60,880,-60,960,330),(880,330,820,352,772,300),(740,352,650,366,600,306),(560,372,470,372,430,304),(380,366,300,356,262,298),(210,366,120,390,40,330))
        else: pts=path((30,520),(40,-40,960,-40,970,520),(900,420,860,380,800,356),(650,330,560,300,540,236),(500,330,330,372,206,372),(130,400,70,450,30,520))
        pts.close(); fill(cv,pts,c,15); [cv.drawPath(path((x,210),(x+dx,270,x+dx*.6,320)),P(dk(c,.72),9)) for x,dx in(((330,-16),(520,10),(690,18)) if kind=='boy' else ((300,-30),(660,40),(760,40)))]
    for i,sx in enumerate((-1,1)):
        x,y=500+sx*ex+sh,500; b=E[1]*big
        by=y-b-E[3]-up-(tw*sx); tl=E[4]*(1+up/60); A=(x-sx*62,by-tl); B=(x+sx*66,by+tl*.95); cv.drawPath(path(A,(x+sx*4,by-tl*.15-20,*B)),P(INK,44)); cv.drawPath(path(A,(x+sx*4,by-tl*.15-20,*B)),P(brow,25))
    return s.toarray(colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if hasattr(skia,'kUnpremul_AlphaType') else s.toarray()
if __name__=='__main__':
    import cv2
    T=[dict(mo='grit',sweat=1,fringe=((150,84,44),'boy'),look=(.1,0)),dict(mo='wavy',sweat=1,fringe=((74,44,34),'girl'),skin=(214,152,108),brow=(60,34,26),look=(-.5,-.3)),dict(mo='grit',mous=(232,232,238),brow=(200,200,210),sweat=1,look=(0,.3)),dict(mo='a',mous=(232,232,238),brow=(200,200,210),sweat=1),dict(mo='e',mous=(232,232,238),brow=(200,200,210)),dict(mo='o',mood='calm',look=(.4,0))]
    o=[]
    for k in T: a=draw(t=.4,**k).astype(np.float32); sk=k.get('skin',(250,204,168)); b=np.zeros((S,S,3),np.float32)+(120,170,220); Y,X=np.mgrid[:S,:S]; b[(X-500)**2+(Y-500)**2<430**2]=sk; al=a[...,3:]/255; o.append(b*(1-al)+a[...,:3]*al)
    im=np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]); cv2.imwrite('r/f.png',cv2.resize(im[...,::-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
