from measure import *
from collections import Counter
import statistics as st
# Proximity to the drawn leaf, flower or vessel on manually identified sides.
# Values in TIFF x. Only specific endpoints where penwork approaches a drawing.
stops={('A1',5):[1486], ('C1',3):[1698],('C1',4):[1630],('C1',5):[1646],('C1',6):[1612],
       ('C4',1):[536,956],('C4',2):[1112],('C4',5):[430],
       ('D1',2):[1644],('D1',3):[1628],('D1',4):[1592],('D1',5):[1568],
       ('D3',6):[1663],('D3',7):[2047],('D3',11):[1605]}
def median(v):
 return st.median(v) if v else ''
def counts(v):
 return [len(v)]+[sum(int(r[m]) for r in v) for m in ['Ldown','Rdown','Lup','Rup']]
def score(q):
 return int(q['Ldown'])-int(q['Rdown'])
def delta(q):
 return score(q)-score(q['control'])
def measure(rows):
 groups=[]
 for (d,i),g in groupby(rows,lambda r:(r['id'],int(r['track']))):
  a=[r for r in g if r['state']=='clear' and r['edge']=='in' and r['Ldown']!='']
  for r in a:
   r['s']=(int(r['s0'])+int(r['s1']))/2
   r['w']=int(r['px']);r['h']=int(r['H'])
   r['stable']=all(r[f].isdigit() and 0<int(r[f]) and abs(int(r[f])-r['w'])<=.25*r['h'] for f in ['weak_px','strong_px'])
   r['near']=min([abs(int(r['mid_x'])-x)/r['h'] for x in stops.get((d,i),[])]+[999])
   r['rank']=sum(j['px'] is not None and int(j['px'])<r['w'] for j in a)/len(a)
   r['density']=sum(0<abs((int(j['s0'])+int(j['s1']))/2-r['s'])<=6*r['h'] for j in a)
  for r in a:
   if len(a)<10 or r['rank']<.8:continue
   cand=[j for j in a if j['rank']<.5 and 2*r['h']<=abs(j['s']-r['s'])<=12*r['h']]
   if not cand:continue
   r['control']=min(cand,key=lambda j:(abs(j['s']-r['s']),j['s']))
  groups+=a
 return groups
def summary(q):
 v=[r for r in q if 'control' in r];c=[r['control'] for r in v]
 return [len(q),*counts(v),*counts(c)[1:],sum(delta(r)>0 for r in v),sum(delta(r)==0 for r in v),sum(delta(r)<0 for r in v),sum(map(delta,v))]
if __name__=='__main__':
 a=measure(list(csv.DictReader(open('map.csv'))))
 out=[['id','type','eligible_gaps','pairs','wide_Ldown','wide_Rdown','wide_Lup','wide_Rup','control_Ldown','control_Rdown','control_Lup','control_Rup','win','tie','loss','net']]
 for r in register:
  for k in 'paimb':
   b=[j for j in a if j['id']==r['id'] and j['type']==k]
   if b:out.append([r['id'],k,*summary(b)])
 for k in 'paimb':
  b=[r for r in a if r['type']==k]
  out.append(['all',k,*summary(b)])
 emit('results',out)
 pairs=[['id','track','type','s0','mid_x','mid_y','width','Ldown','Rdown','stable','density','control_s0','control_x','control_y','control_width','control_Ldown','control_Rdown','control_stable','delta']]
 for r in a:
  if 'control' in r:
   c=r['control'];keys=['s0','mid_x','mid_y','px','Ldown','Rdown','stable']
   pairs.append([r['id'],r['track'],r['type'],*[r[k] for k in keys],r['density'],*[c[k] for k in keys],delta(r)])
 emit('pairs',pairs)
 p=[r for r in a if r['type']=='p']
 for name,q in [('stable',[r for r in p if 'control' in r and r['stable'] and r['control']['stable']]),('drawing near',[r for r in p if r['near']<=8]),('drawing far',[r for r in p if 8<r['near']<999]),('sparse',[r for r in p if r['density']<7]),('crowded',[r for r in p if r['density']>=7])]:
  print(name,summary(q),median([r['w'] for r in q]),median([r['w']/r['h'] for r in q]))
 print('unique controls',len({(r['id'],r['track'],r['control']['s0']) for r in p if 'control' in r}))
