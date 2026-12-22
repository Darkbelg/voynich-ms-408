"""Verbatim source crops enlarged to 3x."""
from pathlib import Path
import csv, subprocess, hashlib, random
from collections import defaultdict
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parent
def read(p):
 with open(root/p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(fn,vals):
 with open(root/fn,'w') as f:
  w=csv.DictWriter(f,fieldnames=vals[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(vals)
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def v(*args):subprocess.run(['vips',*map(str,args)],check=True)
if __name__=='__main__':
 group=defaultdict(list)
 sources={d['order']:d for d in read('../../grounding/sources.tsv')}
 for d in read('../curve-sites.tsv'):
  if d['inside'] in ('●','●●') and d['strict']=='1':group[(d['scan'],d['row'])].append(d)
 selected=[i for v0 in group.values() if len(set(j['inside'] for j in v0))==2 for i in v0]
 selected.extend(d for d in read('../curve-sites.tsv') if d['first'] in ('139036015','86005001','149021025'))
 original=read('../long-sites.tsv')
 nset=sorted({d['scan'] for d in selected},key=int)
 display=subprocess.check_output(['node',root/'../../grounding/display.cjs',*nset])
 print(len(selected),'sites',len(nset),'scans, display SHA-256',hashlib.sha256(display).hexdigest())
 ms=defaultdict(list)
 for m in csv.reader(display.decode().splitlines(),delimiter='\t'):ms[m[1]].append(m)
 where={}
 for i in nset:
  src=sources[i];path=root/'..'/src['file'];assert sha(path)==src['sha256']
  where[i]=path
 random.Random(408777).shuffle(selected)
 books=[];sheets=[]
 with TemporaryDirectory() as tmp:
  tiles=[]
  for pos,d in enumerate(selected):
   m=ms[d['run']][2];assert m[3]=='G3'
   ink=int(m[2]);l,t,r,b=map(int,m[7:11])
   x=(l+r)//2-48;y=t-20
   h=min(58,20+(b-t)*56//100)
   n=d['scan'];src=sources[n]
   dst=Path(tmp)/f'{ink}.png';pad=Path(tmp)/f'{ink}b.png'
   v('crop',where[n],dst,x,y,96,h)
   v('embed',dst,pad,0,0,96,60,'--extend','white')
   tiles.append(str(pad))
   record=next((k['order'] for k in original if int(k['start'])<=ink<=int(k['stop'])),'')
   books.append(dict(panel=pos//16+1,tile=pos%16+1,scan=n,folio=d['folio'],row=d['row'],ink=ink,box=' '.join(m[7:11]),crop=f'{x} {y} 96 {h}',run=d['run'],cups=len(d['inside']),original=record,begin=d['first'],end=d['last'],source='../'+src['file'],yale=src['yale_original_url'],institution=src['institution'],retrieved=src['retrieved'],original_sha256=src['sha256']))
  for j in range(0,len(tiles),16):
   panel=Path(tmp)/'panel.png';out=root/f'panel-{j//16+1:02}.png'
   v('arrayjoin',' '.join(tiles[j:j+16]),panel,'--across','4','--shim','4','--background','247')
   v('resize',panel,out,3,'--kernel','nearest')
   sheets.append(dict(file=out.name,sha256=sha(out)))
 save('key.tsv',books);save('plates.tsv',sheets)
 print('original sites',sum(bool(d['original']) for d in books))
