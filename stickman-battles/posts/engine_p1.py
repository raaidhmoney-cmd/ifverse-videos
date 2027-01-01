import sys
sys.path[:0]=['/home/claude/studio/usb17','/home/claude/studio/usb16']
exec(open('/home/claude/studio/usb17/head.py').read())
PALS={'flame':('grd','gir','gdk','ggl'),'frost':('kbl','kwh','kbd','kgl')}
W_,H_=1080,1350
surf=skia.Surface(W_,H_); cv=surf.getCanvas(); cv.clear(skia.ColorWHITE)
TF=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf')
INK=(20,20,26)
def fill(c,a=255): return skia.Paint(Color=skia.Color(*c,a),AntiAlias=True)
def stroke(c,w): return skia.Paint(Color=skia.Color(*c),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def man(who,pose,x,floor,face,ex,z,y=-40,rot=0):
    m=Man('S',0,None,(0,-40),SZ); m.k(0,pose,0,y,f=face,rot=rot) if pose!='' else None
    p=m.at(0).copy()
    p[:,1]-=max(p[J[q],1] for q in ('ftL','ftR','knL','knR','haL','haR','head','hip'))+14*SZ
    chars.__dict__['EX_']=ex
    P_=figp(p,face,SZ,PALS[who],False)
    cv.drawOval(skia.Rect.MakeLTRB(x-120*z,floor-14*z,x+120*z,floor+24*z),fill((0,0,0),38))
    r=render(P_,(x,floor,0.,z,0.),[],2); cv.drawImage(img(r[0]),r[1],r[2])
    return {q:(x+z*p[J[q],0],floor+z*p[J[q],1]) for q in ('head','hip','haL','haR')}
def bubble(lines,cx,top,tip,size=46):
    f=skia.Font(TF,size); w=max(f.measureText(s) for s in lines)+64; h=len(lines)*size*1.22+40
    cx=max(w/2+24,min(W_-w/2-24,cx)); r=skia.Rect.MakeXYWH(cx-w/2,top,w,h)
    path=skia.Path(); path.addRoundRect(r,44,44)
    tx,ty=tip; bx=max(r.left()+60,min(r.right()-60,tx))
    tail=skia.Path(); tail.moveTo(bx-28,r.bottom()-6); tail.lineTo(tx,ty); tail.lineTo(bx+28,r.bottom()-6); tail.close()
    u=skia.Op(path,tail,skia.PathOp.kUnion_PathOp)
    cv.drawPath(u,fill((255,255,255))); cv.drawPath(u,stroke(INK,7))
    for i,s in enumerate(lines): cv.drawString(s,cx-f.measureText(s)/2,top+20+size*(0.93+1.22*i),f,fill(INK))
def tag(s,x,y,col):
    f=skia.Font(TF,44); w=f.measureText(s)+48
    cv.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,68),16,16,fill(col)); cv.drawString(s,x+24,y+49,f,fill((255,255,255)))
def floor_line(y):
    cv.drawLine(0,y+6,W_,y+6,stroke((14,14,18),12))
