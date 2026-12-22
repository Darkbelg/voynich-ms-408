import csv
with open('spans.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s in open('raw'):
  l=s.split()
  if not l:continue
  if len(l)==1:
   if int(l[0])!=globals().get("n"):n=int(l[0]);j=6
   continue
  if l[0].isdigit():j+=1;k=j
  else:k=l.pop(0)
  y,b,x=map(int,l[:3])
  for i,t in enumerate(l[3:],1):
   import re
   z,g,o=re.fullmatch(r'(\d+)(?::(\d+))?(.+)',t).groups();z=int(z)
   assert z>x and not o[0].isdigit(),s
   u=any(c in o for c in '?~^+')
   w.writerow([n,['112r','112v','113r','113v'][n-197],'07',k,i,x,y,z,b,o,'contact or division open' if u else '',g or '','uncertain' if u else 'visible']);x=z
