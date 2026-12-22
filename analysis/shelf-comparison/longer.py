"""Explore longest shared spans after inspection of the five-position repeats."""
from openings import *
data=[]
for s,r,t in sorted({tuple(int(x[a]) for a in ('scan','row1','row2')) for x in read(D/'matches.tsv') if x['detail']=='variant' and x['skip']=='any' and x['star']=='1'}):
 a,b=rows[s,r],rows[s,t]
 z=max((n,-i,-j) for i in range(16) for j in range(16) for n in range(5,21-max(i,j)) if match(a,i,n,'variant') and match(a,i,n,'variant')==match(b,j,n,'variant'))
 n,i,j=z
 data.append([s,r,t,n,*place(a,-i,n),*place(b,-j,n)])
table('longer.tsv','scan row1 row2 length offset1 first1 part1 last1 endpart1 box1 offset2 first2 part2 last2 endpart2 box2',data)
print(Counter(x[3] for x in data))
for x in data:
 if x[3]>=9:
  s,r,t,n,i=x[:5]
  q=match(rows[s,r],i,n,'variant')
  print(x,[(u,v,j) for (u,v),m in rows.items() for j in range(len(m)-n+1) if match(m,j,n,'variant')==q][:20])
q=match(rows[199,10],1,9,'variant')
runs={int(i):x for x in read(A/'dictionary/10-review/visual/symbols/current/words.tsv') for i in x['ink'].split()}
print(q)
out=[]
for p in pages:
 for r,k,rs in p['lines']:
  m=[x for run in rs for x in run[5]]
  for j in range(len(m)-8):
   if match(m,j,9,'variant')!=q:continue
   w=m[j:j+9];x,y=w[4:6]
   gaps=[str(i+1) for i in range(8) if runs[w[i][0]]['word']!=runs[w[i+1][0]]['word']]
   breaks=[runs[w[int(i)-1][0]]['after'] for i in gaps]
   out.append([p['scan'],r,k,*place(m,j,9),' '.join(gaps),' '.join(breaks),y[5][0]-x[5][2],m[j-1][0] if j else '-',m[j-1][1] if j else '-',runs[w[0][0]]['word'],runs[w[-1][0]]['word']])
table('nine.tsv','scan row kind offset first part last endpart box after gap_types dx prev prev_group first_run last_run',out)
# Check the frequency of this break for the same two adjoining forms anywhere in body lines.
# Mate controls by scan, among all such junctions. Keep valid nine-position windows only.
import math
by=defaultdict(Counter)
for (s,r),m in rows.items():
 for i in range(len(m)-8):
  if m[i+4][1]!=q[4] or m[i+5][1]!=q[5]:continue
  w=match(m,i,9,'variant')
  if not w or w[4:6]!=q[4:6]:continue
  a,b=m[i+4:i+6]
  l,rgt=w[:5]==q[:5],w[5:]==q[5:]
  t=by[s];t['all']+=1
  if runs[a[0]]['word']!=runs[b[0]]['word']:
   t['split']+=1
   t['clear']+=int(runs[a[0]]['after']=='clear')
  if l:t['left']+=1
  if rgt:t['right']+=1
  if l and rgt:t['both']+=1
keys='all split clear left right both'.split()
table('junction.tsv','scan '+' '.join(keys),[[s,*[t[k] for k in keys]] for s,t in by.items()])
print(sum(by.values(),Counter()))
print('same scan mean',sum(t['left']*t['right']/t['all'] for t in by.values()))
for x in out:
 a,b=runs[x[4]],runs[x[6]]
 print(x[0],x[1],a['ink'],a['before'],b['ink'],b['after'])
for i,j in [(0,5),(5,9)]:
 h=[(s,r,k,m[k][0],m[k+j-i-1][0]) for (s,r),m in rows.items() for k in range(len(m)-(j-i)+1) if m[k][1]==q[i] and match(m,k,j-i,'variant')==q[i:j]]
 print('fragment',i,j,len(h),sum(runs[a]['ink'].split()[0]==str(a) and runs[b]['ink'].split()[-1]==str(b) and runs[a]['word']==runs[b]['word'] for _,_,_,a,b in h))
labels=[]
for p in pages:
 for r,k,rs in p['lines']:
  m=[x for run in rs for x in run[5]]
  for j in range(len(m)-4):
   if match(m,j,5,'variant')!=q[:5]:continue
   a,b=m[j][0],m[j+4][0]
   complete=runs[a]['ink'].split()[0]==str(a) and runs[b]['ink'].split()[-1]==str(b) and runs[a]['word']==runs[b]['word']
   labels.append([p['scan'],r,k,*place(m,j,5),int(complete),int(len(m)==5),int(match(m,j,9,'variant')==q)])
table('five.tsv','scan row kind offset first part last endpart box complete_run full_row longer',labels)
print('5',Counter((x[2],x[-2]) for x in labels),[(x[0],x[1]) for x in labels if x[2]=='label' or x[0]==7])
