"""Only combine the frozen lists after both readers finish. Preserve individual votes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
T=D/'bends'
rows=read(T/'key.csv',',')
old=read(D/'loss/hidden/scores.csv',',')
def classify(c):
 return '?'if c=='?'else 'Y' if c=='2' else 'N'
def agree(a,b):return a if a==b else '?'
def overlap(r,t):
 if r is t or r['scan']!=t['scan']:return False
 x,y=int(r['x']),int(r['y']);u,v=int(t['x']),int(t['y'])
 return x-3<u and x+154>u-43 and y-80<v+7 and y+39>v-36
assert len(rows)==len(old)==125
for j in ('a','b'):
 ballots=read(T/(j+'.tsv'))
 assert [int(r['id']) for r in ballots]==list(range(1,126))
 for r in rows:
  z=ballots[int(r[j])-1]
  assert z['score'] in ('0','1','2','3','B','?') and z['note'] and None not in z
  r[j+'count']=z['score'];r[j+'note']=z['note']
for r,o in zip(rows,old):
 assert all(r[k]==o[k]for k in ('scan','row','x','y'))
 a,b=r['acount'],r['bcount']
 r.update(drop=o['left'],oval=o['round'],count=agree(a,b),exact=classify(agree(a,b)),binary=agree(classify(a),classify(b)),first=classify(a),second=classify(b),shared=int(any(overlap(r,t)for t in rows)),link='../index.html#entry/loss-hidden-mask/'+str(sorted(old,key=lambda z:z['pair']!='YY').index(o)))
with open(T/'scores.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print('counts',Counter(r['count']for r in rows),'overlap',sum(r['shared']for r in rows))
print('joint',Counter(r['drop']+r['oval']+r['exact']for r in rows))
with open(T/'summary.csv','w')as f:
 w=csv.writer(f);w.writerow('measure sample cue scan YY YN NY NN excluded rule always_two always_other reverse majority_elsewhere'.split())
 for measure in ('exact','binary','first','second'):
  for sample in ('own','common','isolated'):
   for cue in ('drop','oval'):
    def include(r):
     return '?'not in (r[measure],r[cue]) and (sample!='common'or '?'not in (r['drop'],r['oval']))and (sample!='isolated'or not r['shared'])
    totals=Counter(r[measure] for r in rows if include(r))
    pred={}
    for n in sorted(set(r['scan']for r in rows)):
     votes=totals-Counter(r[measure] for r in rows if r['scan']==n and include(r))
     pred[n]='Y'if votes['Y']>votes['N']else 'N'
    for n in list(pred)+['all']:
     group=[r for r in rows if n=='all' or r['scan']==n]
     use=[r for r in group if include(r)]
     c=Counter(r[cue]+r[measure]for r in use)
     a,b,d,e=[c[k]for k in ('YY','YN','NY','NN')]
     res=[measure,sample,cue,n,a,b,d,e,len(group)-len(use),a+e,a+d,b+e,b+d,sum(r[measure]==pred[r['scan']]for r in use)]
     w.writerow(res)
     if n=='all' and (measure=='exact'or sample=='own'):print(*res)
for i,r in enumerate(rows):
 if r['exact']!='?':print(i,r['scan'],r['row'],r['x'],r['y'],r['drop']+r['oval'],r['count'])

sites=sorted(rows,key=lambda r:int(r['link'].split('/')[-1]))
prior=[r for r in read(D/'occurrences.csv',',') if r['entry']=='loss-hidden-mask']
assert len(sites)==len(prior)
for r,p in zip(sites,prior):
 assert r['link']=='../'+p['link'] and r['scan']==p['scan'] and int(r['x'])==int(p['x0'])+140 and int(r['y'])==int(p['y0'])+88
(T/'data.js').write_text('const bends='+save(sites)+';')
