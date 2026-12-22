"""Descriptive stress checks only. Keep the primary forecasts unchanged."""
from assemble import *
raw={r['id']:r for r in table(M/'observations.csv')}
groups=defaultdict(list)
for r in table(M/'predictions.csv'):groups[r['task'],r['model']].append(r)
result=[]
for task,i in [('bends',2),('slants',3)]:
 width=groups[task,'width'];comb=groups[task,'combined']
 assert [a['id']for a in width]==[a['id']for a in comb]
 for which in ['all','second','section1','section2','section3','section4','section5']:
  v=[]
  for a,b in zip(width,comb):
   row=raw[a['id']];y=a['observed']
   if which=='second':
    if not row['again'] or not row['again'][i].isdigit():continue
    y=str(min(2,int(row['again'][i])))
   elif which.startswith('section')and row['section']!=which[-1]:continue
   v.append((a['scan'],a['predicted']==y,b['predicted']==y))
  scans=Counter()
  for n,a,b in v:scans[n]+=b-a
  out=dict(task=task,subset=which,n=len(v),width=sum(a for _,a,b in v),combined=sum(b for _,a,b in v),
   width_only=sum(a and not b for _,a,b in v),combined_only=sum(b and not a for _,a,b in v),
   pages_up=sum(i>0 for i in scans.values()),pages_down=sum(i<0 for i in scans.values()),pages_tied=sum(i==0 for i in scans.values()))
  result.append(out);print(*out.values())
dump('robust.csv',result)
