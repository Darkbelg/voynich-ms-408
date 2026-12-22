"""Edition 14. Test the penultimate choice without consulting trial divisions."""
import sys
from pathlib import Path
from hashlib import sha256
from itertools import groupby, pairwise
from collections import Counter, defaultdict
from statistics import mean

OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import HERE,book,rows,fold,PARTS,write
from evidence.hidden.predict import box,gap,BAN
from evidence.switch14.predict import leaf

SHA='d1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'
C,L,P='G296','G64','G75'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from evidence.carry.previous import pages
    return pages('edition14')

def form(a,exact):
    if not a.codes:return '?'
    return '+'.join((m[2] if exact else '') or m[1] for m in a.ms)

def family(k):
    return 'cup' if k[-1]==C else 'secondary'

def entry(r,p,u,d,flanks):
    sites=[a for a in u if not a.codes]
    grades=' '.join('/'.join(p['evidence'][a.idx][:2]) for a in flanks[:1]+u[:-1]+(u[-1:] if flanks else []))
    return dict(scan=r.s,folio=p['label'],row=r.n,first=u[0].ink,last=u[-1].ink,box=box(u),
                inks=' '.join(str(a.ink) for a in u),tags=' '.join(form(a,True) for a in u),
                gaps=' '.join(map(str,d)),decisions=grades,question=sites[0].ink if sites else '',
                question_box=box(sites) if sites else '',recorded=' '.join(m[2] or m[1] for a in sites for m in a.ms),
                local=str(HERE.parents[2]/p['source']),yale=p['yale'])

def collect(ps):
    labels=[]
    windows=[]
    for scan,rr in rows(ps).items():
        if scan in PARTS or not 3<=scan<=206:continue
        p=ps[scan-1]
        for r in rr:
            if r.bad:continue
            if r.kind=='label' and 3<=len(r.sites)<=8:
                u=r.sites
                if sum(not a.codes for a in u)<=1:labels.append((r,p,u,[],[]))
            if r.kind!='line' or scan in BAN or r.n in p.get('detachedRows',[]):continue
            for _,seg in groupby(r.sites,key=lambda a:a.seg):
                u=list(seg)
                d=[gap(a,b) for a,b in pairwise(u)]
                for j in range(4,len(u)):
                    if not u[j].codes:continue
                    for i in range(max(1,j-8),j-2):
                        if not u[i-1].codes:continue
                        gaps=d[i-1:j]
                        if min(gaps)<-25 or max(gaps)>150:continue
                        fixed=min(gaps[0],gaps[-1])>=20>max(gaps[1:-1])
                        if not fixed and (u[j-1].codes!=(75,) or u[j-2].codes not in ((296,),(64,))):continue
                        if sum(not a.codes for a in u[i:j])>int(fixed):continue
                        windows.append((r,p,u[i:j],gaps,[u[i-1],u[j]]))
    return labels,windows

def counts(c):
    return f'{c[C]}/{c[L]}/{sum(c.values())-c[C]-c[L]}'

def evaluate(labels,windows,exact):
    def key(t):return tuple(form(a,exact) for a in t[2])
    def relevant(w):return w[-2] in (C,L) and w[-1]==P
    lookup=defaultdict(list)
    for t in labels:
        w=key(t)
        if '?' not in w and relevant(w):lookup[w[:-2]].append(t)
    keys=set(lookup)
    for z in [('G1','G87','G3',C),('G87','G54','G3',C),('G3',C),(C,)]:keys.add(z)
    def tally(lst):return Counter(key(t)[-2] for t in lst)
    def ids(lst):return ' '.join(str(t[2][0].ink) for t in lst)
    masks=defaultdict(list)
    opens=[]
    hits=[]
    for t in windows:
        w=key(t)
        d=t[3]
        fixed=min(d[0],d[-1])>=20>max(d[1:-1])
        if fixed:
            if '?' in w:opens.append(t)
            else:
                for j in range(len(w)):
                    masks[w[:j]+('?',)+w[j+1:]].append(t)
        if '?' not in w and relevant(w) and w[:-2] in keys:
            k=w[:-2]
            known=[v for v in lookup[k] if leaf(v[0].s)!=leaf(t[0].s)]
            cnt=tally(known)
            decision=next(iter(cnt)) if len(cnt)==1 else ''
            enclosed=int(min(d[0],d[-1])>max(0,*d[1:-1]))
            hits.append(dict(family=family(k),prefix=' '.join(k),answer=w[-2],enclosed=enclosed,
                   fixed=int(fixed),favoured=decision,sources=ids(known),**entry(*t)))
    summaries=[]
    preds=[]
    for k in sorted(keys):
        data=masks[k+('?',P)]
        summaries.append(dict(family=family(k),prefix=' '.join(k),cup_labels=ids([t for t in lookup[k] if key(t)[-2]==C]),
                      loop_labels=ids([t for t in lookup[k] if key(t)[-2]==L]),lines=counts(tally(data))))
        for f in range(7):
            def train(t):return fold(t[0].s) not in (0,f) and t[0].s not in BAN
            source=[v for v in lookup[k] if train(v)]
            lc=tally(source)
            if len(lc)!=1:continue
            prediction=next(iter(lc))
            tc=tally(v for v in data if train(v))
            for t in data:
                if fold(t[0].s)!=f:continue
                ans=key(t)[-2]
                base=0 if ans not in (C,L) else .5 if tc[C]==tc[L] else int(tc[ans]==max(tc[C],tc[L]))
                preds.append(dict(family=family(k),prefix=' '.join(k),fold=f,answer=ans,choice=prediction,
                           label_score=int(prediction==ans),line_score=base,lines=counts(tc),sources=ids(source),**entry(*t)))
    questions=[]
    for kind,lst in [('label',labels),('line',opens)]:
        for t in lst:
            w=key(t)
            if '?' not in w:continue
            j=w.index('?')
            if w[-2] not in ('?',C,L) or w[-1] not in ('?',P):continue
            ts=[z for z in labels if len(z[2])==len(w) and '?' not in key(z) and key(z)[:j]+('?',)+key(z)[j+1:]==w]
            if kind=='line' and not any(relevant(key(z)) for z in ts):continue
            def opts(v):
                ct=Counter(key(z)[j] for z in v)
                return ' '.join(f'{a}={n}' for a,n in sorted(ct.items(),key=lambda x:-x[1]))
            questions.append(dict(kind=kind,slot=j+1,labels=opts(ts),sources=ids(ts),lines=opts(masks[w]),**entry(*t)))
    pairs=[]
    by=defaultdict(list)
    for h in hits:
        if h['favoured']:by[h['scan'],h['prefix']].append(h)
    for (s,k),lst in by.items():
        a=[h for h in lst if h['answer']==h['favoured']]
        b=[h for h in lst if h['answer']!=h['favoured']]
        if not a or not b:continue
        pairs.append(dict(family=lst[0]['family'],scan=s,prefix=k,choice=a[0]['answer'],fav_n=len(a),alt_n=len(b),
                 fav_enclosed=sum(t['enclosed'] for t in a),alt_enclosed=sum(t['enclosed'] for t in b),
                 difference=round(mean(t['enclosed'] for t in a)-mean(t['enclosed'] for t in b),6)))
    scores=[]
    for fam in ('cup','secondary'):
        for split in ('development','reserve'):
            z=[a for a in preds if a['family']==fam and (a['fold']==0)==(split=='reserve')]
            scores.append(dict(family=fam,split=split,n=len(z),prefixes=len({a['prefix'] for a in z}),
                label_hits=sum(t['label_score'] for t in z),line_hits=sum(t['line_score'] for t in z),
                others=sum(t['answer'] not in (C,L) for t in z)))
    return dict(prefixes=summaries,predictions=preds,questions=questions,pairs=pairs,windows=hits,scores=scores)

def followup(labels,windows):
    # After seeing two open labels, test whether site six has to exist.
    for kind,group in [('label',labels),('line',windows)]:
        for t in group:
            w=tuple(form(y,True) for y in t[2])
            if '?' in w or w[:5]!=('G87','G3',C,C,L):continue
            d=t[3]
            if d and not min(d[0],d[-1])>=20>max(d[1:-1]):continue
            yield dict(kind=kind,remaining=' '.join(w[5:]) or 'end',**entry(*t))

def main():
    labels,windows=collect(edition())
    write(OUT/'continuations.tsv',list(followup(labels,windows)))
    print('labels',len(labels),'assigned',sum(all(a.codes for a in t[2]) for t in labels))
    results=[evaluate(labels,windows,m) for m in (True,False)]
    for name in results[0]:
        data=[dict(mode=mode,**t) for mode,group in zip(('exact','pooled'),results) for t in group[name]]
        if name=='windows':
            data=[t for t in data if t['mode']=='exact']
        assert all(Path(t['local']).is_file() for t in data if 'local' in t)
        write(OUT/(name+'.tsv'),data)
    for fam in ('cup','secondary'):
        for data in results:
            changes=[r['difference'] for r in data['pairs'] if r['family']==fam]
            print(fam,len(changes),Counter((d>0)-(d<0) for d in changes),mean(changes))
    write(OUT/'labels.tsv',[entry(*t) for t in labels if t[2][-2].codes in ((296,),(64,)) and t[2][-1].codes==(75,) and all(a.codes for a in t[2])])

if __name__=='__main__':main()
