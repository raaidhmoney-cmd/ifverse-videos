"""sky for each shot"""
from world import *
DAY=((44,116,222),(96,170,244),(190,228,250)); GOLD=((70,110,214),(150,140,226),(255,170,150),(255,214,140)); HIGH=((34,84,206),(84,146,240),(178,216,252)); G3=((60,104,214),(140,136,226),(255,184,158))
SKY=dict(hook1=(GOLD,.72,None),hook2=(GOLD,.72,None),hook3=(G3,.27,None),A1=(DAY,.62,None),A2=(DAY,.5,None),A3=(DAY,.6,None),A4=(DAY,.66,None),A5=(HIGH,.5,()),B1=(HIGH,.5,()),B1b=(DAY,.5,()),B2a=(HIGH,.62,()),B2b=(HIGH,.62,()),B3=(HIGH,.5,()),B4=(DAY,.5,()),C1=(DAY,.5,()),C2=(DAY,.6,None),C3=(DAY,.5,()),D1=(GOLD,.45,()),D1b=(GOLD,.5,()),D2=(DAY,.62,None),D2b=(DAY,.5,None),D3=(DAY,.55,None),E1=(GOLD,.42,()),E1b=(GOLD,.5,()),E2=(GOLD,.5,()),E2b=(GOLD,.7,None),F1=(GOLD,.72,None),F2=(GOLD,.62,None),F3=(GOLD,.62,None),F3b=(GOLD,.6,None),G1=(GOLD,.62,None),G2=(GOLD,.6,None),G2b=(GOLD,.6,None),X1=(DAY,.5,()),X2=(DAY,.5,()),X3=(GOLD,.72,None))
HZ=dict(DAY=((196,222,246),40,320,.5),GOLD=((255,206,176),30,260,.55),HIGH=((190,214,250),30,170,.75))
_c={}
def get(k):
    if k not in _c: c,h,cl=SKY[k]; _c[k]=sky(c,hor=h,**({} if c in(GOLD,G3) else dict(lo=(158,190,236),hi=(255,255,255))),**({} if cl is None else dict(cl=cl)))
    return _c[k]
def haze(k):
    if k in('hook2','X1','X2','B1b','B4','C1','C3','D1b','E1b','E2'): return None
    c=SKY[k][0]; return HZ['HIGH'] if c is HIGH else HZ['DAY'] if c is DAY else HZ['GOLD']
