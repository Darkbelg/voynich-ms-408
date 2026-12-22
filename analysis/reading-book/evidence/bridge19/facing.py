"""Exploratory check. Does each gap merely follow the two facing forms?"""
from .collect import OUT, edition, rows, eligible, BAN, full, gap, pairwise, table, write
from collections import defaultdict
from statistics import median, mean

def plain(f):
    return 'G3' if f in ('G3a','G3b','G3u') else f

def controls(ps,data):
    groups=defaultdict(list)
    for t in data:
        if t['long']!='1' or t['f2']!='G54':continue
        for j in range(-3,4):
            if j<=-3 and t['f-3']!='G1':continue
            if t['d'+str(j)]=='' or any(t['f'+str(k)]=='?' for k in (j-1,j)):continue
            groups[j if j!=-2 or t['f-3']=='G1' else -20].append(
               (int(t['scan']),t['ink'+str(j)],tuple(plain(t['f'+str(k)]) for k in (j-1,j)),int(t['d'+str(j)])))
    target={(s,i) for records in groups.values() for s,i,_,_ in records}
    wanted={pair for records in groups.values() for _,_,pair,_ in records}
    local=defaultdict(list)
    allpairs=defaultdict(list)
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for a,b in pairwise(r.sites):
                if not a.codes or not b.codes or a.seg!=b.seg or (s,str(b.ink)) in target:continue
                pair=plain(full(a)),plain(full(b))
                if pair in wanted:
                    local[s,pair].append(gap(a,b))
                    allpairs[pair].append(gap(a,b))
    for t in data:
        if t['f2']=='G54' and t['long']=='0' and t['f3'] not in ('','?'):
            s=int(t['scan'])
            pair=plain(t['f2']),plain(t['f3'])
            local[s,('short',*pair)].append(int(t['d3']))
            allpairs[('short',*pair)].append(int(t['d3']))
    groups[30]=[(s,i,('short',*pair),d) for s,i,pair,d in groups[3]]
    for j,records in sorted(groups.items()):
        for scope in ('scan','book'):
            v=[]
            for s,i,pair,d in records:
                pool=local[s,pair] if scope=='scan' else allpairs[pair]
                if pool:v.append((d,mean(int(x>=15) for x in pool),median(pool)))
            yield dict(before=j,control=scope,targets=len(records),matched=len(v),
                  wide=sum(d>=15 for d,_,_ in v),expected=round(sum(p for _,p,_ in v),2),
                  median=median(d for d,_,_ in v),controlMedian=median(m for _,_,m in v))
if __name__=='__main__':
    write(OUT/'facing.tsv',list(controls(edition(),list(table(OUT/'cases.tsv')))))
