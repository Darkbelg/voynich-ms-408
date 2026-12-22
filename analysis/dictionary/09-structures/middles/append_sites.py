"""Append explicitly judged comparisons only. Do not treat agreement as equivalence."""
from pathlib import Path
from build_maps import *
M=Path(__file__).resolve().parent
N=M/'named'
def votes(reader,total):
 raw={}
 for f in sorted((N/'votes').glob(reader+'*.tsv')):
  for line,r in enumerate(read(f),2):
   assert list(r)=='trial side score ink left right'.split() and all(r.values()),(f,line,r)
   k=int(r['trial']),r['side']
   assert k not in raw and r['score']in ('F','P','?','N'),(f,line,r)
   raw[k]=dict(**r,notes=f'middles/named/votes/{f.name}#L{line}')
 assert set(raw)=={(i,s)for i in range(1,total+1)for s in 'AB'}
 return raw
def attach(sites,new,cov):
 rows=read(N/'key.csv',',')
 first,second=[votes(a,len(rows))for a in 'ab']
 ids={(int(r['scan']),r['box']):int(r['id'])for r in read(M/'key.csv',',')}
 boxes=json.load(open(D/'maps.json'))
 evidence=[]
 for r in rows:
  i=int(r['trial']);k=r['entry'];j=int(r['site'])
  ref=sites[k][j]
  assert ref['b']==list(map(int,r['reference'].split()))and ref['scan']==int(r['scan'])
  for side in 'AB':
   n=int(r[side+'scan']);box=r[side+'box']
   b=next(b for b in boxes[str(n)]if b['id']==box)
   a,c=first[i,side],second[i,side]
   score=a['score']+c['score']
   name,role={'FF':('Full visual agreement','variant'),'PP':('Partial agreement only','variant'),'NN':('Different','counter')}.get(score,('Unresolved','uncertain'))
   origin='same seven features' if r['same']==side else 'same earlier features, different interior'
   at=len(sites[k])
   seq=dict(scan=n,b=b['b'],turn=0,role=role,
    visible=f"{name} · Reader 1 · {a['ink']} / Reader 2 · {c['ink']}",
    neighbours=f"Left · {a['left']} / {c['left']}. Right · {a['right']} / {c['right']}.",
    position=f"Map {box} · guide in {b['zone']}. No paragraph division inferred.",
    illustration=cov[n-1]['layout'],reason=f"Interior comparison {i}{side} · {origin}. Ratings {score[0]} and {score[1]}.",
    caution="The red marks on the comparison sheet are in the local orientation. The gallery view is unturned. A close match can hide a stroke difference.",
    source=f'middles/named/sheets/{(i-1)//8+1}.jpg',src=f'crops/interior-{i}-{side}.png',target=j,middle=ids[n,box],comparisonNumber=i,judgments=score)
   sites[k].append(seq);new[n].append(seq)
   evidence.append(dict(trial=i,choice=side,profile='seven'if side==r['same']else 'three',entry=k,reference=j,scan=n,box=box,score=score,site=at,similarity=r[side+'similarity'],other=r[('B'if side=='A'else 'A')+'similarity'],reader1=a['notes'],reader2=c['notes'],link=f'../../index.html#entry/{k}/{at}'))
 with open(N/'scores.csv','w')as f:
  w=csv.DictWriter(f,list(evidence[0]));w.writeheader();w.writerows(evidence)
 for name,group in [('all',evidence),('weaker',[r for r in evidence if (float(r['similarity'])<float(r['other'])if r['profile']=='seven'else float(r['similarity'])>float(r['other']))])]:
  print(name,len(group)//2,Counter((r['profile'],r['score'])for r in group))
  print('full',Counter((a['score']=='FF',b['score']=='FF')for a,b in zip([r for r in group if r['profile']=='seven'],[r for r in group if r['profile']=='three'])))

