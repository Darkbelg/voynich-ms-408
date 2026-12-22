from prep import source
import random
for j,k in enumerate(['1006077','1006130','1006155'],43):
 im=source(k)
 im.thumbnail((980,1300))
 im.save(f'cards/P{j}.png')
for who,seed in [('a',846),('b',313)]:
 rng=random.Random(seed)
 rows=[]
 for j,l in enumerate(open('triples.txt'),1):
  opts=l.split(); assert len(opts)==3
  rng.shuffle(opts)
  rows.append('P%02d '%j+' '.join(opts))
 rng.shuffle(rows)
 open('panel_'+who+'.txt','w').write('\n'.join(rows)+'\n')
