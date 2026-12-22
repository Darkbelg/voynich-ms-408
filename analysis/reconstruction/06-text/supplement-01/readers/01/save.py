import sys,pathlib
n=sys.argv[1]
p={'183':'103r','184':'103v','185':'104r','186':'104v'}[n]
f=pathlib.Path('spans.tsv')
i=7+sum(s.startswith(n+'\t') and s.split('\t')[3].isdigit() and s.split('\t')[4]=='1' for s in (f.read_text().splitlines() if f.exists() else []))
with f.open('a') as out,open(n+'.raw','a') as raw:
 if not out.tell():print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=out)
 for line in sys.stdin:
  print(line.strip(),file=raw)
  a,b,x,*parts=line.split()
  l=i
  if ':' in a:l,a=a.split(':')
  else:i+=1
  for j,t in enumerate(parts,1):
   y,d=t.split(':')
   d,_,gap=d.partition('/')
   print(n,p,'01',l,j,int(x)*10,a,int(y)*10,b,d,'contact or trace unclear' if '?' in d else 'grouping open',gap,'uncertain' if '?' in d else 'visible',sep='\t',file=out)
   x=y
 print(i)
