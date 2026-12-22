"""Agreement includes disagreements and missing labels. A dash means not applicable."""
from assemble import *
rows=table(M/'observations.csv')
def agreement():
 counts=[]
 details=[]
 for i,field in enumerate(['shafts','stack','bends','slants']):
  conf=Counter()
  for r in rows:
   if not r['again']:continue
   a=r['inside'][i];b=r['again'][i]
   conf[a,b]+=1
  details.extend(dict(field=field,first=a,second=b,n=conf[a,b])for a,b in sorted(conf))
  c=Counter()
  for (a,b),n in conf.items():
   c['all']+=n
   if '?'in (a,b):c['abstain']+=n
   elif a==b=='-':c['both_absent']+=n
   elif '-'in (a,b):c['applicability_differs']+=n
   else:
    c['common']+=n
    if a==b:c['agree']+=n
    if a.isdigit()and min(2,int(a))==min(2,int(b)):c['agree_topcoded']+=n
  row={'field':field,**{k:c[k]for k in 'all abstain both_absent applicability_differs common agree agree_topcoded'.split()}}
  counts.append(row);print(row)
 dump('agreement.csv',counts);dump('confusion.csv',details)
def distribution():
 raw=Counter()
 for r in rows:
  x=r['inside'];raw[(r['reader'],r['section'],x)]+=1
 dump('readers.csv',[dict(reader=k,section=i,code=x,n=n)for (k,i,x),n in sorted(raw.items())])
 print('conditions',Counter(r['why']for r in rows))
 print('shafts',Counter(r['inside'][0]for r in rows))
 print('stacks',Counter(r['inside'][1]for r in rows))
 print('bends',Counter(r['inside'][2]for r in rows))
 print('slants',Counter(r['inside'][3]for r in rows))
if __name__=='__main__':agreement();distribution()
