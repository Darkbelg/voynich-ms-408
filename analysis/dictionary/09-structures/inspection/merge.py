from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
I=D/'inspection'
def observations():
 sides=[]
 for side in 'vw':
  records={}
  for group in range(1,6):
   file=I/f'{side}{group}.tsv'
   for j,r in enumerate(read(file),2):
    assert set(r)==set('id score ink left right comparison'.split()) and all(r.values()),(file,j,r)
    i=int(r['id'])
    assert (i-1)//80==group-1 and i not in records and r['score'] in ('F','P','?','N'),(file,j,r)
    records[i]=r
  assert set(records)==set(range(1,385)),set(range(1,385))-set(records)
  sides.append(records)
 return sides
def append(sites,new,cov):
 one,two=observations()
 rows=read(I/'key.csv',',');assert len(rows)==384
 tally=Counter()
 for i,r in enumerate(rows,1):
  assert int(r['id'])==i
  k,n,j=r['entry'],int(r['scan']),int(r['site'])
  ref=sites[k][j]
  assert ref['scan']==int(r['reference']) and ref['b']==list(map(int,r['old'].split()))
  a,b=one[i],two[i]
  pair=a['score']+b['score'];tally[pair]+=1
  desc,role={'FF':('Full visual agreement','variant'),'PP':('Partial agreement only','variant'),'NN':('Different','counter')}.get(pair,('Unresolved','uncertain'))
  s=dict(scan=n,b=list(map(int,r['bbox'].split())),turn=int(r['turn']),role=role,
    visible=f"{desc} · A {a['ink']} / B {b['ink']}",
    neighbours=f"Left · {a['left']} / {b['left']}. Right · {a['right']} / {b['right']}.",
    position=f"Map {r['box']} · {r['bbox']} · local view. Physical row or paragraph not assigned by these readers.",
    illustration=cov[n-1]['layout'],reason=f"A {a['score']} · {a['comparison']} / B {b['score']} · {b['comparison']}",
    caution=f"Image-selected comparison {i} to selection {j+1}. A shared detail can survive a different division.",
    source=f"inspection/page{(i-1)//8+1}.jpg",src=f'crops/review-{i}.png',target=j,inspection=i)
  r.update(scores=pair,assessment=desc,link=f"../index.html#entry/{k}/{len(sites[k])}")
  sites[k].append(s);new[n].append(s)
 with open(I/'outcomes.csv','w')as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 print(tally)
if __name__=='__main__':observations()
