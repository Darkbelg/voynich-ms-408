"""Look up all 581 family-level groups without selecting for the destination."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import permutations, product, combinations
import csv, hashlib, io, subprocess

HERE = Path(__file__).resolve().parent
A = HERE.parents[2]
S = A / 'rescan/shared'
D = A / 'dictionary/10-review/visual/symbols/current'
T = A / 'translation'
inputs = set()


def read(path):
    inputs.add(path)
    with path.open(newline='', encoding='utf-8-sig') as f:
        yield from csv.DictReader(f, delimiter='\t')


def save(stem, header, rows):
    with (HERE/(stem+'.tsv')).open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def join(items):
    return ' '.join(map(str, items))


def ink(m):
    return m[1]+('.'+m[5] if m[5] else '')


def box(ms):
    return join(op(int(m[j]) for m in ms) for j, op in enumerate((min,min,max,max), 14))


def section(scan, page):
    if page in panels:
        return panels[page]['section']
    if scan in (115,116) or 183 <= scan <= 205:
        return 'S'
    if scan == 114 or 121 <= scan <= 126:
        return 'W'
    for last, name in [(120,'M'),(134,'Z'),(154,'A'),(158,'R'),(182,'missing'),(206,'M')]:
        if scan <= last:
            return name
    raise ValueError(scan)


panels = {(r['scan'], r['panel']):r for r in read(S/'panels.tsv')}
marks, book, appearances = defaultdict(list), {}, defaultdict(list)
inputs.update([S/'inventory.cjs', A/'parallel/inventory.cjs'])
raw = subprocess.check_output(['node', S/'inventory.cjs'], text=True)
levels = {}
for i,m in enumerate(csv.reader(io.StringIO(raw), delimiter='\t', quoting=csv.QUOTE_NONE)):
    marks[m[2]].append(m)
    levels[m[1]] = (m[0],m[4],m[3],i)
held = {r['word'] for r in read(D/'held.tsv')}
codes = {r['code'] for r in read(D/'key.tsv')}
locations = defaultdict(list)
for r in read(D/'locations.tsv'):
    locations[r['word']].append(r)
parts = []
for r in read(D/'words.tsv'):
    w = r['word']
    ms = marks[w]
    if r['register'] != 'leaf' or int(r['segment']) >= 900 or not ms:
        continue
    page = (r['scan'], ms[0][4])
    sec = section(int(r['scan']),page)
    assert sec != 'missing'
    f = panels[page]['folio'] if page in panels else r['folio']
    if sec == 'H':
        parts.append((f,r['segment'],ms))
    if r['status'] != 'comparable' or len(ms) < 2:
        continue
    assert w not in held and [m[1] for m in ms] == r['ink'].split()
    assert len(ms) == len(locations[w])
    for m,z in zip(ms,locations[w]):
        assert m[6] == 'form' and m[7] in codes and m[12]=='0'
        assert [m[1],m[4],m[5],*m[7:12]] == [z[k] for k in (
            'ink','panels','part','code','slants','variant','return_variant','contact')]
    firm = r['before'] in ('clear','start') and r['after'] in ('clear','end')
    k = tuple((m[7],m[8]) for m in ms)
    book[w] = dict(r, f=f, sec=sec, panel=page[1], firm=firm, key=k, detail=tuple(tuple(m[7:12]) for m in ms))
    appearances[k].append(w)
assert len(book)==35812
hero, others = {}, {}
for k,ws in appearances.items():
    h = [w for w in ws if book[w]['sec']=='H']
    if 0 < len(h) < len(ws) and len({book[w]['f'] for w in h})==1:
        hero[k] = h
        others[k] = [w for w in ws if w not in h]
assert len(hero)==581
owner = {k:book[ws[0]]['f'] for k,ws in hero.items()}
anchor = {k:ws[0] for k,ws in hero.items()}
# A second plant page may contain this sequence across spaces or embedded.
width = max(map(len,hero))
stream = []
previous = None
rivals = defaultdict(dict)
for f,seg,ms in parts:
    for m in ms:
        if previous != (f,seg) or (stream and int(m[14])-int(stream[-1][16])>150):
            stream = []
        previous = (f,seg)
        if m[6]!='form' or m[12]!='0' or m[13]=='?':
            stream = []
            continue
        stream = (stream+[m])[-width:]
        for j in range(len(stream)-1):
            k = tuple((v[7],v[8]) for v in stream[j:])
            if k in hero and owner[k]!=f:
                rivals[k].setdefault(f, (join(map(ink,stream[j:])), box(stream[j:])))
save('other-plants','anchor_run other_panel ink box',(
    (anchor[k],f,*hit) for k in hero for f,hit in rivals[k].items()))

# Look up caption placement and the previously fixed mapping to prose.
register = {r['id']:r for r in read(T/'labels/register.tsv')}
pictures = {r['id']:r for r in read(T/'labels/large.tsv')}
vlabels = {r['run']:r['vessel'] for r in read(T/'vessels/inscriptions.tsv') if r['run']}
prose = {w:r['vessel'] for r in read(T/'paired_labels/blocks.tsv') for w in r['words'].split()}
captions = defaultdict(set)
for q in read(T/'labels/queries.tsv'):
    for w in q['words'].split():
        captions[w].add(q['role']+'_'+q['drawings'].replace(' ', '+'))
clear = {r['words']:i for i,r in register.items() if r['status']=='clear' and
         pictures[i]['search']=='known' and r['words'] in book}
def context(w):
    if w in vlabels:
        return 'vessel_'+vlabels[w]
    if w in clear:
        return clear[w]
    if w in captions:
        return join(sorted(captions[w]))
    if w in prose:
        return prose[w]
    return ''

def detail(w,k):
    return any(book[w]['detail']==book[h]['detail'] for h in hero[k])

def firm_pair(w,k,strict=False):
    return book[w]['firm'] and any(book[h]['firm'] and (not strict or
        book[w]['detail']==book[h]['detail']) for h in hero[k])

def for_panel(k,sec):
    return [w for w in others[k] if book[w]['sec'] in sec]

def rows():
    for k in hero:
        for w in hero[k]+others[k]:
            r,ms = book[w],marks[w]
            yield [anchor[k],owner[k],r['sec'],r['f'],r['scan'],r['panel'],ms[0][3],r['segment'],w,
                   join(map(ink,ms)),join(z['aliases'].replace(' ','+') or '-' for z in locations[w]),
                   box(ms),r['before'],r['after'],int(r['firm']),int(detail(w,k)),context(w),
                   f"../../../parallel/index.html#{r['scan']}/{r['panel']}/{ms[0][1]}"]
save('occurrences','anchor_run plant section folio scan panel line segment run ink aliases box before after firm same_details context viewer',rows())
groups = sorted(hero,key=lambda k:int(anchor[k]))
def group_row(k):
    return [anchor[k],owner[k],len(k),join(hero[k]),len(others[k]),len(rivals[k])+1,
            *[len(for_panel(k,s)) for s in 'ISAWZRM'],
            join(w for w in others[k] if firm_pair(w,k)),join(w for w in others[k] if firm_pair(w,k,True)),
            join(w for w in others[k] if w in clear),join(others[k])]
save('groups','anchor_run plant positions plant_runs outside_runs plant_panels_ignoring_gaps I S A W Z R M firm_rivals firm_same_detail_rivals clear_caption_runs all_outside_runs',map(group_row,groups))
def counts(sec):
    def ok(k,mode):
        return all(any(firm_pair(w,k,mode==2) if mode else True for w in for_panel(k,letter)) for letter in sec)
    def includes(k,mode):
        if sec=='all':
            return any(firm_pair(w,k,mode==2) if mode else True for w in others[k])
        return ok(k,mode)
    keys = [k for k in hero if includes(k,0)]
    return [sec,len(keys),len({owner[k] for k in keys}),
            sum(len(others[k] if sec=='all' else for_panel(k,sec)) for k in keys),
            sum(includes(k,1) for k in keys),sum(includes(k,2) for k in keys),
            sum(not rivals[k] for k in keys),sum(not rivals[k] and includes(k,1) for k in keys),
            sum(not rivals[k] and includes(k,2) for k in keys)]
save('sections','section types panels external_occurrences firm firm_detail exclusive_ignoring_gaps exclusive_firm exclusive_firm_detail',map(counts,['all','I','S','IS','A','W','Z','R','M']))
print('H groups',len(hero),'panels',len(set(owner.values())),'H sites',sum(map(len,hero.values())))
print('no I or S',sum(not for_panel(k,'IS') for k in hero),'no transfer panels',set(r['folio'] for r in panels.values() if r['section']=='H')-set(owner.values()))
print('firm triple',[(anchor[k],owner[k],len(k),not rivals[k]) for k in hero if all(any(firm_pair(w,k) for w in for_panel(k,s)) for s in 'IS')])
print('firm repeated H, I & S',[(anchor[k],owner[k],len(k)) for k in hero if all(for_panel(k,s) for s in 'IS') and sum(book[w]['firm'] for w in hero[k])>1])
print('context I',Counter(context(w)[:1] for k in hero for w in for_panel(k,'I')))
print('vessel inscriptions',[(w,context(w)) for w in vlabels if w in book and book[w]['key'] in hero])
print('repeated H',[(owner[k],anchor[k],len(k),len(hero[k]),len(others[k]),' '.join(sorted(set(book[w]['sec'] for w in others[k])))) for k in hero if len(hero[k])>1])
print('single matches',sum(len(others[k])==1 for k in hero))

# Compare fixed picture choices, including the misses and uninformative cases.
top = defaultdict(list)
for r in read(A/'visualize-roots/top-five.tsv'):
    if r['role']=='main':
        top[f"F{int(r['small']):03d}"].append((int(r['rank']),r['plant']))
pool = [(i,w) for w,i in clear.items() if pictures[i]['grade'] in ('strong','partial')]
assert len(clear)==87 and len(pool)==74
def caption_row(i,w):
    k = book[w]['key']
    p = pictures[i]
    return [i,w,p['grade'],p['folio'],join(f for _,f in sorted(top[i])),anchor.get(k,''),
            owner.get(k,''),int(owner.get(k)==p['folio']),len(rivals[k])+1 if k in hero else '',
            int(firm_pair(w,k,True)) if k in hero else '']
save('captions','drawing run grade picture_choice top_five anchor_run predicted_panel agreement plant_panels_ignoring_gaps firm_same_details',
     [caption_row(i,w) for i,w in pool])
tests = []
def compare(title, n, scores):
    observed, controls = scores[0], scores[1:]
    tests.append([title,n,observed,len(controls),round(sum(controls)/len(controls),5),
                  sum(x>=observed for x in controls),join(f'{v}={n}' for v,n in sorted(Counter(controls).items()))])
expected = [pictures[i]['folio'] for i,w in pool]
observed = [owner.get(book[w]['key']) for i,w in pool]
compare('caption_shifts',len(pool),[sum(p==expected[(j+t)%len(pool)] for j,p in enumerate(observed)) for t in range(len(pool))])

reviewed = {'V14':[('F054','f48v')], 'V16':[('F061','f48r')], 'V22':[('F094','f96v')],
            'V38':[('F203','f37v'),('F204','f1v')], 'V39':[('F205','f47v'),('F206','f32v')],
            'V41':[('F212','f18v')]}
roster = {r['vessel']:r for r in read(A/'reference-plan/roster.tsv')}
sets = defaultdict(set)
for k in hero:
    for w in for_panel(k,'I'):
        if w in prose and w not in captions and w not in vlabels:
            sets[prose[w]].add(owner[k])
save('links','block drawing expected predicted_in_prose hit caption_status',(
    (v,i,f,join(sorted(sets[v])),int(f in sets[v]),register[i]['status'])
    for v in reviewed for i,f in reviewed[v]))
scores = []
for order in permutations(reviewed):
    n = sum(f in sets[v] for u,v in zip(reviewed,order) for i,f in reviewed[u])
    same = all(roster[u]['scan']==roster[v]['scan'] for u,v in zip(reviewed,order))
    scores.append((join(order), n, int(same)))
save('orders','blocks_in_order hits within_scan',scores)
for scope in ('all','within_scan'):
    s = [n for o,n,t in scores if t or scope=='all']
    compare('six_blocks_'+scope,8,[s[0]]+s)  # all permutations include the original
# Broader exploratory check. Keep each band's set intact, permute within photograph.
vessels = {r['vessel']:r for r in read(T/'vessels/vessels.tsv')}
by_scan = defaultdict(list)
for v,r in roster.items():
    if r['role'] not in ('no_block','check'):
        by_scan[r['scan']].append(v)
assert sum(map(len,by_scan.values()))==33
wide = []
for rule in ('first','five'):
    pred = {}
    for scan,vs in by_scan.items():
        for v in vs:
            pred[v] = set()
            for i in vessels[v]['drawings'].split():
                p = pictures[i]
                if rule=='first' and p['grade'] in ('strong','partial'):
                    pred[v].add(p['folio'])
                if rule=='five':
                    pred[v].update(f for _,f in top[i])
            wide.append([rule,v,scan,join(sorted(pred[v])),join(sorted(sets[v])),join(sorted(pred[v]&sets[v]))])
    actual = sum(bool(pred[v]&sets[v]) for v in pred)
    distribution = Counter({0:1})
    for vs in by_scan.values():
        local = Counter(sum(bool(pred[u]&sets[v]) for u,v in zip(vs,order)) for order in permutations(vs))
        total = Counter()
        for (x,n),(y,m) in product(distribution.items(),local.items()):
            total[x+y] += n*m
        distribution = total
    tests.append(['broader_'+rule,len(pred),actual,sum(distribution.values()),
                  round(sum(t*n for t,n in distribution.items())/sum(distribution.values()),5),
                  sum(n for t,n in distribution.items() if t>=actual),
                  join(f'{v}={n}' for v,n in sorted(distribution.items()))])
save('bands','rule block scan picture_panels text_panels intersection',wide)
save('tests','test n observed comparisons mean at_least distribution',tests)
print(tests)
# Check a positional explanation for the f96r lead, after seeing its matches.
# Use the first assigned prose row of each block, leaving out the three ingredient hits.
opening = {}
for r in read(T/'paired_labels/blocks.tsv'):
    opening.setdefault(r['vessel'],r['line'])
position = []
for w,r in book.items():
    v = prose.get(w)
    if v in pred and w not in captions and w not in vlabels and w not in others[book['17300105']['key']]:
        position.append([v, w, marks[w][0][3], int(marks[w][0][3] == opening[v]),
                         int(marks[w][0][7]=='G6')])
save('position','block run line first_row starts_with_G6',position)
print('position',Counter((a,b) for _,_,_,a,b in position))
# Explore the earlier segment-based stretch table by physical row. Never join across a stem.
pairs = defaultdict(list)
for r in read(S/'stretches.tsv'):
    a,b,c,d = [levels[r[k]] for k in ('first','last','other_first','other_last')]
    assert a[:3]==b[:3] and c[:3]==d[:3]
    if a[2] and c[2]:
        pairs[(a[:3],c[:3])].append((int(r['positions']),a[3],b[3],c[3],d[3],r))
double = []
for (a,b),ls in pairs.items():
    for (n,i,j,u,v,w),(m,h,l,x,y,z) in combinations(ls,2):
        if (j<h or l<i) and (v<x or y<u):
            double.append([w['plant'],a[2],w['ingredient'],b[2],n,m,w['first'],z['first'],w['other_first'],z['other_first'],
                           'same' if (j<h)==(v<x) else 'reverse'])
save('doubles','plant row ingredient other_row length_a length_b plant_a plant_b ingredient_a ingredient_b order',double)
print('Two-stretch context',sum(map(len,pairs.values())),len(pairs),len(double),len({tuple(r[:4]) for r in double}))
save('inputs','path sha256',[(p.relative_to(A.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
