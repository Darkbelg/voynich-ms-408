"""Exploratory screen for the two uncommon entire runs missed by all poppies."""
import math,itertools
from collections import Counter
from search import c,ROOT,OUT,SOURCES,TARGETS,EXTRA,save,corpus,collect

def main():
    _,pages,records=corpus()
    del pages[EXTRA]
    index={k:collect(ll,'whole runs') for k,ll in pages.items()}
    f=Counter(q for d in index.values() for q in d)
    secondary={tuple(row['G'].split()):row['id'] for row in c.rows(OUT/'candidates.tsv') if row['mode']=='whole runs'}
    assert set(secondary)==set(index[SOURCES[0]])&set(index[SOURCES[1]])
    # A and B have two specified complete runs in common. Score by the LESS rare of their two rarest shared runs.
    def score(a,b):
        avail=sorted((f[q],q) for q in index[a].keys() & index[b].keys())
        return avail[1][0] if len(avail)>1 else len(index)+1,avail[:2]
    base,two=score(*SOURCES)
    print('two',base,two)
    for k in SOURCES:
        for _,q in two:
            for l,i,j in index[k][q]:
                print(k,secondary[q],l[i].line,c.addr(l[i:j]))
    signs={k:Counter(m.base for l in ll for m in l if m.certain) for k,ll in pages.items()}
    lengths={k:sum(map(len,ll)) for k,ll in pages.items()}
    def distance(k,t):
        a,b=signs[k],signs[t]
        sa,sb=sum(a.values()),sum(b.values())
        return abs(math.log(lengths[k]/lengths[t]))+sum(abs(a[x]/sa-b[x]/sb) for x in sorted(a.keys() | b.keys()))
    pool=sorted(set(index)-set(SOURCES+TARGETS))
    samples=[sorted(pool,key=lambda k:(distance(k,t),k))[:24] for t in SOURCES]
    results=[]
    for typ,comparators in [('all',itertools.combinations(pool,2)),('matched',itertools.product(*samples))]:
        dist=Counter(score(a,b)[0] for a,b in comparators if a!=b)
        results.extend([typ,key if key<=len(index) else 'fewer than two shared',v,int(key<=base)] for key,v in sorted(dist.items()))
        print(typ,sum(v for k,v in dist.items() if k<=base),sum(dist.values()))
    save('pair.tsv','comparison second_rarest_frequency pairs at_least_observed',results)
    save('pair-controls.tsv','source rank control distance',[(t,i,k,round(distance(k,t),6)) for t,s in zip(SOURCES,samples) for i,k in enumerate(s,1)])
    findings=[]
    for k in sorted(index):
        for _,q in two:
            for ll,i,j in index[k].get(q,[]):
                findings.append([k,secondary[q],records[k]['folio'],ll[i].scan,ll[i].line,c.addr(ll),c.boxes(ll)])
    save('pair-hits.tsv','record id folio scan line ink box',findings)
if __name__=='__main__': main()
