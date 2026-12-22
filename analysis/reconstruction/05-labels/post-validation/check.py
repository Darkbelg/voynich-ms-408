from group import *
import re
def require(condition,*details):
 if not condition:raise ValueError(details)
rs=readtab('spans.tsv')
raw=[]
for role in ['r05','r06']:
 part=readtab(role+'/spans.tsv')
 require(all(r['reader']==role for r in part),role)
 require(list(dict.fromkeys(int(r['scan']) for r in part))==([173,174] if role=='r05' else [174,173]),role,'scan order')
 raw+=part
require(rs==raw,'merge')
ids=set()
for r in rs:
 require(list(r)==H.split(),r)
 s=int(r['scan'])
 require(r['panel']==nav[s]['panel'] and r['observed'].strip(),r)
 key=(s,r['reader'],r['line'],int(r['order']))
 require(key not in ids,key)
 ids.add(key)
 a,b,c,d=bounds([r])
 require(0<=a<c<=int(nav[s]['right']) and 0<=b<d<=int(nav[s]['bottom']),r)
for s in scans:
 index=src[s]
 f=root/index['file']
 require(f.stat().st_size==int(index['bytes']) and hashlib.sha256(f.read_bytes()).hexdigest()==index['sha256'],f)
 with Image.open(f) as im:
  coverage=Image.new('1',im.size,0)
  for t in readtab('guide.tsv')+readtab('lead/focus.tsv'):
   if int(t['scan'])!=s:continue
   rect=tuple(bounds([t]))
   crop=im.crop(rect)
   if t.get('zoom')=='2':crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST)
   with Image.open(t['file']) as actual:
    require(actual.size==crop.size and actual.tobytes()==crop.tobytes(),t)
   if t.get('kind')=='surface':coverage.paste(1,rect)
  require(coverage.getextrema()==(1,1),s,'surface hole')
loc=readtab('locator.tsv')
require(len(loc)==len(rs),'locator length')
for i,(l,r) in enumerate(zip(loc,rs),2):
 require(i==int(l['record']) and Path(l['crop']).is_file(),l)
for f in Path('.').rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if not link.startswith('https://'):require((f.parent/link).is_file(),f,link)
for f in ['ledger.csv','coverage.csv','provenance.csv','report.md','r05/report.md','r06/report.md']:
 require(Path(f).stat().st_size,f)
require({int(r['scan']) for r in rows('coverage.csv')}==scans,'coverage')
print('OK',len(ids),'unique raw records, merge, geometry, two TIFFs, tile fidelity, full surface tiling, locator, local links and required files')
