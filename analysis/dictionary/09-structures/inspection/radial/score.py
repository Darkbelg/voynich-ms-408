from pathlib import Path
import csv
D=Path(__file__).resolve().parent
a,b=[list(csv.DictReader(open(D/f'{s}.tsv'),delimiter='\t'))for s in ('one','two')]
assert len(a)==len(b)==28
seen=set()
for r in b:
 def dist(t):return sum((int(r[k])-int(t[k]))**2 for k in ('x','y'))
 s=min(a,key=dist)
 assert dist(s)<25**2 and s['id'] not in seen and s['colour']==r['colour']
 seen.add(s['id']);r.update(first=s['id'],other=s['oval'],both=r['oval'] if r['oval']==s['oval'] else '?')
with open(D/'pairs.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=b[0]);w.writeheader();w.writerows(b)
for cut in (3000,1710,1700,1720,1740):
 rs=[r for r in b if int(r['y'])<cut and r['both']!='?']
 print(cut,len(rs),*[sum(r['both']==c and r['colour']==k for r in rs)for k in ('pale','blue')for c in ('Y','N')])
