"""Generate shuffled upper details from the ordinary colour originals using libvips."""
from pathlib import Path
import csv, subprocess, hashlib, random, tempfile
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
base=here.parent
repo=here.parents[2]
src=base/'bull-test/ranking/runs.tsv'
A,B='▲■✦▼▼▷','▲■◆▲◈'
first=[10,11,12,13,47,48,49,115,175,189]
second=[78,79,141,176,201]
def read(p):
 with open(here/p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,ls):
 with open(here/p,'w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=ls[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(ls)
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def v(*args):subprocess.run(['vips',*map(str,args)],check=True)
sources={r['order']:r for r in read(base/'sources.tsv')}
def getrows(extra=False):
 assert digest(src)=='093a980c2cc6f64248ad4cc2bf594e797417d52dd64f61b95c387ea2ecebd7e7'
 pages=first+second
 rr=read(src)
 selected={r['run']:r for r in rr if r['use']=='1' and '■' in r['signs'] and (int(r['scan']) in pages or (r['signs'] in (A,B) and r['section']!='zodiac'))}
 if extra:
  selected={r['run']:r for r in rr if r['use']=='1' and r['signs'] in ('◇'+A,'◇'+B) and r['section']!='zodiac' and int(r['scan']) not in pages}
 book=defaultdict(list)
 stream=subprocess.check_output(['node',base/'display.cjs',*map(str,range(1,214))])
 assert hashlib.sha256(stream).hexdigest()==(src.parent/'projection.sha256').read_text().split()[0]
 for m in csv.reader(stream.decode().splitlines(),delimiter='\t'):
  if m[1] in selected:book[m[1]].append(m)
 info=[]
 for w,r in selected.items():
  g=book[w]
  assert ''.join(m[5] for m in g)==r['signs']
  for j,m in enumerate(g):
   if m[5]!='■':continue
   n=r['scan'];l,t,a,b=map(int,m[7:11]);z=int(r['angle'])
   assert m[3]=='G3'
   sig=r['signs']
   top=t-14
   width=116
   height=min(76,14+round((b-t)*.60))
   x=(l+a)//2-width//2
   which='first' if int(n) in first else 'second' if int(n) in second else 'supplement'
   info.append(dict(scan=n,panel=r['panel'],sample=which,run=w,segment=r['segment'],ink=m[2],box=' '.join(m[7:11]),angle=z,crop=f'{x} {top} {width} {height}' if not z else 'upright',signs=sig,at=j,before=r['before'],after=r['after'],firm=r['firm'],prefix=sig[:j],suffix=sig[j+1:],target=({'◇'+A:'DA','◇'+B:'DB'} if extra else {A:'A',B:'B'}).get(sig,'')))
 assert len(set(r['ink'] for r in info))==len(info)
 random.Random(40820261221).shuffle(info)
 out=[dict(batch=k%7+1,item=k//7+1,plate=k//140+1,tile=k//7%20+1,**r) for k,r in enumerate(info)]
 if extra:out=[dict(batch=8+k%2,item=k//2+1,plate=k//40+1,tile=k//2%20+1,**r) for k,r in enumerate(info)]
 save('additional.tsv' if extra else 'key.tsv',out)
 print(len(out),Counter(r['sample'] for r in out),Counter(r['target'] for r in out),flush=True)
 return out
def make(extra=False):
 out=getrows(extra)
 used=sorted(set(t['scan'] for t in out),key=int)
 for n in used:assert digest(base/sources[n]['file'])==sources[n]['sha256']
 save('additional-sources.tsv' if extra else 'sources.tsv',[{**sources[n],'file':'../'+sources[n]['file']} for n in used])
 with tempfile.TemporaryDirectory() as td:
  work=Path(td)
  def crop(t):
   path=base/sources[t['scan']]['file'];p=work/t['ink']
   if not t['angle']:
    x,y,w,h=map(int,t['crop'].split())
    v('crop',path,str(p)+'.v',x,y,w,h)
   else:
    l,y,a,b=map(int,t['box'].split())
    v('crop',path,str(p)+'a.v',(l+a)//2-115,(y+b)//2-115,230,230)
    v('rotate',str(p)+'a.v',str(p)+'b.v',(-t['angle'])%360)
    v('smartcrop',str(p)+'b.v',str(p)+'c.v',116,102,'--interesting','centre')
    v('crop',str(p)+'c.v',str(p)+'.v',0,0,116,54)
   return str(p)+'.v'
  plates=defaultdict(list)
  for t in out:plates[t['batch'],t['plate']].append(t)
  with ThreadPoolExecutor(max_workers=9) as pool:
   for (batch,k),items in sorted(plates.items()):
    paths=list(pool.map(crop,items))
    tmp=work/'plate.v'
    v('arrayjoin',' '.join(paths),tmp,'--across',4,'--shim',4,'--halign','centre','--valign','low','--hspacing',116,'--vspacing',76,'--background','245 245 245')
    v('resize',tmp,here/f'plates/{batch}-{k:02}.png',2.45)
    if k==1 or k==10:print(batch,k,flush=True)
if __name__=='__main__':
 make()
 make(True)
