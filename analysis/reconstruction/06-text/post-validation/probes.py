from register import *
import numpy as np
def origin(s,n):
 if s==187 and n==36:return 940
 return {187:250,188:380,189:302,190:460}[s]
def openings(a,y,x,thr):
 h=a[y-9:y+10,x:x+605]
 clear=(h>=thr).all(axis=0)
 return [(int(i)+x,int(j)+x) for i,j in np.where(np.diff(np.r_[False,clear,False].astype(int)))[0].reshape(-1,2) if i>=6 and j<598 and j-i>=8]
def grids():
 rows=[]
 for s,Y in bodies.items():
  pic=Image.open(src[s]['local']);a=np.asarray(pic.convert('L'))
  for n,y in enumerate(Y,1):
   k=(n-1)%24;col=k//12;v=(k%12)*123
   if k==0:sh=Image.new('RGB',(1410,1476),'white');dr=ImageDraw.Draw(sh)
   x=origin(s,n);u=col*705+86
   b=pic.crop((x,y-58,x+605,y+55))
   sh.paste(b,(u,v+4))
   dr.text((u-81,v+15),f'{s}/{n}\n{y}\nx{x}',font_size=14,fill='black')
   for p in (v+53,v+72):dr.line((u-15,p,u-1,p),fill='red')
   gs=openings(a,y,x,151)
   gs=[(i,j) for i,j in gs if i>x+95 and j-i>=14]
   for l,(i,j) in enumerate(gs,1):
    center=u+(i+j)//2-x
    dr.text((center,v+1),str(l),fill='blue',anchor='mt',font_size=13)
    for dx in (i,j-1):dr.point((u+dx-x,v+51),fill='blue')
    rows.append([s,n,y,l,i,j])
   if k==23 or n==len(Y):sh.save(f'probe-{s}-{(n-1)//24}.jpg',quality=96)
 write('candidates.csv','scan row y candidate x0 x1',rows)
if __name__=='__main__':grids()
