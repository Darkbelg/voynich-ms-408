"""Edge forecasts on fixed locations. No training on the evaluation scans."""
from collect import *
from math import log2
seen={(int(r['scan']),r['box']):r['profile']for r in read(T/'observations.csv',',')}
def profiles(r):
 n=int(r['scan'])
 return [seen[n,r[k]]for k in ('first','second','third')if k in r]
def complete(rs,status):
 return all(v[3]in status and '?'not in v[:3] and v[1]!='T'for v in rs)
def cases(r,task):
 a,b=profiles(r)
 base=r['section'];g=int(r['gap']);geometry=(base,0 if g<13 else 1 if g<26 else 2)
 if task in ('inside_right','inside_left'):
  target,src=(a[2],a[0]) if task=='inside_right' else (a[0],a[2])
  return target,dict(pool=(),layout=base,other=(base,src),height=(base,a[1]),combined=(base,src,a[1]))
 target,src,edge=(b[0],a[:3],a[2]) if task=='across_right' else (a[2],b[:3],b[0])
 return target,dict(pool=(),layout=base,gap=geometry,facing=(geometry,edge),all_three=(geometry,src))
def model(r,task):
 target,keys=cases(r,task)
 for name,key in keys.items():yield name,key,target
def forecast(train,q,task):
 d=defaultdict(Counter)
 for r in train:
  for name,k,t in model(r,task):d[name,k][t]+=1
 for r in q:
  prob={}
  for name,k,t in model(r,task):
   c=d[name,k];total=sum(c.values())
   base='pool' if name=='layout' else 'layout'if name=='gap' or task.startswith('inside')else 'gap'
   p={j:(c[j]+(1 if name=='pool'else 10*prob[base][j]))/(total+10) for j in EDGE}
   assert abs(sum(p.values())-1)<1e-8
   prob[name]=p
   yield r,name,t,max(p,key=p.get),p[t]
pairs=read(T/'pairs.csv',',')
triples=read(T/'triples.csv',',')
with open(T/'performance.csv','w')as fa,open(T/'guesses.csv','w')as fb,open(T/'repeats.csv','w')as fc,open(T/'by-scan.csv','w')as fd:
 summary=csv.writer(fa);detail=csv.writer(fb);rep=csv.writer(fc);page=csv.writer(fd)
 head='cuts task model scan eligible scored omitted hits accuracy bits'.split()
 summary.writerow(head);page.writerow(head)
 detail.writerow('scan first second gap profile1 profile2 task model target forecast probability hit link'.split())
 rep.writerow('cuts scan triples scored omitted near_from_first near_from_last far'.split())
 for status in ('K','KF'):
  train=[r for r in pairs if r['split']=='fit'and complete(profiles(r),status)]
  val=[r for r in pairs if r['split']=='test']
  q=[r for r in val if complete(profiles(r),status)]
  print(status,'fit',len(train),'/',len(pairs)-len(val),'evaluate',len(q),'/',len(val))
  totals=Counter(int(r['scan'])for r in val);totals['all']=len(val)
  for task in ('inside_right','inside_left','across_right','across_left'):
   scores=defaultdict(list)
   for r,name,t,guess,p in forecast(train,q,task):
    n=int(r['scan']);a,b=profiles(r)
    if status=='K':detail.writerow([n,r['first'],r['second'],r['gap'],a,b,task,name,t,guess,round(p,7),int(t==guess),f"../index.html#map/{n}/{r['first']}"])
    for key in ('all',n):scores[name,key].append((int(t==guess),-log2(p)))
   for name in cases(q[0],task)[1]:
    for n in ['all',*sorted(test)]:
     results=scores[name,n]
     hits=sum(z for z,_ in results);k=len(results)
     rec=[status,task,name,n,totals[n],k,totals[n]-k,hits,round(hits/k,5)if k else '',round(sum(v for _,v in results)/k,5)if k else '']
     (summary if n=='all'else page).writerow(rec)
     if n=='all' and status=='K':print(*rec)
  for n in ['all',*sorted(test)]:
   tr=[r for r in triples if r['split']=='test'and(n=='all'or int(r['scan'])==n)]
   active=[profiles(r)for r in tr if complete(profiles(r),status)]
   rec=[status,n,len(tr),len(active),len(tr)-len(active),*[sum(t[a][:3]==t[b][:3]for t in active)for a,b in [(0,1),(2,1),(0,2)]]]
   rep.writerow(rec)
   if n=='all':print('repeats',*rec)
