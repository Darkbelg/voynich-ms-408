from assemble import *
raw=json.loads((M/'data.js').read_text().split('=',1)[1].split(';')[0])
pos={(r[1],r[2]):r for r in raw if r[13]and r[6]in ('',r[4]) and r[8]in ('',r[7])}
links={(int(r['scan']),r['left']):r for r in table(D/'outlines/crossings.csv')}
trials=[]
for (n,l),a in sorted(links.items()):
 m=a['right'];b=links.get((n,m))
 if not b:continue
 r=b['right'];g=[pos.get((n,z))for z in (l,m,r)]
 if not all(g):continue
 row=dict(scan=n,left=l,mid=m,right=r,gap_l=a['gap'],gap_r=b['gap'])
 for s,v in zip('abc',g):row[s]=v[13];row[s+'_id']=v[0]
 row['link']=f'../index.html#middle/{g[1][0]}'
 trials.append(row)
dump('triples.csv',trials)
results=[]
for k in [3,7]:
 for order,s,t in [('increasing','a','c'),('decreasing','c','a')]:
  c=Counter();pagescores=Counter()
  for v in trials:
   same=v[s][:k]==v['b'][:k];skip=v[s][:k]==v[t][:k]
   c[same,skip]+=1;pagescores[v['scan']]+=same-skip
  results.append(dict(fields=k,order=order,n=len(trials),near_only=c[1,0],far_only=c[0,1],both=c[1,1],neither=c[0,0],near_pages=sum(u>0 for u in pagescores.values()),far_pages=sum(u<0 for u in pagescores.values()),tied_pages=sum(u==0 for u in pagescores.values())))
  print(results[-1])
dump('sequence-scores.csv',results)
for v in [r for r in trials if r['a']==r['b']==r['c']][:6]:print(v)
for v in [r for r in trials if r['a']==r['c']!=r['b']][:3]:print(v)
