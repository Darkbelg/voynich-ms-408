"""Independent integer-numerator check of three reserve predictions in carry17."""
from pathlib import Path
from math import fsum, lcm, log2
from collections import Counter, defaultdict
from functools import lru_cache
import csv
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from evidence.switch14.predict import leaf

ROOT=Path(__file__).resolve().parent
def read(name):
    with open(ROOT.parent/name,newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(name,data):
    with open(ROOT/name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(data)

def predict(mode):
    rows=list(read(mode+'-groups.tsv'))
    heads={(t['scan'],t['row']):tuple(t['word'].split()) for t in read(mode+'-heads.tsv') if t['start']=='1'}
    train=[q for q in rows if q['band'] in ('1','2','3','4','5','6')]
    test=[q for q in rows if q['band']=='0' and q['head']!='0']
    assert not {leaf(int(q['scan'])) for q in train} & {leaf(int(q['scan'])) for q in test}
    def seeding(t):
        h=heads[t['scan'],t['head']]
        return [(i,key) for i,key in enumerate((h[:1],h[:2],h[-1:],h[-2:],h))]
    def flanks(t):
        return ('L',t['left']),('R',t['right']),('both',t['left'],t['right'])
    n=Counter()
    counts=defaultdict(Counter)
    count_all=Counter()
    widths=defaultdict(set)
    for t in train:
        v=t['word']
        size=int(t['length'])
        width=int(t['width'])
        assert len(v.split())==size
        n[v]+=1
        count_all[size]+=1
        for w in range(width-15,width+16):widths[size,w].add(v)
        relevant=list(flanks(t))
        if t['head']!='0':relevant.extend(seeding(t))
        for key in relevant:counts[size,key][v]+=1
    @lru_cache(maxsize=None)
    def mass(size,key):
        return 20+sum(counts[size,key].values())
    for q in test:
        size=int(q['length'])
        pool=widths[size,int(q['width'])]
        truth=q['word']
        out={k:q[k] for k in ('mode','scan','row','head','first','last')}
        out.update(pool=len(pool),available=int(truth in pool))
        S=count_all[size]
        l,r,j=flanks(q)
        A,B=mass(size,l),mass(size,r)
        seed=seeding(q)
        den=[mass(size,k) for k in seed]
        D=lcm(*den)
        multipliers=[D//v for v in den]
        values=defaultdict(list)
        for v in sorted(pool):
            a=n[v]
            b=S*A*B*counts[size,j][v]+10*((S*counts[size,l][v]+20*a)*B+(S*counts[size,r][v]+20*a)*A)
            c=b*sum(weight*(S*counts[size,key][v]+20*a) for key,weight in zip(seed,multipliers))
            for measure,top,bottom in [('base',a,1),('flank',b,1),('opening',c,a)]:
                values[measure].append((v,top,bottom))
        for measure in ('base','flank','opening'):
            top,bottom=0,1
            winners=[]
            Z=[]
            for v,num,div in values[measure]:
                Z.append(num/div)
                if v==truth:p=num/div
                if num*bottom>top*div:
                    winners=[v]
                    top,bottom=num,div
                elif num*bottom==top*div:
                    winners.append(v)
            out[measure]=int(truth in winners)/max(1,len(winners))
            out[measure+'_log2']=log2(p/fsum(Z)) if truth in pool else ''
            out[measure+'_guess']='|'.join(winners)
        yield out

def summary(mode,subset,data):
    known=[t for t in data if t['available']]
    out=dict(mode=mode,subset=subset,total=len(data),available=len(known))
    for k in ('base','flank','opening'):
        out[k+'_credit']=fsum(t[k] for t in data)
        out[k+'_log2']=fsum(t[k+'_log2'] for t in known)/len(known)
    return out

if __name__=='__main__':
    combined=[]
    stats=[]
    for mode in ('book','px'):
        data=list(predict(mode))
        combined.extend(data)
        first={}
        for q in data:first.setdefault((q['scan'],q['row']),q)
        stats.append(summary(mode,'all',data))
        stats.append(summary(mode,'first',list(first.values())))
    save('reserve.tsv',combined)
    save('reserve-score.tsv',stats)
