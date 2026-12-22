"""Fixed sign predictions for the zodiac. Python 3, from any working directory."""
import csv
import hashlib
from collections import defaultdict, Counter
from itertools import permutations, product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
CUR = A/'dictionary/10-review/visual/symbols/current'
sys.dont_write_bytecode = True
sys.path.insert(0,str(A/'shelf-study'))
from corpus import load, ok, bbox, read, table, slug, sha, raw

order = 'Pisces Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius'.split()
train = frozenset(order[:6])
def names(ss):
    return ' '.join(n for n in order if n in ss)
assert sha(HERE/'predictions.md') == (HERE/'predictions.sha256').read_text().split()[0]
spec = {}
for line in (HERE/'predictions.md').read_text().splitlines():
    if line.startswith('| ') and not line.startswith('| Expression'):
        name, first, last = map(str.strip, line[1:-1].split('|'))
        a,b = frozenset(first.split()),frozenset(last.split())
        assert a<=train and b<=set(order)-train
        spec[name] = (a,b)
assert len(spec)==17

def shifts():
    for doubles, singles, later in product(permutations(order[1:3]),permutations(order[:1]+order[3:6]),permutations(order[6:])):
        yield dict(zip(order,singles[:1]+doubles+singles[1:]+later))

def load_rings():
    # Earlier work supplies panel names only. Re-read all values from the shared book.
    mapping={int(d['run']):d for d in read(A/'grounding/centres/rings.tsv')}
    words={int(d['word']):d for d in read(CUR/'words.tsv') if int(d['word']) in mapping}
    with (CUR/'locations.tsv').open() as f:
        loc=defaultdict(list)
        for d in csv.DictReader(f,delimiter='\t'):
            if int(d['word']) in mapping:loc[int(d['ink'])].append(d)
    held={int(d['ink']) for d in read(CUR/'held.tsv')}
    key={d['code'] for d in read(CUR/'key.tsv')}
    book=[r for r in load(True) if r.k=='ring' and 127<=r.s<=134]
    assert set(mapping)=={w for r in book for w in r.groups.values()}==set(words)
    assert len(book)==36
    for r in book:
        d=mapping[next(iter(r.groups.values()))]
        r.sign=d['sign']
        r.panel=d['folio']
        r.band=int(d['band'])
        r.ids=[0]*len(r.m)
        for (i,j),w in r.groups.items():
            assert mapping[w]['folio']==r.panel
            r.ids[i:j]=[w]*(j-i)
        for ink,g,v,part,tent,b,*extra in r.m:
            assert g=='?' or g in key
            assert ink in loc
            if ink in held: assert g=='?'
    return book,words,loc

def windows(r,ns):
    n=len(r.m)
    for count in ns:
        for i in range(n-count+1):
            j=i+count
            if i and r.m[i-1][0]==r.m[i][0]:continue
            if j<n and r.m[j-1][0]==r.m[j][0]:continue
            yield i,j

def collect(rings,words,ns):
    occ={k:defaultdict(list) for k in ('whole','both_clear','window','unspaced')}
    for r in rings:
        for (i,j),wid in r.groups.items():
            if j-i<2 or not ok(r,i,j):continue
            key=r.strict[i:j]
            occ['whole'][key].append((r,i,j))
            if words[wid]['before']==words[wid]['after']=='clear':
                occ['both_clear'][key].append((r,i,j))
        for i,j in windows(r,ns):
            if not ok(r,i,j):continue
            k=r.strict[i:j]
            occ['unspaced'][k].append((r,i,j))
            if 3<=j-i<=6:occ['window'][k].append((r,i,j))
    return occ

def evidence(rec,words,loc):
    r,i,j=rec
    parts=r.m[i:j]
    ids=[m[0] for m in parts]
    ww=list(dict.fromkeys(r.ids[i:j]))
    angles=[words[w]['rotation'] for w in ww]
    aliases={d['aliases'] for ink in ids for d in loc[ink] if d['aliases']}
    return dict(codes=slug(r.strict[i:j]),sign=r.sign,folio='f'+r.panel,scan=r.s,band=r.band,
                row=r.n,offset=i,ink=' '.join(f'{m[0]}.{m[3]}' for m in parts),aliases=' '.join(sorted(aliases)),
                box=','.join(map(str,bbox(parts))),runs=' '.join(map(str,ww)),rotation=' '.join(angles),
                before=words[ww[0]]['before'] if not i or r.ids[i-1]!=ww[0] else 'internal',
                after=words[ww[-1]]['after'] if j==len(r.m) or r.ids[j]!=ww[-1] else 'internal',
                unit='run' if (i,j) in r.groups else 'part' if len(ww)==1 else 'across',
                trial=int((i,j) in r.trial),book=f'../../parallel/index.html#{r.s}/0/{ids[0]}')

def compare(occ):
    rows=[];summary=[];null=[];chosen=set()
    signs={k:{t:frozenset(r.sign for r,i,j in rr) for t,rr in d.items()} for k,d in occ.items()}
    for mode in ('whole','window','both_clear'):
        bysign=signs[mode]
        histogram=Counter(bysign.values())
        for label,(fit,hold) in spec.items():
            candidates = sorted(t for t,x in bysign.items() if x & train==fit)
            for t in candidates:
                hits=bysign[t]
                chosen.add(t)
                rows.append(dict(mode=mode,reading=label,codes=slug(t),expected=names(hold),
                    fit=names(fit),found=names(hits-train),miss=names(hold-hits),extra=names(hits-(fit|hold)),
                    correct=int(hits==fit|hold),whole=names(signs['whole'].get(t,())),clear=names(signs['both_clear'].get(t,())),
                    unspaced=names(signs['unspaced'][t])))
            summary.append(dict(mode=mode,reading=label,fit=names(fit),reserve=names(hold),eligible=len(candidates),
                 exact=histogram[fit|hold],clear=sum(signs['both_clear'].get(t)==fit|hold for t in candidates),
                 insensitive=sum(signs['unspaced'].get(t)==fit|hold and signs['whole'].get(t)==fit|hold for t in candidates)))
        def score(sub):
            return sum(histogram[frozenset(sub[s] for s in a|b)]>0 for a,b in spec.values())
        observed=score(dict(zip(order,order)))
        counts=Counter(score(s) for s in shifts())
        n=counts.total()
        assert n==1152
        tail=sum(c for k,c in counts.items() if k>=observed)
        for k,v in sorted(counts.items()):
            null.append(dict(mode=mode,solved=k,permutations=v,total=n,observed=observed,at_least_observed=tail,
                    adjusted_descriptive=min(1.,2*tail/n) if mode!='both_clear' else 'sensitivity'))
    table(HERE/'candidates.tsv',rows)
    table(HERE/'summary.tsv',summary)
    table(HERE/'null.tsv',null)
    return chosen

def sources():
    out=[]
    for d in read(A.parent/'index.csv',','):
        if 127<=int(d['order'])<=134:
            out.append(dict(path='../../../'+d['file'],source=d['yale_original_url'],institution='Yale University Library',
                    version=d['image_id'],retrieval='unknown',sha256=d['sha256']))
    base=A/'sky/aldebaran-medieval/calendar'
    for d in read(base/'sources.csv',','):
        if d['local_path'] in ('originals/harley-text.html','originals/harley/1v.jpg','originals/harley/11v.jpg'):
            out.append(dict(path='../../sky/aldebaran-medieval/calendar/'+d['local_path'],source=d['original_url'],
                  institution=d['author_or_institution'],version=d['version'],retrieval=d['retrieval_date'],sha256=d['sha256']))
    for d in out: assert sha(HERE/d['path'])==d['sha256']
    table(HERE/'sources.tsv',out)

if __name__=='__main__':
    book,words,loc=load_rings()
    lengths={j-i for r in book for i,j in r.groups if j-i>=2}
    occ=collect(book,words,lengths|set(range(3,7)))
    chosen=compare(occ)
    table(HERE/'locations.tsv',(evidence(x,words,loc) for k in sorted(chosen) for x in occ['unspaced'][k]))
    print('rings',len(book),'runs',len(words),'eligible unique forms and occurrences',
          {k:(len(d),sum(map(len,d.values()))) for k,d in occ.items()})
    sources()
    with (HERE/'inputs.sha256').open('w') as f:
        for p in (raw,CUR/'key.tsv',CUR/'held.tsv',CUR/'locations.tsv',CUR/'words.tsv',A/'grounding/centres/rings.tsv'):
            f.write(sha(p)+'  ../../'+str(p.relative_to(A))+'\n')
