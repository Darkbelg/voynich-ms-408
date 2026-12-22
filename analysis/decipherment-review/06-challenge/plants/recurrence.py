"""Whole-label search. Python standard library only. Run from any directory."""
from pathlib import Path
from collections import defaultdict
import re
import csv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LIST = ROOT/'analysis/plant-precedents/jon/record/tools/s128_p72_label_partner.py'
pairs = {}
with LIST.open() as f:
    for n, line in enumerate(f, 1):
        if n > 125:
            break
        if n >= 108:
            pid, source, target, locus, _ = re.findall('"([^"]+)"', line)
            assert locus.split('.')[0] == source
            pairs[pid] = locus, target, n
assert len(pairs) == 18

def read(edition):
    herb = {}
    labels = {}
    wanted = {p[0] for p in pairs.values()}
    with (ROOT/f'handoff/sources/{edition}-n.txt').open() as f:
        for i, line in enumerate(f, 1):
            head = re.match(r'^<(f\d+[rv]\d*)>\s+<! .*\$I=H\b', line)
            if head:
                herb[head[1]] = []
                continue
            locus = re.match(r'^<((f\d+[rv]\d*)\.\d+),.(..)>\s+', line)
            if not locus:
                continue
            name, face, kind = locus.groups()
            if name in wanted:
                assert name not in labels and kind.startswith('L')
                label = re.sub(r'^<!\d+b?>', '', line[locus.end():].strip())
                assert re.fullmatch('[a-z]+([.,][a-z]+)*', label)
                labels[name] = (i, label)
            elif face in herb and kind.startswith('P'):
                herb[face].append((i, name, line[locus.end():].strip()))
    assert set(labels) == wanted
    assert {face for face in herb if not herb[face]} == {'f65r'}
    del herb['f65r']
    assert len(herb) == 128 and sum(map(len,herb.values())) == 1608
    return herb, labels

# Preserve string offsets. Mask uncertain and annotated blocks with one
# non-letter per original character. No synthetic gap beside a masked sign.
opaque = re.compile(r'\[[^\]]*\]|\{[^}]*\}|<![^>]*>|@\d+;|[?\x27]')
def hits(raw, query, strict):
    masked = opaque.sub(lambda m: '#' * len(m[0]), raw)
    masked = re.sub(r'<[-%$~]>', '|||', masked)
    assert re.fullmatch('[a-z.,#|]+',masked), raw
    if strict:
        pattern = r'(?<![^.,|])' + query.replace('.', '[.,]') + r'(?![^.,|])'
    else:
        pattern = '[.,]*'.join(query.replace('.', ''))
    for m in re.finditer('(?=(' + pattern + '))', masked):
        a,b = m.span(1)
        yield a+1, b, raw[a:b]

def assign(edges, slots):
    # Each augmenting path adds one matched pair, displacing earlier choices
    # only if the previous holder can be given another available destination.
    owner = {}
    def place(pid, seen):
        for slot,face in enumerate(slots):
            if slot in seen or face not in edges[pid]:
                continue
            seen.add(slot)
            if slot not in owner or place(owner[slot], seen):
                owner[slot] = pid
                return True
        return False
    for pid in pairs:
        place(pid,set())
    return {pid:slots[slot] for slot,pid in owner.items()}

def save(file, header, rows):
    with (HERE/file).open('w', newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

slots = [p[1] for p in pairs.values()]
distinct = list(dict.fromkeys(slots))
assert len(distinct) == 17
matches, rows, pages, summary = [], [], [], []
for edition in ('ZL3b','IT2a'):
    herb, labels = read(edition)
    assert set(slots) <= herb.keys()
    for face, lines in herb.items():
        pages.append((edition,face,len(lines),' '.join(str(l[0]) for l in lines)))
    for rule in ('strict','embedded'):
        edges = defaultdict(set)
        for pid,(name,dest,n) in pairs.items():
            src,label = labels[name]
            for face, lines in herb.items():
                for i,locus,raw in lines:
                    for a,b,fragment in hits(raw,label.replace(',','.'),rule=='strict'):
                        edges[pid].add(face)
                        matches.append((edition,rule,pid,face,i,locus,a,b,fragment,raw))
        best, multi = assign(edges,distinct), assign(edges,slots)
        for pid,(name,dest,n) in pairs.items():
            src,label = labels[name]
            allhits = [h for h in herb if h in edges[pid]]
            rows.append((edition,rule,pid,n,name,src,label,dest,int(dest in edges[pid]),
                         len(allhits),' '.join(allhits),' '.join(f for f in allhits if f in distinct),
                         best.get(pid,''),multi.get(pid,'')))
        summary.append((edition,rule,sum(d in edges[p] for p,(_,d,_) in pairs.items()),
                        sum(bool(edges[p]) for p in pairs),len(best),len(multi)))
        print(summary[-1])
save('hits.csv','edition rule pair face file_line locus start end match raw_body',matches)
save('pairs.csv','edition rule pair list_line source label_line label destination own_hit face_count faces allowed_faces best_distinct best_slots',rows)
save('pages.csv','edition face paragraphs_loci file_lines',pages)
save('summary.csv','edition rule own_hits pairs_with_any_hit maximum_distinct maximum_slots',summary)
