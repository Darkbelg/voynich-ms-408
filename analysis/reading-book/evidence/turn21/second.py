"""Can an opening be detected without its first group?"""
from .geometry import *
from math import log2
from random import Random

def features(g):
    yield 'start',g[:1]
    yield 'end',g[-1:]
    yield 'pair',g[:2]
    yield 'ending',g[-2:]
    yield 'whole',g
    yield 'length',len(g)

def opening(r,p,mode):
    a=r.sites
    group=[]
    gs=[]
    for i,b in enumerate(a):
        if i and b.seg!=a[0].seg:break
        group.append(b)
        if i+1>=len(a) or a[i+1].seg!=b.seg:break
        w=gap(b,a[i+1])
        if not -25<=w<=150:break
        if (p['evidence'][b.idx][0]=='space' if mode=='book' else w>=15):
            gs.append(tuple(full(t) for t in group) if len(group)<=9 and all(t.codes for t in group) else ())
            group=[]
            if len(gs)==2:break
    return (gs+[(),()])[:2]

def estimate(frames,method,pos):
    pool=[t for t in frames if t['gs'][pos]]
    out=[]
    for l in sorted(set(leaf(t['scan']) for t in pool)):
        train=[t for t in pool if leaf(t['scan'])!=l and t['scan'] not in TEST and (method!='retained' or not t['blocked'])]
        counts=[Counter(),Counter()]
        for t in train:
            c=counts[bool(t[method])]
            c.update(features(t['gs'][pos]))
            c['N']+=1
        for t in pool:
            if leaf(t['scan'])!=l:continue
            def score(v):
                a,b=counts
                p=(a[v]+b[v]+.5)/(a['N']+b['N']+1)
                def prob(c):return (c[v]+30*p)/(c['N']+30)
                return log2(prob(b)/prob(a))
            vals=[score(v) for v in features(t['gs'][pos])]
            out.append(dict(scan=t['scan'],row=t['row'],start=t['start'],blank=t['blank'],initial=t['initial'],
                     mark=int(bool(t[method])),blocked=t['blocked'],part=pos+1,source=method,score=mean(vals),
                     group=' '.join(t['gs'][pos])))
    return out

def compare(data,match):
    pairs=[]
    for a in data:
        if not a['mark'] or a['blank']>=.15 or a['scan']==187 and a['row']==8:continue
        for b in data:
            if a['scan']!=b['scan'] or b['mark'] or b['blocked'] or b['blank']>=.15:continue
            if abs(a['row']-b['row'])<2 or abs(a['blank']-b['blank'])>.05:continue
            if match and a['initial']!=b['initial']:continue
            delta=a['score']-b['score']
            pairs.append(dict(scan=a['scan'],star=a['start'],other=b['start'],initial=int(match),win=1 if delta>0 else 0 if delta<0 else .5,delta=delta))
    return pairs

def summarise(pairs):
    by=defaultdict(list)
    for t in pairs:by[t['scan'],t['star']].append(t['win'])
    scans=defaultdict(list)
    for (s,k),v in by.items():scans[s].append(mean(v))
    leaves=defaultdict(list)
    for s,v in scans.items():leaves[leaf(s)].append(mean(v))
    z=[mean(v) for v in leaves.values()]
    rand=Random(625)
    draws=sorted(sum(rand.choices(z,k=len(z)))/len(z) for i in range(2000)) if z else []
    return dict(pairs=len(pairs),stars=len(by),scans=len(scans),leaves=len(z),win=mean(z) if z else None,lo=draws[49] if z else None,hi=draws[1949] if z else None)

def main():
    ps=edition()
    fr,_=geometry(ps)
    line={(r.s,r.n):r for rr in rows(ps).values() for r in rr}
    allz=[];alls=[];allp=[]
    for mode in ('book','px'):
        data=[]
        for t in fr:
            if not t['valid'] or t['initial']=='?' or t['scan']==187 and t['row']==8:continue
            r=line[t['scan'],t['row']]
            data.append(t|dict(gs=opening(r,ps[r.s-1],mode)))
        for method in ('retained','body','first','head','middle','midAfter'):
            for pos in (0,1):
                z=estimate(data,method,pos)
                allz.extend(dict(mode=mode,**t) for t in z)
                for match in (0,1):
                    pairs=compare(z,match)
                    key=dict(mode=mode,method=method,part=pos+1)
                    allp.extend(dict(**key,**t) for t in pairs)
                    for name in ('all','reserve','other','leads'):
                        s=[t for t in pairs if name=='all' or sample(t['scan'])==name]
                        alls.append(dict(**key,match=match,sample=name,**summarise(s)))
    for name,u in [('opening',allz),('pairs',allp),('comparison',alls)]:write(OUT/(name+'.tsv'),u)
if __name__=='__main__':main()
