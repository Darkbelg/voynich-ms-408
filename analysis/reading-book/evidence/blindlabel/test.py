"""Whole-group and single-site predictions on held-out reading-book scans."""
from pathlib import Path
from collections import Counter, defaultdict
from functools import cached_property
from dataclasses import dataclass
from itertools import groupby, pairwise
import sys, re, hashlib, json, random
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import model
sys.path.insert(0,str(HERE.parents[1]))
from evidence.hidden.predict import edition

@dataclass
class Span:
    scan:int
    row:int
    sites:list
    left:tuple=()
    right:tuple=()
    gaps:tuple=()

    @cached_property
    def key(self):
        return tuple(a.codes for a in self.sites)

    def desc(self):
        return f'{self.scan}/{self.row}/{self.sites[0].ink}/{self.sites[-1].ink}'

    def info(self):
        box = [fn(a.box[i] for a in self.sites) for i,fn in enumerate((min,min,max,max))]
        return dict(scan=self.scan,folio=pages[self.scan]['label'],row=self.row,
                    inks=' '.join(str(a.ink) for a in self.sites),box=' '.join(map(str,box)),
                    gaps=' '.join(map(str,self.gaps)),local=ROOT/pages[self.scan]['source'],
                    yale=pages[self.scan]['yale'])

def collect(rows):
    for r in rows:
        if r.bad: continue
        if r.kind=='label' and 3<=len(r.sites)<=8 and all(a.codes for a in r.sites):
            yield Span(r.s,r.n,r.sites)
        if r.kind!='line': continue
        for _, seq in groupby(r.sites,lambda a:a.seg):
            sites=list(seq)
            d=[b.box[0]-a.box[2] for a,b in pairwise(sites)]
            bounds=[j for j,x in enumerate(d) if x>=20]
            for i,j in pairwise(bounds):
                if not 3<=j-i<=8 or max(d[i:j+1])>150 or min(d[i:j+1])< -25: continue
                l,rh=sites[i].codes,sites[j+1].codes
                if l and rh:
                    yield Span(r.s,r.n,sites[i+1:j+1],l,rh,tuple(d[i:j+1]))

class Fit:
    def __init__(self,src):
        self.labels=defaultdict(list)
        self.text=defaultdict(list)
        self.counts=defaultdict(Counter)
        self.index=defaultdict(list)
        for a in src:
            if not all(a.key): continue
            if not a.left:
                self.labels[a.key].append(a)
                continue
            self.text[a.key].append(a)
            for pair in [((),()),(a.left,()),((),a.right),(a.left,a.right)]:
                self.counts[pair][a.key]+=1
        self.f=self.counts[(),()]
        self.total={p:sum(c.values()) for p,c in self.counts.items()}
        self.strata=Counter(self.f.values())
        self.positives=Counter(self.f[t] for t in self.f if t in self.labels)
        for t in sorted(self.text.keys() | self.labels.keys()):
            for i in range(len(t)):
                self.index[i,t[:i]+t[i+1:]].append(t)
        self.cache={}

    def predict(self,a,i):
        k=() if i is None else (i,a.key[:i]+a.key[i+1:])
        pair=(a.left,a.right)
        if (pair,k) in self.cache: return self.cache[pair,k]
        options=self.index[k] if k else self.f
        freq=self.f
        left,right=(a.left,()),((),a.right)
        def single(t,p):
            return (self.counts[p][t]+5*freq[t]/self.total[(),()])/(self.total.get(p,0)+5)
        def rank(t):
            return (-self.counts[pair][t]-2.5*(single(t,left)+single(t,right)),-freq[t],t)
        order=sorted((t for t in options if t in freq),key=rank)
        base=sorted(order,key=lambda t:(-freq[t],t))
        restricted=[t for t in order if t in self.labels]
        f_restricted=[t for t in base if t in self.labels]
        raw_labels=[t for t in options if t in self.labels]
        # Exact expectation under random assignment of the observed number of
        # labels to each frequency class without replacement. Stop at first hit.
        seen=Counter()
        miss=1.
        prob={}
        for t in order:
            n=freq[t]
            p=self.positives[n]/(self.strata[n]-seen[n])
            if p: prob[t]=miss*p
            miss*=1-p
            if not miss: break
            seen[n]+=1
        assert abs(sum(prob.values())+miss-1)<1e-8
        data=([next(iter(lst),None) for lst in [base,order,f_restricted,restricted]],
              prob,len(prob)+(miss>0)>1,raw_labels,order)
        if not k: self.cache[pair,k]=data
        return data

def witness(seq,where):
    return where[seq][0].desc() if seq else ''

def random_lookup(fit):
    # Follow-up: each bit is a draw of the entire eligible list, reused at
    # every test site. Shuffle within (length, exact frequency) cells.
    rand=random.Random(408)
    flags=Counter()
    for m in fit.values():
        for n in sorted(m.positives):
            options=sorted(t for t in m.f if m.f[t]==n)
            for i in range(DRAWS):
                for t in rand.sample(options,m.positives[n]):
                    flags[t] |= 1<<i
    return flags

def evaluate(fold,train,test):
    fit={n:Fit(a for a in train if len(a.key)==n) for n in range(3,9)}
    scores=defaultdict(Counter)
    if fold==0:
        lookup=random_lookup(fit)
        draws=defaultdict(Counter)
    for a in test:
        m=fit[len(a.key)]
        unknown=[i for i,t in enumerate(a.key) if not t]
        if unknown:
            if len(unknown)>1:
                unresolved.append(dict(fold=fold,**a.info(),unknown=' '.join(str(a.sites[i].ink) for i in unknown)))
                continue
            i=unknown[0]
            (_,best,_,lab),_,_,raw,order=m.predict(a,i)
            target=a.sites[i]
            for t in order:
                for source in m.text[t]:
                    if (source.left,source.right)==(a.left,a.right):
                        comparisons.append(dict(target=target.ink,match=source.sites[i].ink,
                            ids=json.dumps(t[i]),**source.info()))
            open_cases.append(dict(fold=fold,**a.info(),unknown=target.ink,
                site_box=' '.join(map(str,target.box)),
                status='open' if any(x[1]=='?' for x in target.ms) else 'tentative',
                text_options=len(order),label_options=len(raw),
                shared_options=sum(t in m.f for t in raw),
                context_site=json.dumps(best[i] if best else None),
                label_site=json.dumps(lab[i] if lab else None),
                text_n=m.f[best],label_text_n=m.f[lab],
                both_neighbors=m.counts[a.left,a.right][lab],
                both_unrestricted=m.counts[a.left,a.right][best],
                compatible_both=sum(m.counts[a.left,a.right][t] for t in order),
                text_ref=witness(best,m.text),label_text_ref=witness(lab,m.text),
                label_ref=witness(lab,m.labels),
                label_sources=' '.join(witness(t,m.labels) for t in raw)))
            continue
        for i in [None,*range(len(a.key))]:
            typ='whole' if i is None else 'one'
            (base,best,flab,lab),prob,variable,raw,order=m.predict(a,i)
            truth=a.key
            win=lab==truth
            hit=best==truth
            scores[typ].update(dict(tests=1,in_text=int(truth in m.f),
                in_labels=int(truth in m.labels),in_both=int(truth in m.f and truth in m.labels),
                frequency=int(base==truth),context=int(hit),label_frequency=int(flab==truth),
                label_context=int(win),shuffle_expected=prob.get(truth,0),
                variable=int(variable),covered=int(lab is not None),
                different=int(best!=lab and lab is not None),
                gains=int(win and not hit),losses=int(hit and not win),
                losses_with_label=int(hit and not win and lab is not None)))
            if fold==0 and truth in prob:
                mask=lookup[truth]
                for t in order:
                    if t==truth or not mask: break
                    mask &= ~lookup[t]
                draws[typ][mask]+=1
            if win!=hit and lab:
                contrasts.append(dict(fold=fold,**a.info(),masked=a.sites[i].ink if i is not None else 'whole',
                    winner='label' if win else 'unrestricted',text_n=m.f[best],label_text_n=m.f[lab],
                    both_neighbors=m.counts[a.left,a.right][lab],text_ref=witness(best,m.text),
                    label_text_ref=witness(lab,m.text),label_ref=witness(lab,m.labels)))
    if fold==0:
        samples=[dict(draw=j+1,**{typ:sum(n for bits,n in counts.items() if bits & (1<<j))
                for typ,counts in draws.items()}) for j in range(DRAWS)]
        model.write(HERE/'shuffles.tsv',samples)
    return scores

def leaves(s):
    return set(re.findall(r'(\d+)[rv]',pages[s]['label']))

def run():
    eligible={s:list(collect(rr)) for s,rr in model.rows(list(pages.values())).items()
              if 3<=s<=206 and s not in model.PARTS|{129,130}}
    tables=[]
    pooled=defaultdict(Counter)
    for f in [1,2,3,4,5,6,0]:
        target={s for s in eligible if model.fold(s)==f}
        blocked=set().union(*(leaves(s) for s in target))
        fit={s for s in eligible if s not in target|model.RESERVE and not blocked&leaves(s)}
        assert all(leaves(s) for s in target|fit)
        src=[a for s in sorted(fit) for a in eligible[s]]
        test=[a for s in sorted(target) for a in eligible[s] if a.left]
        for typ,scores in evaluate(f,src,test).items():
            tables.append(dict(fold=f,mask=typ,**scores))
            if f: pooled[typ].update(scores)
    for typ,scores in pooled.items():
        tables.append(dict(fold='development',mask=typ,**scores))
    for name,rows in [('scores',tables),('contrasts',contrasts),('open',open_cases),('comparisons',comparisons),('multiple',unresolved)]:
        print(name,len(rows))
        if rows: model.write(HERE/(name+'.tsv'),rows)

DRAWS=2000

if __name__=='__main__':
    ROOT=HERE.parents[3]
    print('Reproducing edition 12')
    pages={p['scan']:p for p in edition()}
    comparisons,contrasts,open_cases,unresolved=[],[],[],[]
    run()
