from pathlib import Path
import collections,csv
# Use the exact same paired positions as the primary test.
import score as s
def read(i):
    out=collections.defaultdict(list)
    for f in sorted(Path('readings').glob(f'*{i}.tsv')):
        for page,line,y,seq,x,notes in csv.reader(f.open(),delimiter='\t'):
            out[page].extend(s.pairs(seq,'primary'))
    return out
ring=s.ring.replace('I','G')
def guess(a,d,r):
    return {r[(i+step)%len(r)] for i,c in enumerate(r) if c==a for step in (d,-d)}
def predict(train,test):
    prior=collections.Counter(b for a,b in train)
    joint=collections.Counter(train)
    d=max(range(1,9),key=lambda d:sum(b in guess(a,d,ring) for a,b in train))
    active=''.join(c for c in ring if c in ''.join(train))
    results=[0]*5
    for a,b in test:
        base=sorted(set(ring)-{a},key=lambda x:(-prior[x],x))
        cond=sorted(base,key=lambda x:-joint[a+x])
        for j,g in enumerate((guess(a,1,ring),base[:2],cond[:2],guess(a,d,ring),guess(a,1,active))):
            results[j]+=int(b in g)
    return [len(test),*results,d]
if __name__=="__main__":
    with open('prediction.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['test_reading','split','withheld','eligible','band','frequency','preceding_shape','skip','compressed','trained_step'])
        for i in [1,2]:
            seen,held=read(3-i),read(i)
            sectors=[['8r','32v','47r'],['76v','82r'],['104r','111v','114r']]
            assert set(sum(sectors,[]))==set(seen)==set(held)
            for label,groups in [('page',[[p] for p in held]),('section',sectors)]:
                total=[0]*6
                for group in groups:
                    train=sum([seen[p] for p in seen if p not in group],[])
                    test=sum([held[p] for p in group],[])
                    result=predict(train,test)
                    w.writerow([i,label,' '.join(group),*result])
                    total=[a+b for a,b in zip(total,result)]
                w.writerow([i,label,'total',*total,''])
