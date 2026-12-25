"""Look up paired endings using the current book. No photographs are classified here."""
import sys
import hashlib
from pathlib import Path
from collections import Counter
from itertools import product

D = Path(__file__).resolve().parent
A = D.parents[2]
sys.path.insert(0, str(A/'translation'))
import corpus as c

opening = ('G87','G3','G296','G296')
endings = {('G87','G63'):'hook', ('G75',):'curl', ('G87','G54'):'cross', ('G64','G75'):'lobes'}
exclude = {149,177,181,199,96,178}
words = {int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
captions = {int(r['run']) for r in c.rows(A/'translation/outlets/captions.tsv')}
captions.update(int(z) for r in c.rows(A/'translation/labels/queries.tsv') for z in r['words'].split())
book = c.pages()
loc = {int(r['ink']):r for r in c.rows(c.VIS/'locations.tsv') if r['code']=='G3'}
held = {int(r['ink']) for r in c.rows(c.VIS/'held.tsv')}
def collect(mode):
    rows = []
    for s,ll in book.items():
        for line in ll:
            if not line or line[0].kind!='line':
                continue
            prose = int(not any(m.word in captions for m in line))
            for u in c.units([line],mode):
                q = c.seq(u,False)
                if q[:4]!=opening or not all(m.certain for m in u):
                    continue
                m = u[1]
                pos = loc[m.ink]
                assert not any(v.ink in held for v in u)
                w = words[u[0].word]
                before,after = w['before'],words[u[-1].word]['after']
                rows.append(dict(scan=s,folio=w['folio'],panel=pos['panels'],row=m.line,
                    prose=prose,ending=endings.get(q[4:],'other'),shaft=m.ink,tip=m.strict,
                    note=pos['note'],shaft_box=c.boxes([m]),ink=c.addr(u),box=c.boxes(u),
                    before=before,after=after,firm=int('possible' not in (before,after)),
                    details=' '.join(c.seq(u)),aliases='|'.join(' '.join(map(str,v.aliases)) for v in u)))
    return rows

def compare(rows,kind='hook'):
    for a,b in product([a for a in rows if a['ending']==kind],[b for b in rows if b['ending']=='curl']):
        if a['scan']!=b['scan'] or a['row']==b['row']:
            continue
        yield dict(scan=a['scan'],long_shaft=a['shaft'],short_shaft=b['shaft'],
            rows_apart=abs(a['row']-b['row']),long_firm=a['firm'],short_firm=b['firm'],
            same_panel=int(a['panel']==b['panel'] and a['panel'].isdigit()),
            both_assigned=int(all(r['tip'] in ('G3a','G3b') for r in (a,b))),
            new=int(a['scan'] not in exclude and all(r['tip']=='G3' and not r['note'] for r in (a,b))))

def matching(pairs):
    # Maximal number of disjoint sites (not independent texts). Each long and short run used once.
    matched = {}
    def place(shaft,tried):
        for p in pairs:
            b = p['short_shaft']
            if p['long_shaft']!=shaft or b in tried:
                continue
            tried.add(b)
            if b not in matched or place(matched[b],tried):
                matched[b] = shaft
                return True
        return False
    for shaft in sorted({p['long_shaft'] for p in pairs}):
        place(shaft,set())
    return len(matched)

allrows = collect('index')
c.save(D/'sites.tsv', allrows)
prose = [r for r in allrows if r['prose']]
pairs = list(compare(prose))
c.save(D/'pairs.tsv',pairs)
selected = []
for s in sorted({p['scan'] for p in pairs if p['new']}):
    selected.append(min((p for p in pairs if p['new'] and p['scan']==s),
        key=lambda p:(-p['short_firm'],-p['long_firm'],p['rows_apart'],p['short_shaft'])))
trial = collect('trial')
trial_ids = {(r['shaft'],r['ending']) for r in trial if r['prose']}
for p in selected:
    p['long_trial'] = int((p['long_shaft'],'hook') in trial_ids)
    p['short_trial'] = int((p['short_shaft'],'curl') in trial_ids)
c.save(D/'selected.tsv',selected)
print(selected)
stats = []
for mode,base in [('index',allrows),('trial',trial)]:
    for sample in ['lines','prose','firm','outside']:
        if sample=='firm' and mode=='trial':
            continue
        data = [r for r in base if (sample=='lines' or r['prose']) and
            (sample!='firm' or r['firm']) and (sample!='outside' or r['scan'] not in exclude)]
        for kind in ['hook','curl','cross','lobes','other']:
            subset = [r for r in data if r['ending']==kind]
            tips = Counter(r['tip'] for r in subset)
            count = dict(mode=mode,sample=sample,ending=kind,runs=len(subset),scans=len({r['scan'] for r in subset}),
                free=tips['G3a'],loop=tips['G3b'],unclear=tips['G3u'],unassigned=tips['G3'])
            if kind not in ['curl','other']:
                matches = list(compare(data,kind))
                count.update(pairs=len(matches),long_sites=len({p['long_shaft'] for p in matches}),
                    short_sites=len({p['short_shaft'] for p in matches}),
                    paired_scans=len({p['scan'] for p in matches}),disjoint=matching(matches),
                    same_panel_scans=len({p['scan'] for p in matches if p['same_panel']}),
                    both_assigned=sum(p['both_assigned'] for p in matches))
            stats.append(count)
c.save(D/'summary.tsv',stats)
# Other starts with the same shafts and two cups, and this start with different cup counts.
controls = []
for ll in book.values():
    for line in ll:
        if not line or line[0].kind!='line' or any(m.word in captions for m in line):
            continue
        for u in c.units([line]):
            if not all(m.certain for m in u):
                continue
            q = c.seq(u,False)
            for ending,name in endings.items():
                if q[-len(ending):]!=ending:
                    continue
                pre = q[:-len(ending)]
                for n in (1,2,3):
                    if pre[-1-n:]!=('G3',)+n*('G296',):
                        continue
                    m = u[len(pre)-1-n]
                    controls.append(dict(scan=m.scan,row=m.line,ending=name,cups=n,
                        ring=int(pre[:-1-n]==('G87',)),shaft=m.ink,tip=m.strict,ink=c.addr(u),box=c.boxes(u),
                        details=' '.join(c.seq(u))))
c.save(D/'controls.tsv',controls)
coverage = []
for n,ring,name in product((1,2,3),(1,0),endings.values()):
    sample = [r for r in controls if (r['cups'],r['ring'],r['ending'])==(n,ring,name)]
    tips = Counter(r['tip'] for r in sample)
    coverage.append(dict(cups=n,ring=ring,ending=name,runs=len(sample),scans=len({r['scan'] for r in sample}),
        free=tips['G3a'],loop=tips['G3b'],unclear=tips['G3u'],unassigned=tips['G3']))
c.save(D/'controls-summary.tsv',coverage)
sources = [r for r in c.rows(A/'dictionary/10-review/corpus/sources.csv') if int(r['order']) in {p['scan'] for p in selected}]
for r in sources:
    with (A.parent/r['file']).open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
c.save(D/'sources.tsv',sources)
