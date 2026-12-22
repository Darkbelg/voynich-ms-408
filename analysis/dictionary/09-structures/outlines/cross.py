"""Search for local horizontal contact between two proposals without scoring word breaks."""
from pairing import *
import numpy as np
from PIL import Image,ImageFilter,ImageChops
def path(tile):
 ink=np.asarray(ImageChops.subtract(tile.filter(ImageFilter.BoxBlur(7)),tile))
 score=ink[:,0]
 for col in ink.T[1:]:
  alt=np.maximum(score,np.r_[score[1:],score[-1]])
  score=np.minimum(col,np.maximum(alt,np.r_[score[0],score[:-1]]))
 return int(score.max())
records=[]
for n in scans:
 groups=defaultdict(list)
 for r in maps[str(n)]:
  if (n,r['id']) in locations and 'zone'in r and regs[r['zone']]['state']=='inspected':
   groups[group(r)].append(r)
 for (zone,g),bs in groups.items():
  bs.sort(key=lambda t:t['uv'][0])
  for b,c in zip(bs,bs[1:]):
   if not valid(b,c):continue
   x=b['uv'][2];u=c['uv'][0]
   y=round((b['uv'][1]+b['uv'][3]+c['uv'][1]+c['uv'][3])/4)
   records.append(dict(scan=n,left=b['id'],right=c['id'],zone=zone,x=x,u=u,y=y,gap=u-x))
for z in sorted(set(r['zone']for r in records)):
 with Image.open(A/regs[z]['view'])as im:
  for r in records:
   if r['zone']!=z:continue
   x,y,u=r['x'],r['y'],r['u']
   r['strength']=path(im.crop((x-5,y-23,u+5,y+24)).convert('L'))
   r['locate']=f"../index.html#map/{r['scan']}/{r['left']}"
records.sort(key=lambda r:-r['strength'])
with open(T/'crossings.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
print(len(records),Counter(int(r['strength'])//5 for r in records))
for r in records[:10]:print(r)

