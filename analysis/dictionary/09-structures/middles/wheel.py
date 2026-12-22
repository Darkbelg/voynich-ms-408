from passages import *
def cases():
 for r in table(M/'outer/wheel.csv'):
  if int(r['scan'])in (133,134,153):yield 'wheel',addr(r),None,r['id']
build(cases(),32,'wheel.csv')
for i,(_,k,_,v)in enumerate(cases(),32):
 b=boxes[k];w,h=size(b)
 with Image.open(D/pages[k[0]-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
 tile(im,b,w,h,min(1,420/w,120/h)).save(C/f'{i}-local.png')
from collections import Counter
for c in ('PY0-','PY1-'):
 a=[r for r in table(M/'outer/wheel.csv')if r['first']==c and not r['flag']]
 print(c,len(a),len(set(r['scan']for r in a)),Counter(layout(int(r['scan']))for r in a))
