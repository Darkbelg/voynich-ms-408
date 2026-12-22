from pathlib import Path
import base64,csv,io,json,re,html
from urllib.parse import quote
from PIL import Image
A=Path('analysis')
def lines(name):return (A/name).read_text().splitlines()
def pairs(name):return [l.split('|') for l in lines(name) if l.strip()]
scans={int(r['order']):r for r in csv.DictReader(open('index.csv'))}
names={}
for f in ['late','early','middle','fragments']:
 for title,url in pairs(f+'.sources'):names.setdefault(url,title)
wider=set('Agapanthus Aloe Ananas Apios Arctotis Arisaema Bergenia Calceolaria Canna Celosia Centella Colocasia Conoclinium Coreopsis Cuphea Dahlia Dionaea Erigeron Eurybia Fuchsia Helianthus Hemerocallis Ipomoea Justicia Liquidambar Lobelia Manihot Meconopsis Medeola Mimosa Monstera Musa Nepenthes Nymphoides Osteospermum Panax Passiflora Phacelia Phytolacca Platycodon Podophyllum Rauvolfia Rheum Streptocarpus Trillium Tropaeolum Zingiber Zinnia'.split())
def area(latin):
 return 'Wider' if latin.split()[0] in wider or latin in ['Maianthemum racemosum','Oxalis purpurea','Salvia patens','Fritillaria imperialis'] else 'Regional'
def match(a,b,c,d):
 return dict(name=a,latin=b,score=int(c),why=d,area=area(b),photos='https://commons.wikimedia.org/wiki/Special:MediaSearch?type=image&search='+quote(b.replace(' Cristata Group','')))
plates={}
def imgdata(img):
 return 'data:image/jpeg;base64,'+base64.b64encode(img).decode()
for l,pat,by in [('Paris quadrifolia','Paris','Sturm'),('Viola tricolor','227','Lindman · wild and field pansies'),('Achillea millefolium','Illustration_Achillea','Thomé'),('Herniaria glabra','Illustration_Herniaria','Thomé'),('Nymphaea alba','Illustration_Nymphaea','Thomé'),('Papaver somniferum','Illustration_Papaver','Thomé')]:
 f=next((A/'plates').glob(pat+'*'))
 plates[l]=dict(src=imgdata(f.read_bytes()),credit=by,url='https://commons.wikimedia.org/wiki/File:'+f.name)
rows=[]
def entry(n,folio,pos,box,feature,options,k=0):
 assert all(0<=x<=1 for x in box) and box[0]<box[2] and box[1]<box[3],(k,n,box)
 assert len(options)==(0 if k==217 else 2 if k else 3) and all(0<m['score']<=100 for m in options)
 assert options==sorted(options,key=lambda m:-m['score'])
 if options and all(m['area']=='Wider' for m in options): print('All wider',n,k)
 rows.append(dict(scan=n,folio='f'+folio,where=pos,box=box,feature=feature.rstrip('.')+'.',options=options,id=k,url=scans[n]['yale_original_url'],file=scans[n]['file']))
panels={(164,'middle'):('90r1',.38,.69),(164,'right'):('90r2',.686,1),(170,'left'):('94v',.06,.39),(170,'middle'):('95r1',.387,.70),(170,'right'):('95r2',.70,1)}
for f in ['early','middle','late']:
 for a in pairs(f+'.psv'):
  n=int(a[0]);pos=a[1];folio={165:'90v2',166:'90v1',171:'95v2',172:'95v1'}.get(n,scans[n]['yale_label'])
  box=(0,0,1,1)
  if (n,pos) in panels:
   folio,x,z=panels[n,pos];box=(x,0,z,1);pos+=' panel'
  elif n in [53,80,83,86,160]:
   left='left' in pos
   box={53:((.28,.03,.87,1),(.59,.595,.93,1)),80:((.10,.54,.48,.97),(.39,.03,.97,.98)),83:((.025,0,.92,1),(.585,.43,.90,.96)),86:((.14,.26,.45,.97),(.335,.34,.98,.98)),160:((.195,.336,.594,.957),(.421,.11,.986,.96))}[n][0 if left else 1]
  entry(n,folio,pos,box,a[2],[match(*a[i:i+4]) for i in [3,7,11]])
mapping={}
for end,folio,num in [(12,'88r',161),(22,'88v',162),(32,'89r1',162),(49,'89r2',162),(61,'89v2',163),(67,'89v1',164),(94,'99r',175),(114,'99v',176),(130,'100r',177),(143,'100v',178),(172,'101r',178),(185,'101v',179),(200,'101v',180),(204,'102r1',180),(213,'102r2',180),(233,'102v2',181),(241,'102v1',182)]:
 for k in range(len(mapping)+1,end+1):mapping[k]=(folio,num)
for k,a in zip([i for i in range(1,68) if i!=39],pairs('fragments.psv')):
 folio,n=mapping[k];assert int(a[0])==n
 entry(n,folio,'#'+str(k),tuple(int(x)/1000 for x in a[1].split(',')),a[2],[match(*a[i:i+4]) for i in [3,7]],k)
shapes={a[0]:a[1:] for a in pairs('shapes.txt')}
for line in lines('details.txt'):
 num,x,y,r,b,first,second,feature=line.split(' ',7)
 k=int(num);folio,n=mapping[k]
 w,h=[(700,975),(700,924),(700,983),(1934,960),(700,980),(2031,960),(700,891),(700,912)][n-175]
 box=tuple(round(int(s)/t,6) for s,t in zip((x,y,r,b),(w,h,w,h)))
 options=[]
 if k!=217:
  for code in (first,second):
   key,score=re.fullmatch('([a-z]+)([0-9]+)',code).groups()
   common,latin,why=shapes[key]
   options.append(match(common,latin,score,why))
 entry(n,folio,'#'+str(k),box,feature,options,k)
rows.sort(key=lambda r:(r['scan'],r['box'][0] if not r['id'] else -10+r['id']/1000))
assert sorted(r['id'] for r in rows if r['id'])==[i for i in range(1,242) if i not in (39,228)]
assert len([r for r in rows if not r['id']])==134
previous=None
with open('Plant matches.csv','w',encoding='utf-8-sig',newline='') as fh:
 out=csv.writer(fh)
 out.writerow(['Folio','Position or fragment','Drawing','Standout features','Rank','Common name','Scientific name','Visual match (%)','Search pool','Reasons and limits','Image search','Scan order','Original TIFF','Yale TIFF URL','Crop left px','Top px','Right px','Bottom px'])
 for j,row in enumerate(rows):
  n=row['scan'];row['index']=j
  if previous!=n:
   if previous:source.close()
   source=Image.open(row['file']);previous=n
  coords=tuple(round(x*s) for x,s in zip(row['box'],source.size*2))
  im=source.crop(coords);im.thumbnail((475,530) if row['id'] else (735,950))
  buf=io.BytesIO();im.save(buf,'JPEG',quality=84,optimize=True)
  row['image']=imgdata(buf.getvalue())
  for i,m in enumerate(row['options'] or [{}],1):
   out.writerow([row['folio'],row['where'],'Unscored' if not m else 'Fragment' if row['id'] else 'Herbal',row['feature'],i if m else '',*[m.get(t,'') for t in ('name','latin','score','area','why','photos')],n,row['file'],row['url'],*coords])
template=(A/'template.html').read_text()
for key,data in [('SOURCES',names),('PLATES',plates),('DATA',rows)]:template=template.replace('@@'+key+'@@',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
Path('Voynich plant atlas.html').write_text(template)
print(len(rows),sum(len(r['options']) for r in rows),'ranked candidates,',sum(bool(r['options'] and r['options'][0]['area']=='Wider') for r in rows),'wider leads')
print([r['folio'] for r in rows if r['options'] and r['options'][0]['score']>=80])
