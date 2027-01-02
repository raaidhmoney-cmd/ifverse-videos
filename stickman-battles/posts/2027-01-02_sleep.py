exec(open('p1.py').read())
PALS={'dark':ELEM['dark'][0],'sand':ELEM['sand'][0]}
INKW=(20,20,26)
def bub(lines,x0,cx,top,tip,size=38):
    f=skia.Font(TF,size); w=max(f.measureText(s) for s in lines)+48; h=len(lines)*size*1.22+32
    assert w<=508,(lines,w)
    cx=max(x0+w/2+16,min(x0+540-w/2-16,cx)); r=skia.Rect.MakeXYWH(cx-w/2,top,w,h)
    a=skia.Path(); a.addRoundRect(r,34,34); tx,ty=tip; bx=max(r.left()+50,min(r.right()-50,tx))
    t=skia.Path(); t.moveTo(bx-22,r.bottom()-6); t.lineTo(tx,ty); t.lineTo(bx+22,r.bottom()-6); t.close()
    u=skia.Op(a,t,skia.PathOp.kUnion_PathOp); cv.drawPath(u,fill((255,255,255))); cv.drawPath(u,stroke(INK,6))
    for i,s in enumerate(lines): cv.drawString(s,cx-f.measureText(s)/2,top+16+size*(0.93+1.22*i),f,fill(INK))
def panel(x,y,bg):
    cv.drawRect(skia.Rect.MakeXYWH(x,y,540,675),fill(bg)); cv.drawLine(x,y+626,x+540,y+626,stroke((14,14,18),10))
def lab(s,x,y,col):
    f=skia.Font(TF,34); w=f.measureText(s)+36
    cv.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,52),14,14,fill(col)); cv.drawString(s,x+18,y+38,f,fill((255,255,255)))
def who(n,pose,x,floor,face,ex,z=.56,**kw): return man(n,pose,x,floor,face,ex,z,**kw)
def head_tip(h,dy=52): return (h['head'][0],h['head'][1]-dy)
# 1: Saturday, the plan
panel(0,0,(255,255,255))
a=who('dark','castup',150,621,1,'smile'); b=who('sand','stand',410,621,-1,'smile')
bub(['Work tomorrow.','Tonight I fix','my sleep!'],0,200,84,head_tip(a))
lab('SUNDAY',16,16,(225,60,20))
# 2: 9 PM
panel(540,0,(214,224,246))
cv.drawCircle(990,110,52,fill((255,244,190))); cv.drawCircle(968,94,46,fill((214,224,246)))
a=who('dark','lay',810,556,1,'blink',rot=-90)
bub(['Goodnight!'],540,810,300,head_tip(a,48),46)
lab('9:00 PM',556,16,(40,60,140))
# 3: 3 AM
panel(0,675,(150,162,204))
a=who('dark','lay',270,1231,1,'fear',rot=-90)
bub(['Do penguins','have knees?'],0,270,895,head_tip(a,48),46)
lab('3:00 AM',16,691,(20,28,80))
# 4: Monday
panel(540,675,(255,238,205))
cv.drawCircle(990,800,54,fill((255,176,40)))
b=who('sand','castup',660,1296,1,'smile'); a=who('dark','crouch',940,1296,-1,'hurt')
bub(['Up! It’s MONDAY!'],540,760,760,head_tip(b),38)
bub(['I fell asleep','6 minutes ago.'],540,900,900,head_tip(a),38)
lab('MONDAY 6 AM',556,691,(225,60,20))
cv.drawRect(skia.Rect.MakeXYWH(534,0,12,1350),fill(INK)); cv.drawRect(skia.Rect.MakeXYWH(0,669,1080,12),fill(INK))
f=skia.Font(TF,26); s='@ultrastickmanbattles'; cv.drawString(s,1080-f.measureText(s)-18,1340,f,fill((90,90,100)))
surf.makeImageSnapshot().save('p3.png',skia.kPNG)
