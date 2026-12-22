from read import *
out=open('spans.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=out)
m=open('notes.md','w')
print('Context ../Nc.png, detail ../N.png full width y0–1300 and Na.png full width y300–680 here. Other coordinates outside row boxes not read in this batch. Spatial left to right. Pair means two high shafts unless qualified. Gaps are visually estimated clear columns to preceding run from native crop, conservative where specified. Blank means unmeasured. No implied cuts or sequence.\n',file=m)
for l in open('raw'):
 if l.startswith('#'):
  n=int(l[1:4]);a=Image.open(root+d[n]);print('\n##',n,a.size,l[4:],file=m);dx=dy=0;continue
 if l.startswith('@'):dx,dy=map(int,l[1:].split());continue
 line,t,b,x,s=l.strip().split(' ',4);x=int(x)+dx;t=int(t)+dy;b=int(b)+dy;start=x
 for i,v in enumerate(s.split('|'),1):
  z,o=v.split(' ',1);z=int(z)+dx
  g=''
  if o.startswith('+'):g,o=o[1:].split(' ',1);x+=int(g)
  o,_,alt=o.partition('/')
  panel=next(r['panel'] for r in p if int(r['scan'])==n and int(r['left'])<=x<int(r['right']))
  print(n,panel,'10',line,i,x,t,z,b,o,alt or 'joins unresolved',g,'uncertain' if alt else 'visible',sep='\t',file=out);x=z
 print('-',line,(start,t,z,b),file=m)
