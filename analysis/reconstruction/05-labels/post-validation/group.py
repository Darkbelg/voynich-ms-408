from prepare import *
from collections import Counter,defaultdict
H='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
def readtab(f):
 with open(f,encoding='utf-8-sig',newline='') as h:
  return list(csv.DictReader(h,delimiter='\t'))
def bounds(group):
 return [fun(int(r[k]) for r in group) for k,fun in [('x0',min),('y0',min),('x1',max),('y1',max)]]
def groups(records):
 result=defaultdict(list)
 for r in records:result[(int(r['scan']),r['reader'],r['line'])].append(r)
 return result
if __name__=='__main__':
 for rd in ['r05','r06']:
  assert Path(rd+'/report.md').exists()
  rs=readtab(rd+'/spans.tsv')
  print(rd,len(rs),rs[0])
  for k,g in groups(rs).items():
   print(*k,len(g),*bounds(g),sum(bool(r['gap_px']) for r in g))
  print(Counter(r['status'] for r in rs).most_common(10))
