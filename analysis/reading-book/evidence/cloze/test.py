"""Supply whole missing groups from frequencies learned on other scans."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import groupby
from pathlib import Path
from statistics import mean
from ..model import book, rows, write, RESERVE, PARTS

HERE=Path(__file__).resolve().parent
SECOND={s for a,b in [(15,18),(53,56),(89,92),(113,116),(139,142),(161,163),(187,190),(201,204)] for s in range(a,b+1)}
EXCLUDE=PARTS|{129,130}
METHODS=['physical','trial','earlier','minus','plus','any']
def sample(s):
    return 'reserve' if s in RESERVE else 'second' if s in SECOND else 'train'
def chunks(pages):
    for s,rr in rows(pages).items():
        if s in EXCLUDE:continue
        for row in rr:
            if row.kind!='line' or row.bad: continue
            for _,seq in groupby(row.sites,key=lambda a:a.seg):
                a=list(seq)
                if len(a)<6:continue
                dist=[None]+[y.box[0]-x.box[2] for x,y in zip(a,a[1:])]
                flags=[None]+[pages[s-1]['evidence'][x.idx][1] for x in a[:-1]]
                dots=[None]+[pages[s-1]['evidence'][x.idx][0]=='space' for x in a[:-1]]
                prior=[None]+[x.reason in ('clear','possible') for x in a[:-1]]
                yield s,row,a,dist,flags,dots,prior

def bounds(chunk,method):
    s,row,a,d,g,dots,prior=chunk
    if method=='any':
        for i in range(2,len(a)-3):
            for j in range(i+2,min(len(a)-1,i+7)):yield i,j
        return
    if method=='trial':cuts=[i for i in range(1,len(a)) if dots[i]]
    elif method=='earlier':cuts=[i for i in range(1,len(a)) if prior[i]]
    else: cuts=[i for i in range(1,len(a)) if 20<=d[i]<=150]
    shift={'minus':-1,'plus':1}.get(method,0)
    for i,j in zip(cuts,cuts[1:]):
        if not (2<=j-i<=6 and 2<=i+shift and j+shift+2<=len(a)):continue
        if method=='trial' and 'open' in g[i+1:j]:continue
        if method not in ('trial','earlier') and any(v< -25 or v>=20 for v in d[i+1:j]):continue
        yield i+shift,j+shift

def context(seq,i,j):
    return ((seq[i-1].codes,seq[j].codes),
            (seq[i-2].codes,seq[i-1].codes,seq[j].codes,seq[j+1].codes))
def value(seq):return tuple(t.codes for t in seq)
def tags(seq):return tuple(tuple(m[2] or '' for m in t.ms) for t in seq)
def earlier_repeat(row,group,first):
    for i in range(len(row.sites)-len(group)+1):
        region=row.sites[i:i+len(group)]
        if region[0].ink!=first and region[0].seg==region[-1].seg and value(region)==group:return True
    return False

class Fit:
    def __init__(self,blocks,method):
        self.by=defaultdict(Counter)
        self.tips=defaultdict(Counter)
        self.edge=defaultdict(Counter)
        for block in blocks:
            s,row,a,*_=block
            if sample(s)!='train':continue
            for i,j in bounds(block,method):
                near,full=context(a,i,j)
                y=value(a[i:j])
                if not all(full) or not all(y):continue
                n=j-i
                self.by[n,()][y]+=1
                self.by[n,near][y]+=1
                self.by[n,full][y]+=1
                self.tips[y][tags(a[i:j])]+=1
                self.edge[n,y[0],y[-1]][y]+=1
        self.rank=lru_cache(None)(self.rank)

    def rank(self,n,near,full,edges):
        overall=self.by[n,()]
        freq=self.edge[(n,)+edges] if edges else overall
        if not freq:return ((),(),())
        total=overall.total()
        first=freq.most_common(1)[0][1]
        winners=tuple(k for k,v in freq.items() if v==first)
        res=[winners]
        numer=lambda y:overall[y]
        for ctx in (near,full):
            updates=self.by.get((n,ctx))
            if updates:
                candidates=set(winners)
                candidates.update(k for k in updates if k in freq)
                numer=lambda y,u=updates,den=total,old=numer: u[y]*den+10*old(y)
                total*=updates.total()+10
                best=max(numer(k) for k in candidates)
                winners=tuple(k for k in candidates if numer(k)==best)
            res.append(winners)
        return tuple(res)

def eligible(blocks,missing=False):
    for block in blocks:
        s,row,a,d,*_=block
        if sample(s)=='train':continue
        for i,j in bounds(block,'physical'):
            near,full=context(a,i,j)
            y=value(a[i:j])
            if not all(full) or (not missing and not all(y)):continue
            if missing and y.count(())!=1:continue
            yield s,row,a,i,j,near,full,y

def scores(blocks):
    queries=list(eligible(blocks))
    out=[]
    leads=[]
    for method in METHODS:
        fit=Fit(blocks,method)
        if method=='physical':
            edges={key for key,v in fit.edge.items() if len(v)>=2}
            for s,row,a,i,j,near,full,y in eligible(blocks,True):
                pos=y.index(())
                t=a[i+pos]
                if not all(m[1]=='?' for m in t.ms):continue
                matches=Counter()
                for k,v in fit.by[len(y),()].items():
                    if k[:pos]+k[pos+1:]==y[:pos]+y[pos+1:]:matches[k[pos]]+=v
                if not matches:continue
                guess,ct=matches.most_common(1)[0]
                leads.append(dict(scan=s,row=row.n,ink=t.ink,part=t.part,first=a[i].ink,last=a[j-1].ink,
                     box=' '.join(map(str,t.box)),site=pos+1,n=len(y),candidate='+'.join(f'G{g}' for g in guess),
                     count=ct,total=matches.total(),types=len(matches)))
        for s,row,a,i,j,near,full,y in queries:
            n=len(y)
            base=fit.by[n,()]
            tag=fit.tips.get(y)
            seen=base[y]
            if seen:
                ma=max(tag.values())
                weight=(tag[tags(a[i:j])]==ma)/sum(v==ma for v in tag.values())
            else:weight=0
            shared=earlier_repeat(row,y,a[i].ink)
            for cond in ('whole','middle'):
                if cond=='middle' and (n,y[0],y[-1]) not in edges:continue
                pred=fit.rank(n,near,full,() if cond=='whole' else (y[0],y[-1]))
                hits=[(y in guesses)/len(guesses) if guesses else 0 for guesses in pred]
                out.append(dict(sample=sample(s),method=method,task=cond,scan=s,row=row.n,first=a[i].ink,
                        last=a[j-1].ink,n=n,echo=int(shared),seen=seen,common=hits[0],near=hits[1],full=hits[2],variants=hits[2]*weight))
        print(method,len(out),flush=True)
        fit.rank.cache_clear()
        del fit
    write(HERE/'leads.tsv',leads)
    write(HERE/'predictions.tsv',out)
    summary=[]
    channels=['common','near','full','variants']
    groups=defaultdict(list)
    for t in out:
        for subset in (['all'] if t['echo'] else ['all','no_echo']):
            groups[t['sample'],t['method'],t['task'],subset].append(t)
    for (sp,m,c,f),g in sorted(groups.items()):
        scans=defaultdict(list)
        for t in g:scans[t['scan']].append(t)
        summary.append(dict(sample=sp,method=m,task=c,subset=f,scans=len(scans),n=len(g),seen=sum(t['seen']>0 for t in g),
             **{k:round(sum(t[k] for t in g),3) for k in channels},
             **{k+'_rate':round(mean(mean(t[k] for t in v) for v in scans.values()),5) for k in channels}))
    write(HERE/'results.tsv',summary)

if __name__=='__main__':scores(list(chunks(book())))
