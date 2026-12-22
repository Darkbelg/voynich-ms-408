import sys,os
n,p,x,y=sys.argv[1:]
h=n+'.tsv'
new=not os.path.exists(h)
with open(h,'a') as f,open(n+'.md','a') as m:
 if new:print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 for line in sys.stdin:
  l,*s=line.strip().split(';')
  boxes=[]
  for i,t in enumerate(s,1):
   a,b,c,d,r=t.split(' ',4)
   o,u,*g=r.split('|')
   z=[int(a)+int(x),int(b)+int(y),int(c)+int(x),int(d)+int(y)]
   boxes.append(z)
   print(n,p,'01',n+l,i,*z,o,u,* (g or ['']),'visual',sep='\t',file=f)
  print('-',n+l,tuple(hh(tt) for hh,tt in zip([min,min,max,max],zip(*boxes))),file=m)
