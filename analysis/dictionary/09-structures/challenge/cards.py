from PIL import Image,ImageDraw,ImageOps
from pathlib import Path
import random,csv
out=Path(__file__).parent
records=[]
def wheel(scan,name,x,y,k,p):
 im=Image.open(next(Path('images').glob(str(scan)+'_*.tif')))
 for i,(a,b) in enumerate(p):
  xx,yy=round(x+a*k),round(y+b*k)
  t=(-90*(i//2))%360
  w,h=(220,130) if not t%180 else (130,220)
  box=(xx-w,yy-h,xx+w,yy+h)
  records.append(([scan,name,'NESW'[i//2]+str(i%2+1),*box,t],im.crop(box).rotate(-t,expand=True)))
wheel(127,'A',0,0,3772/740,[(376,119),(427,125),(619,347),(596,428),(393,571),(305,555),(164,336),(190,431)])
wheel(128,'B',0,0,5,[(267,173),(393,164),(523,355),(495,250),(432,504),(310,521),(156,385),(155,289)])
wheel(129,'C',0,0,3762/740,[(200,160),(309,153),(440,309),(432,421),(336,521),(221,537),(88,451),(58,334)])
wheel(130,'D',430,410,20/9,[(383,110),(562,124),(789,414),(777,599),(585,782),(352,792),(148,620),(111,405)])
wheel(130,'E',2190,400,20/9,[(323,137),(519,113),(813,498),(787,320),(522,786),(452,793),(177,637),(130,450)])
wheel(130,'F',4100,400,20/9,[(469,148),(591,156),(767,345),(770,512),(540,786),(392,779),(176,595),(155,437)])
wheel(130,'G',5820,100,2600/1150,[(491,171),(596,176),(884,380),(956,603),(610,1032),(390,1013),(102,649),(174,353)])
wheel(131,'H',950,450,2620/900,[(401,90),(496,88),(806,371),(790,611),(521,818),(369,821),(126,504),(130,405)])
wheel(131,'I',3270,450,2620/900,[(444,136),(568,154),(776,414),(766,541),(552,768),(446,785),(149,549),(144,444)])
wheel(132,'J',0,0,3712/740,[(294,172),(343,168),(505,330),(489,391),(351,518),(294,516),(151,406),(151,340)])
rnd=random.Random(301072)
ids=list(range(80));rnd.shuffle(ids)
with (out/'selection.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('card scan wheel ray x0 y0 x1 y1 turn extra'.split())
 for j in range(5):
  sheet=Image.new('RGB',(1800,1160),'white')
  d=ImageDraw.Draw(sheet)
  for m in range(16):
   i=16*j+m;v,im=records[ids[i]];flip=rnd.choice([0,180]); w.writerow([i+1,*v,flip])
   X,Y=m%4*450,m//4*290
   d.text((X+6,Y+4),str(i+1)+'   outside '+('bottom' if flip else 'top'),fill='black',font_size=16)
   sheet.paste(im.rotate(flip),(X+5,Y+26))
  sheet.save(out/('sheet'+str(j)+'.jpg'),quality=97)
