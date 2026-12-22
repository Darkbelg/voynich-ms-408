import math,polar
# polar strip x,y -> source; row 0/1
def src(name,row,x,y,W={**polar.W,'virgo':(131,4600,1770,(3284,449,5900,3132)),'sagittarius':(134,1670,1707,(501,62,2819,2910))}):
    s,cx,cy,b=W[name]; R=max(cx-b[0],b[2]-cx,cy-b[1],b[3]-cy)
    a=math.radians((-5,175)[row]+190*x/2000); r=R-(R*.75)*y/900
    return s,int(cx+r*math.sin(a)),int(cy-r*math.cos(a))
from crop import crop
for lab,(n,row,x,y,h) in {'gem122':('gemini',0,1350,580,330),'can107':('cancer',0,1150,580,330),'can212':('cancer',1,400,320,330),'vir37':('virgo',0,450,680,350),'sag234':('sagittarius',1,620,600,330),'sag204':('sagittarius',1,340,600,330),'leo312':('leo',1,1440,350,380),'leo222':('leo',1,480,320,380)}.items():
    s,X,Y=src(n,row,x,y); print(lab,s,X,Y); crop(s,(X-h,Y-h,X+h,Y+h),'z-'+lab,900)
