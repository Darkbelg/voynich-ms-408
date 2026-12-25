"""Look for a complete second set of ordinal steps. Whole G13. Selection in plan.md."""
from pathlib import Path
import hashlib, json, csv, subprocess
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
a=d.parents[2]
v=a/'dictionary/10-review/visual/symbols/current'
def load(p):
 with open(p, encoding='utf-8-sig') as f: yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def save(n,rows):
 with open(d/n,'w') as f:
  t=csv.DictWriter(f, fieldnames=rows[0],delimiter='\t',lineterminator='\n'); t.writeheader(); t.writerows(rows)
sets=[('57v-inner',114,range(54,58)),('57v-arcs',114,range(50,54)),('67r1',121,range(51,63)),('67r2-inner-ends',121,[85,89,93,97,101,105,109,113,118,123,127,131]),('67r2-hub',121,range(132,140)),('67v2',122,[13,12,10,8]),('73r-top',133,range(26,30)),('73v-top',134,range(26,30)),('69v',126,range(51,79)),('70r1',126,range(116,125)),('69r',125,range(45,51))]
scans=sorted({n for _,n,_ in sets})
loc={(int(r['ink']),int(r['part'] or 0)):r for r in load(v/'locations.tsv') if int(r['scan']) in scans}
words={int(r['word']):r for r in load(v/'words.tsv') if int(r['scan']) in scans}
key={r['code'] for r in load(v/'key.tsv')}
held={int(r['ink']) for r in load(v/'held.tsv')}
outside={int(r['ink']) for r in load(a/'parallel/outside.csv')}
sd=defaultdict(list)
with subprocess.Popen(['node',a/'parallel/inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
 for line in p.stdout:
  m=json.loads(line)
  r=loc[m['id'],m['part'] or 0]
  assert r['code']==(m['code'] or '') and int(r['word'])==m['word']
  sd[m['scan'],int(r['segment'])].append(m)
 assert not p.wait()
def test(arr,mode):
 if len(arr)<2 and mode=='second':return None
 if mode=='second':k=1
 else:k=next((k for k,m in enumerate(arr) if m['code']=='G3'),None)
 if k is None or arr[k]['code']!='G3' or arr[k]['tentative']: return None
 n=0
 for m in arr[k+1:]:
  if not m['code'] or m['tentative']:return None
  if m['code']!='G296':return n
  n+=1
 return n
def cycle(p):
 q=(0,1,2,3)
 for i in range(4):
  if tuple(p)==q[i:]+q[:i]:return 1
  if tuple(p[::-1])==q[i:]+q[:i]:return -1
 return 0
def text(vals):return ' '.join('-' if x is None else str(x) for x in vals)
def addr(m):return str(m['id'])+('.'+str(m['part']) if m['part'] else '')
rows=[];cases=[];sums=[]
for name,s,segs in sets:
 sites=[]
 for j in segs:
  ms=sd[s,j]; assert ms,(name,s,j)
  assert all(m['code'] in key or m['id'] in held for m in ms)
  assert all(not outside.intersection([m['id'],*m['aliases']]) for m in ms)
  bounds=' '.join(map(str,[(min if i<2 else max)(m['box'][i] for m in ms) for i in range(4)]))
  rec=dict(label=name,scan=s,segment=j,second=test(ms,'second'),first=test(ms,'first'),box=bounds,ink=' '.join(map(addr,ms)),aliases=' '.join(str(m['aliases']) for m in ms if m['aliases']),codes=' '.join((m['variant'] or m['code'] or '?')+(('.'+str(m['slants'])) if m['code']=='G13' else '')+('?' if m['tentative'] else '') for m in ms),runs=' '.join(str(w) for w in dict.fromkeys(m['word'] for m in ms)),gaps=' '.join(words[w]['after'] for w in dict.fromkeys(m['word'] for m in ms)))
  sites.append(rec);rows.append(rec)
 for mode in ('second','first'):
  eligible=[r for r in sites if r[mode]!=None]
  for probe in ('quarter','adjacent','filtered'):
   src=eligible if probe=='filtered' else sites
   n=len(src)
   if n<4 or probe=='quarter' and n%4:continue
   starts=n//4 if probe=='quarter' else (1 if n==4 else n)
   step=n//4 if probe=='quarter' else 1
   complete=allfour=cw=ccw=0
   for i in range(starts):
    u=[src[(i+k*step)%n] for k in range(4)]
    vals=[r[mode] for r in u]
    hit=cycle(vals)
    complete+=None not in vals; allfour+=set(vals)=={0,1,2,3};cw+=hit==1;ccw+=hit==-1
    cases.append(dict(label=name,mode=mode,probe=probe,segments=text([r['segment'] for r in u]),values=text(vals),cycle=hit))
   sums.append(dict(label=name,mode=mode,probe=probe,slots=len(sites),eligible=len(eligible),attempts=starts,complete=complete,allfour=allfour,cw=cw,ccw=ccw,counts=text([r[mode] for r in sites])))
save('sites.tsv',rows);save('tests.tsv',cases);save('summaries.tsv',sums)
src=[]
for r in load(a/'dictionary/10-review/corpus/sources.csv'):
 if int(r['order']) not in scans:continue
 f=a.parent/r['file']
 if f.exists():
  with f.open('rb') as g:assert hashlib.file_digest(g,'sha256').hexdigest()==r['sha256']
 src.append(dict(scan=r['order'],folio=r['yale_label'],local='../../../../'+r['file'],yale=r['yale_original_url'],institution=r['institution'],image_id=r['image_id'],retrieved=r['retrieved'],sha256=r['sha256'],checked=int(f.exists())))
save('sources.tsv',src)
for mode in ['second','first']:
 print(mode,Counter(r[mode] for r in rows))
 for probe in ['quarter','adjacent','filtered']:
  print(probe,{k:sum(r[k] for r in sums if r['mode']==mode and r['probe']==probe) for k in ['attempts','complete','allfour','cw','ccw']})
