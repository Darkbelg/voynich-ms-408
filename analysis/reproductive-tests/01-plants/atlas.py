from pathlib import Path
from PIL import Image,ImageDraw
from collections import defaultdict, Counter
import csv, json, hashlib, os
os.chdir(Path(__file__).parent)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def write(p,rows):
 with open(p,'w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
idx=read('../../../index.csv')
sources=[]
def reg(k,p,who,what,url,date='2026-12-18',digest=None,via=''):
 assert Path(p).exists(),p
 sources.append(dict(id=k,path=p,creator=who,locator=what,url=url,retrieved=date,sha256=digest or sha(p),via=via))
for r in idx:
 reg(r['image_id'],'../../../'+r['file'],'Yale Beinecke MS 408',r['yale_label'],r['yale_original_url'],'2026-12-17*',r['sha256'],'Yale index, hash inherited')
for r in read('../../figures/fertility/comparison/sources.csv')[:2]:
 reg(r['file'][10:],'../../figures/fertility/comparison/'+r['file'],r['creator'],r['version'],r['url'],r['retrieved'])
reg('H','originals/hortulus.pdf','Walahfrid Strabo, ETH Zürich Rar 44236','Hortulus, Würzburg 1834','https://www.e-rara.ch/download/pdf/27994916.pdf')
for p in ['../../../Historical plant matches.csv','../../../index.csv','../../historical/auslasser.json','../../historical/early.sources','../../historical/late.sources','../../regions/wcvp.json']:
 reg(Path(p).name,p,'project data','inherited lead or index only','https://doi.org/10.34885/egs6-cp24' if 'wcvp' in p else '', '2026-12-17*')
plates={}
for k,(name,fn,via,u) in json.load(open('../../historical/auslasser.json')).items():
 plates[u]=k
 reg(k,'originals/'+k+'.jpg','BSB, Auslasser 1479',u.split('/')[-5],u,via=via)
 if k in '283 210 232 264 291 136 197 202 130 123 124'.split():
  reg('reader-'+k,'../../historical/plates/'+fn,'BSB, Auslasser via project','archived reduced plate '+k,via,'2026-12-17*',via=u)
for k,t,u,v,p in csv.reader(open('commons.csv')):
 plates[u]=k
 reg(k,p,t.split(' ·')[0],t.split(' ·')[-1]+' (atlas description)',v,via=u)
write('sources.csv',sources)
groups=defaultdict(list)
for i,r in enumerate(read('../../../Historical plant matches.csv'),2):groups[r['Folio'],r['Position']].append((i,r))
imgs=Counter()
records=[]
Path('views').mkdir(exist_ok=True)
for j,((f,pos),items) in enumerate(groups.items()):
 r=items[0][1]; i=items[0][0]; src='../../../'+r['Source TIFF']; imgs[src]+=1
 box=tuple(int(r[c]) for c in ('Crop left','Top','Right','Bottom'))
 ps=[plates[u] for u in r['Period illustration'].split()]
 n=j//30+1; cell=j%30; x=cell%5*316; y=cell//5*203
 path='views/%02d.jpg'%n
 if not cell:sheet=Image.new('RGB',(1580,1218),'white'); d=ImageDraw.Draw(sheet)
 if j==0 or src!=last:
  im=Image.open(src);last=src
 assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
 def draw(pic,left,width):
  pic.thumbnail((width,181));sheet.paste(pic,(x+left+(width-pic.width)//2,y+18+(181-pic.height)//2))
 width=146 if ps else 310
 draw(im.crop(box),0,width)
 for a,p in enumerate(ps):
  w=164//len(ps);draw(Image.open('originals/'+p+'.jpg'),148+w*a,w)
 d.text((x+3,y+1),f'{i}  {f} {pos}    '+', '.join(ps),fill='black')
 if cell==29 or j==len(groups)-1:sheet.save(path,quality=91)
 records.append(dict(row=i,folio=f,position=pos,section=r['Section'],ranked=' | '.join(str(l)+' '+v['Taxon'] for l,v in items),scan=src,url=r['Yale scan'],xyxy=' '.join(map(str,box)),sheet=path,cell=cell+1,compared=' '.join(ps),readers='A B' if src.split('/')[-1][:3] in '004 005 006 041 042 044 053 057 082 084'.split() else ''))
write('drawings.csv',records)
write('scans.csv',[dict(order=r['order'],side=r['yale_label'],source=r['image_id'],subjects=imgs['../../../'+r['file']],status='catalogued regions' if imgs['../../../'+r['file']] else 'outside botanical catalogue, no inference') for r in idx])
print(len(records),len(+imgs),Counter(len(r['compared'].split()) for r in records),len(set(k for r in records for k in r['compared'].split())))
