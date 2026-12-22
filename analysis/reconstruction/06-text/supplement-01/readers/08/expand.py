import re
with open('spans.tsv','w') as f,open('windows.md','w') as m:
 print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 for row in open('raw'):
  if row.strip().isdigit():
   n=row.strip();continue
  l,y,b,*a=re.sub(r' (?=[A-Za-z])','',row).split()
  print(n,l,a[0].split(':')[0],y,a[-1],b,file=m)
  for j,(u,v) in enumerate(zip(a,a[1:]),1):
   x,t=u.split(':');x,_,g=x.partition('+');r=v.split(':')[0].split('+')[0]
   print(n,dict(zip(['200','199','198','197'],['113v','113r','112v','112r']))[n],'08',l,j,x,y,int(r)-int(v.split(':')[0].partition('+')[2] or 0),b,t,'unclear contact or form' if '?' in t else 'grouping open',g,'margin' if not l.isdigit() else 'visible',sep='\t',file=f)
