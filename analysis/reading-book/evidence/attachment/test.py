"""From analysis/reading-book run python3 -m evidence.attachment.test"""
from ..model import book, fold, PARTS, write
from collections import defaultdict, Counter
from itertools import groupby, chain, product
from pathlib import Path
from statistics import mean
from math import log2

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
PREV = {'G75', 'G54', 'G63', 'G9'}
MODELS = ('near', 'left', 'left_in', 'left_out', 'right', 'right_in', 'right_out')


def locs(ms):
    return [list(g) for k,g in groupby(ms, key=lambda a:a[0])]


def form(seq):
    return tuple(tuple(m[2] or m[1] for m in g) for g in seq)


def known(seq):
    return all(m[1]!='?' and not m[4] for g in seq for m in g)


def coords(ms):
    return ' '.join(str(fn(m[5][i] for m in ms)) for i,fn in enumerate([min,min,max,max]))


def ref(g):
    ids = []
    for m in g:
        part = '.'+str(m[3]) if m[3] else ''
        aliases = ''.join('='+str(k) for k in m[6]) if len(m)>6 else ''
        ids.append(str(m[0])+part+aliases)
    return ','.join(ids)


def select():
    raw, rows = [], []
    for p in book():
        s = p['scan']
        if s in PARTS|{129,130}:continue
        for line,kind,rr in p['lines']:
            if kind!='line':continue
            for seg,grp in groupby(rr,key=lambda r:r[1]):
                runs = [locs(r[-1]) for r in grp]
                seq = list(chain.from_iterable(runs))
                assert len({g[0][0] for g in seq})==len(seq)
                meta = dict(scan=s,fold=fold(s),folio=p['label'],line=line,seg=seg,
                            file=ROOT/p['source'],yale=p['yale'])
                for i in range(1,len(seq)-2):
                    l,g,r = seq[i-1:i+2]
                    if (l[-1][1] not in PREV or len(g)!=1 or g[0][1]!='G1'
                        or r[0][1]!='G87' or not known(seq[i-1:i+3])):continue
                    a = g[0][5][0]-max(m[5][2] for m in l)
                    b = min(m[5][0] for m in r)-g[0][5][2]
                    if min(a,b)<-25 or max(a,b)>150:continue
                    raw.append(dict(**meta,ink=ref(g),xyxy=coords(l+g+r),before=a,after=b,
                                    wide=('neither','after','before','both')[2*(a>=20)+(b>=20)]))
                for i in range(1,len(runs)-2):
                    prev,left,whole,nxt = runs[i-1:i+3]
                    y = int(whole[0][0][1]=='G1')
                    if y and len(whole[0])!=1:continue
                    right = whole[y:]
                    marks = list(chain.from_iterable(right))
                    if (left[-1][-1][1] not in PREV or len(marks)<2 or marks[0][1]!='G87'
                        or not known(prev[-1:]+left+whole+nxt[:1])):continue
                    L,R = form(left),form(right)
                    near = (L[-1][-1],)+(tuple(m[2] or m[1] for m in marks[:2]))
                    keys = dict(near=near,left=L,left_in=L[1:] or L,left_out=form(prev[-1:])+L,
                                right=R,right_in=R[:-1] or R,right_out=R+form(nxt[:1]))
                    data = dict(**meta,left_end=left[-1][-1][1],present=y,second=marks[1][1],
                                first=left[0][0][0],cut=left[-1][0][0],start=whole[0][0][0],
                                last=whole[-1][0][0],left_ids=' '.join(map(ref,left)),
                                right_ids=' '.join(map(ref,whole)),xyxy=coords(list(chain.from_iterable(left+whole))))
                    rows.append(dict(**data,keys=keys))
    return raw,rows


def group(items,fn):
    d = defaultdict(list)
    for r in items:d[fn(r)].append(r)
    return d.values()


def score(train,test):
    freqs=defaultdict(Counter)
    n = 0
    for r in train:
        n+=r['present']
        for k,v in r['keys'].items():freqs[k,r['keys']['near'],v][r['present']]+=1
    base=(n+1)/(len(train)+2)
    scored=[]
    for r in test:
        rates,hits,both={},{},{}
        for k,v in r['keys'].items():
            c=freqs[k,r['keys']['near'],v]
            hits[k]=sum(c.values())
            rates[k]=(c[1]+10*rates.get('near',base))/(hits[k]+10)
            both[k]=len(c)==2
        scored.append(dict(**r,rates=rates,hits=hits,both=both))
    return scored


def describe(rows):
    out={}
    for k in ('left','right','pair','scan_pair'):
        def key(r):
            if k in ('left','right'):return r['keys'][k]
            return (r['keys']['left'],r['keys']['right'],r['scan'] if k=='scan_pair' else 0)
        groups=group(rows,key)
        mixed=[g for g in groups if len({r['present'] for r in g})==2]
        out[k+'_types']=len(groups)
        out[k+'_repeat']=sum(len(g)>1 for g in groups)
        out[k+'_mixed']=len(mixed)
        out[k+'_sites']=sum(map(len,mixed))
    votes=Counter()
    for g in group(rows,lambda r:(r['scan'],r['keys']['right'])):
        for a,b in product([r for r in g if r['left_end']=='G75'],[r for r in g if r['left_end']!='G75']):
            votes[a['present']-b['present']]+=1
    return dict(**out,g75_wins=votes[1],g75_losses=votes[-1],ties=votes[0])


def exchanges(rows,match):
    def key(r):
        x=r['keys']
        return (r['scan'],x['near'],len(x['left']),len(x['right']),x.get(match))
    matches=[]
    for g in group(rows,key):
        for a,b in product([r for r in g if r['present']],[r for r in g if not r['present']]):
            votes={}
            for k in MODELS:
                u,v=a['rates'][k],b['rates'][k]
                votes[k]=1 if u>v else 0 if u<v else .5
            matches.append(dict(scan=a['scan'],with_ink=a['cut'],without_ink=b['cut'],**votes))
    return matches


def main():
    raw,rows=select()
    write(OUT/'intervals.tsv',raw)
    assert len({(r['scan'],r['cut']) for r in rows})==len(rows)
    scored=[]
    for f in [1,2,3,4,5,6,0]:
        scored.extend(score([r for r in rows if r['fold'] not in {0,f}],[r for r in rows if r['fold']==f]))
    # Retain exact counterexamples for checking the predictions against the scans.
    reversals = []
    for g in group(scored,lambda r:(r['scan'],r['keys']['left'],r['keys']['right'])):
        if len({r['present'] for r in g})<2:continue
        for r in g:
            reversals.append(dict(pair=g[0]['cut'],**{k:r[k] for k in
                'scan fold folio line first cut start last left_end present xyxy file yale'.split()}))
    write(OUT/'reversals.tsv',reversals)
    controls,stats,metrics,pairs=[],[],[],[]
    for name,F in [('development',range(1,7)),('reserve',[0])]+[(str(i),[i]) for i in range(1,7)]:
        widths=Counter(r['wide'] for r in raw if r['fold'] in F)
        controls.append(dict(sample=name,**{k:widths[k] for k in ['before','after','both','neither']}))
        for sub in ('all','G3'):
            subset=[r for r in scored if r['fold'] in F and (sub=='all' or r['second']==sub)]
            stats.append(dict(sample=name,opening=sub,n=len(subset),present=sum(r['present'] for r in subset),**describe(subset)))
            for pool in ('all','both'):
                part=[r for r in subset if pool=='all' or (r['both']['left'] and r['both']['right'])]
                if not part:continue
                results={}
                for match in ['length','left','right']:
                    tests=exchanges(part,match)
                    if sub==pool=='all' and name in ('development','reserve'):
                        pairs.extend(dict(sample=name,fixed=match,**r) for r in tests)
                    scans=group(tests,lambda r:r['scan'])
                    for k in MODELS:
                        val=mean(mean(r[k] for r in g) for g in scans) if scans else None
                        results.setdefault(k,{}).update({match+'_pairs':len(tests),match+'_scans':len(scans),
                            match+'_ties':sum(r[k]==.5 for r in tests),match+'_rank':round(val,5) if scans else ''})
                for k,extra in results.items():
                    loss=mean(-log2(r['rates'][k] if r['present'] else 1-r['rates'][k]) for r in part)
                    metrics.append(dict(sample=name,opening=sub,pool=pool,model=k,n=len(part),
                                        seen=sum(r['hits'][k]>0 for r in part),bits=round(loss,6),**extra))
    write(OUT/'summary.tsv',stats)
    write(OUT/'spacing.tsv',controls)
    write(OUT/'scores.tsv',metrics)
    write(OUT/'exchanges.tsv',pairs)
    write(OUT/'sites.tsv',[{**{k:v for k,v in r.items() if k not in ('keys','rates','hits','both')},
        **{k:round(p,6) for k,p in r['rates'].items()},
        **{k+'_both':int(r['both'][k]) for k in ['left','right']}} for r in scored])


if __name__=='__main__':main()
