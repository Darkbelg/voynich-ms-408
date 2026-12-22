import sys,pathlib
n=sys.argv[1]
i=1
f=pathlib.Path('spans.tsv')
if f.exists():i+=sum(s.startswith(n+'\t') and s.split('\t')[3].isdigit() and s.split('\t')[4]=='1' for s in f.read_text().splitlines())
with f.open('a') as out,open(n+'.raw','a') as raw:
 if not out.tell(): print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=out)
 for row in sys.stdin:
  print(row.strip(),file=raw)
  a,b,x,*rest=row.split()
  l=i
  if ':' in a:l,a=a.split(':')
  else:i+=1
  for j,r in enumerate(rest,1):
   y,d=r.split(':');d,_,gap=d.partition('/')
   print(n,'105r' if n=='187' else '105v','01',l,j,int(x)*10,a,int(y)*10,b,d,'possible other stroke or overlap' if '?' in d else 'grouping open',gap,'uncertain' if '?' in d else 'visible',sep='\t',file=out)
   x=y
 print('next',i)
