"""Development only. Find possible exchanges, without claiming held-out tests."""
import csv
import re
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[3]
fixed = root / 'analysis/plant-precedents/jon/record/tools/s128_p72_label_partner.py'
ratings = root / 'analysis/bouchard-overlap/originals/research/2026-12-15-feuilles-et-ombelles/resultats/yale_lectures.csv'

# Parse data literals as text. Never import or execute the archived program.
faces = defaultdict(list)
for n, line in enumerate(fixed.open(), 1):
    if 106 <= n <= 125:
        row = re.search(r'\("(P\d+)", "\w+", "(\w+)", \["([\w.]+)"\]', line)
        if row:
            case, face, label = row.groups()
            faces[face].append(f'{case}@{label}')
folio = {p: re.match(r'f\d+', p)[0] for p in faces}
assert sum(map(len, faces.values())) == 18 and len(faces) == 17 and len(set(folio.values())) == 15
classes = {p: ('', '-', '-', '') for p in faces}
for n, r in enumerate(csv.DictReader(ratings.open()), 2):
    if r['page'] in faces:
        classes[r['page']] = n, r['leaf'], r['tip'], r['stratum']

def write(name, columns, rows):
    with (here/name).open('w', newline='') as out:
        w = csv.writer(out, lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)

def lines(ed):
    prefixes = tuple(f'<{p}.'.encode() for p in faces)
    result = []
    with (root/f'handoff/sources/{ed}-n.txt').open('rb') as f:
        for n, line in enumerate(f, 1):
            if not line.startswith(prefixes):
                continue
            row = re.fullmatch(r'<((\w+)\.\d+),.P0>\s+(.+)', line.decode().strip())
            if row:
                locus, p, raw = row.groups()
                result.append((ed, n, p, locus, raw))
    assert {r[2] for r in result} == faces.keys()
    return result

def runs(rows, mode, start):
    for ed, n, p, locus, raw in rows:
        if start == 'paragraph' and not raw.startswith('<%>'):
            continue
        chunks = raw.removeprefix('<%>').removesuffix('<$>').split('<->')
        for part, chunk in enumerate(chunks, 1):
            if part > 1 and start != 'any':
                continue
            fields = chunk.replace(',', '.' if mode == 'split' else '').split('.')
            words = [x if re.fullmatch("[a-z']+", x) else '' for x in fields]
            for i, x in enumerate(words):
                if not x or (i and start != 'any'):
                    continue
                tail = []
                for y in words[i+1:]:
                    if not y:
                        break
                    tail.append(y)
                yield x, tuple(tail), p, f'{locus}@{n}/{part}.{i+1}'

def support(hits):
    return len({folio[p] for p, *_ in hits})

def contrast(hits, axis):
    # Can two different ending forms occur twice each on four leaves?
    # axis 0 grants any reassignment of pictures after seeing the answers.
    by = defaultdict(set)
    for p, loc, value in hits:
        kind = classes[p][axis] if axis else '*'
        if kind != '-':
            by[kind, value].add(folio[p])
    one = two = False
    for (c, a), (d, b) in combinations(by, 2):
        if a == b or (axis and c == d):
            continue
        x, y = by[c,a], by[d,b]
        one |= len(x | y) >= 2
        two |= len(x) >= 2 and len(y) >= 2 and len(x | y) >= 4
    return int(one), int(two)

def census(rows, mode, start, offset):
    base = rows[0][0], mode, start, offset
    lead = defaultdict(list)
    pair = defaultdict(list)
    slots = defaultdict(list)
    for x, tail, p, loc in runs(rows, mode, start):
        lead[x].append((p, loc, tail))
        if tail:
            pair[x, tail[0]].append((p, loc, tail))
        if offset == 'free':
            later = tail[1:]
        else:
            later = tail[offset-1:offset]
        for z in later:
            slots[x, tail[0]].append((p, loc, z))
    s = Counter()
    for (x,y), hits in pair.items():
        local = slots[x,y]
        k = support(local)
        if support(hits) < 2:
            continue
        a, b = contrast(local, 0)
        c, d = contrast(local, 1)
        e, f = contrast(local, 2)
        s.update(dict(variable=a, perfect=b, foliage=c, foliage_repeat=d, fan=e, fan_repeat=f))
        if offset == 2:
            for p, loc, t in lead[x]:
                details.append((*base,x,y,support(hits),k,p,loc,*classes[p][1:3],'.'.join(t)))
    return (*base, len(lead), sum(support(h)>=4 for h in lead.values()),
            sum(support(h)>=2 for h in pair.values()), max(map(support, pair.values()), default=0),
            sum(support(h)>=2 for h in slots.values()), max(map(support, slots.values()), default=0),
            sum(support(h)>=4 for h in slots.values()),s['variable'],s['perfect'],s['foliage'],
            s['foliage_repeat'],s['fan'],s['fan_repeat'])

def trigger_test(rows, mode):
    # A test leaf need only have the trigger, even if the common field misses.
    candidates = defaultdict(list)
    for x,t,p,loc in runs(rows, mode, 'any'):
        if classes[p][2] in ('U','N') and len(t)>=2:
            candidates[x].append((p, loc, t))
    for x, group in candidates.items():
        if support(group)<4:
            continue
        for (u,l,a), (v,m,b) in combinations(group,2):
            if classes[u][2] == classes[v][2] or a[0]!=b[0]:
                continue
            for j in range(1,min(len(a),len(b))):
                if a[j]==b[j]:
                    continue
                options = defaultdict(list)
                for p,loc,t in group:
                    if folio[p] not in {folio[u],folio[v]} and len(t)>j:
                        options[classes[p][2]].append((loc,t))
                for n,t in options[classes[u][2]]:
                    for o,w in options[classes[v][2]]:
                        yield (rows[0][0], mode, x, j+1, l,m,a[0],a[j],b[j],n,o,
                               t[0],w[0],t[j],w[j],int(t[0]==a[0])+int(w[0]==a[0]),
                               int(t[j]==a[j])+int(w[j]==b[j]),int(t[j]==b[j])+int(w[j]==a[j]))

details, summary, allrows, tests = [], [], [], []
for ed in ['ZL3b','IT2a']:
    rows = lines(ed)
    allrows.extend(rows)
    for mode in ['split','join']:
        for start in ['paragraph','line','any']:
            for offset in (2,3,4,5,'free'):
                summary.append(census(rows,mode,start,offset))
        tests.extend(trigger_test(rows, mode))
write('faces.csv','face folio cases ratings_line foliage tip stratum',
      [(p,folio[p],' '.join(faces[p]),*classes[p]) for p in sorted(faces)])
write('lines.csv','edition line face locus raw',allrows)
write('results.csv','edition mode start offset leads leads4 pairs2 max_pair slots2 max_slot slots4 different perfect foliage_fit foliage_perfect tip_fit tip_perfect',summary)
write('candidates.csv','edition mode start offset lead predicted pair_leaves slot_leaves face position foliage tip actual_tail',details)
write('exchanges.csv','edition mode lead offset train1 train2 expected v1 v2 test1 test2 common1 common2 actual1 actual2 common correct swapped',tests)

# Boundary sensitivity. Any internal start, all intra-run spaces erased.
# Each recurrence w of length n can stand for any split of w into two
# adjacent nonempty strings. A single extra character is the weakest tail.
def embedded(rows, width):
    hits, tails = defaultdict(list), defaultdict(list)
    for ed, n, p, locus, raw in rows:
        clean = re.sub(r"<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;", "|", raw)
        for part, match in enumerate(re.finditer("[a-z'.,]+",clean),1):
            t = re.sub('[.,]', '', match[0])
            for i in range(len(t)-width+1):
                key = t[i:i+width]
                pos = f'{locus}@{n}/{part}.{i+1}'
                hits[key].append((p,pos))
                if i+width<len(t):
                    tails[key].append((p,pos,t[i+width]))
    keep = [w for w in hits if support(hits[w])>=4]
    fit = [w for w in keep if support(tails[w])>=4]
    for w in keep:
        for p,pos in hits[w]:
            z = next((v for a,b,v in tails[w] if b==pos), '')
            embedded_rows.append((ed,width,w,p,pos,z,*classes[p][1:3]))
    return (ed,width,len(hits),max(map(support,hits.values())),len(keep),len(fit),
            *(sum(contrast(tails[w],axis)[1] for w in fit) for axis in (0,1,2)))

embedded_rows = []
write('joined.csv','edition width types max_leaves four_leaves plus_one perfect foliage_perfect tip_perfect',
      [embedded([r for r in allrows if r[0]==ed], width)
       for ed in ['ZL3b','IT2a'] for width in range(5,11)])
write('joined-cases.csv','edition width anchor face position next foliage tip',embedded_rows)
