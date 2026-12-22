"""Recount occurrences on straight lines of edition 12. No trial cuts or row-end hypotheses."""
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path
from statistics import median, mean
import sys
OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[2]))
from evidence.hidden.predict import edition, valid, table, write, box, gap, HERE

def key(a):
    if a.codes:
        return tuple((m[1],m[2]) for m in a.ms)
def label(k):
    return ' '.join('+'.join(tag or name for name,tag in s) for s in k)
def isolated(d,t=20):
    return (None not in d and t<=min(d[0],d[-1]) and
            max(d[0],d[-1])<=150 and max(d[1:-1])<t)

def record(r,p,u,w,dist,i,n):
    return dict(scan=r.s,folio=p['label'],row=r.n,first=u[i].ink,last=u[i+n-1].ink,
                box=box(u[i:i+n]),groups=label(w[i:i+n]),
                gaps=' '.join(str(v) if v!=None else '-' for v in dist[i:i+n+1]),
                local=str(HERE.parents[2]/p['source']),yale=p['yale'])

def main():
    pages=edition()
    rs=valid(pages)
    skip={(int(t['scan']),int(t['row'])) for t in table(HERE/'blindend/doubles.tsv')}
    assert len(skip)==10
    ref=next(r for r in rs if (r.s,r.n)==(192,44))
    six=tuple(map(key,ref.sites[-6:]))
    assert label(six)=='G1 G87 G3 G296 G296 G75'
    head,tail=six[:2],six[2:]
    singles=[]
    controls=defaultdict(list)
    other=defaultdict(list)
    double=set()
    witnesses=[]
    for r in rs:
        p=pages[r.s-1]
        for _,seg in groupby(r.sites,key=lambda a:a.seg):
            u=list(seg)
            w=tuple(map(key,u))
            if any(w[i:i+12]==six*2 for i in range(len(u)-11)):
                double.add((r.s,r.n))
            if (r.s,r.n) in skip:continue
            dist=[None]+[gap(a,b) for a,b in zip(u,u[1:])]+[None]
            touched=set()
            for i in range(len(u)-5):
                if w[i:i+6]!=six:continue
                touched.update(range(i,i+6))
                rec=record(r,p,u,w,dist,i,6)
                witnesses.append(rec)
                pairs=[w[j-1:j+1] if 0<j<len(u) else None for j in range(i,i+7)]
                singles.append((r.s,dist[i:i+7],pairs,
                                 dist[i-1:i+8] if i>=2 and i+8<=len(u) else None))
            for j in range(1,len(u)):
                if j-1 not in touched and j not in touched and all(w[j-1:j+1]):
                    controls[r.s,w[j-1:j+1]].append(dist[j])
            for i in range(1,len(u)):
                for n,fragment in [(2,head),(4,tail),(6,None)]:
                    k=w[i:i+n]
                    if n==6:
                        if k==six:continue
                    elif k!=fragment:continue
                    if i+n>=len(u) or not all(k) or not isolated(dist[i:i+n+1]):continue
                    other[k].append(record(r,p,u,w,dist,i,n))
    assert double==skip
    print('outside double rows',len(singles),'on',len({s for s,*_ in singles}),'scans')
    for j in range(7):
        x=[d[j] for _,d,_,_ in singles if d[j]!=None]
        print('slot',j,'n med min max <=6 >=20',len(x),median(x),min(x),max(x),sum(v<=6 for v in x),sum(v>=20 for v in x))
    for sample in [singles,[z for z in singles if z[0] not in {s for s,n in skip}]]:
        both=[d for s,d,_,_ in sample if None not in d]
        shifted=[d for s,_,_,d in sample if d]
        print('n',len(sample),'two measurable',len(both),'both > all internal',sum(min(d[0],d[-1])>max(d[1:-1]) for d in both))
        for t in [20,15,10]:
            print(t,'bracketed',sum(isolated(d,t) for d in both),'after two reaches threshold',sum(d[2]>=t for _,d,_,_ in sample),
                'shared',len(shifted),'left original right',[sum(isolated(d[i:i+7],t) for d in shifted) for i in range(3)])
    # Standardize controls to the scan and tagged pair of each target interval.
    for j in range(7):
        cells=[(d[j],controls[s,pairs[j]]) for s,d,pairs,_ in singles if len(controls[s,pairs[j]])>=5]
        if cells:
            print('match',j,'n',len(cells),'wide actual vs expected',sum(x>=20 for x,v in cells),round(sum(mean(y>=20 for y in v) for x,v in cells),1),
                 'median observed and median of medians',median(x for x,v in cells),median(median(v) for x,v in cells))
    # For each direction use the most frequent alternative with the complementary piece.
    for k in (head,tail):
        print('alone',label(k),len(other[k]),len(set(r['scan'] for r in other[k])))
        witnesses.extend(other[k])
    alts=[]
    for i in (0,1):
        pool=Counter({k:len(rows) for k,rows in other.items() if len(k)==6 and (k[:2]==head if i else k[2:]==tail)})
        top=pool.most_common(1)[0][0]
        print('alternatives',pool.total(),len(pool),label(top),pool[top])
        alts.append(top)
        witnesses.extend(other[top])
    cross=alts[0][:2]+alts[1][2:]
    witnesses.extend(other[cross])
    print('cross',label(cross),len(other[cross]))
    group=[Counter(r['scan'] for r in witnesses if r['groups']==label(k) and isolated([int(x) if x!='-' else None for x in r['gaps'].split()])) for k in (six,*alts,cross)]
    print('same scan all four',[(s,[c[s] for c in group]) for s in sorted(set.intersection(*map(set,group)))])
    assert all(Path(r['local']).is_file() for r in witnesses)
    write(OUT/'cases.tsv',sorted(witnesses,key=lambda r:(r['scan'],r['row'],r['first'])))

if __name__=='__main__':main()
