import sys
_,n,p=sys.argv
with open('spans.tsv','a') as f,open('notes.md','a') as m:
 if not f.tell(): print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 for row in sys.stdin:
  meta,*parts=row.strip().split('|')
  l,y,b=meta.split()
  print(l,parts[0].split()[0],y,parts[-1].split()[1],b,file=m)
  for j,s in enumerate(parts,1):
   x,r,t=s.split(' ',2)
   a,_,c=t.partition('/')
   print(n,p,'08',l,j,x,y,r,b,a,c or 'internal cuts open',int(x)-prev if j>1 and int(x)-prev>=15 else '', 'visible' if l in ['C','D','E','F'] else 'context',sep='\t',file=f)
   prev=int(r)
