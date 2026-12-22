"""Descriptive conditional tests on photographed writing. No phonetic assignments."""
from prepare import *
from math import comb
from statistics import median
data=read('sites.tsv')
allpages=[r for r in data if r['sample']!='supplement']
extra=[r for r in data if r['sample']=='supplement']
assert len(data)==1708 and len(allpages)==1034
def classify(r,mode):
 if mode in ('a','b'):return r[mode][0]
 if mode=='right' and r['right']!='R':return '?'
 if mode=='firm' and r['firm']!='1':return '?'
 if mode=='both' and (r['firm']!='1' or r['right']!='R'):return '?'
 if mode=='low' and r['left'] not in 'RN':return 'N' if r['prefix']=='▲' else 'R'
 if mode=='high' and r['left'] not in 'RN':return 'R' if r['prefix']=='▲' else 'N'
 return r['left']
def stat(rows,study,mode='left',match='scan',var='prefix',x='▲',y='◇▲'):
 groups=defaultdict(Counter)
 count=Counter()
 for r in rows:
  if r[var] not in (x,y):continue
  label=classify(r,mode)
  j=int(r[var]==y)
  count[j,'all']+=1
  if label not in ('R','N'):continue
  groups[tuple(r[f] for f in match.split())][j,label]+=1
  count[j,label]+=1
 n,m=[count[j,'R']+count[j,'N'] for j in (0,1)]
 u,v=[count[j,'R'] for j in (0,1)]
 score=weight=0
 distribution={0:1.0}
 observed=hi=lo=tie=slots=nx=ny=rx=ry=0
 for cells in groups.values():
  a,b=cells[0,'R'],cells[0,'N']
  c,d=cells[1,'R'],cells[1,'N']
  if not (a+b and c+d):continue
  total=a+b+c+d;slots+=total
  nx+=a+b;ny+=c+d;rx+=a;ry+=c
  hi+=a*d>b*c;lo+=a*d<b*c;tie+=a*d==b*c
  score+=(a*d-b*c)/total
  weight+=(a+b)*(c+d)/total
  observed+=a
  mass={j:comb(a+c,j)*comb(b+d,a+b-j)/comb(total,a+b) for j in range(max(0,a-d),min(a+b,a+c)+1)}
  nxt=defaultdict(float)
  for t,p in distribution.items():
   for h,q in mass.items():nxt[t+h]+=p*q
  distribution=nxt
 assert abs(sum(distribution.values())-1)<1e-8
 mean=sum(k*v for k,v in distribution.items())
 assert abs(observed-mean-score)<1e-7
 p=sum(q for k,q in distribution.items() if abs(k-mean)+1e-9>=abs(score))
 return dict(study=study,rule=mode,match=match,variable=var,X=x,Y=y,X_R=u,X_n=n,Y_R=v,Y_n=m,X_all=count[0,'all'],Y_all=count[1,'all'],X_greater=hi,Y_greater=lo,ties=tie,slots=slots,matched_X_R=rx,matched_X_n=nx,matched_Y_R=ry,matched_Y_n=ny,adjusted_points=round(100*score/weight,3) if weight else '',two_sided=format(p,'.5g') if weight else '')
def build():
 records=[]
 def add(*a,**kw):records.append(stat(*a,**kw))
 for name,rows in [('sample',allpages),('first',[r for r in allpages if r['sample']=='first']),('second',[r for r in allpages if r['sample']=='second'])]:
  for mode in ('left','right','firm','both','a','b','low','high'):
   for match in ('scan','scan next','scan suffix'):
    add(rows,name,mode,match)
  for match in ('scan x_quarter','scan interference','scan ring_bin','scan space_bin','scan segment','scan next first_on_line','scan next first_on_line x_quarter interference','scan segment suffix'):
   add(rows,name,'left',match)
  add(rows,name,'left','scan','continuous')
  add(rows,name,'right','scan nextfree','continuous')
  add([r for r in rows if r['first_on_line']=='0'],name+' midline')
 for n in sorted(first+second):
  add([r for r in allpages if int(r['scan'])==n],'scan '+str(n))
  add([r for r in allpages if int(r['scan'])!=n],'omit '+str(n))
 for mode in ('left','right','firm','both','a','b','low','high'):
  for subset,source in (('all',data),('extra',extra)):
   for ending in ('A','B'):
    rows=[r for r in source if r['ending']==ending]
    for match in ('scan','scan first_on_line','scan segment'):
     add(rows,subset+' '+ending,mode,match)
   add([r for r in source if r['prefix']=='▲' and r['ending']!='-'],subset+' A vs B',mode,'scan','ending','A','B')
  if mode in ('low','high'):continue
  for match in ['scan','scan next','scan suffix']:
   add(allpages,'preceding',mode,match,'g54','loop','oval')
  for match in ['scan','scan prefix','scan prefix after1']:
   add(allpages,'following',mode,match,'rightpair','bar','cup')
  add(allpages,'two cups',mode,'scan prefix tail','altend','bar','cup')
  for var,x,y in [('first_on_line','1','0'),('interference','1','0'),('space_bin','1','0')]:
   for match in ('scan','scan prefix next'):
    add(allpages,var,mode,match,var,x,y)
 for mode in ('left','right'):
  for match in ('scan batch','scan batch next','scan first_on_line','scan next first_on_line x_quarter interference','scan segment','scan segment suffix','scan space_bin'):
   add(allpages,'checks',mode,match)
  for batch in range(1,8):
   add([r for r in allpages if int(r['batch'])==batch],'readers '+str(batch),mode,'scan')
  for occupied in ['1','0']:
   add([r for r in allpages if r['interference']==occupied],'overlap '+occupied,mode,'scan next')
 save('comparisons.tsv',records)
 out=[]
 for subset,rows in [('sample',allpages),('extra',extra),('all',data)]:
  for var in ['scan','prefix','next','last','suffix','first_on_line','exact','signs','batch','interference']:
   c=defaultdict(Counter)
   for r in rows:c[r[var]][r['left']+r['right']]+=1
   for k,v in c.items():
    out.append(dict(set=subset,variable=var,value=k,n=sum(v.values()),R=sum(j for s,j in v.items() if s[0]=='R'),N=sum(j for s,j in v.items() if s[0]=='N'),RR=v['RR'],NR=v['NR'],P=sum(j for s,j in v.items() if s[0]=='P'),unclear=sum(j for s,j in v.items() if s[0] in '?-')))
 save('counts.tsv',out)
if __name__=='__main__':build()
