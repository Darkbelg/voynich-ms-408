import random
for who,seed in [('c',432),('d',637)]:
 rng=random.Random(seed)
 rows=[]
 for j,(l,s) in enumerate(zip(open('triples.txt'),open('substitutes.txt')),1):
  opts=l.split(); opts[0]=s.strip()
  assert len(set(opts))==3
  rng.shuffle(opts)
  rows.append('P%02d '%j+' '.join(opts))
 rng.shuffle(rows)
 open('panel_'+who+'.txt','w').write('\n'.join(rows)+'\n')
