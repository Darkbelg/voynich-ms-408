from cards import *
from retrieval.build import describe,np
per=defaultdict(list)
excluded={(int(r['scan']),r['box'])for r in read(D/'ledger/inventory.csv',',') if int(r['exposure_warning'])}
for (n,k),r in eligible(80,350,40,120):
 if n in (94,107) or (n,k) in excluded:continue
 per[n,r['zone'],r['guide'],r['line']].append(r)
cases=[];src=None
for (n,z,g,line),rs in per.items():
 rs.sort(key=lambda r:r['uv'][0])
 for i in range(len(rs)-3):
  b=rs[i:i+4]
  if all(int(r['id'].split('.')[1])==int(l['id'].split('.')[1])+1 and 0<=r['uv'][0]-l['uv'][2]<=60 for l,r in zip(b,b[1:])):
   if src!=z:
    im=Image.open(A/zones[z]['view']).convert('L');src=z
   v=[describe(im.crop(r['uv'])) for r in b]
   s=[round(float(v[a]@v[c]),5)for a,c in ((0,1),(2,3),(0,2),(1,3),(1,2),(0,3))]
   a,c,d,e=map(width,b)
   cases.append([n,z,g,*[r['id']for r in b],*s,abs(a-d)+abs(c-e)-abs(a-c)-abs(d-e)])
   break
with open(T/'repeats.csv','w') as f:
 w=csv.writer(f);w.writerow('scan zone guide a b c d ab cd ac bd bc ad widthAdvantage'.split());w.writerows(cases)
print(len(cases),len(set(r[0]for r in cases)))
s=np.array([r[7:]for r in cases])
pairs=s[:,:6].reshape(-1,3,2).mean(axis=2)
print(pairs.mean(axis=0),Counter(np.argmax(pairs,axis=1)))
for d in (pairs[:,0]-pairs[:,1],s[:,4]-s[:,5],s[:,6]):
 print(Counter(np.sign(d)))
for i in np.argsort(-s[:,:2].max(axis=1))[:5]:print(cases[i])
