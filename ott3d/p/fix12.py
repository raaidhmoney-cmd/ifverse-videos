f=open('face2d.py').read()
def R(a,b):
    global f
    assert a in f,a[:60]; f=f.replace(a,b,1)
R("cv.drawLine(x-a*1.2,yy,x+a*1.2,yy,P(INK,13))","cv.drawLine(x-a*1.2,yy,x+a*1.2,yy,P(INK,14))")
R("        cv.restore(); cv.drawPath(q,P(INK,14))\n","        cv.restore()\n        if blink<=.02: cv.drawPath(q,P(INK,14))\n        elif blink<.8: cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x-a*1.4,y-b+2*b*blink-7,x+a*1.4,y+b*1.4)); cv.drawPath(q,P(INK,14)); cv.restore()\n")
R("        if blink>.02:","        if blink>=.8: cv.restore(); cv.drawPath(q,P(skin)); cv.drawPath(q,P(skin,16)); cv.drawPath(path((x-a*.92,y+b*.30),(x,y+b*.72,x+a*.92,y+b*.30)),P(INK,17)); cv.save()\n        elif blink>.02:")
open('face2d.py','w').write(f)
h=open('hook3.py').read(); h=h.replace("d=19-12.6*u**.85","d=19-14.1*u**.85").replace("cam.data.lens=24+3*pu","cam.data.lens=24+5*pu").replace("s*(20+118*lk)","s*(20+128*lk)"); open('hook3.py','w').write(h)
import importlib,face2d,cv2,numpy as np
o=[]
for b in(0,.3,.6,1): a=face2d.draw(t=.4,mo='grit',blink=b).astype(np.float32); al=a[...,3:]/255; o.append((np.zeros((1000,1000,3))+(250,204,168))*(1-al)+a[...,:3]*al)
cv2.imwrite('r/f.png',cv2.resize(np.hstack(o)[...,::-1].astype(np.uint8),None,fx=.4,fy=.4))
