from pathlib import Path
import csv,hashlib
from PIL import Image
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t' if str(p).endswith('.tsv') else ','))
def write(p,rows):
 with open(p,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t' if str(p).endswith('.tsv') else ',',lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
if __name__=='__main__':
 pairs=[r for r in read('../../coordination/post-validation-pairs.csv') if r['team']=='02']
 assert [(r['reader'],int(r['first']),int(r['second'])) for r in pairs]==[('03',69,70),('04',70,69),('05',79,80),('06',80,79),('07',87,88),('08',88,87)]
 scans={r['first'] for r in pairs}
 nav={r['scan']:r for r in read('../../coordination/post-validation-navigation.csv') if r['scan'] in scans}
 files=[r for r in read('../../../../index.csv') if r['order'] in scans]
 assert set(nav)==scans=={r['order'] for r in files} and len(files)==6
 write('pairs.csv',pairs);write('panels.csv',list(nav.values()))
 for r in pairs:Path('readers/'+r['reader']).mkdir(parents=True,exist_ok=True)
 Path('views').mkdir(exist_ok=True)
 strips=[]
 for r in files:
  n=r['order'];p=nav[n];f='../../../../'+r['file'];assert sha(f)==r['sha256']
  r.update(local=f,institution='Yale University Library, Beinecke MS 408',local_access='2026-12-17',retrieval='original download date unknown',version='indexed image_id and SHA-256')
  with Image.open(f) as im:
   W,H=im.size
   assert (0,0,W,H)==tuple(int(p[k]) for k in ('left','top','right','bottom')) and p['panel']==r['yale_label']
   im.resize((W//4,H//4),Image.Resampling.LANCZOS).save('views/'+n+'.jpg',quality=94)
   for y in range(0,H,440):
    a=max(0,y-110);b=min(y+550,H);name=f'views/{n}-0-{a}-{W}-{b}.png'
    strips.append(dict(scan=n,x0=0,y0=a,x1=W,y1=b,core_y0=y,core_y1=min(y+440,H),file=name))
    im.crop((0,a,W,b)).save(name,compress_level=1)
 write('sources.csv',files);write('strips.csv',strips)
