"""Look for near and far examples with the same three sites at left."""
from ..model import book,rows,table,write,PARTS,RESERVE,HERE
from collections import defaultdict, Counter
from pathlib import Path
OUT=HERE/'distances'
ROOT=HERE.parents[2]
def valid(ps):
    old={int(z['order']) for fn in ('sources','probe-sources') for z in table(HERE/'cupend'/(fn+'.tsv'))}
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130}:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.n in p.get('detachedRows',[]):continue
            yield 'additional' if s in old else 'earlier',s,p,r
def seq(a):
    return '+'.join(map(str,a.codes))
def full(a):
    return '+'.join(m[2] or m[1] for m in a.ms)
def gap(a,b):
    return b.box[0]-a.box[2]
def main():
    ps=book()
    z=[]
    for group,s,p,r in valid(ps):
        for i in range(1,len(r.sites)):
            a,b=r.sites[i-1:i+1]
            if a.codes!=(75,) or b.codes!=(64,) or a.seg!=b.seg:continue
            prev=[x for x in r.sites[max(0,i-3):i-1] if x.seg==a.seg]
            post=[x for x in r.sites[i+1:i+3] if x.seg==a.seg]
            d=gap(a,b)
            z.append(dict(group=group,split='reserve' if s in RESERVE else 'dev',scan=s,folio=p['label'],row=r.n,left=a.ink,right=b.ink,
                        prior=' '.join(map(seq,prev)) if len(prev)==2 and all(t.codes for t in prev) else '',
                        variant=' '.join(map(full,prev+[a,b])),gap=d,kind='close' if d<=6 else 'wide' if d>=20 else 'mid',
                        continuation=seq(post[0]) if post else '',after=post[0].ink if post else '',box=' '.join(map(str,a.box)),
                        other_box=' '.join(map(str,b.box)),local=str(ROOT/p['source']),yale=p['yale']))
    write(OUT/'cases.tsv',z)
    matches=defaultdict(list)
    for t in z:
        if t['prior']:matches[t['scan'],t['prior']].append(t)
    sels=[]
    for k,x in matches.items():
        if not {'close','wide'}<={t['kind'] for t in x}:continue
        print(x[0]['group'],x[0]['split'],k,len(x),[(t['left'],t['gap']) for t in x if t['kind']!='mid'])
        sels.extend(x)
    write(OUT/'matched.tsv',sels)
    print(Counter((t['group'],t['kind']) for t in sels))
if __name__=='__main__':main()
