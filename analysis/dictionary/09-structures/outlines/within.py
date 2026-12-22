"""Descriptive control motivated by the sparse 77v / 84r flanks study.
Exact conditional mean, not a significance test. Preserve scan, region, row and
optionally width class. Keep all usable score pairs, no reconstruction of boxes."""
from pairing import *
obs={(int(r['scan']),r['box']):r for r in read(T/'observations.csv',',')}
pairs=read(T/'pairs.csv',',')
detail=[]
def compare(part,binning,condition):
 out=defaultdict(list)
 for r in pairs:
  if part!='audit'and part!=r['split']:continue
  n=int(r['scan']);field='second'if part=='audit'else 'profile'
  a,b=[obs[n,r[k]][field]for k in ('first','second')]
  if not (a and b and all(x[3]=='K'and '?'not in x and x[1]!='T'for x in(a,b))):continue
  if condition=='rise'and a[2]not in 'DU':continue
  gap=int(r['gap']);band=(0 if gap<13 else 1 if gap<26 else 2)if binning else '-'
  out[n,r['region'],r['guide'],band].append((a[2]=='D',b[0]=='A',r['first']))
 stats=defaultdict(Counter)
 for k,items in out.items():
  n,z,g,band=k
  size=len(items);d=sum(q[0]for q in items);a=sum(q[1]for q in items);h=sum(x and y for x,y,_ in items)
  expected=d*a/size
  varies=0<d<size and 0<a<size
  for scan in (n,'all'):
   v=stats[scan];v.update(dict(pairs=size,falls=d,angles=a,observed=h,expected=expected,rows=1))
   if varies:v.update(dict(informative=1,above=h>expected,equal=h==expected,below=h<expected,variable_pairs=size,variable_observed=h,variable_expected=expected))
  if varies:detail.append([part,condition,n,z,g,band,size,d,a,h,round(expected,5),' '.join(t[2]for t in items),f'../index.html#map/{n}/{items[0][2]}'])
 for scan,v in stats.items():
  w.writerow([part,condition,'band'if binning else 'any',scan,*[round(v[k],5)for k in cols]])
 print(part,condition,binning,' '.join(str(round(stats['all'][k],2))for k in cols))
cols='pairs falls angles observed expected rows informative above equal below variable_pairs variable_observed variable_expected'.split()
print(*cols)
with open(T/'within.csv','w')as f:
 w=csv.writer(f);w.writerow(['part','alternative','width','scan',*cols])
 for part in ('test','fit','audit'):
  for cond in ('others','rise'):
   for band in (False,True):compare(part,band,cond)
with open(T/'within-rows.csv','w')as f:
 w=csv.writer(f);w.writerow('part alternative scan region guide band pairs falls angles observed expected first_boxes link'.split());w.writerows(detail)
