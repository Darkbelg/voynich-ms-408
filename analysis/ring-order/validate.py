import csv, collections, re
from pathlib import Path
import numpy as np
import score as s
import followup as m
train=[p for i in [1,2] for v in m.read(i).values() for p in v]
def shuffled(ps):
    # Both slots are allowed for G/I, each distance counts at most once per pair.
    out=np.zeros((8,s.N+1),dtype=np.int32)
    for (a,b),c in collections.Counter(s.key(p) for p in ps).items():
        ds=[np.minimum(d,17-d) for d in s.steps(a,b,False)]
        for k in range(1,9):out[k-1]+=np.logical_or.reduce([d==k for d in ds])*c
    return out
learn=shuffled(train)
col=np.arange(s.N+1)
best=learn.argmax(0)
print('training scores at steps 1-8',learn[:,0], 'training best vs refitted shuffles',s.summary(learn[best,col]))
prior=collections.Counter(b for a,b in train)
joint=collections.Counter(train)
print('training counts',joint.most_common())
for a in sorted(set(x for x,y in train)):
    base=sorted(set(m.ring)-{a},key=lambda x:(-prior[x],x))
    cond=sorted(base,key=lambda x:-joint[a+x])
    print(a,'band',sorted(m.guess(a,1,m.ring)),'base',base[:2],'conditional',cond[:2], 'skip',sorted(m.guess(a,best[0]+1,m.ring)))
with open('fresh/prediction.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['test_reading','withheld','eligible','band','frequency','preceding_shape','skip','compressed','trained_step'])
    for i in [1,2]:
        seen=set()
        held=collections.defaultdict(list)
        tokens=collections.Counter()
        for file in sorted(Path('fresh').glob(f'*{i}.tsv')):
            for page,line,y,seq,x,notes in csv.reader(file.open(),delimiter='\t'):
                assert (page,line) not in seen
                seen.add((page,line))
                tokens.update(s.symbols(seq,'primary'))
                held[page].extend(s.pairs(seq,'primary'))
        assert seen=={(page,str(line)) for page in '19v 40r 79r 99r 106v 113r'.split() for line in (range(2,5) if page=='99r' else range(4,7))}
        test=sum(held.values(),[])
        print('reading',i,tokens,'matched',sum(tokens[c] for c in set(m.ring)))
        for page,ps in held.items():
            w.writerow([i,page,*m.predict(train,ps)])
            print(page,collections.Counter(ps).most_common())
        r=m.predict(train,test)
        w.writerow([i,'total',*r])
        null=shuffled(test)
        assert null[0,0]==r[1] and null[best[0],0]==r[4]
        print('neighbours',s.summary(null[0]),'fit step',s.summary(null[best,col]), 'fixed step',s.summary(null[best[0]]))
        print('hits trained skip',collections.Counter(a+b for a,b in test if b in m.guess(a,best[0]+1,m.ring)))
        print('hits neighbours',collections.Counter(a+b for a,b in test if b in m.guess(a,1,m.ring)))
