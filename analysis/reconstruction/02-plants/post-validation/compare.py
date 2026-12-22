from prepare import *
from itertools import combinations
# Single uninterrupted order of facing runs, conditional on that assumption.
results=[]
for n in ['69','79','80']:
 rows=[d for d in read('alignments.csv') if d['scan']==n]
 left=[d for d in rows if d['side']=='left']
 right=[d for d in rows if d['side']=='right']
 for choice in combinations(left,len(right)):
  gaps=[int(b['low_y'])-int(a['low_y']) for a,b in zip(choice,right)]
  for rise in [-20,0,20]:
   results.append(dict(scan=n,assumed_right_minus_left_px=rise,left_levels=' '.join(d['level'] for d in choice),right_levels=' '.join(d['level'] for d in right),observed_offsets=' '.join(map(str,gaps)),total_absolute_deviation_px=sum(abs(g-rise) for g in gaps)))
results.sort(key=lambda d:(d['scan'],d['assumed_right_minus_left_px'],d['total_absolute_deviation_px']))
write('placements.csv',results)
for n in ['69','79','80']:
 for shift in [-20,0,20]:
  print(n,shift,[(q['left_levels'],q['total_absolute_deviation_px']) for q in results if q['scan']==n and q['assumed_right_minus_left_px']==shift][:3])
