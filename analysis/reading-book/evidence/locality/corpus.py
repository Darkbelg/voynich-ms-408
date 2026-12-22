"""Count all running matches for the same unaltered queries, including pages without labels."""
from collections import defaultdict
from statistics import mean
from evidence.model import rows, write, PARTS
from evidence.arms.prepare import base as archived
from evidence.locality.measure import SETS, HERE, index, labels

def main():
    pages={p['scan']:p for p in archived() if p['scan'] not in PARTS}
    rs=rows(pages.values())
    sources={}
    for section,(lo,hi,kinds) in SETS.items():
        if section=='diagrams':
            continue
        queries=defaultdict(dict)
        for s,runs in rs.items():
            if lo<=s<=hi and any(r.kind in kinds for r in runs):
                for mode,(q,*_),src in labels(runs):
                    if mode=='exact':
                        queries[s].setdefault(q,src)
        sources[section]=queries
    wanted={x for qs in sources.values() for qq in qs.values() for x in qq}
    found=defaultdict(list)
    for s,runs in rs.items():
        d=index(pages[s],runs,{'line','ring','turned'},wanted)
        for q,hits in d.items():
            found[q].extend((s,h[1],h[0][0].ink,h[0][-1].ink) for h in hits)
    audit=[]
    summaries=[]
    for section,queries in sources.items():
        lo,hi,kinds=SETS[section]
        targets=[s for s,runs in rs.items() if lo<=s<=hi and any(r.kind in kinds for r in runs)]
        wins=[]
        for s,qq in queries.items():
            own=wrong=0
            for q,src in qq.items():
                m={t for t,k,_,_ in found[q] if t in targets and k in kinds}
                own+=int(s in m)
                wrong+=len(m-{s})/(len(targets)-1)
                audit.append(dict(section=section,scan=s,first=src[0].ink,match=int(s in m),
                    hits=len(found[q]),in_section=','.join(map(str,sorted(m))),
                    book_spans=','.join(f'{a}-{b}' for _,_,a,b in found[q])))
            wins.append((own/len(qq),wrong/len(qq)))
        summaries.append(dict(section=section,sources=len(queries),targets=len(targets),
            own=round(mean(x for x,y in wins),5),wrong=round(mean(y for x,y in wins),5)))
    write(HERE/'corpus.tsv',audit)
    write(HERE/'expanded.tsv',summaries)

if __name__=='__main__':
    main()
