"""Exploratory null for dropping inactive slots. Apply the same restriction to every shuffled ring."""
import followup as m, score as s
import numpy as np, collections, csv
from pathlib import Path
trained=''.join(p for i in [1,2] for v in m.read(i).values() for p in v)
indices=[i for i,c in enumerate(m.ring) if c in trained]
active=''.join(m.ring[i] for i in indices)
position=s.positions[:,indices].argsort(axis=1).argsort(axis=1)
print('retained positions',active)
for i in [1,2]:
 pairs=collections.Counter()
 for f in sorted(Path('fresh').glob(f'*{i}.tsv')):
    for row in csv.reader(f.open(),delimiter='\t'):
        pairs.update(s.key(p) for p in s.pairs(row[3],'primary'))
 hits=np.zeros(s.N+1,dtype=int)
 for (a,b),c in pairs.items():
    flags=[np.isin((position[:,y]-position[:,x])%len(active),[1,len(active)-1]) for x,u in enumerate(active) for y,v in enumerate(active) if (a,b)==(u,v)]
    if flags:hits+=c*np.logical_or.reduce(flags)
 print('reading',i,'compressed',s.summary(hits))
