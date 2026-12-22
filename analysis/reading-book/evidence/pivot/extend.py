"""Test the two edges of the right-hand five without selecting on spacing."""
from .check import ROOT,OUT
from ..model import table,write,rows,book,PARTS,RESERVE
from collections import Counter, defaultdict
from statistics import mean
SIG=((1,),(87,),(3,),(296,),(296,))
NEXT={(64,),(75,),(87,),(63,)}
def collect():
    ps=book()
    skip={int(e['order']) for e in table(OUT/'sources.tsv')}|PARTS|{129,130}
    for s,rr in rows(ps).items():
        if s in skip:continue
        p=ps[s-1]
        for r in rr:
            if r.bad or r.kind!='line' or r.n in p.get('detachedRows',[]):continue
            for i in range(len(r.sites)-6):
                a,*mid,b=r.sites[i:i+7]
                if a.seg!=b.seg or not all(t.codes for t in (a,*mid,b)):continue
                seq=tuple(t.codes for t in mid)
                if seq[-2:]!=SIG[-2:]:continue
                c=next((x for x in r.sites[i+7:i+8] if x.seg==b.seg and x.codes),None)
                before=mid[0].box[0]-a.box[2]
                after=b.box[0]-mid[-1].box[2]
                yield dict(scan=s,folio=p['label'],row=r.n,reserve=int(s in RESERVE),first=mid[0].ink,last=mid[-1].ink,
                     shaft_tag=mid[2].ms[0][2] if seq==SIG else '',target=int(seq==SIG),pocket=int(a.codes==(75,)),before=before,after=after,
                     left=int(before>=20),right=int(after>=20),family=int(b.codes in NEXT),
                     following=' '.join(map(str,b.codes)),extends=int(c.codes==(75,) and c.box[0]-b.box[2]<20) if b.codes==(64,) and c else '',
                     ink=' '.join(str(t.ink) for t in (a,*mid,b,c) if t),box=' '.join(map(str,mid[-1].box)),
                     local=str(ROOT/p['source']),yale=p['yale'])
def main():
    data=list(collect())
    write(OUT/'extension.tsv',data)
    res=[]
    for label,q in [('all',data),('development',[e for e in data if not e['reserve']]),('reserve',[e for e in data if e['reserve']])]:
        for pre in (0,1):
            t=[e for e in q if not pre or e['pocket']]
            for metric in ('left','right','family','extends'):
                both=defaultdict(lambda:[[],[]])
                for e in t:
                    if e[metric]!='':both[e['scan']][e['target']].append(e[metric])
                vals=[[x for b in both.values() for x in b[i]] for i in (0,1)]
                hits=[(a,b) for a,b in both.values() if a and b]
                res.append(dict(sample=label,require75=pre,test=metric,n=len(vals[1]),count=sum(vals[1]),
                  controls=len(vals[0]),control_count=sum(vals[0]),matched_scans=len(hits),
                  matched_n=sum(len(b) for a,b in hits),matched_count=sum(sum(b) for a,b in hits),
                  expected=round(sum(len(b)*mean(a) for a,b in hits),2),
                  scan_difference=round(mean(mean(b)-mean(a) for a,b in hits),4) if hits else ''))
    write(OUT/'extension-summary.tsv',res)
    for pre in (0,1):
        for target in (0,1):
            print(pre,target,Counter(e['following'] for e in data if e['target']==target and (not pre or e['pocket'])).most_common(10))
if __name__=='__main__':main()
