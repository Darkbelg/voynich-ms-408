"""Evaluate without replacing any vote. Give all ties half a point."""
import csv,json
from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
T=Path(__file__).resolve().parent
data=list(csv.DictReader(open(T/'key.csv')))
names=['left1','left2','right1','right2']
for name in names:
 votes=(T/(name+'.txt')).read_text().splitlines()
 assert len(votes)==len(data),(name,len(votes))
 for i,line in enumerate(votes,1):
  k,v=line.split()
  assert i==int(k) and len(v)==1 and v in ('FRO?' if name.startswith('left')else 'AO?'),(i,line)
 for r in data:r[name]=votes[int(r[name[:-1]])-1].split()[1]
for r in data:
 for s in ('left','right'):
  r[s+'_shared']=r[s+'1'] if r[s+'1']==r[s+'2'] else '?'
 r['width']=int(r['u'])-int(r['x'])
 r['link']=f"../../index.html#light/{r['site']}"
def paired(rs,a,b,other):
 valid=[r for r in rs if r[a]in other+'F'and r[b]!='?']
 groups=defaultdict(list)
 for r in valid:groups[r['scan'],r['row']].append(r)
 counts=Counter(selected=len(rs),clear=len(valid),excluded=len(rs)-len(valid))
 for r in valid:
  fall=r[a]=='F';angle=r[b]=='A'
  counts['falls' if fall else 'others']+=1
  counts['after_fall' if fall else 'after_other']+=angle
  counts['rule']+=angle==fall;counts['no']+=not angle;counts['yes']+=angle
 for g in groups.values():
  wins=0;total=0
  for x,y in product([r for r in g if r[a]=='F'],[r for r in g if r[a]in other]):
   diff=int(x[b]=='A')-int(y[b]=='A')
   total+=1;wins+=diff
   counts['win'if diff>0 else 'loss'if diff<0 else 'tie']+=1
   counts['same']+=(1+diff)/2;counts['reverse']+=(1-diff)/2;counts['flat']+=0.5
   for kind,d in [('wider',x['width']-y['width']),('earlier',int(y['x'])-int(x['x']))]:
    counts[kind]+=(1+diff*((d>0)-(d<0)))/2
   if a=='left_shared'and b=='right_shared'and rs is data:
    details.append([other,x['scan'],x['row'],x['site'],y['site'],x['width'],y['width'],x[b],y[b],diff,x['link'],y['link']])
  if total:counts['row_win'if wins>0 else 'row_loss'if wins<0 else 'row_tie']+=1
 return counts
details=[]
cols='selected clear excluded falls after_fall others after_other rule no yes win loss tie same reverse flat wider earlier row_win row_loss row_tie'.split()
groups={'all':data}
for r in data:
 n=int(r['scan'])
 for tag in [n,'botanical' if n<100 else 'figures' if n<180 else 'stars']:groups.setdefault(tag,[]).append(r)
with open(T/'performance.csv','w')as f:
 w=csv.writer(f);w.writerow(['group','control','left','right',*cols])
 for other in ('R','RO'):
  for part,rs in groups.items():
   for a,b in [('left_shared','right_shared'),*product(names[:2],names[2:])]:
    c=paired(rs,a,b,other)
    row=[part,other,a,b,*[c[k]for k in cols]]
    w.writerow(row)
    if part=='all' or (other=='R'and a=='left_shared'):print(*row)
with open(T/'decisions.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
with open(T/'pairs.csv','w')as f:
 w=csv.writer(f);w.writerow('control scan row fall rival width1 width2 response1 response2 difference link1 link2'.split());w.writerows(details)
for s in ('left','right'):print(s,Counter(r[s+'1']+r[s+'2']for r in data))
