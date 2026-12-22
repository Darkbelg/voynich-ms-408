from lines import *
rows=table(C/'observations.csv')
def more():
 ids=[(int(r['one']),int(r['two']))for r in table(C/'pairs.csv')if r['matched']=='1']
 ids.extend((int(r['id']),0) for r in rows if r['marked']=='1'and mark(r['second'])=='1'and {r['first'][3],r['second'][3]}=={'J','G'})
 for j,(i,k)in enumerate(ids,4):
  n,name=addr(rows[i-1]);b=boxes[n,name];end=''
  w,h=size(b)
  if k:
   end=rows[k-1]['box']
   w=boxes[n,end]['uv'][2]-b['uv'][0]
  yield C,j,n,b,w//2,h//2,(0,0,w,h),end
build(list(more()),'extended.csv')
