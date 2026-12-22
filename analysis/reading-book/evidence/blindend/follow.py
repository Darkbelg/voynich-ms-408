"""Descriptive follow-up. Run predict.py first to recheck the book edition."""
from collections import defaultdict, Counter
from predict import HERE, Word, words, prepare, fit, addr, model, edition

pages = edition()
rs = model.rows(pages)
counts, targets = prepare(pages, rs, 'trial')
fits = {f:fit(counts,f) for f in range(7)}
summary = defaultdict(Counter)
for scan,tt in targets.items():
    f = model.fold(scan)
    train = fits[f][0]
    for t in tt:
        c = summary['dev' if f else 'reserve','stop' if t.stop else 'wrap']
        c['eligible'] += 1
        c['opening_available'] += t.first is not None
        c['opening_correct'] += bool(t.first and t.first.key==t.word.key)
        choices = [w.key for w in reversed(t.earlier) if len(w.key)>=3]
        c['any_correct'] += t.word.key in choices
        if choices:
            local = Counter(choices)
            c['has_choice'] += 1
            c['earlier_frequency'] += max(choices,key=local.__getitem__)==t.word.key
            c['training_frequency'] += max(choices,key=train.__getitem__)==t.word.key
model.write(HERE/'supply.tsv',[dict(sample=a,role=b,**c) for (a,b),c in summary.items()])

reference, = [t.word for t in targets[192] if t.n==44]
tags = lambda w: tuple(tuple(m[2] for m in p.ms) for p in w.sites)
witnesses = []
for s,rr in rs.items():
    if s in model.PARTS|{129,130}:
        continue
    page = pages[s-1]
    for r in rr:
        if r.kind!='line' or r.bad:
            continue
        for w in words(r,page['evidence'],'trial'):
            if not w.firm or w.key!=reference.key:
                continue
            end = w.sites[-1] is r.sites[-1]
            role = ('stop' if r.end else 'wrap') if model.trans(r) else 'unknown'
            left = r.sites.index(w.sites[0])
            right = left+len(w.key)
            witnesses.append(dict(scan=s,folio=page['label'],row=r.n,site=addr(w),
                    role=role if end else 'interior',tags=int(tags(reference)==tags(w)),
                    before=w.sites[0].box[0]-r.sites[left-1].box[2] if left else '',
                    after=r.sites[right].box[0]-w.sites[-1].box[2] if not end else '',
                    image=str(HERE.parents[3]/page['source']),yale=page['yale']))
model.write(HERE/'copies.tsv',witnesses)

refrow = next(r for r in rs[192] if r.n==44)
def token(p):
    return p.codes,tuple(m[2] for m in p.ms)
match = [token(p) for p in refrow.sites]
assert match[-6:]==match[-12:-6]
doubles = []
for s,rr in rs.items():
    if s in model.PARTS|{129,130}:
        continue
    page = pages[s-1]
    ev = page['evidence']
    for r in rr:
        if r.kind!='line' or r.bad:
            continue
        row = r.sites
        keys = [token(p) for p in row]
        for j in range(12,len(row)+1):
            if keys[j-12:j]!=match[-12:] or row[j-12].seg!=row[j-1].seg:
                continue
            k=12
            while (k<min(j,len(match)) and row[j-k-1].seg==row[j-1].seg and
                   refrow.sites[-k-1].seg==refrow.sites[-1].seg and
                   keys[j-k-1]==match[-k-1] and row[j-k-1].codes):
                k+=1
            def gap(i):
                if i==0 or i==len(row) or row[i-1].seg!=row[i].seg:
                    return ''
                return row[i].box[0]-row[i-1].box[2]
            cuts = [i+1 for i,p in enumerate(row[j-12:j-1]) if ev[p.idx][0]=='space']
            doubles.append(dict(scan=s,folio=page['label'],row=r.n,
                      twelve=addr(Word(row[j-12:j],(),True)),n=k,
                      extended=addr(Word(row[j-k:j],(),True)),before=gap(j-12),
                      center=gap(j-6),after=gap(j),cuts=' '.join(map(str,cuts)),
                      following=ev[row[j-1].idx][0],image=str(HERE.parents[3]/page['source']),
                      yale=page['yale']))
model.write(HERE/'doubles.tsv',doubles)
