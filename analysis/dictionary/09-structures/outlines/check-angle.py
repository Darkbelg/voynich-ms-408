"""Descriptive follow-up after the primary forecast. Contrast two endings on the same scan."""
from pairing import *
obs={(int(r['scan']),r['box']):r for r in read(T/'observations.csv',',')}
pairs=read(T/'pairs.csv',',')
def summarize(use,source,control):
 c=defaultdict(Counter)
 for r in pairs:
  if use!='audit'and use!=r['split']:continue
  n=int(r['scan']);a,b=[obs[n,r[k]][source]for k in ('first','second')]
  if not (a and b and all(x[3]=='K'and '?'not in x and x[1]!='T'for x in (a,b))):continue
  if a[2] not in 'DU':continue
  g=int(r['gap']);band=0 if g<13 else 1 if g<26 else 2
  k=(n,band if control=='gap'else '-')
  c[k][a[2]]+=1
  c[k][a[2]+'A']+=b[0]=='A'
 totals=sum(c.values(),Counter());common=[z for z in c.values()if z['D']and z['U']]
 def high(z):return z['DA']*z['U']-z['UA']*z['D']
 print(use,source,control,totals,'matched strata',len(common),'higher/equal/lower',Counter((high(z)>0)-(high(z)<0) for z in common))
 def mean(k):return sum(z[k+'A']/z[k]for z in common)/len(common)
 print('same weights',round(mean('D'),4),round(mean('U'),4))
 for (n,b),v in sorted(c.items()):w.writerow([use,source,control,n,b,*[v[k]for k in ('D','DA','U','UA')]])
with open(T/'angle.csv','w')as f:
 w=csv.writer(f);w.writerow('partition votes stratify scan band fall fall_angle rise rise_angle'.split())
 for s in ('test','fit','audit'):
  for ctrl in ('scan','gap'):summarize(s,'second' if s=='audit'else 'profile',ctrl)
