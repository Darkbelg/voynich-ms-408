"""One panel only? Count complete groups and consecutive positions separately."""
import csv
import hashlib
import io
import statistics
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
CURRENT = A / 'dictionary/10-review/visual/symbols/current'
SHARED = HERE.parent / 'shared'


def read(path, sep='\t'):
    with path.open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter=sep)


def save(name, fields, rows):
    with (HERE / (name + '.tsv')).open('w', newline='') as f:
        t = csv.writer(f, delimiter='\t', lineterminator='\n')
        t.writerow(fields.split())
        t.writerows(rows)


plants = {(r['scan'], r['panel']): r['folio'] for r in read(SHARED / 'panels.tsv') if r['section'] == 'H'}
pictures = Counter(r['folio'] for r in read(A / 'herbal-index/voynich.tsv') if r['id'].startswith('H'))
assert set(plants.values()) == pictures.keys() and len(plants) == 129
outside = {r['ink'] for r in read(A / 'parallel/outside.csv', ',')}
held = {r['word'] for r in read(CURRENT / 'held.tsv')}
codes = {r['code'] for r in read(CURRENT / 'key.tsv')}
# Project book positions once. Keep the location export for aliases and details.
raw = subprocess.check_output(['node', SHARED / 'inventory.cjs'], text=True)
marks = defaultdict(list)
for m in csv.reader(io.StringIO(raw), delimiter='\t', quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
locations = defaultdict(list)
for r in read(CURRENT / 'locations.tsv'):
    locations[r['word']].append(r)

runs = {}
panel = defaultdict(list)
chains = []
assigned = []
tail = []
partial = []
prev = None
for r in read(CURRENT / 'words.tsv'):
    if r['register'] != 'leaf' or int(r['segment']) >= 900:
        continue
    w = r['word']
    ms = marks[w]
    if not ms:
        assert r['status'] != 'comparable'
        tail = []
        partial = []
        continue
    p = (r['scan'], ms[0][4])
    if p in plants:
        assert all(m[4] == p[1] for m in ms)
    r['page'] = p
    r['firm'] = r['before'] in ('clear', 'start') and r['after'] in ('clear', 'end')
    r['ok'] = r['status'] == 'comparable'
    r['base'] = tuple(m[7] for m in ms)
    r['family'] = tuple((m[7], m[8]) for m in ms)
    r['detail'] = tuple(tuple(m[7:12]) for m in ms)
    if r['ok']:
        assert w not in held and [m[1] for m in ms] == r['ink'].split()
        assert len(ms) == len(locations[w])
        for m, z in zip(ms, locations[w]):
            assert m[6] == 'form' and m[7] in codes and m[12] == '0' and m[1] not in outside
            assert m[1:3] == [z['ink'], z['word']] and m[4:6] == [z['panels'], z['part']]
            assert m[7:12] == [z[k] for k in ('code','slants','variant','return_variant','contact')]
    if p in plants:
        panel[p].append(w)
    runs[w] = r
    for m in ms:
        key = (m[0], m[4], r['segment'])
        if key != prev or (partial and int(m[14]) - int(partial[-1][16]) > 150):
            tail = []
            partial = []
        prev = key
        if m[6] != 'form' or m[12] != '0' or m[13] == '?' or m[1] in outside:
            assert not r['ok']
            partial = []
            tail = []
            continue
        if not partial:
            assigned.append(partial)
        partial.append(m)
        if not r['ok']:
            tail = []
            continue
        if not tail:
            chains.append(tail)
        tail.append(m)

eligible = [w for w, r in runs.items() if r['ok'] and len(marks[w]) >= 2]
assert sum(r['ok'] for r in runs.values()) == 37258
assert sum(r['ok'] and r['page'] in plants for r in runs.values()) == 10740
print('eligible book and plant groups', len(eligible), sum(runs[w]['page'] in plants for w in eligible))


def group_test(rule, plants_only):
    found = defaultdict(set)
    for w in eligible:
        r = runs[w]
        if not plants_only or r['page'] in plants:
            found[r[rule]].add(r['page'])
    unique = {p: defaultdict(list) for p in plants}
    for p, words in panel.items():
        for w in words:
            r = runs[w]
            if r['ok'] and found[r[rule]] == {p}:
                unique[p][r[rule]].append(w)
    return unique


def exclusive(w, subset):
    r = runs[w]
    return int(r['family'] in subset[r['page']]) if r['ok'] and len(marks[w]) >= 2 else ''


summary = []
for rule in ('family', 'base', 'detail'):
    for scope in ('plants', 'book'):
        u = group_test(rule, scope == 'plants')
        counts = [len(d) for d in u.values()]
        repeated = [[ws for ws in d.values() if len(ws) > 1] for d in u.values()]
        clear = [[sum(runs[w]['firm'] for w in ws) for ws in d.values()] for d in u.values()]
        summary.append([rule, scope, sum(map(bool, counts)), min(counts), statistics.median(counts),
                        max(counts), sum(counts), sum(map(bool, repeated)), sum(map(len, repeated)),
                        sum(any(ns) for ns in clear), sum(any(n >= 2 for n in ns) for ns in clear)])
save('summary', 'rule against panels min median max types repeat_panels repeat_types firm_panels firm_repeat_panels', summary)

H, B = group_test('family', True), group_test('family', False)
# A whole group can also occur across a space or inside a longer group.
owners = {k: p for p in plants for k in B[p]}
sizes = sorted({len(k) for k in owners})
embedded = {}
for line in assigned:
    keys = tuple((m[7], m[8]) for m in line)
    for i, m in enumerate(line):
        for size in sizes:
            if i + size > len(line):
                break
            k = keys[i:i+size]
            if k in owners and owners[k] != (m[0], m[4]):
                embedded.setdefault(k, (m[0], m[4], m[1]))
save('embedded', 'folio run rival_scan panel first_ink',
     [[plants[p], B[p][k][0], *embedded[k]] for p in plants for k in B[p] if k in embedded])
print('whole group also exclusive across spaces', sum(any(k not in embedded for k in B[p]) for p in plants))
# Fixed windows need no proposed word edges. Do not jump over a rejected run.
windows = []
examples = {}
other_hits = []
extended = defaultdict(set)
for line in assigned:
    for i in range(len(line) - 6):
        k = tuple((m[7], m[8]) for m in line[i:i+7])
        extended[k].add((line[i][0], line[i][4]))
for size in range(2, 8):
    counts = defaultdict(Counter)
    first = {}
    for line in chains:
        for i in range(len(line) - size + 1):
            t = line[i:i+size]
            k = tuple((m[7], m[8]) for m in t)
            p = (t[0][0], t[0][4])
            counts[k][p] += 1
            if p in plants:
                first.setdefault(k, t)
    for scope in ('plants', 'book'):
        matches = defaultdict(list)
        for k, t in first.items():
            ps = counts[k].keys() & plants.keys() if scope == 'plants' else counts[k].keys()
            if len(ps) == 1:
                p, = ps
                matches[p].append(counts[k][p])
                if size == 7 and scope == 'book':
                    if extended[k] == {p}:
                        examples.setdefault(p, t)
                    else:
                        for n, j in sorted(extended[k] - {p}):
                            other_hits.append([plants[p], t[0][1], n, j])
        windows.append([size, scope, len(matches), sum(any(n > 1 for n in ns) for ns in matches.values()),
                        ' '.join(f for p, f in plants.items() if p not in matches)])
save('windows', 'positions against panels repeat_panels missing', windows)

save('extra-matches', 'folio first_ink other_scan other_panel', other_hits)
print('panels retaining a seven-position example against assigned parts', len(examples))


def span(ms):
    return ' '.join(m[1] + ('.' + m[5] if m[5] else '') for m in ms)


def box(ms):
    return ' '.join(str(op(int(m[j]) for m in ms)) for j, op in enumerate((min,min,max,max), 14))


pages, repeats = [], []
for p, f in plants.items():
    ws = panel[p]
    first = ws[0]
    groups = [w for w in ws if runs[w]['ok'] and len(marks[w]) >= 2]
    selected = [w for w in groups if exclusive(w, B)]
    firm = [w for w in selected if runs[w]['firm']]
    sample = (firm or selected or [''])[0]
    pages.append([f, *p, pictures[f], len(groups), len(H[p]), len(B[p]), len({runs[w]['family'] for w in firm}),
                  sum(len(v) > 1 for v in H[p].values()), sum(len(v) > 1 for v in B[p].values()),
                  first, exclusive(first, H), exclusive(first, B), sample,
                  span(marks[sample]), box(marks[sample]) if sample else '',
                  span(examples[p]) if p in examples else '', box(examples[p]) if p in examples else '',
                  sum(k not in embedded for k in B[p])])
    for k, v in H[p].items():
        if len(v) > 1:
            for w in v:
                repeats.append([f, 'book' if k in B[p] else 'plants', v[0], w, runs[w]['segment'],
                                span(marks[w]), box(marks[w]), runs[w]['before'], runs[w]['after']])
save('pages', 'folio scan panel drawings eligible_groups plant_only book_only book_firm plant_repeated book_repeated first_run first_plant_only first_book_only example_run example_ink example_box seven_ink seven_box book_only_even_inside', pages)
save('repeats', 'folio exclusive_in example_run run segment ink box before after', repeats)
for i in [11,12]:
    print('first groups', i, Counter(r[i] for r in pages))

# Compare the first indexed opening to later physical row openings. Never
# advance to the next group because the first one was damaged.
starts = []
anchors = A / 'reading-book/layout/anchors.tsv'
ends = {(r['scan'], r['row']) for r in read(anchors) if r['kind'] == 'line' and r['decision'] == 'end'}
for p, f in plants.items():
    rows = {}
    for w in panel[p]:
        line = marks[w][0][3]
        if line:
            rows.setdefault(line, w)
    first = panel[p][0]
    if not rows or first != next(iter(rows.values())) or exclusive(first, B) == '':
        continue
    for rule in ('next_row', 'same_length', 'same_length_initial', 'next_entry'):
        for line, w in list(rows.items())[1:]:
            if rule == 'next_entry' and (p[0], str(int(line)-1)) not in ends:
                continue
            if rule in ('same_length', 'same_length_initial') and len(marks[w]) != len(marks[first]):
                continue
            if rule == 'same_length_initial' and runs[w]['family'][0] != runs[first]['family'][0]:
                continue
            if exclusive(w, B) != '':
                starts.append([rule, f, first, w, len(marks[first]), len(marks[w]),
                               exclusive(first, B), exclusive(w, B)])
            break
save('openings', 'rule folio first_run later_run first_size later_size first_book_only later_book_only', starts)
for rule in dict.fromkeys(r[0] for r in starts):
    a = [r for r in starts if r[0] == rule]
    print(rule, len(a), sum(r[-2] for r in a), sum(r[-1] for r in a), Counter((r[-2],r[-1]) for r in a))
entries = [r for r in starts if r[0] == 'next_entry']
for relation, test in [('longer', int.__gt__), ('equal', int.__eq__), ('shorter', int.__lt__)]:
    pairs = [r for r in entries if test(r[4], r[5])]
    print(relation, len(pairs), sum(r[-2] for r in pairs), sum(r[-1] for r in pairs))

probes = []
left, right = (runs[w]['family'] for w in ('11700101','11700102'))
slant = left[:-1] + (('G8', ''),) + left[-1:]
for name, k in [('left', left), ('middle', right), ('together', left + right),
                ('left_extra_slant', slant), ('together_extra_slant', slant + right),
                ('row_4', runs['12000406']['family']),
                ('row_4_open_cup', runs['12000406']['family'][:3] + (('G296',''),('G75',''))),
                ('row_8', runs['12000806']['family']),
                ('only_10v', runs['2200103']['family']),
                ('only_38v', runs['7600307']['family']),
                ('opening_1v', runs['400101']['family'])]:
    hits = [w for w in eligible if runs[w]['family'] == k]
    places = {runs[w]['page'] for w in hits}
    any_gap = [t[i:i+len(k)] for t in chains for i in range(len(t)-len(k)+1)
               if tuple((m[7], m[8]) for m in t[i:i+len(k)]) == k]
    probes.append([name, len(k), len(places & plants.keys()), len(hits), len(any_gap),
                   ' '.join(m[0][1] for m in any_gap if len(any_gap) <= 10)])
save('probes', 'query positions plant_panels_as_group book_groups book_windows starts_if_at_most_ten', probes)
inputs = [SHARED/'inventory.cjs', A/'parallel/inventory.cjs', SHARED/'panels.tsv', A/'herbal-index/voynich.tsv', anchors,
          A/'parallel/outside.csv', *(CURRENT / (n+'.tsv') for n in ('locations','words','held','key'))]
save('inputs', 'path sha256', [(p.relative_to(A.parent), hashlib.sha256(p.read_bytes()).hexdigest()) for p in inputs])
