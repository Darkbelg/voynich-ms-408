import sys
n,p=sys.argv[1:]
f=open('spans.tsv','a')
if not f.tell(): print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open('notes.md','a')
print('\n##',n,p,*sys.argv[3:],file=g)
for row in sys.stdin:
 l,a,b,x,*parts=row.strip().split('|')
 print(l,x,a,parts[-1].split()[0],b,file=g)
 for i,t in enumerate(parts,1):
  y,s=t.split(' ',1)
  gap=''
  if '+' in x: x,gap=x.split('+')
  s,_,alt=s.partition('/')
  print(n,p,'01',l,i,x,a,y,b,s,alt or 'internal cuts open',gap,'uncertain' if alt else 'visible',sep='\t',file=f)
  x=y
