"""One fixed contrast. Run with --select first and no option to assess it."""
import csv
import hashlib
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parents[3]
analysis = repo / 'analysis'
trans = analysis / 'translation'
sys.path.insert(0, str(trans))
from corpus import pages, rows, units, seq, addr, boxes, VIS


def save(name, table):
    with (here/name).open("w") as out:
        w = csv.DictWriter(out, table[0].keys(), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(table)


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


readers = [trans/r/'colours.tsv' for r in ('flowers', 'petals')]
labels = [{r['id']: r for r in rows(path)} for path in readers]
register = analysis / 'herbal-index/voynich.tsv'
drawings = [r for r in rows(register) if r['id'].startswith('H')]
by_face = defaultdict(list)
for d in drawings:
    by_face[d['folio']].append(d)
blue, roster, fit, test = {}, {}, {0: [], 1: []}, {}
for folio, ds in by_face.items():
    if len(ds) != 1 or not re.fullmatch(r'f[0-9]+[rv]', folio):
        continue
    h = ds[0]['id']
    a, b = [v[h]['blue'] for v in labels]
    if a == b and a in ('yes', 'no'):
        blue[folio] = int(a == 'yes')
for recto in blue:
    verso = recto[:-1] + 'v'
    if not recto.endswith('r') or verso not in blue:
        continue
    n = int(recto[1:-1])
    if blue[recto] == blue[verso]:
        fit[blue[recto]].append((recto, verso))
        role = 'fit'
    else:
        test[n] = (recto, verso)
        role = 'check'
    roster[recto] = roster[verso] = role
print('fit leaves by blue', {k: len(v) for k,v in fit.items()}, 'held leaves', len(test))

pp = pages()
# Validate complete run affiliations against the current visual book.
word = {int(r['word']): r for r in rows(VIS/'words.tsv')}
runs, stable, counts, lengths = {}, {}, {}, {}
for f, role in roster.items():
    if role != 'fit' and '--select' in sys.argv:
        continue
    ll = [ln for ln in pp[int(by_face[f][0]['scan'])] if ln and ln[0].kind == 'line']
    raw = list(units(ll))
    assert all(len({m.word for m in u}) == 1 and u[0].before and u[-1].after for u in raw)
    assert all(word[u[0].word]['rotation'] == '0' for u in raw)
    lengths[f] = len(raw)
    if not raw:
        print("No main lines", f, by_face[f][0]["scan"])
    runs[f] = [u for u in raw if len(u) >= 2 and all(m.certain for m in u)]
    stable[f] = {addr(u) for u in units(ll, 'trial')}
    counts[f] = Counter(map(seq, runs[f]))


def select():
    eligible = Counter()
    for pairs in fit.values():
        for r,v in pairs:
            eligible.update(set(counts[r]) | set(counts[v]))
    scores = []
    for form, n in eligible.items():
        if n < 4:
            continue
        def means(x):
            return [(counts[r][form]/lengths[r] + counts[v][form]/lengths[v])/2
                    for r,v in fit[x]]
        pos, neg = means(1), means(0)
        a,b = map(statistics.mean,(pos,neg))
        se = math.sqrt(sum(statistics.variance(t)/len(t) for t in (pos,neg)))
        if a != b and se:
            scores.append(((a-b)/se, n, form, a, b))
    print(len(scores), 'ranked forms')
    winners = [min(scores, key=lambda x:(-sign*x[0], -x[1], x[2])) for sign in (1,-1)]
    table = [dict(direction=d, form=' '.join(s[2]), leaves=s[1], blue=s[3],
                  other=s[4], difference_over_se=s[0]) for d,s in zip(('blue','other'),winners)]
    if '--select' in sys.argv:
        save('choice.tsv', table)
        print(table)
        return
    assert list(rows(here/'choice.tsv')) == [{k:str(v) for k,v in r.items()} for r in table]
    return [s[2] for s in winners]


def score(chosen):
    evidence, obs, evaluated, summary = [], [], [], []
    sources = {r['file']:r for r in rows(analysis/'dictionary/10-review/corpus/sources.csv')}
    rates = {}
    archived = {r['path']:r['archive'] for r in rows(repo/'archive-index.tsv')}
    for f,role in roster.items():
        d = by_face[f][0]
        h = d['id']
        source = sources[d['image']]
        assert source['sha256'] == d['sha256'] and source['yale_original_url'] == d['url']
        view = analysis / 'dictionary/10-review/corpus/overview' / f"{int(d['scan']):03d}.jpg"
        assert view.is_file()
        if f in ('f31v','f34r','f34v','f46r'):
            assert digest(repo/d['image']) == d['sha256']
        hist = Counter()
        for u in runs[f]:
            if seq(u) not in chosen:
                continue
            key = ('blue','other')[chosen.index(seq(u))]
            both = addr(u) in stable[f]
            hist[key] += 1
            if both:
                hist[key+'_stable'] += 1
            w = word[u[0].word]
            evidence.append(dict(folio=f, drawing=h, scan=d['scan'], role=role, kind=key,
                word=w['word'], line=u[0].line, inks=addr(u), aliases=' '.join(
                    f"{m.ink}={alias}" for m in u for alias in m.aliases), box=boxes(u),
                left=w['before'], right=w['after'], both_divisions=int(both)))
        a,b,x,y = [hist[k] for k in ('blue','other','blue_stable','other_stable')]
        if lengths[f] == 0:
            rates[f] = {}
        else:
            rates[f] = dict(primary=Fraction(a-b,lengths[f]), trial=Fraction(x-y,lengths[f]),
                        blue_only=Fraction(a,lengths[f]), other_only=Fraction(-b,lengths[f]), length=lengths[f])
        obs.append(dict(folio=f, drawing=h, role=role, painted_blue=blue[f], length=lengths[f],
            blue_hits=a, other_hits=b, blue_stable=x, other_stable=y,
            first_reader=labels[0][h]['note'], second_reader=labels[1][h]['note'],
            file=d['image'], original=d['url'], sha256=source['sha256'],
            institution=source['institution'], retrieved=source['retrieved'],
            archive=archived.get(d['image'], ''), overview=view.relative_to(repo),
            overview_sha256=digest(view)))
    save('faces.tsv',obs)
    save('locations.tsv', evidence)
    keys = ('primary','trial','blue_only','other_only','length')
    for n,(r,v) in test.items():
        answers = dict.fromkeys(keys, '-')
        if lengths[r] and lengths[v]:
            answers = {k: r if x > rates[v][k] else v if x < rates[v][k] else '-'
                       for k,x in rates[r].items()}
        evaluated.append(dict(leaf=n, painted_blue=r if blue[r] else v, **answers))
    save('paired.tsv',evaluated)
    for k in keys:
        c = Counter('abstain' if row[k]=='-' else 'correct' if row[k]==row['painted_blue'] else 'wrong' for row in evaluated)
        n,w = c['correct']+c['wrong'],c['correct']
        tail = sum(math.comb(n,j) for j in range(w,n+1))/2**n
        summary.append(dict(rule=k,correct=w,wrong=c['wrong'],abstain=c['abstain'],one_sided=tail))
    save('outcomes.tsv', summary)
    for row in summary:
        print(row)
    inputs = readers + [register, trans/'corpus.py', analysis/'reading-book/readings.js',
        analysis/'parallel/inventory.cjs', analysis/'dictionary/10-review/corpus/sources.csv',
        VIS/'locations.tsv', VIS/'words.tsv', VIS/'key.tsv', VIS/'held.tsv', here/'plan.md', here/'choice.tsv']
    save('inputs.tsv', [dict(path=p.relative_to(repo), sha256=digest(p)) for p in inputs])


choices = select()
if choices:
    score(choices)
