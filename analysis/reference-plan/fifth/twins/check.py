"""Reassign masked beginnings between paired drawings. Compare prior block definitions."""
import csv,hashlib,itertools
from collections import defaultdict, Counter
from pathlib import Path
d=Path(__file__).resolve().parent
a=d.parents[2]
v=a/'dictionary/10-review/visual/symbols/current'
via=a/'translation'
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t'))
def save(file,headers,rows):
 with open(d/(file+'.tsv'),'w') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(headers.split());wr.writerows(rows)
pic={r['id']:r for r in read(via/'labels/register.tsv')}
large=sorted(n for n,vv in Counter(int(r['scan']) for r in read(a/'herbal-index/voynich.tsv') if r['id'].startswith('H')).items() if vv==1)
assert len(large)==119
vs={'V38':(74,4),'V39':(94,64)}
cut={'V38':(3510+4420)/2,'V39':sum(int(t) for f in ('F205','F206') for t in pic[f]['box'].split()[::2])/4}
b={j:r['vessel'] for r in read(via/'paired_labels/blocks.tsv') if r['vessel'] in vs for j in r['words'].split()}
skip={w for r in read(via/'labels/queries.tsv') for w in r['words'].split()}|{r['run'] for r in read(via/'vessels/inscriptions.tsv') if r['run']}
held={r['word'] for r in read(v/'held.tsv')}
key={r['code'] for r in read(v/'key.tsv')}
outside={r['ink'] for r in read(a/'parallel/outside.csv')}
words={r['word']:r for r in read(v/'words.tsv')}
marks=defaultdict(list)
for row in read(v/'locations.tsv'):marks[row['word']].append(row)
def good(w):
 return w not in held and words[w]['status']=='comparable' and all(m['code'] in key and m['tentative']=='0' and not set([m['ink'],*m['aliases'].split()])&outside for m in marks[w])
def firm(w):return words[w]['before'] in ('clear','start') and words[w]['after'] in ('clear','end')
def seq(w,mode):
 fields=('code',) if mode=='pool' else ('code','variant','slants','return_variant','contact')
 return tuple(tuple(m[k] for k in fields) for m in marks[w])
def loc(w):
 return ' '.join(r['ink']+('.'+r['part'] if r['part'] else '')+('+'+r['aliases'].replace(' ','+') if r['aliases'] else '') for r in marks[w])
pool=defaultdict(list)
for w,r in words.items():
 n=int(r['scan'])
 if w in b:lbl=b[w]
 elif n in large and int(r['segment'])<100 and r['register']=='leaf' and r['rotation']=='0':lbl=n
 else:continue
 if w not in skip and good(w):pool[lbl].append(w)
def center(w): return sum(map(int,words[w]['box'].split()[::2]))/2
def sides(vsname,split):
 ws=[w for w in b if b[w]==vsname]
 return [[w for w in ws if w in pool[vsname] and int((ws.index(w)+.5>=len(ws)/2) if split=='order' else center(w)>=cut[vsname]+int(split))==j] for j in range(2)]
def index(ws,k,mode):
 q=defaultdict(list)
 for w in ws:
  if len(marks[w])>k and (mode!='firm' or firm(w)):q[seq(w,mode)[:k]].append(w)
 return q
def printloc(name,tag,target,slot,w,n,p,q):
 return [name,tag,target,slot,w,loc(w),words[w]['box'],int(firm(w)),n,p,loc(p),words[p]['box'],int(firm(p)),q]
summ=[];matches=[];stems=[];caps=[]
for mode,k in [('strict',3),('firm',3),('pool',3),('strict',2),('strict',4)]:
 ends={n:index(pool[n],k,mode) for n in large}
 df=Counter(e for n in large for e in ends[n])
 def score(pref,n):return sum(1/df[e] for e in sorted(pref.keys()&ends[n].keys()))
 for ves,(lo,hi) in vs.items():
  for split in (['0','-100','100','order'] if (mode,k)==('strict',3) else ['0']):
   x,y=sides(ves,split)
   xq,yq=index(x,k,mode),index(y,k,mode)
   left={n:score(xq,n) for n in large}
   right={n:score(yq,n) for n in large}
   own=left[lo]+right[hi];swap=left[hi]+right[lo]
   others=[left[m]+right[n] for m,n in itertools.permutations(large,2)]
   summ.append([mode,k,ves,split,cut[ves] if split=='0' else '',sum(map(len,xq.values())),sum(map(len,yq.values())),*(round(z,6) for z in [left[lo],left[hi],right[lo],right[hi],own,swap]),int(own>swap)-int(own<swap),sum(z>=own-1e-10 for z in others),len(others)])
   if (mode,k,split)==('strict',3,'0'):
    for idx,query in enumerate((xq,yq)):
     for n in [lo,hi]:
      for e in sorted(query.keys()&ends[n].keys()):
       for w,p in itertools.product(query[e],ends[n][e]):
        matches.append(printloc(ves,idx+1,[lo,hi][idx],'own' if n==[lo,hi][idx] else 'rival',w,n,p,df[e]))
 for f,n in [('F054',96),('F061',95),('F094',174),('F203',74),('F204',4),('F205',94),('F206',64),('F212',36)]:
  w=pic[f]['words']
  capq={} if not w or ' ' in w or not good(w) else index([w],k,mode)
  hit=[n for n in large if score(capq,n)>0]
  caps.append([mode,k,f,n,pic[f]['status'],w,int(bool(capq)),len(hit),int(n in hit) if capq else '',','.join(map(str,hit))])
for ves,targets in vs.items():
 for i,ws in enumerate(sides(ves,'0')):
  for w in ws:
   s=seq(w,'strict')
   if len(s)<4 or s[-1][0]!='G75':continue
   pfx=s[:-1]
   hits={n:[p for p in pool[n] if len(marks[p])>=len(pfx)+2 and seq(p,'strict')[:len(pfx)]==pfx and seq(p,'strict')[-1][0]!='G75'] for n in large}
   stems.append([ves,i+1,targets[i],w,loc(w),words[w]['box'],int(firm(w)),len(pfx),sum(bool(z) for z in hits.values()),*[','.join(hits[n]) for n in (targets[i],targets[1-i])]])
save('summary','mode kept vessel split boundary left_n right_n left_first left_second right_first right_second own swap direction at_least all',summ)
save('matches','vessel side expected status word ink box firm plant plant_run plant_ink plant_box plant_firm prevalence',matches)
save('stems','vessel side expected word ink box firm retained plant_scans assigned opposing',stems)
save('captions','mode kept drawing large status word answerable any_scans intended_included candidates',caps)
# Follow-up after scoring. Preserve alternatives in the earlier F212 review.
p='18012101'
original=[r['code'] for r in marks[p]]
cases=[('book',original),('ring',original[:2]+['G87']+original[3:]),('no-extra-cup',original[:1]+original[2:]),('no-extra-cup-ring',original[:1]+['G87']+original[3:])]
sens=[]
for name,forms in cases:
 for k in (3,4):
  test=tuple((u,) for u in forms[:k])
  indexes={n:index(pool[n],k,'pool') for n in large}
  hit=[n for n in large if test in indexes[n]]
  sens.append([name,k,len(hit),int(36 in hit),','.join(map(str,hit)),','.join(str(q) for n in hit for q in indexes[n][test])])
save('alternative','reading retained scans target_included candidates runs',sens)
cand=[]
w='18002110'
pfx=seq(w,'strict')[:-1]
for n in large:
 for p in pool[n]:
  if len(marks[p])>=len(pfx)+2 and seq(p,'strict')[:len(pfx)]==pfx and seq(p,'strict')[-1][0]!='G75':
   cand.append([n,p,loc(p),words[p]['box'],int(firm(p)),len(marks[p])-len(pfx)])
save('extensions','scan word ink box firm extra',cand)
sources=[]
for r in read(a/'dictionary/10-review/corpus/sources.csv'):
 n=int(r['order'])
 if n in set(large)|{180,183,175,163}:
  p=a.parent/r['file']
  if p.exists():
   with open(p,'rb') as file: assert hashlib.file_digest(file,'sha256').hexdigest()==r['sha256']
  sources.append([n,r['yale_label'],'../../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],r['sha256'],str(p.exists())])
save('sources','scan label local original author version retrieved sha256 present',sources)
