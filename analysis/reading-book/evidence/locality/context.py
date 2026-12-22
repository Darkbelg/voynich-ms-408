"""Exploratory controls for local combinations of common shapes and available text."""
from collections import defaultdict
from statistics import mean
from evidence.model import rows, write, PARTS
from evidence.arms.prepare import base as archived
from evidence.locality.measure import SETS, HERE, codes, index, labels, random_test

def pieces(src,k):
    n=len(src)-1 if k=='ends' else k
    if n>=len(src):
        return []
    return [codes(src[i:i+n]) for i in range(len(src)-n+1)]

def main():
    pages={p['scan']:p for p in archived() if 121<=p['scan']<=182 and p['scan'] not in PARTS}
    rs=rows(pages.values())
    results=[]
    details=[]
    for k in (2,3,'ends'):
        allmats=[]
        for section,(lo,hi,kinds) in SETS.items():
            if section=='diagrams':
                continue
            queries=defaultdict(dict)
            for s,runs in rs.items():
                if lo<=s<=hi and any(r.kind in kinds for r in runs):
                    for mode,(q,*_),src in labels(runs):
                        if mode=='exact':
                            queries[s].setdefault(q,src)
            scans=sorted(queries)
            wanted={x for s in scans for q,src in queries[s].items() for x in [q,*pieces(src,k)]}
            idx={s:index(pages[s],rs[s],kinds,wanted) for s in scans}
            mat=[]
            for s in scans:
                row=[0.0]*len(scans)
                for q,src in queries[s].items():
                    pp=pieces(src,k)
                    if not pp:
                        continue
                    eligible=[t for t in scans if all(x in idx[t] for x in pp)]
                    exact=[t for t in eligible if q in idx[t]]
                    if len(eligible)<2 or not exact or len(exact)==len(eligible):
                        continue
                    # Compare only pages hosting all required fragments. No contrast for others.
                    for i,t in enumerate(scans):
                        if t in eligible:
                            row[i]+=((t in exact)-len(exact)/len(eligible))/len(queries[s])
                    details.append(dict(section=section,pieces=k,src=src[0].ink,scan=s,
                        possible=','.join(map(str,eligible)),exact=','.join(map(str,exact)),
                        tested=int(s in eligible),own=int(s in exact),
                        expected=round(len(exact)/len(eligible),6) if s in eligible else 0))
                mat.append(row)
            allmats.append(mat)
            results.append(summarise(section,k,[mat],details))
        results.append(summarise('main',k,allmats,details))
    write(HERE/'context.tsv',results)
    write(HERE/'contrasts.tsv',details)

def summarise(section,k,mats,details):
    data=[d for d in details if d['pieces']==k and (section=='main' or d['section']==section)]
    return dict(section=section,pieces=k,contrasts=len(data),tested=sum(d['tested'] for d in data),
                found=sum(d['own'] for d in data),expected=round(sum(d['expected'] for d in data),3),
                scan_mean_residual=round(mean(row[i] for m in mats for i,row in enumerate(m)),5),
                p_ge=random_test(mats))

if __name__=='__main__':
    main()
