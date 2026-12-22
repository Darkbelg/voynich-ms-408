from register import *
def subregions():
 for s,(x,X,y,Y) in safe.items():
  W,H=map(int,(src[s]['width'],src[s]['height']))
  inside=[(x,y,X,Y)] if s!=188 else [(x,161,1100,Y),(1100,142,1750,Y),(1750,y,X,Y)]
  guards=[tuple(int(t[k]) for k in ('x0','y0','x1','y1')) for t in read('edge-index.csv') if int(t['scan'])==s]
  bound=guards+inside+[(0,0,W,H)]
  ys=sorted({v for b in bound for v in b[1::2]})
  xs=sorted({v for b in bound for v in b[::2]})
  area=0
  for a,b in zip(ys,ys[1:]):
   runs=[]
   for i,j in zip(xs,xs[1:]):
    def has(boxes):return any(l<=i<r and u<=a<d for l,u,r,d in boxes)
    role='reader field' if has(inside) else 'lead edge' if has(guards) else 'outside detail'
    if runs and runs[-1][0]==role:runs[-1][2]=j
    else:runs.append([role,i,j])
   for role,i,j in runs:
    area+=(j-i)*(b-a)
    yield [s,i,a,j,b,role]
  assert area==W*H
write('regions.csv','scan x0 y0 x1 y1 scope',subregions())
