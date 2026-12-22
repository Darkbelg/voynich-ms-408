"""Offline publication and input checks. Does not write any files."""
import csv, gzip, hashlib, re, subprocess
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urldefrag,unquote
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent
S=D.parent/'manuscript-shelf'
def read(p,sep='\t'):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=sep))
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
books={x['id']:int(x['views']) for x in read(D/'inputs/catalogue.tsv') if x['added']=='2026-12-22'}
views={(x['id'],int(x['view'])):x for x in read(D/'inputs/views.tsv') if x['id'] in books}
yale={int(x['order']):x for x in read(D.parents[1]/'index.csv',',')}
originals={x['local']:x for x in read(D/'inputs/sources.tsv')}
assert len(books)==13 and len(views)==2517 and len(yale)==213
class Page(HTMLParser):
 def handle_starttag(self,tag,attrs):
  q=dict(attrs)
  for k in ('href','src'):
   if k in q:validate(self.path,q[k])
count=0
def validate(p,x):
 global count
 if x.startswith('https://'):return
 h,frag=urldefrag(x)
 assert not h.startswith(('/','http:','file:')),x
 q=(p.parent/unquote(h)).resolve() if h else p
 assert q.is_file(),(p,q,x)
 if q.parent==S/'books' and frag:
  a,*b=map(int,frag.split('/'))
  assert (q.stem,a) in views and (not b or b[0] in yale)
 if frag and q.parent==D and q.suffix=='.html':assert f'id="{frag}"' in q.read_text(),(q,frag)
 count+=1
for p in D.rglob('*.html'):
 parser=Page();parser.path=p;parser.feed(p.read_text());parser.close()
for p in D.rglob('*.md'):
 for x in re.findall(r'\]\(([^ )]+)\)',p.read_text()):validate(p,x)
for p in D.rglob('*'):
 if p.suffix in ('.png','.jpg'):
  with Image.open(p) as im:im.load()
print(count,'local references and all comparison plates OK',flush=True)
for path in ('inputs.sha256','followup.sha256'):
 subprocess.run(['sha256sum','-c',path],cwd=D,check=True)
coverage=read(D/'matrix/coverage.tsv')
assert sum(int(x['pairs']) for x in coverage)==936324
assert {x['book']:int(x['views']) for x in coverage}==books
assert len(read(D/'matrix/order.tsv'))==26
assert len(read(D/'matrix/ranks.tsv'))==372*10*13
assert Counter((x['book'],int(x['view'])) for x in read(D/'matrix/windows.tsv'))==Counter({k:7 if k[0]=='mejce2xx' else 1 for k in views})
with gzip.open(D/'matrix/scores.tsv.gz','rt') as file:
 assert file.readline().strip().split('\t')[1:]==[k+'-'+str(n) for k,n in views]
 for y in read(D/'matrix/yale.tsv'):
  row=file.readline().strip().split('\t')
  assert len(row)==2518 and row[0]==y['id']
  assert digest(S.parent/'herbal-index/views'/(y['id']+'.jpg'))==y['jpg_sha256']
 assert not file.readline()
assert len(read(D/'nine.tsv'))==10 and all(x['after']=='5' for x in read(D/'nine.tsv'))
assert len(read(D/'longer.tsv'))==70 and len(read(D/'row-sample.tsv'))==1051
assert len(read(D/'label-search.tsv'))==118
assert Counter(x['target'] for x in read(D/'herb-starts.tsv'))=={'0':272,'1':24}
assert len(read(D/'faces.tsv'))==60 and not any(int(x['full']) for x in read(D/'faces.tsv'))
print('Counts, image matrix and Yale derivatives OK',flush=True)
files={}
for v in views.values():
 p=urldefrag(v['original'])[0]
 assert p in originals and originals[p]['retrieved_utc'] and originals[p]['institution']
 assert urldefrag(v['source_url'])[0] in (originals[p]['original_url'],originals[p]['resolved_url']),(p,v['source_url'])
 files[S/p]=originals[p]['sha256']
 files[S/v['image']]=v['image_sha256']
for v in yale.values():files[D.parents[1]/v['file']]=v['sha256']
for p,h in files.items():assert digest(p)==h,p
print(len(files),'source files and page images verified')
