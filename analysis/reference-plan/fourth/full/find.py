from pathlib import Path
import sys
import csv
from collections import defaultdict, Counter
from itertools import combinations
here=Path(__file__).resolve().parent
root=here.parents[3]
sys.path.insert(0,str(root/'analysis/translation'))
import corpus as c
book=c.pages()
words={int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
def triples(mode='index'):
    for s,ll in book.items():
        for l in ll:
            if not l or l[0].kind!='line': continue
            units=list(c.units([l],mode))
            for a,b,d in zip(units,units[1:],units[2:]):
                if all(m.certain for m in a+b+d) and len(b)>=3 and len(set(m.seg for m in a+b+d))==1:
                    yield (a,b,d)
def solid(x):
    return all(words[g[0].word]['before'] in ('clear','start') and words[g[-1].word]['after'] in ('clear','end') for g in x)
def key(x,strict=False):
    return tuple(c.seq(g,strict) for g in x)
# Hold out an entire block of overlapping photographs and their opposite sides.
import re
from functools import lru_cache
sources={int(r['order']):r for r in c.rows(root/'analysis/dictionary/10-review/corpus/sources.csv')}
block={}
prev=set()
for s in range(3,207):
    names=set(re.findall(r'(\d+)[rv]',sources[s]['yale_label']))
    if 155<=s<=158: names={'85','86'}
    assert names
    block[s]=block[s-1] if prev&names else s
    prev=names

def rep(seq):
    return ' '.join(seq)
def number(x):
    return x[0][0].ink
def site(x):
    return dict(first=number(x),scan=x[0][0].scan,row=x[0][0].line,
                ink=' | '.join(c.addr(g) for g in x), boxes=' | '.join(c.boxes(g) for g in x),
                edges=' '.join(words[g[0].word]['before'] for g in x)+' '+words[x[-1][-1].word]['after'],
                strict=' | '.join(rep(k) for k in key(x,True)))
totals=[]
def experiment(mode,strict=False):
    data=list(triples(mode))
    keys=[key(x,strict) for x in data]
    blocks=[block[x[0][0].scan] for x in data]
    groupings=defaultdict(list)
    for i,(l,m,r) in enumerate(keys): groupings[l,r].append(i)
    for width in (0,1,2):
        def context(l,r):
            return (l[-width:],r[:width]) if width else (l,r)
        counts=defaultdict(Counter)
        held=defaultdict(Counter)
        for (l,m,r),b in zip(keys,blocks):
            a,d=context(l,r)
            for k in [(a,d),(a,None),(None,d),(None,None)]:
                counts[k][m]+=1
                held[b,k][m]+=1
        @lru_cache(None)
        def predict(b,k):
            # Unknown contexts abstain. Resolve modal ties by the prevalence
            # of the candidate in training, then lexicographically by G code.
            dist=counts[k]-held[b,k]
            if not dist: return (),0,0,0
            h=max(dist.values())
            choices=[z for z,n in dist.items() if n==h]
            winner=min(choices,key=lambda z:(held[b,(None,None)][z]-counts[None,None][z],z))
            return winner,sum(dist.values()),h,len(choices)
        results=defaultdict(Counter)
        details=[]
        for i,((l,m,r),b,x) in enumerate(zip(keys,blocks,data)):
            a,d=context(l,r)
            g,n,t,ties=predict(b,(a,d))
            q=predict(b,(a,None))[0]
            p=predict(b,(None,d))[0]
            baseline=predict(b,(None,None))[0]
            row=dict(total=1,available=int(n>0),both=int(g==m),left=int(q==m),right=int(p==m),
                     frequent=int(m==baseline),copy_left=int(m==l),copy_right=int(m==r),
                     extra=int(g==m and m not in (q,p,l,r,baseline)),novel_context=int(not n))
            results['all'].update(row)
            if n:
                results['matched'].update(row)
                if len({l,m,r})==3: results['matched_unlike'].update(row)
                if ties==1: results['unique_mode'].update(row)
                if width==0 and mode=='index' and solid(x): results['firm_query'].update(row)
                if width==0 and mode=='index' and not strict:
                    references=[number(data[j]) for j in groupings[l,r] if blocks[j]!=b]
                    details.append(dict(**site(x),n=n,top_count=t,ties=ties,
                                        guess=rep(g),left_only=rep(q),right_only=rep(p),frequent=rep(baseline),
                                        hit=row['both'],extra=row['extra'],sources=' '.join(map(str,references))))
        if details: c.save(here/'questions.tsv',details)
        for k,r in results.items():
            totals.append(dict(cuts=mode,strict=int(strict),width=width or 'full',subset=k,**r))
    if mode=='index' and not strict:
        pairs=[]
        for group in groupings.values():
            for i,j in combinations(group,2):
                if blocks[i]==blocks[j]:continue
                l,u,r=keys[i]
                v=keys[j][1]
                if v[-1]=='G75' and u[-1]!='G75': i,j,u,v=j,i,v,u
                if u==v or u[-1]=='G75' and v[-1]!='G75' and u[:-1]==v[:len(u)-1] and len(v)>len(u):
                    strict1=key(data[i],True)
                    strict2=key(data[j],True)
                    pairs.append(dict(case='identical' if u==v else 'change',first=number(data[i]),second=number(data[j]),
                        unlike=int(len({l,u,v,r})==3+(u!=v)),firm=int(solid(data[i]))+int(solid(data[j])),
                        variants_agree=int(strict1[::2]==strict2[::2] and
                                         (strict1[1]==strict2[1] if u==v else strict1[1][:-1]==strict2[1][:len(u)-1])),
                        left=rep(l),one=rep(u),two=rep(v),right=rep(r)))
        c.save(here/'pairs.tsv',pairs)
        # Any two consecutive hidden groups with different neighbours.
        quads=defaultdict(list)
        for s,ll in book.items():
            for line in ll:
                if not line or line[0].kind!='line': continue
                groups=list(c.units([line]))
                for x in zip(groups,groups[1:],groups[2:],groups[3:]):
                    marks=sum(x,[])
                    if len({m.seg for m in marks})!=1 or not all(m.certain for m in marks): continue
                    if min(map(len,x[1:3]))<3:continue
                    k=key(x)
                    quads[k[0],k[-1]].append(x)
        rows=[]
        for group in quads.values():
            for x,y in combinations(group,2):
                if block[x[0][0].scan]==block[y[0][0].scan]:continue
                rows.append(dict(first=number(x),second=number(y),exact=int(key(x)==key(y)),
                    distinct=int(len(set(key(x)))==len(set(key(y)))==4),strict=int(key(x,True)==key(y,True)),
                    one=' | '.join(map(rep,key(x))),two=' | '.join(map(rep,key(y)))))
        c.save(here/'double.tsv',rows)
        focus={190011024,190016021,204034020,146010015,146010018,150005013,150005016}
        c.save(here/'focus.tsv',(site(x) for x in data if number(x) in focus))
        c.save(here/'sources.tsv',(sources[s] for s in sorted({i//1000000 for i in focus})))
if __name__=='__main__':
    experiment('index')
    experiment('index',True)
    experiment('trial')
    c.save(here/'scores.tsv',totals)
