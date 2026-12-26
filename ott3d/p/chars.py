import skia, math
INK=skia.Color(30,20,32); T=0.
W,H=1400,1800
def C(c): return skia.Color(*c)
def P(c,s=None,w=0,cap=True):
    p=skia.Paint(AntiAlias=True,Color=C(c) if isinstance(c,tuple) else c)
    if s: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def dk(c,f=.78): return tuple(int(x*f) for x in c)
def lt(c,f=.35): return tuple(int(x+(255-x)*f) for x in c)
def curve(a,b,c):
    p=skia.Path(); p.moveTo(*a); 
    q=(2*b[0]-(a[0]+c[0])/2, 2*b[1]-(a[1]+c[1])/2); p.quadTo(*q,*c); return p
def shape(cv,path,col,ink=17,shade=True):
    cv.drawPath(path,P(col))
    if shade:
        b=path.getBounds(); cv.save(); cv.clipPath(path,doAntiAlias=True)
        p2=skia.Path(path); p2.offset(-b.width()*.13,-b.height()*.05)
        d=skia.Op(path,p2,skia.kDifference_PathOp)
        if d: cv.drawPath(d,P(dk(col,.74)))
        p3=skia.Path(path); p3.offset(b.width()*.05,b.height()*.045)
        l=skia.Op(path,p3,skia.kDifference_PathOp)
        if l: cv.drawPath(l,P(lt(col,.38)))
        cv.restore()
        b=path.getBounds(); g=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(b.left(),b.top()),skia.Point(b.right(),b.bottom())],[skia.Color(255,250,226,64),skia.Color(255,250,226,0),skia.Color(40,24,70,0),skia.Color(40,24,70,58)],[0,.42,.55,1])); cv.drawPath(path,g)
    cv.drawPath(path,P(INK,1,ink))
def hand(cv,h,col,kind,side):
    x,y=h
    if kind=='open':
        for a,l in((-62,64),(-28,80),(4,82),(34,72)): r=math.radians(a*(1+.13*math.sin(T*11+x*.013))+3*math.sin(T*9+a+x*.01)-90+side*12); e=(x+math.cos(r)*l,y+math.sin(r)*l); cv.drawLine(x,y,*e,P(INK,1,44))
        for a,l in((-62,64),(-28,80),(4,82),(34,72)): r=math.radians(a*(1+.13*math.sin(T*11+x*.013))+3*math.sin(T*9+a+x*.01)-90+side*12); e=(x+math.cos(r)*l,y+math.sin(r)*l); cv.drawLine(x,y,*e,P(col,1,22))
        r=math.radians(180 if side>0 else 0); e=(x+math.cos(r)*62,y-6); cv.drawLine(x,y+6,*e,P(INK,1,46)); shape(cv,oval(x,y,46,43),col,15); cv.drawLine(x,y+6,*e,P(col,1,24)); cv.drawPath(curve((x-20,y+14),(x,y+24),(x+20,y+12)),P(dk(col,.7),1,7)); return
    shape(cv,oval(x,y,50,44),col,15)
    if kind=='grip':
        for q in(-22,2,26): cv.drawPath(curve((x+q,y-38),(x+q+3,y-20),(x+q,y-4)),P(dk(col,.55),1,8))
        t=(x+side*-40,y+16); cv.drawLine(x-side*10,y+20,*t,P(INK,1,42)); cv.drawLine(x-side*10,y+20,*t,P(col,1,20))
def oval(cx,cy,rx,ry):
    p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx-rx,cy-ry,cx+rx,cy+ry)); return p
def poly(pts,r=0):
    p=skia.Path(); p.addPoly([skia.Point(*q) for q in pts],True)
    return p
def rpoly(cv,pts,col,r=22,ink=17):
    # rounded polygon through path effect
    pa=skia.Paint(PathEffect=skia.CornerPathEffect.Make(r)); q=skia.Path(); pa.getFillPath(poly(pts),q); shape(cv,q,col,ink)
def limb(cv,a,b,c,col,w=54,ink=15):
    p=curve(a,b,c); cv.drawPath(p,P(INK,1,w+2*ink)); cv.drawPath(p,P(col,1,w))
    p2=skia.Path(p); p2.offset(-w*.16,-w*.1); cv.drawPath(p2,P(lt(col,.22),1,w*.3))
def draw_on(cv,skin=(246,190,150),shirt=(70,120,200),pants=(60,62,90),shoe=(60,40,40),hair=None,hat=None,hatc=(250,200,40),
         expr='shock',look=(0,0),arms=(((470,1010),(420,1190)),((930,1010),(980,1190))),legs=(((620,1500),(600,1680)),((780,1500),(800,1680))),
         vest=None,badge=False,mous=None,prop=None,tilt=0,beard=None,tie=None,coat=False,furry=False,ears=False,hands=None,handfront=(True,True),dy=0,talk=0,lid=0,mo=1.,brow_up=0,blink=False,hx0=(630,770),back=None,hk=('fist','fist'),vis=None,stripes=None,scarf=None,iris=(112,72,44),ear=True,rear=False,old=False,phones=False,brow=None,over=None,bodyover=None):
    legs_=legs; arms=[[(e[0],e[1]-dy),(h[0],h[1]-dy)] for e,h in arms]
    if back: back(cv)
    hands=hands or skin
    def arm(i):
        e,h=arms[i]; sh=(560,900) if i==0 else (840,900)
        limb(cv,sh,e,h,shirt); hand(cv,h,hands,hk[i],1 if i else -1)
    cv.save(); cv.translate(0,dy)
    for i in (0,1):
        if not handfront[i]: arm(i)
    cv.restore()
    for (k,f),hx in zip(legs,hx0):
        limb(cv,(hx,1330+dy),k,f,pants,60)
        d=-1 if f[0]<700 else 1
        shape(cv,oval(f[0]+d*22,f[1]+18,74,40),shoe,15)
    cv.save(); cv.translate(0,dy)
    bt=1440 if coat else 1370
    rpoly(cv,[(565,800),(835,800),(905,bt),(495,bt)],shirt,70)
    if vest:
        for x0,x1,y in((548,640,840),(760,852,840)): cv.drawPath(poly([(x0+12,y),(x1,y),(x1+(-6 if x0<700 else 34),1340),(x0-34 if x0<700 else x0+6,1340)]),P(vest))
        for y in(1040,1200): cv.drawRect(skia.Rect.MakeLTRB(520,y,880,y+42),P((245,250,210)))
        q=skia.Path(); skia.Paint(PathEffect=skia.CornerPathEffect.Make(70)).getFillPath(poly([(565,800),(835,800),(905,bt),(495,bt)]),q); cv.drawPath(q,P(INK,1,17))
        cv.drawLine(700,840,700,1360,P(INK,1,9))
    if coat:
        cv.drawLine(700,860,700,bt-12,P(INK,1,9))
        for y in(1010,1110,1210): cv.drawCircle(735,y,13,P((250,215,90))); cv.drawCircle(735,y,13,P(INK,1,6))
    if hat=='helmet':
        cv.save(); q=skia.Path(); skia.Paint(PathEffect=skia.CornerPathEffect.Make(70)).getFillPath(poly([(565,800),(835,800),(905,bt),(495,bt)]),q); cv.clipPath(q,doAntiAlias=True)
        cv.drawRect(skia.Rect.MakeLTRB(480,1170,920,1232),P((104,76,48))); cv.drawLine(480,1170,920,1170,P(INK,1,9)); cv.drawLine(480,1232,920,1232,P(INK,1,9)); cv.restore(); cv.drawPath(q,P(INK,1,17))
        rpoly(cv,[(664,1160),(736,1160),(736,1242),(664,1242)],(232,192,84),10,9)
        cv.drawLine(700,890,700,1160,P(dk(shirt,.62),1,8))
        for s_ in(-1,1): rpoly(cv,[(700,884),(700+s_*98,806),(700+s_*118,872),(700+s_*52,924)],lt(shirt,.16),12,10)
        for y in(960,1040,1120): cv.drawCircle(700,y,11,P((232,206,130))); cv.drawCircle(700,y,11,P(INK,1,5))
        for x in(590,752): rpoly(cv,[(x,985),(x+70,985),(x+70,1070),(x,1070)],lt(shirt,.12),10,8); rpoly(cv,[(x-4,972),(x+74,972),(x+74,1008),(x+35,1022),(x-4,1008)],lt(shirt,.2),8,8)
    if stripes:
        q=skia.Path(); skia.Paint(PathEffect=skia.CornerPathEffect.Make(70)).getFillPath(poly([(565,800),(835,800),(905,bt),(495,bt)]),q); cv.save(); cv.clipPath(q,doAntiAlias=True)
        for y in range(880,bt,74): cv.drawPath(curve((470,y),(700,y+26),(930,y)),P(stripes,1,26))
        cv.drawPath(q,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([skia.Point(560,0),skia.Point(900,0)],[skia.Color(40,24,70,0),skia.Color(40,24,70,0),skia.Color(40,24,70,70)],[0,.6,1]))); cv.restore(); cv.drawPath(q,P(INK,1,17))
    if scarf:
        rpoly(cv,[(700,850),(770,900),(742,1010),(690,960)],scarf,14,11); rpoly(cv,[(575,790),(825,790),(845,858),(700,892),(555,858)],scarf,26,14)
    if badge:
        cv.drawPath(poly([(780,970),(840,970),(836,1035),(810,1065),(784,1035)]),P((255,214,70))); cv.drawPath(poly([(780,970),(840,970),(836,1035),(810,1065),(784,1035)]),P(INK,1,8))
        cv.drawRect(skia.Rect.MakeLTRB(505,1255,895,1310),P((40,34,44)))
        cv.drawRect(skia.Rect.MakeLTRB(665,1250,735,1315),P((230,190,80)))
    if tie: rpoly(cv,[(700,850),(650,815),(650,890)],tie,8,9); rpoly(cv,[(700,850),(750,815),(750,890)],tie,8,9)
    if bodyover: bodyover(cv)
    # head
    cv.save(); cv.rotate(tilt,700,780)
    if ears:
        for x in(500,900): shape(cv,oval(x,385,72,72),skin,17); cv.drawCircle(x,390,34,P(dk(skin,.65)))
    if ear and not ears:
        for x in(446,954): shape(cv,oval(x,612,38,50),skin,15); cv.drawPath(curve((x-(10 if x<700 else -10),590),(x+(10 if x<700 else -10),612),(x-(8 if x<700 else -8),634)),P(dk(skin,.62),1,8))
    if hair and hat!='bald': shape(cv,oval(700,535,262,250),hair,17)
    shape(cv,oval(700,570,248,232),skin,19)
    if hair and not hat:
        q=skia.Path(); q.moveTo(456,540); q.cubicTo(470,270,930,270,944,540); q.cubicTo(880,430,760,440,690,400); q.cubicTo(640,450,520,440,456,540); q.close(); shape(cv,q,hair,17)
    if rear:
        hc=hair or (90,60,44); q=skia.Path(); q.addOval(skia.Rect.MakeLTRB(452,338,948,802)); cv.save(); cv.clipPath(q,doAntiAlias=True); q2=skia.Path(); q2.moveTo(440,300); q2.lineTo(960,300); q2.lineTo(960,640); q2.cubicTo(900,720,820,742,700,744); q2.cubicTo(580,742,500,720,440,640); q2.close(); cv.drawPath(q2,P(hc)); cv.drawPath(q2,P(INK,1,11)); [cv.drawPath(curve((x,520),(x+(700-x)*.06,640),(x+(700-x)*.16,715)),P(dk(hc,.7),1,8)) for x in(540,620,700,780,860)]; cv.restore(); cv.drawOval(skia.Rect.MakeLTRB(452,338,948,802),P(INK,1,19))
    # cheeks
    if not rear:
        for x in(535,865): cv.drawOval(skia.Rect.MakeLTRB(x-38,650-20,x+38,650+20),P((*[min(255,int(v*f)) for v,f in zip(skin,(1.02,.74,.72))],)))
        lx,ly=look; nx,ny=700+lx*44,668+ly*14
        for sx in(-1,1):
            ex,ey=700+sx*92+lx*26,575+ly*16
            if expr=='laugh':
                cv.drawPath(curve((ex-56,ey+20),(ex,ey-62),(ex+56,ey+20)),P(INK,1,21)); cv.drawLine(ex-48,ey-92+(12 if sx<0 else -12)*-1,ex+48,ey-92+(-12 if sx<0 else 12)*-1,P(hair and dk(hair,.7) or INK,1,20)); continue
            big={'shock':(66,72),'smug':(56,58),'calm':(56,62),'happy':(58,64),'panic':(72,76),'strain':(58,30),'dead':(58,62)}[expr]
            if blink or expr=='strain':
                k=1 if sx<0 else -1
                if blink: cv.drawPath(curve((ex-50,ey),(ex,ey+16),(ex+50,ey)),P(INK,1,15))
                else:
                    p=skia.Path(); p.moveTo(ex-k*46,ey-34); p.lineTo(ex+k*40,ey); p.lineTo(ex-k*46,ey+34); cv.drawPath(p,P(INK,1,17))
                cv.drawLine(ex-52,ey-62+(-26 if sx<0 else 26)*(expr=='strain')*1,ex+52,ey-62+(26 if sx<0 else -26)*(expr=='strain'),P(hair and dk(hair,.7) or INK,1,20)); continue
            cv.drawPath(oval(ex,ey,*big),P((255,255,255))); 
            pr=22 if expr in('shock','panic') else 32
            px,py=ex+lx*30,ey+ly*30
            cv.save(); cv.clipPath(oval(ex,ey,*big),doAntiAlias=True); cv.drawCircle(px,py,pr+13,P(iris)); cv.drawCircle(px,py,pr+13,P(dk(iris,.5),1,5)); cv.drawCircle(px,py,pr,P(INK)); cv.drawCircle(px-pr*.35,py-pr*.4,pr*.36,P((255,255,255)))
            if expr in('smug','dead'): cv.drawRect(skia.Rect.MakeLTRB(ex-80,ey-80,ex+80,ey-12),P(dk(skin,.9))); 
            if lid>.02:
                yl=ey-big[1]-6+(2*big[1]+6)*lid*.93; q=skia.Path(); q.moveTo(ex-90,ey-100); q.lineTo(ex+90,ey-100); q.lineTo(ex+90,yl-8*(1-lid)); q.quadTo(ex,yl+16*lid,ex-90,yl-8*(1-lid)); q.close(); cv.drawPath(q,P(dk(skin,.92))); cv.drawPath(q,P(INK,1,11))
            cv.restore()
            if expr in('smug','dead'): cv.drawLine(ex-54,ey-12,ex+54,ey-12,P(INK,1,12))
            cv.drawPath(oval(ex,ey,*big),P(INK,1,12))
            by=ey-big[1]-(48 if expr in('shock','panic') else 26)-brow_up+lid*14
            t={'shock':14,'panic':26,'smug':-12,'calm':0,'happy':6,'strain':-26,'dead':0}[expr]
            if not(hat in('hard','police','beanie') and by<440 and False): cv.drawLine(ex-48,by+sx*-t*(-1 if sx<0 else 1)*0+(t if sx<0 else -t)*1,ex+48,by+(-t if sx<0 else t),P(hair and dk(hair,.7) or INK,1,20))
        mx,my=700+lx*36,728+ly*8
        cv.drawPath(oval(nx,ny,27,20),P(dk(skin,.86))); cv.drawPath(oval(nx-4,ny-4,20,13),P(lt(skin,.22))); cv.drawPath(curve((nx-24,ny+6),(nx,ny+24),(nx+24,ny+6)),P(INK,1,10))
        if mous: 
            q=skia.Path(); q.moveTo(mx,my-40); q.cubicTo(mx-40,my-78,mx-110,my-40,mx-135,my-2); q.cubicTo(mx-80,my+4,mx-30,my+2,mx,my-14); q.cubicTo(mx+30,my+2,mx+80,my+4,mx+135,my-2); q.cubicTo(mx+110,my-40,mx+40,my-78,mx,my-40); shape(cv,q,mous,11); my+=26
        if beard:
            q=skia.Path(); q.moveTo(470,610); q.cubicTo(520,690,600,665,700,670); q.cubicTo(800,665,880,690,930,610); q.cubicTo(950,800,820,930,700,940); q.cubicTo(580,930,450,800,470,610); shape(cv,q,beard,15); my+=20
        if vis:
            if vis=='m': cv.drawPath(curve((mx-46,my),(mx,my+8),(mx+46,my)),P(INK,1,16))
            else:
                w,h,te,tg={'a':(56,44,1,1),'e':(68,26,1,0),'o':(34,38,0,0),'u':(26,24,0,0),'f':(48,14,1,0),'l':(50,30,1,1),'s':(58,18,2,0),'r':(36,24,0,1)}[vis]
                q=skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(mx-w,my+4-h,mx+w,my+4+h),w*.8,h*.9)); cv.drawPath(q,P((92,24,40))); cv.save(); cv.clipPath(q,doAntiAlias=True)
                if tg: cv.drawPath(oval(mx,my+4+h*1.0,w*.72,h*.62),P((232,96,104)))
                if te: cv.drawRect(skia.Rect.MakeLTRB(mx-w,my-h-6,mx+w,my+4-h*.42),P((255,255,255)))
                if te==2: cv.drawRect(skia.Rect.MakeLTRB(mx-w,my+4+h*.3,mx+w,my+h+10),P((255,255,255)))
                cv.restore(); cv.drawPath(q,P(INK,1,13))
        elif talk>0.05:
            cv.drawPath(oval(mx,my+6,46,8+34*talk),P((88,22,38))); cv.drawPath(oval(mx,my+6,46,8+34*talk),P(INK,1,13))
        elif expr=='strain':
            rpoly(cv,[(mx-78,my-26),(mx+78,my-26),(mx+78,my+34),(mx-78,my+34)],(255,255,255),26,13); [cv.drawLine(mx+q,my-20,mx+q,my+28,P(INK,1,7)) for q in(-38,0,38)]; cv.drawLine(mx-66,my+4,mx+66,my+4,P(INK,1,7))
        elif expr in('shock','panic'):
            r=(32,44) if expr=='shock' else (44,54)
            r=(r[0]*(1.12-.12*mo),r[1]*mo); cv.drawPath(oval(mx,my+6+r[1]*.12*(mo-1),*r),P((88,22,38))); cv.drawPath(oval(mx,my+6+r[1]*.12*(mo-1),*r),P(INK,1,13)); cv.save(); cv.clipPath(oval(mx,my+6,*r)); cv.drawPath(oval(mx,my-r[1]*.35,r[0]*1.1,r[1]*.75),P((56,12,28))); cv.restore()
        elif expr=='laugh':
            q=skia.Path(); q.moveTo(mx-94,my-22); q.quadTo(mx,my+2,mx+94,my-22); q.cubicTo(mx+92,my+66,mx+52,my+98,mx,my+98); q.cubicTo(mx-52,my+98,mx-92,my+66,mx-94,my-22); q.close(); cv.drawPath(q,P((92,24,40))); cv.save(); cv.clipPath(q,doAntiAlias=True); cv.drawPath(oval(mx,my+92,56,40),P((232,96,104))); cv.drawRect(skia.Rect.MakeLTRB(mx-100,my-30,mx+100,my+14),P((255,255,255))); cv.restore(); cv.drawPath(q,P(INK,1,14))
        elif expr in('smug','happy'):
            w=70 if expr=='smug' else 82
            q=skia.Path(); q.moveTo(mx-w,my-10); q.quadTo(mx,my+(90 if expr=='happy' else 62),mx+w,my-22); q.quadTo(mx,my+10,mx-w,my-10); q.close()
            cv.drawPath(q,P((255,255,255))); cv.drawPath(q,P(INK,1,13))
        else: cv.drawPath(curve((mx-40,my),(mx,my+10),(mx+44,my-4)),P(INK,1,14))
        if old:
            for q in(0,1): cv.drawPath(curve((620+q*12,452+q*30),(700,440+q*30),(780-q*12,452+q*30)),P(dk(skin,.72),1,7))
            for sx in(-1,1): cv.drawPath(curve((700+sx*166,560),(700+sx*186,570),(700+sx*196,590)),P(dk(skin,.7),1,6))
    if expr in('panic',) and not rear:
        for x,y in((925,430),(965,520)):
            q=skia.Path(); q.moveTo(x,y); q.cubicTo(x-34,y+58,x+34,y+58,x,y); cv.drawPath(q,P((130,205,255))); cv.drawPath(q,P(INK,1,8))
    if hat=='hard':
        q=skia.Path(); q.moveTo(462,470); q.cubicTo(470,240,930,240,938,470); q.close(); shape(cv,q,hatc,17)
        rpoly(cv,[(665,268),(735,268),(735,468),(665,468)],lt(hatc,.25),14,11); rpoly(cv,[(425,452),(975,452),(975,498),(425,498)],hatc,20,17)
    if hat=='police':
        q=skia.Path(); q.moveTo(410,370); q.cubicTo(480,230,920,230,990,370); q.cubicTo(930,430,470,430,410,370); shape(cv,q,hatc,17)
        rpoly(cv,[(478,385),(922,385),(935,468),(465,468)],dk(hatc,.55),14,15)
        q=skia.Path(); q.moveTo(470,462); q.quadTo(700,570,930,462); q.quadTo(700,500,470,462); cv.drawPath(q,P((28,24,34))); cv.drawPath(q,P(INK,1,14))
        cv.drawCircle(700,340,32,P((255,214,70))); cv.drawCircle(700,340,32,P(INK,1,10))
    if hat=='helmet':
        q=skia.Path(); q.moveTo(428,500); q.cubicTo(440,215,960,215,972,500); q.cubicTo(900,462,500,462,428,500); shape(cv,q,hatc,17)
        q=skia.Path(); q.moveTo(428,500); q.quadTo(700,440,972,500); cv.drawPath(q,P(INK,1,26)); cv.drawPath(q,P(lt(hatc,.2),1,10))
        
        cv.save(); hp=skia.Path(); hp.moveTo(428,500); hp.cubicTo(440,215,960,215,972,500); hp.cubicTo(900,462,500,462,428,500); cv.clipPath(hp,doAntiAlias=True)
        for q in range(-6,16): cv.drawLine(380+q*56,180,120+q*56,520,P((*dk(hatc,.62),120),1,5)); cv.drawLine(120+q*56+180,180,440+q*56+180,520,P((*dk(hatc,.62),120),1,5))
        cv.drawPath(oval(590,318,96,34),P((*lt(hatc,.7),110))); cv.restore()
        for a_,b_,c_ in(((468,508),(486,700),(610,790)),((932,508),(914,700),(790,790))): cv.drawPath(curve(a_,b_,c_),P(INK,1,24)); cv.drawPath(curve(a_,b_,c_),P((128,94,60),1,11))
    if phones:
        cv.drawPath(curve((440,560),(700,292),(960,560)),P(INK,1,46)); cv.drawPath(curve((440,560),(700,292),(960,560)),P((70,72,84),1,22))
        for x in(438,962): shape(cv,oval(x,590,56,84),(222,70,56),15)
    if hat=='beret':
        q=skia.Path(); q.moveTo(470,430); q.cubicTo(380,400,470,240,700,262); q.cubicTo(900,232,1040,330,985,420); q.cubicTo(860,470,620,470,470,430); shape(cv,q,hatc,17); cv.drawLine(700,262,712,222,P(INK,1,18))
    if hat=='top':
        rpoly(cv,[(530,120),(870,120),(850,420),(550,420)],hatc,16,17); rpoly(cv,[(546,350),(854,350),(850,410),(550,410)],(170,40,50),6,9); rpoly(cv,[(430,408),(970,408),(970,456),(430,456)],hatc,22,17)
    if hat=='beanie':
        q=skia.Path(); q.moveTo(458,480); q.cubicTo(470,240,930,240,942,480); q.close(); shape(cv,q,hatc,17); rpoly(cv,[(446,430),(954,430),(954,505),(446,505)],(245,240,235),26,15); shape(cv,oval(700,280,52,50),(245,240,235),14)
    if hat=='santa':
        q=skia.Path(); q.moveTo(458,470); q.cubicTo(500,250,760,200,1010,400); q.cubicTo(940,390,930,430,942,470); q.close(); shape(cv,q,(214,36,44),17); rpoly(cv,[(440,428),(960,428),(960,505),(440,505)],(250,248,244),30,15); shape(cv,oval(1010,415,48,46),(250,248,244),14)
    if over: over(cv)
    cv.restore()
    for i in (0,1):
        if handfront[i]: arm(i)
    if prop: prop(cv)
    cv.restore()

def draw(path,**k):
    s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0); draw_on(cv,**k); s.makeImageSnapshot().save(path,skia.kPNG)
