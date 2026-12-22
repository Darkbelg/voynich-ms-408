"""Audit edition 10 boundary packet exposure by physical site, row and page."""
import csv
import hashlib
import itertools
from collections import Counter, defaultdict
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parents[1]))
from evidence.model import book, rows, HERE, RESERVE, PARTS, table, write
from evidence.distances.forward import events, test

ROOT = HERE.parents[2]
BLOCK = PARTS | {129, 130}
# Use only pre-existing studies, including controls and context locations.
FOLDERS = 'arms carry cloze cupend distances isolation pivot pockets restarts tipcheck'.split()
LOCATORS = [p for d in FOLDERS for p in sorted((HERE/d).glob('*/locations.tsv'))]
LOCATORS.append(HERE/'completion/locations.tsv')
BY_PAIR = (sorted((HERE/'challenge').glob('[0-9]*.tsv'))
           + sorted((HERE/'inspection').glob('[0-9].tsv')) + [HERE/'carry/hooks.tsv'])
BY_INK = sorted((HERE/'ink').glob('[0-9]*.tsv'))
REG = ROOT/'analysis/dictionary/10-review/corpus/sources.csv'
with REG.open() as f:
    sources = {int(t['order']):t for t in csv.DictReader(f)}
pages = book()
rs = rows(pages)
catalog = {p['source']:p['scan'] for p in pages}
rows_by_ink = {}
for s, rr in rs.items():
    p = pages[s-1]
    assert p['source'] == sources[s]['file'] and p['yale'] == sources[s]['yale_original_url']
    assert (ROOT/p['source']).stat().st_size == int(sources[s]['bytes'])
    assert sum(len(a.ms) for r in rr for a in r.sites) == len(p['evidence'])
    for r in rr:
        for a in r.sites:
            for ink in {a.ink, *(k for m in a.ms if len(m)>6 for k in m[6])}:
                assert (s,ink) not in rows_by_ink
                rows_by_ink[s,ink] = (r,a.ink)

def locate(s, ink):
    return rows_by_ink[int(s),int(ink)]

def box(sites):
    return ' '.join(str(f(a.box[i] for a in sites)) for i,f in enumerate((min,min,max,max)))

def collect(vals):
    return ' '.join(map(str, sorted(vals)))

manifest, area = [], defaultdict(list)
selected, families, page_families = defaultdict(set), defaultdict(set), defaultdict(set)
for path in LOCATORS + BY_PAIR + BY_INK + [HERE/'pivot/units.tsv']:
    hits, ids = set(), set()
    family = path.relative_to(HERE).parts[0]
    for t in table(path):
        s = int(t['scan']) if 'scan' in t else catalog[t['file']]
        if path.name == 'units.tsv':
            keys = ('first','last','following')
        elif path in BY_PAIR:
            keys = ('left','right')
        elif 'ink' in t:
            keys = ('ink',)
        else:
            keys = ('a','b')
        for k in keys:
            r,ink = locate(s,t[k])
            selected[r].add(ink)
            families[r].add(family)
            page_families[s].add(family)
            hits.add(r)
            ids.add((s,ink))
        if family == 'inspection':
            x,y = int(t['x']),int(t['y'])
            area[s].append((x-340,y-110,x+340,y+110))
    manifest.append(dict(path=path,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                         sites=len(ids),rows=len(hits),scans=collect({r.s for r in hits})))
# Additional narrative reports, and correction log. Keep separate from packet hits.
whole = {int(p.name[1:]) for p in (HERE/'carry').glob('p[0-9]*') if (p/'1.md').exists()}
notes = {(38,5),(38,6),(147,8),(119,2),(119,15)}
reviews = {locate(t['scan'], t['ink'])[0] for t in table(HERE/'review.tsv')}
prior = whole | {s for s,n in notes} | {r.s for r in reviews} | {3,26,203}
free = set(rs) - page_families.keys() - prior
# Counts of numerical exposure. Events reconstruct the existing forward input.
numerical = defaultdict(Counter)
inputs = events(pages,0)
for s,_,_,_,_,_,left,_ in inputs:
    numerical[locate(s,left)[0]]['forward_input'] += 1
one = list(test(inputs,1,0))
for t in one:
    for side in ('close','wide'):
        numerical[locate(t['scan'],t[side])[0]]['matched1'] += 1
for source,key,cols in [('distances/history0.tsv','matched3',('close','wide')),
                        ('distances/cases.tsv','pair_sweep',('left',)),
                        ('conditioned/locations.tsv','conditioned',('ink',)),
                        ('isolation/audit/cuts.tsv','isolation',('ink',))]:
    for t in table(HERE/source):
        for col in cols:
            numerical[locate(t['scan'],t[col])[0]][key] += 1

for t in table(HERE/'distances/forward.tsv'):
    if t['skip']=='0' and t['inside']=='0':
        n = sum(c['matched'+t['history']] for r,c in numerical.items()
                if (r.s in RESERVE)==(t['sample']=='reserve'))
        assert n == 2*int(t['pairs'])

def overlaps(a,b):
    return a[0]<b[2] and a[1]<b[3] and a[2]>b[0] and a[3]>b[1]

def streaks(rr):
    run = []
    for r in rr:
        if run and (run[-1].next is not r or run[-1].end):
            yield run
            run = []
        run.append(r)
    yield run

records, scans, trials, secondary = [], [], [], []
for s,rr in rs.items():
    p = pages[s-1]
    touched = {r for r in rr if r in selected}
    neighbours = {rr[j] for i,r in enumerate(rr) if r in touched for j in (i-1,i+1) if 0<=j<len(rr)}
    near = {r for r in rr if any(overlaps(a.box,b) for a in r.sites for b in area[s])}
    # No exact view extents for context-led studies. Apply a sensitivity buffer
    # around each named location, independently of the exact inspection crops.
    windows = [(a.box[0]-340,a.box[1]-110,a.box[2]+340,a.box[3]+110)
               for r in touched for a in r.sites if a.ink in selected[r]]
    info = {}
    for r in rr:
        extra = (s in whole or r in reviews or (s,r.n) in notes or s in {3,26,203})
        status = ('packet' if r in touched else 'report_screen' if extra else 'crop' if r in near
                  else 'adjacent' if r in neighbours else 'same_scan' if s not in free else 'no_packet')
        nums = numerical[r]
        unusable = r.bad or r.unsure or (r.kind=='line' and r.n in p.get('detachedRows',[]))
        site = r.sites
        unknown = [a.ink for a in site if not a.codes]
        pieces = len(list(itertools.groupby(site,key=lambda a:a.seg)))
        rec = dict(scan=s,folio=p['label'],kind=r.kind,row=r.n,first=site[0].ink,last=site[-1].ink,
                   box=box(site),sites=len(site),segments=pieces,uncertain=collect(unknown),
                   layout_flag=int(unusable),status=status,packet_ids=collect(selected[r]),
                   packets=collect(families[r]),report_screen=int(extra),crop=int(r in near),
                   adjacent=int(r in neighbours),design='reserve' if s in RESERVE else 'dev',
                   overlap_screen=int(s in BLOCK),forward_input=nums['forward_input'],
                   matched1=nums['matched1'],matched3=nums['matched3'],pair_sweep=nums['pair_sweep'],conditioned=nums['conditioned'],
                   isolation=nums['isolation'],
                   buffer=int(any(overlaps(a.box,b) for a in site for b in windows)))
        records.append(rec)
        info[r] = rec
    clean = [r for r in rr if r.kind=='line' and not info[r]['layout_flag'] and
             not info[r]['uncertain'] and info[r]['segments']==1 and len(r.sites)>=8]
    if s in free - BLOCK - {206}:
        for run in streaks(clean):
            if len(run)<3:
                continue
            assert all(a.next is b and not a.end for a,b in itertools.pairwise(run))
            for r in run:
                trials.append(dict(test='straight',**info[r]))
        for r in rr:
            if r.kind in ('label','turned') and len(r.sites)>=3 and not info[r]['layout_flag']:
                trials.append(dict(test='partial' if info[r]['uncertain'] else r.kind,**info[r]))
    if s not in free | BLOCK | {206}:
        for r in rr:
            if (r.kind=='label' and len(r.sites)>=3 and not info[r]['uncertain']
                    and not info[r]['buffer'] and info[r]['status']=='same_scan' and info[r]['segments']==1):
                secondary.append(dict(test='same_scan_label',**info[r]))
    ct = Counter(t['status'] for t in info.values())
    scans.append(dict(scan=s,folio=p['label'],rows=len(rr),sites=sum(len(r.sites) for r in rr),
                      packets=collect(page_families[s]),packet_rows=ct['packet'],
                      report_only=ct['report_screen'],crop_only=ct['crop'],adjacent_only=ct['adjacent'],
                      same_scan=ct['same_scan'],no_packet=ct['no_packet'],overlap_screen=int(s in BLOCK),
                      forward_input=sum(t['forward_input'] for t in info.values()),
                      matched1=sum(t['matched1'] for t in info.values()),
                      matched3=sum(t['matched3'] for t in info.values()),
                      local=ROOT/p['source'],yale=p['yale'],institution=sources[s]['institution'],
                      retrieved=sources[s]['retrieved'],sha256=sources[s]['sha256']))
for s in {t['scan'] for t in trials}:
    src = sources[s]
    with (ROOT/src['file']).open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest() == src['sha256']
for t in trials + secondary:
    p=pages[t['scan']-1]
    t.update(local=ROOT/p['source'],yale=p['yale'])
print('Packet files',len(manifest),'Scans',sum(bool(s['packets']) for s in scans),'Rows',sum(bool(t['packets']) for t in records),'Sites',sum(map(len,selected.values())))
print('By row',Counter(t['status'] for t in records))
print('No packet or report',sorted(free))
for k,group in itertools.groupby(trials,key=lambda t:t['scan']):
    entries=list(group)
    print(k,[(t['test'],t['row']) for t in entries],sum(t['sites'] for t in entries))
for kind in ['straight','label','turned','partial']:
    group=[t for t in trials if t['test']==kind]
    print(kind,len(group),sum(t['sites'] for t in group),sum(t['forward_input'] for t in group),sum(t['matched1'] for t in group),sum(t['matched3'] for t in group))
assert len(records)==sum(int(t['rows']) for t in table(HERE.parent/'layout/coverage.tsv'))
assert len(scans)==204 and len(manifest)==145
assert sum(len(v) for v in selected.values())==7200
assert sum(t['test']=='straight' for t in trials)==29
write(OUT/'packets.tsv',manifest)
write(OUT/'rows.tsv',records)
write(OUT/'scans.tsv',scans)
write(OUT/'passages.tsv',trials)
write(OUT/'secondary.tsv',secondary)
