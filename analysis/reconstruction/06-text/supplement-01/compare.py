from register import *
from collections import Counter,defaultdict
ys=dict(anchors())
ys[194].append(3230)
ys[201].insert(33,2290)
sources={int(r['scan']):r for r in read('sources.csv')}
pairs={s:cov[s]['reader_pair'].split() for s in safe}
head="scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status".split()
def bounds(group):
 return tuple(f(int(r[k]) for r in group) for f,k in zip([min,min,max,max],['x0','y0','x1','y1']))
def load():
 records=defaultdict(list)
 for p in sorted(Path('readers').glob('*/spans.tsv')):
  with p.open() as f:
   reader=csv.DictReader(f,delimiter='\t')
   assert reader.fieldnames==head
   for i,r in enumerate(reader,2):
    s=int(r['scan']);a=r['reader'];l=r['line'];x,y,X,Y=bounds([r]);lo,hi=safe[s]
    if not (a==p.parent.name and a in pairs[s] and r['panel']==sources[s]['panel'] and lo<=x<X<=hi and 100<=y<Y<=3400 and (int(r['order'])==len(records[s,a,l])+1 or (not l.isdigit() and int(r['order'])==1)) and r['observed'] and (not r['gap_px'] or r['gap_px'].isdigit())):
        print('problem',p,i,r)
    records[s,a,l].append(dict(r,file=str(p),num=i))
 return records
def rows(s,a,records):
 return {int(l):bounds(g) for (t,b,l),g in records.items() if s==t and a==b and l.isdigit()}
def align(s,rs):
 # Fit monotone correspondences, with separate skips. Allow slope in envelopes.
 u=list(enumerate(ys[s],1));v=sorted(rs.items());d={(0,0):(0,[])}
 for i in range(len(u)+1):
  for j in range(len(v)+1):
   if i==j==0:continue
   opts=[]
   if i:
    w,t=d[i-1,j];opts.append((w+34,t))
   if j:
    w,t=d[i,j-1];opts.append((w+34,t))
   if i and j:
    w,t=d[i-1,j-1];n,y=u[i-1];l,(x,b,X,B)=v[j-1]
    dif=abs((b+B)/2+8-y)
    if s==201 and (n==34)!=(x>1000):dif+=120
    opts.append((w+dif,t+[(n,l)]))
   d[i,j]=min(opts)
 return dict(d[len(u),len(v)][1])
if __name__=='__main__':
 records=load()
 for s in safe:
  print(s,'targets 7..',len(ys[s])-2)
  for a in pairs[s]:
   rs=rows(s,a,records);m=align(s,rs)
   if not rs:continue
   print(a,'end',max(rs),'unmatched',sorted(set(rs)-set(m.values())),'holes',[n for n in range(7,max(m)) if n not in m],'shifts',[(n,l) for n,l in m.items() if m.get(n-1)!=l-1],'short',[(l,X) for l,(x,y,X,Y) in rs.items() if X<1460])
