"""Run from analysis/reading-book with python3 -B -m evidence.pairedges.count."""
from collections import Counter, defaultdict
from itertools import groupby, pairwise
from pathlib import Path
from evidence.model import book, rows, RESERVE, PARTS, distance, table, write

OUT = Path(__file__).resolve().parent
omit = PARTS | {129,130}
prior = {int(row['scan']) for row in table(OUT.parent/'distances/series-results.tsv')}
photos = {int(row['scan']):row for row in table(OUT.parent/'coverage.tsv')}
rs = rows([p for p in book() if p['scan'] not in omit])
label_scans = {s for s,rr in rs.items() if any(r.kind=='label' for r in rr)}
fresh = (RESERVE & rs.keys()) - prior - label_scans
G,P = (64,), (75,)
pair = G,P

def kind(ab):
    if ab==pair: return 'target'
    if ab==(P,G): return 'reverse'
    if ab[1]==P: return 'other75'
    return ''

def detail(row, ss, gaps):
    box = [fn(a.box[i] for a in ss) for i,fn in enumerate((min,min,max,max))]
    photo = photos[row.s]
    aliases = [f'{a.ink}={",".join(map(str,a.ms[0][6]))}' for a in ss if len(a.ms[0])>6]
    parts = [f'{a.ink}={",".join(str(m[3]) for m in a.ms)}' for a in ss if any(m[3] for m in a.ms)]
    return dict(scan=row.s,folio=photo['folio'],row=row.n,
                inks=' '.join(str(a.ink) for a in ss),box=' '.join(map(str,box)),
                gaps=' '.join(map(str,gaps)),
                tags=' '.join('/'.join(str(m[2] or '-') for m in a.ms) for a in ss),
                aliases=' '.join(aliases),parts=' '.join(parts),
                file=OUT.parents[3]/photo['photograph'],yale=photo['yale'])

def sets(s,k):
    yield 'reserve' if s in RESERVE else 'development'
    if k=='line' and s in fresh: yield 'restricted'

def pos(i,n):
    if n==2: return 'whole'
    if i==0: return 'first'
    if i==n-2: return 'last'
    return 'internal'

def state(x):
    return 'C' if -25<=x<=6 else 'W' if 20<=x<=150 else '?'

def bounds(ss,gaps,h):
    cuts = [i for i,g in enumerate(gaps) if h<=g<=150]
    for i,j in pairwise(cuts):
        if all(a.codes for a in ss[i:j+2]) and all(-25<=g<h for g in gaps[i+1:j]):
            yield ss[i+1:j+1],gaps[i:j+1]

def count_group(r,ss,gaps,threshold):
    seq = tuple(a.codes for a in ss)
    if not all(seq): return
    samples = list(sets(r.s,r.kind))
    for sample in samples:
        totals[sample,threshold] += 1
        if threshold=="label": lengths[sample][len(seq)] += 1
    if r.kind=='label' and r.s not in RESERVE and len(seq)>=4 and seq[-1]==P:
        seeds[seq[:-2]][kind(seq[-2:])].append(ss[0].ink)
    if r.kind=='line' and r.s in RESERVE:
        reserve[threshold].append((seq,r,ss,gaps))
    for i,ab in enumerate(pairwise(seq)):
        k = kind(ab)
        if not k: continue
        p = pos(i,len(seq))
        for sample in samples:
            key = sample,threshold,k
            counts[key][p]+=1
            byscan[key].add(r.s)
            if p=='last': lefts[key].add(seq[:i])
        if (threshold in ('label',20) and k=='target') or (threshold=='label' and seq[-1]==P and i==len(seq)-2):
            cases.append(dict(sample=samples[0],restricted=int('restricted' in samples),
                              kind=k,setting=threshold,position=p,pair_start=ss[i].ink,
                              **detail(r,ss,gaps)))

seeds = defaultdict(lambda:defaultdict(list))
counts,patterns = defaultdict(Counter),defaultdict(Counter)
byscan,lefts = defaultdict(set),defaultdict(set)
totals,reserve = Counter(),defaultdict(list)
windows,cases = [],[]
strata = defaultdict(lambda:defaultdict(lambda:defaultdict(Counter)))
lengths = defaultdict(Counter)
for s,rr in rs.items():
    for r in rr:
        if r.kind=='label':
            count_group(r,r.sites,[distance(x,y,'label') for x,y in pairwise(r.sites)],'label')
        elif r.kind=='line':
            for _,slice_ in groupby(r.sites,key=lambda a:a.seg):
                ss = list(slice_)
                gaps = [distance(x,y,'line') for x,y in pairwise(ss)]
                for h in (20,12,24):
                    for grp,gg in bounds(ss,gaps,h): count_group(r,grp,gg,h)
                for i in range(1,len(ss)-2):
                    a,b,c,d = ss[i-1:i+3]
                    if not all(x.codes for x in (a,b,c,d)): continue
                    k = kind((b.codes,c.codes))
                    if not k: continue
                    gg = gaps[i-1:i+2]
                    code = ''.join(map(state,gg))
                    samples = list(sets(s,r.kind))
                    for sample in samples: patterns[sample,k][code]+=1
                    if code[1]=='C' and c.codes==P:
                        for sample in samples:
                            for test,context in [('next',(s,d.codes)),('both',(s,d.codes,a.codes))]:
                                strata[sample,test][context][k][code[2]]+=1
                    if k=='target':
                        windows.append(dict(sample=samples[0],restricted=int(s in fresh),pattern=code,
                                            pair_start=b.ink,**detail(r,[a,b,c,d],gg)))
reports = []
for key,c in counts.items():
    sample,h,k = key
    reports.append(dict(sample=sample,setting=h,pair=k,groups=totals[sample,h],hits=c.total(),
                        scans=len(byscan[key]),whole=c['whole'],first=c['first'],last=c['last'],
                        internal=c['internal'],distinct_lefts_last=len(lefts[key])))
write(OUT/'positions.tsv',reports)
write(OUT/'cases.tsv',cases)
write(OUT/'windows.tsv',windows)
write(OUT/'patterns.tsv',[dict(sample=sample,pair=k,total=c.total(),
                               **{code:c[code] for code in sorted(set().union(*patterns.values()))})
                          for (sample,k),c in patterns.items()])

def outcome(tail):
    if not tail: return 'bare'
    if tail==(P,): return 'G75'
    if tail==pair: return 'pair'
    if tail[:2]==pair: return 'pair_continued'
    return 'other'

def idstring(source):
    return ' '.join(map(str,source))

summary, hits = [],[]
for h,targets in reserve.items():
    for sample in ('reserve','restricted'):
        tests = defaultdict(Counter)
        families = defaultdict(list)
        for stem,src in seeds.items():
            label = 'shared' if len(src)>1 else next(iter(src))
            for seq,r,ss,gaps in targets:
                if sample=='restricted' and r.s not in fresh: continue
                if seq[:len(stem)]!=stem: continue
                result = outcome(seq[len(stem):])
                tests[stem][result]+=1
                if sample=='reserve' and h==20:
                    hits.append(dict(restricted=int(r.s in fresh),source=label,
                                     target_source=idstring(src.get('target',[])),
                                     other_source=idstring(src.get('other75',[])),
                                     n=len(stem),outcome=result,**detail(r,ss,gaps)))
            families[label].append(stem)
        for match in ('none','last2_length'):
            def key(t): return (len(t),t[-2:])
            matched = {key(t) for t in families['target'] if tests[t]} & {key(t) for t in families['other75'] if tests[t]}
            for label,stems in families.items():
                if match!='none' and label=='shared': continue
                subset = [t for t in stems if match=='none' or key(t) in matched]
                c = sum((tests[t] for t in subset),Counter())
                summary.append(dict(sample=sample,cut=h,match=match,source=label,
                                    classes=len({key(t) for t in subset}),stems=len(subset),
                                    seen=sum(bool(tests[t]) for t in subset),
                                    seen_pair=sum(bool(tests[t]['pair']) for t in subset),
                                    seen_bare=sum(bool(tests[t]['bare']) for t in subset),
                                    seen_both=sum(bool(tests[t]['pair'] and tests[t]['bare']) for t in subset),
                                    seen_rival=sum(bool(tests[t]['pair'] and (tests[t]['G75'] or tests[t]['other'])) for t in subset),
                                    hits=c.total(),pair=c['pair'],bare=c['bare'],G75=c['G75'],
                                    continued=c['pair_continued'],other=c['other']))
write(OUT/'transfer.tsv',summary)
write(OUT/'hits.tsv',hits)
print('Restricted scans',sorted(fresh))
print('Omitted reserve scans',sorted(RESERVE-fresh))

write(OUT/'lengths.tsv',[dict(sample=k,length=n,rows=count) for k,c in lengths.items() for n,count in sorted(c.items())])
comparisons = []
for (sample,test),cells in strata.items():
    weight, target, control = 0,0,0
    by_scan = Counter()
    nt,nc,nkeys = 0,0,0
    for context,count in cells.items():
        a,b = count['target'],count['other75']
        x,y = a.total(),b.total()
        if not x or not y: continue
        nt+=x
        nc+=y
        nkeys+=1
        w = x*y/(x+y)
        weight+=w
        target+=w*a['W']/x
        control+=w*b['W']/y
        by_scan[context[0]]+=w*(a['W']/x-b['W']/y)
    comparisons.append(dict(sample=sample,match=test,classes=nkeys,target_n=nt,other_n=nc,
                            target_pct=round(100*target/weight,2),other_pct=round(100*control/weight,2),
                            difference_pp=round(100*(target-control)/weight,2),
                            scans=len(by_scan),positive=sum(v>1e-10 for v in by_scan.values()),
                            negative=sum(v< -1e-10 for v in by_scan.values())))
write(OUT/'controls.tsv',comparisons)
