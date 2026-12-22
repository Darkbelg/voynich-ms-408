import csv,random
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
sources={a['yale_label']:a for a in csv.DictReader(open('../../index.csv'))}
pages='8r 32v 47r 76v 82r 104r 111v 114r'.split()
out=Image.new('RGB',(1600,1400),'white')
for i,page in enumerate(pages):
 im=Image.open('../../'+sources[page]['file'])
 im.thumbnail((400,650))
 x=i%4*400;y=i//4*700
 out.paste(im,(x,y+20)); ImageDraw.Draw(out).text((x,y),page+' '+sources[page]['width'])
out.save('selection.jpg',quality=90)
strip=Image.open('strip.png')
cuts=[[312,452,530,645,745,816,897,978,1051,1135,1226,1294,1366,1466,1547,1634,1713,1828],
[1828,476+1500,555+1500,652+1500,735+1500,797+1500,885+1500,966+1500,1044+1500,1130+1500,1218+1500,1302+1500,1374+1500,1470+1500,1556+1500,1650+1500,1710+1500,1787+1500],
[3287,3415,3488,3567,3651,3698,3746,3815,3887,3954,4028,4104,4183,4302,4396,4498,4598,4676]]
keys=list('ABCDEFGHIJKLMNOPQ')
random.Random(40857).shuffle(keys)
Path('order.txt').write_text(''.join(keys)+'\n')
def piece(a,b):
 return strip.crop((a,144,b,278))
sheet=Image.new('RGB',(1260,6*152),'white')
d=ImageDraw.Draw(sheet)
for i,k in enumerate(sorted(keys)):
 j=keys.index(k)
 x=i%3*420;y=i//3*152
 d.text((x+5,y+46),k,fill='black',font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',30))
 for n,row in enumerate(cuts):
  p=piece(row[j],row[j+1])
  sheet.paste(p,(x+34+125*n+(125-p.width)//2,y+5))
sheet.save('cards.png')
for i,(l,t) in enumerate([(43,145),(90,36),(29,51),(82,21),(32,34),(46,10),(84,9),(28,8)]):
 pg=pages[i];im=Image.open('../../'+sources[pg]['file'])
 x,y=[round(c*im.width/400) for c in (l,t)]
 im.crop((x,y,x+1470,y+630)).save(pg+'.png')
 print(pg,x,y)
check=Image.new('RGB',(1636,210))
check.paste(strip.crop((4676,105,6000,315)))
check.paste(strip.crop((0,105,312,315)),(1324,0))
check.save('sample.png')
