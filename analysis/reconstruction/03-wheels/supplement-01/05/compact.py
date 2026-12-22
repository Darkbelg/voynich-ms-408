import sys
k=sys.argv[1]
f=open(k+'.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open(k+'.md','w')
print(open(k+'intro').read(),file=g)
for i,s in enumerate(open(k+'data').read().strip().split('\n\n'),1):
 h,*rows=s.splitlines()
 n,p,x,y,t=h.split(' ',4)
 l='s1'+k+str(i).zfill(2)
 boxes=[]
 for j,r in enumerate(rows,1):
  a,b,c,d,desc=r.split(' ',4)
  o,q=desc.split('|')
  box=[int(u)+int(v) for u,v in zip((a,b,c,d),(x,y,x,y))]
  boxes.append(box)
  print(n,p,'05',l,j,*box,o,q,'','partial',sep='\t',file=f)
 print('\n- ',n,p,l,tuple(fn(col) for fn,col in zip([min,min,max,max],zip(*boxes))),t,file=g)
