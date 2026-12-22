"""Cross an opening with a different later group at fixed length and width."""
from check import *
import csv

@lru_cache(maxsize=16384)
def split(v):
    return tuple(v.split())

@lru_cache(maxsize=16384)
def cnt(v):
    return Counter(split(v))

@lru_cache(maxsize=131072)
def shared(a,b):
    return sum((cnt(a)&cnt(b)).values())

def match(z,scope):
    buckets=defaultdict(list)
    for t in z:
        if scope=='cross':
            key=t['band'],t['reserve'],t['length'],t['left'],t['right']
        else:key=t['scan'],t['length']
        buckets[key].append(t)
    for group in buckets.values():
        for t,u in combinations(group,2):
            left=t['left']==u['left']
            right=t['right']==u['right']
            if not (left or right):continue
            if scope=='cross' and leaf(t['scan'])==leaf(u['scan']):continue
            dw=abs(t['width']-u['width'])
            if dw>15:continue
            A,B=t['head_forms'],u['head_forms']
            X,Y=t['target_forms'],u['target_forms']
            if A==B or X==Y:continue
            a,b,x,y=map(split,(A,B,X,Y))
            k=shared(A,X)+shared(B,Y)
            j=shared(A,Y)+shared(B,X)
            tie=lambda d:(d>0)-(d<0)
            def ends(s):
                m,n,o,p=(v[s] for v in (a,b,x,y))
                return tie((m==o)+(n==p)-(m==p)-(n==o))
            yield dict(mode=t['mode'],scope=scope,match='both' if left and right else 'left' if left else 'right',
                band=t['band'],reserve=t['reserve'],scan1=t['scan'],scan2=u['scan'],
                head1=t['head_first'],head2=u['head_first'],first1=t['target_first'],first2=u['target_first'],
                length=t['length'],delta=dw,any_copy=int(bool({A,B}&{X,Y})),
                open_count=sum(q[r+'_open_count'] for q in (t,u) for r in ('head','target')),
                observed=k,swap=j,shared=tie(k-j),initial=ends(slice(None,2)),final=ends(slice(-2,None)),
                later=int(t['row']-t['startrow']>=2 and u['row']-u['startrow']>=2))

def disjoint(z):
    seen=set()
    for t in sorted(z,key=lambda t:(t['delta'],t['scan1'],t['first1'],t['scan2'],t['first2'])):
        pair={t['head1'],t['head2']}
        if seen&pair:continue
        seen.update(pair)
        yield t

def scores(group):
    t=group[0]
    for subset,z in [('all',group),('no_copy',[q for q in group if not q['any_copy']]),
         ('no_open',[q for q in group if not q['open_count']]),('later',[q for q in group if q['later']]),
         ('tight',[q for q in group if q['delta']<=5]),('disjoint',list(disjoint(group)))]:
        for panel,pairs in [('both',z),('reserve',[x for x in z if x['reserve']]),('development',[x for x in z if not x['reserve']])]:
            if not pairs:continue
            for measure in ['shared','initial','final']:
                outcomes=Counter(q[measure] for q in pairs)
                scans=defaultdict(Counter)
                for q in pairs:
                    for side in {q['scan1'],q['scan2']}:scans[side][q[measure]]+=1
                gains=[(c[1]-c[-1])/c.total() for c in scans.values()]
                yield dict(mode=t['mode'],scope=t['scope'],match=t['match'],panel=panel,subset=subset,measure=measure,
                    pairs=len(pairs),pages=len(scans),entries=len({q[k] for q in pairs for k in ('head1','head2')}),
                    targets=len({q[k] for q in pairs for k in ('first1','first2')}),
                    wins=outcomes[1],ties=outcomes[0],losses=outcomes[-1],
                    credit=round((outcomes[1]+outcomes[0]/2)/len(pairs),5),
                    page_credit=round(.5+.5*mean(gains),5),
                    pages_up=sum(i>0 for i in gains),pages_down=sum(i<0 for i in gains))

def main():
    allscores=[]
    pages=[]
    ps=edition()
    rs=rows(ps)
    records=[]
    for mode in ('book','15'):
        a=list(extract(ps,rs,mode))
        records.extend(a)
        for scope in ('same','cross'):
            pairs=list(match(a,scope))
            write(OUT/(mode+'_'+scope+'.tsv'),pairs)
            for flank in ('both','left','right'):
                z=[t for t in pairs if t['match']==flank]
                if not z:continue
                allscores.extend(scores(z))
                if scope=='same' and flank=='both':
                    for s in sorted({q['scan1'] for q in z}):
                        group=[q for q in z if q['scan1']==s]
                        head=next(scores(group))
                        pages.append(dict(scan=s,**head))
                        assert head['measure']=='shared'
    write(OUT/'targets.tsv',records)
    write(OUT/'score.tsv',allscores)
    write(OUT/'by_scan.tsv',pages)

if __name__=='__main__':main()
