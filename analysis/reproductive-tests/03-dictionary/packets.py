from PIL import Image,ImageDraw
from pathlib import Path
import csv,random
root=Path('../../..')
def page(n): return Image.open(next((root/'images').glob('%03d_*'%n)))
def packet(name,n,b,boxes,mask=None):
 p=page(n)
 im=p.crop(b)
 im.save(name+'-context.png')
 d=ImageDraw.Draw(im)
 for x,y,r,t in mask or boxes:
  d.rectangle((x-b[0],y-b[1],r-b[0]-1,t-b[1]-1),'#aaaaaa')
 im.save(name+'-picture.png')
 order=list(range(len(boxes)))
 random.Random(n).shuffle(order)
 sheet=Image.new('RGB',(1400,265*((len(order)+2)//3)),'#ddd')
 with open(name+'-key.csv','w') as f:
  w=csv.writer(f);w.writerow('card scan place x0 y0 x1 y1'.split())
  for i,j in enumerate(order):
   a=boxes[j]; x=i%3*465;y=i//3*265
   z=p.crop(a);z.thumbnail((420,230))
   sheet.paste(z,(x+30,y+20));ImageDraw.Draw(sheet).text((x+4,y+2),name+str(i+1),'black')
   w.writerow([name+str(i+1),n,j+1,*a])
 sheet.save(name+'-ink.png')
if __name__=='__main__':
 packet('A',136,(330,1000,2390,1880),[(585,1288,752,1460),(790,1335,958,1485),(1000,1385,1175,1530),(1207,1410,1401,1565),(1424,1465,1511,1595),(1529,1446,1626,1606),(1666,1480,1780,1610),(1806,1495,1956,1630),(1971,1510,2108,1674),(2147,1510,2326,1684)])
 packet('B',140,(380,100,2710,760),[(820,152,1144,260),(1735,126,1965,226),(2230,123,2490,192),(892,389,1150,480),(1860,333,2065,431)])
 page(136).crop((400,1875,2440,2140)).save('lines.png')
