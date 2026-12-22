from pathlib import Path
from PIL import Image,ImageDraw
import csv,hashlib
here=Path(__file__).resolve().parent
repo=here.parents[2]
atlas=repo/'analysis/herbal-index'
def read(name):return {r['id']:r for r in csv.DictReader(open(atlas/(name+'.tsv')),delimiter='\t')}
s=read('sources')
plants=read('plants')
v=read('voynich')
pages=[['H089','H121','H108','jac-0226','marciana-0775','m873-137-03'],['marciana-0119','marciana-0415','marciana-0209','m873-123-03','m873-106-01','m873-138-01'],['auslasser-124r','auslasser-193r','auslasser-200r','marciana-0459','auslasser-232r','jac-0227']]
with open(here/'ledger.md','w') as f:
 print('# Source ledger\n\nOrdinary Yale TIFFs and comparison plates from the local [sources](../../herbal-index/sources.tsv), [herbals](../../herbal-index/plants.tsv), [Yale entries](../../herbal-index/voynich.tsv) and [photo index](../../../index.csv). Original Yale retrieval dates unknown. Existing by 2026-12-17 in the [local source list](../../star-pages/sources.csv). Coordinates are x y X Y. Empty boxes denote full sheets. SHA-256 verified from original files.\n\n| ID | Institution and item | Retrieval | Box | Source | SHA-256 |\n|---|---|---|---|---|---|',file=f)
 for idx,ids in enumerate([['F153']]+pages):
  sheet=Image.new('RGB',(1740,1410),'white')
  d=ImageDraw.Draw(sheet)
  for j,k in enumerate(ids):
   if k in v:
    r=v[k];name='Yale University Library MS 408 '+r['folio']+' scan '+r['scan']; date='unknown';path=r['image'];box='' if idx==0 else r['box']
   else:
    r=s[k];p=plants[k];name=r['institution_or_author']+' '+p['title']+' '+p['location'];date=r['retrieved'];path=r['original'];box=p['box']
   assert hashlib.sha256((repo/path).read_bytes()).hexdigest()==r['sha256']
   print('|',k if idx else 'scan 178','|',name,'|',date,'|',box,'| [local](../../../'+path+') · [original]('+r['url']+') | `'+r['sha256']+'` |',file=f)
   if not idx:continue
   im=Image.open(repo/path)
   if box:im=im.crop(tuple(map(int,box.split(','))))
   im.thumbnail((570,680))
   x,y=580*(j%3),705*(j//3)
   sheet.paste(im,(x,y+20));d.text((x+10,y+3),k,fill='black')
  if idx:sheet.save(here/('sheet'+str(idx)+'.jpg'),quality=94)
