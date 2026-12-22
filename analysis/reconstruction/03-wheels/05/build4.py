f=open('spans4.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
g=open('notes4.md','w')
print(open('intro4').read(),file=g)
for block in open('data4').read().strip().split('\n\n'):
 h,*rows=block.splitlines()
 n,p,l,x,y,t=h.split(' ',5)
 boxes=[]
 for j,r in enumerate(rows,1):
  coords,o,a=r.split('|')
  u,v,w,z,*gap=coords.split()
  b=[int(c)+int(d) for c,d in zip([u,v,w,z],[x,y,x,y])]
  boxes.append(b)
  print(n,p,'05',l,j,*b,o,a,*[gap[0] if gap else ''],'sampled',sep='\t',file=f)
 print('\n- ',n,p,l,tuple(fn(col) for fn,col in zip([min,min,max,max],zip(*boxes))),t,file=g)
