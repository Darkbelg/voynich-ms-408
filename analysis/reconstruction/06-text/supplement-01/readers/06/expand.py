import re,sys
n=int(sys.argv[1]);p={196:'111v',195:'111r',194:'108v',193:'108r'}[n]
rows=sys.stdin.read()
with open('raw','a') as raw:print(n,rows,file=raw)
f=open('spans.tsv','a')
if not f.tell():print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
for l in rows.splitlines():
 if not l:continue
 if l.startswith('#'):
  with open('notes.md','a') as m:print(l,file=m)
  continue
 k,y,b,a,*items=l.split()
 for j,t in enumerate(items,1):
  x,o=re.fullmatch(r'(\d+)(.*)',t).groups();g=''
  if ':' in o:g,o=o.split(':');g=g[1:];a=str(int(a)+int(g))
  o,_,r=o.partition('/')
  assert int(x)>int(a),(k,t)
  print(n,p,'06',k,j,a,y,x,b,o,r,g,'uncertain' if '?' in o else 'visible',sep='\t',file=f)
  a=x
