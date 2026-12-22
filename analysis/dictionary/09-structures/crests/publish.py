"""Publish visual groups and contrary examples without changing earlier assignments."""
from collect import *
rows=table(C/'observations.csv')
scans=table(M/'scans.csv')
live={addr(r):r['coverage'] for r in table(D/'ledger/inventory.csv')}
groups=defaultdict(list)
reviewed={r['id'] for r in read(M/'corrections.tsv')}
for r in rows:
 v=r['first']
 if r['features'] and v.startswith('LN') and r['marked'] and r['id']not in reviewed and r['oldcheck']in ('',r['profile']) and r['oldinside']in ('',r['inside']):
  groups[r['features']].append(r)
other={};families=[];siteset=[]
for code,g in sorted(groups.items()):
 pageset={r['scan']for r in g}
 if len(pageset)<2:continue
 tagged=Counter(r['first'][2]for r in g)
 flips=0
 for r in g:
  cand=[q for q in g if q['marked']!=r['marked']and q['scan']!=r['scan']]
  if not cand:continue
  # Prefer double readings with the same mark, then nearby width.
  cand.sort(key=lambda q:(not(q['second'].startswith('LN') and mark(q['second'])==q['marked']),abs(int(r['width'])-int(q['width'])),int(q['id'])))
  seen=set();v=[]
  for q in cand:
   if q['scan']in seen:continue
   v.append(int(q['id']));seen.add(q['scan'])
   if len(v)==4:break
  other[int(r['id'])]=v;flips+=1
  siteset.append(dict(features=code,id=r['id'],scan=r['scan'],box=r['box'],first=r['first'],second=r['second'],earlier=live[addr(r)],opposite=len(cand),shown=' '.join(map(str,v)),locate=r['link']))
 families.append(dict(features=code,scans=len(pageset),positions=len(g),bare=tagged['B'],hook=tagged['H'],eye=tagged['O'],spot=tagged['F'],opposite_elsewhere=flips,link=f'../index.html#middles/{code}/0/0/linked'))
write('families.csv',families);write('alternatives.csv',siteset)
print(len(families),'families',sum(r['opposite_elsewhere']>0 for r in families),'vary',len(other),'contrasts',Counter(r['earlier']for r in siteset))
def summary(scan):
 n=scan['scan']
 group=[r for r in rows if r['scan']==n]
 vs=[r['first']for r in group]
 two=[r for r in group if r['second']]
 assert len(vs)==int(scan['inspected'])
 return dict(scan=n,all_boxes=scan['all_boxes'],reserved=scan['reserved'],control=scan['control'],exposure=scan['exposure'],read=len(vs),left_bare=vs.count('LNB-'),bare=sum(mark(v)=='0'for v in vs),any_bar=sum(len(v)==4 for v in vs),marked=sum(mark(v)=='1' for v in vs),intruding=sum(v[2:3]=='X'for v in vs),uncertain=sum('?'in v for v in vs),no_bar=vs.count('-'),twice=len(two),different=sum(r['first']!=r['second']for r in two),opposite=sum(int(r['id'])in other for r in group),unassigned=sum(live[addr(r)]=='open'for r in group),link=f'../index.html#bars/****/{n}/0/all')
totals=[summary(r)for r in scans]
write('scans.csv',totals)
print({k:sum(int(r[k])for r in totals)for k in list(totals[0])[1:-1]})
pred=defaultdict(lambda:defaultdict(list))
for r in table(C/'predictions.csv'):
 pred[r['id']][r['task']].append([r['model'],r['guess'],int(r['hit']),round(json.loads(r['probabilities'])[r['guess']],5)])
barlist=[[r['reader'],r['first'],r['checker'],r['second'],int(r['left']or 0),int(r['right']or 0),r['why'],r['stage']]for r in rows]
(C/'data.js').write_text('const barList='+save(barlist)+',barOther='+save(other)+',barPred='+save(pred)+';')
print(Counter(r['first']for r in rows).most_common(20))
