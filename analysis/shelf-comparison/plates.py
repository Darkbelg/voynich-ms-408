"""Pair unretouched ordinary photographs. Each caption records the upper left and lower right."""
import csv
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
S=D.parent/'manuscript-shelf'
Y={int(r['order']):D.parents[1]/r['file'] for r in csv.DictReader(open(D.parents[1]/'index.csv'))}
W={(r['id'],int(r['view'])):S/r['image'] for r in csv.DictReader(open(D/'inputs/views.tsv'),delimiter='\t')}
def plate(name,items,width,cols):
 cell=width//cols
 panels=[]
 for key,bb,title in items:
  with Image.open(Y[key] if isinstance(key,int) else W[key]) as im:
   p=im.crop(bb or (0,0,*im.size)).convert('RGB')
   p.thumbnail((cell-24,cell*1.35),Image.Resampling.LANCZOS)
   panels.append((p,title,','.join(map(str,bb)) if bb else 'Full page'))
 rows=[panels[i:i+cols] for i in range(0,len(panels),cols)]
 heights=[max(x[0].height for x in row)+78 for row in rows]
 canvas=Image.new('RGB',(width,sum(heights)+10),'#faf8f2');dr=ImageDraw.Draw(canvas)
 y=0
 for h,row in zip(heights,rows):
  for col,(p,title,bb) in enumerate(row):
   x=cell*col
   for i,line in enumerate((title,bb)):
    dr.text((x+12,y+10+i*26),line,font=ImageFont.truetype('DejaVuSans.ttf',19-i*3),fill='#193f40')
   canvas.paste(p,(x+(cell-p.width)//2,y+60))
  y+=h
 canvas.save(D/(name+'.jpg'),quality=96,subsampling=0)
if __name__=='__main__':
 plate('labels',[(179,(799,116,1435,332),'f101v  ·  179101001–007 and 179102001–006'),(169,(1200,700,1836,916),'f94r  ·  169006025–027 across the gap')],1320,2)
 plate('stars',[(int(a['scan']), (max(0,b[0]-222),b[1]-38,b[0]+365,b[3]+30),a['scan']+'  ·  '+a['first'+j]+' to '+a['last'+j]) for a in csv.DictReader(open(D/'matches.tsv'),delimiter='\t') if (a['star'],a['detail'],a['skip'],a['length'])==('1','variant','0','5') for j in ('1','2') for b in [list(map(int,a['box'+j].split(',')))]],1224,2)
 plate('retrieval',[(69,(),'f35r  ·  H067'),(('mejce2xx',19),(),'MS.574  ·  f6r'),(179,(1707,598,2455,1415),'f101v  ·  F180'),(('ljs490',113),(),'LJS 490  ·  view 113')],1440,4)
 plate('tube',[(('hyv25euh',267),(75,215,1110,495),'MS.517  ·  f131r'),(('f63maau8',282),(325,1510,1500,1800),'MS.548  ·  f140v')],1210,1)
 plate('cascade',[(146,(310,1915,1050,3390),'f80v  ·  scan 146')],780,1)
 plate('repeat',[(175,(583,1680,985,1890),'f99r  ·  175126001–005'),(175,(1890,2260,2292,2470),'f99r  ·  175012036–040'),(175,(1640,1128,2042,1338),'f99r  ·  175121001–006'),(175,(1640,980,2042,1190),'f99r  ·  175004027–032')],860,2)
 plate('headache',[(('g3zxd4t8',12),(270,180,1280,555),'MS.575  ·  f2r  ·  betony'),(('g3zxd4t8',20),(310,610,1320,985),'MS.575  ·  f6r  ·  plantain')],1050,1)
 yale={r['id']:r for r in csv.DictReader(open(D/'matrix/yale.tsv'),delimiter='\t')}
 for typ,tag in [('H','cpp_10a_189'),('F','ljs468'),('H','mejce2xx'),('F','mejce2xx')]:
  r=next(r for r in csv.DictReader(open(D/'matrix/order.tsv'),delimiter='\t') if r['section']==typ and r['book']==tag)
  subjects=[yale[i] for i in r['yale'].split()]
  plate('order-'+typ+tag,[(int(x['scan']),tuple(map(int,x['original_box'].split(','))),x['id']+'  ·  '+x['folio']) for x in subjects]+[((tag,int(n)),(),tag+'  ·  '+n) for n in r['views'].split()],1050,3)
 plate('internal',[(190,(145,592,2420,930),'f106v  ·  190009029 and 190009035, line 9'),(183,(165,122,2440,460),'f103r  ·  183002019, 183002024 and 183002032, line 2')],1800,1)
 samples=[]
 for row in csv.DictReader(open(D/'nine.tsv'),delimiter='\t'):
  l,t,r,b=map(int,row['box'].split(','))
  samples.append((int(row['scan']),(l-118,t-35,r+106,b+37),row['first']+' – '+row['last']))
 plate('nine',samples,1250,2)
 plate('context',[(199,(34,555,1234,1105),'f113r  ·  scan 199  ·  lines 8–16')],1224,1)
 plate('root-label',[(162,(6210,1790,7240,2450),'f88v–89r  ·  162310001–005')],1054,1)
 plate('other-labels',[(123,(1800,856,2480,1376),'f68r  ·  123015001–007'),(123,(3078,1840,3758,2360),'f68r  ·  123073001–007'),(131,(2350,540,3030,1060),'f72v  ·  131025001–007'),(162,(6370,1870,7050,2390),'f89r2  ·  162310001–005')],1408,2)
