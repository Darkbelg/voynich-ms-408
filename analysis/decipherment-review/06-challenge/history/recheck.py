"""Recount written edition sequences from the local sources only. Python 3."""
import ast
import csv
import gzip
import re
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[3]
ARCHIVE = PROJECT / 'analysis/bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz'
LIST = PROJECT / 'analysis/plant-precedents/jon/record/tools/s128_p72_label_partner.py'
assignments = []
for number, line in enumerate(LIST.read_text().splitlines(), 1):
    if 108 <= number <= 125:
        pair, _, face, [label], _ = ast.literal_eval(line.strip().rstrip(','))
        assignments.append((pair, number, face, label))
assert len(assignments) == 18

def latin():
    blocks, titles = {}, []
    active = False
    def clean(s):
        return re.sub('[^a-zë]', '', re.sub(r'{{.*?}}', '', s).lower())
    with gzip.open(ARCHIVE, 'rt', encoding='utf8') as stream:
        for i, line in enumerate(stream, 1):
            title = re.fullmatch(r'==[IVXL]+\.\s*(.+?)\.==', line.strip())
            if title:
                index = len(blocks) + 1
                face = str(index)
                blocks[face] = []
                if 51 <= index <= 68:
                    titles.append((face, '', face, title[1], i, title[1], clean(title[1])))
            elif '<poem>' in line:
                active = True
            elif '</poem>' in line:
                active = False
            elif active and clean(line):
                blocks[face].append((i, clean(line)))
    assert len(blocks) == 77 and len(titles) == 18
    return blocks, titles

def edition(name):
    path = PROJECT / 'handoff/sources' / (name + '-n.txt')
    blocks, labels = {}, {label: None for _, _, _, label in assignments}
    face = None
    with path.open(encoding='latin1') as stream:
        for i, line in enumerate(stream, 1):
            header = re.match(r'^<(f\w+)>', line)
            if header:
                face = header[1] if '$I=H' in line and not header[1].startswith('f73') else None
                if face:
                    blocks[face] = []
                continue
            locus = re.match(r'^<(f\w+\.\d+),.(\w\w)>\s*', line)
            if not locus:
                continue
            if locus[1] in labels:
                raw = line[locus.end():].strip()
                joined = re.sub(r'^<![^>]*>', '', raw).replace('.', '').replace(',', '')
                assert re.fullmatch("[a-z']+", joined) and labels[locus[1]] is None
                labels[locus[1]] = (i, raw, joined)
            elif face and locus[2] == 'P0':
                assert locus[1].split('.')[0] == face
                body = line[locus.end():].strip().replace('<%>', '').replace('<$>', '')
                barrier = re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|', body)
                blocks[face].append((i, barrier.replace('.', '').replace(',', '')))
    blocks = {f: lines for f, lines in blocks.items() if lines}
    assert len(blocks) == 128 and all(labels.values()), (len(blocks), [l for l in labels if not labels[l]])
    return blocks, [(p, n, f, l, *labels[l]) for p, n, f, l in assignments]

def scores(cases):
    targets = [row[2] for row, _ in cases]
    return [sum(targets[(j+k) % len(targets)] in hits for j, (_, hits) in enumerate(cases))
            for k in range(len(targets))]

def write(file, fields, records):
    with (HERE / file).open('w', newline='') as f:
        out = csv.writer(f)
        out.writerow(fields.split())
        out.writerows(records)

totals, details, reduced = [], [], []
for name in ['Latin', 'ZL3b', 'IT2a']:
    pool, items = latin() if name == 'Latin' else edition(name)
    for window, part in [('all', slice(None)), ('first2', slice(2)), ('later', slice(2,None))]:
        for rule, piece in [('full', slice(None)), ('drop2', slice(-2)), ('first4', slice(4)), ('last4', slice(-4,None))]:
            cases, missing = [], set()
            for row in items:
                key = row[-1][piece]
                hits = {}
                for dest, lines in pool.items():
                    for number, body in lines[part]:
                        if key in body:
                            hits[dest] = number
                            break
                if not hits:
                    missing.add(row[-1])
                cases.append((row, hits))
                details.append((name, window, rule, *row, key, hits.get(row[2], ''), len(hits),
                                ' '.join(f'{d}:{n}' for d,n in hits.items())))
            correct, *wrong = scores(cases)
            unique = sum(list(hits) == [row[2]] for row,hits in cases)
            totals.append((name, len(pool), window, rule, correct, unique, sum(wrong), round(sum(wrong)/17, 2),
                           len(missing), len({row[-1] for row in items}), *wrong))
            if name != 'Latin' and rule == 'first4':
                for subset in combinations(cases, 12):
                    if len({r[-1][:4] for r,_ in subset}) == len({r[2] for r,_ in subset}) == 12:
                        count, *rest = scores(subset)
                        reduced.append((name, window, ' '.join(r[0] for r,h in cases if (r,h) not in subset),
                                        count, sum(rest), round(sum(rest)/11, 3), round(count-sum(rest)/11, 3)))
write('totals.csv','edition pool window rule paired unique offdiag mean_rotated absent distinct ' +
      ' '.join('shift'+str(i) for i in range(1,18)), totals)
write('assignments.csv', 'edition window rule id list_line target locus source_line raw joined key target_line destinations first_hits', details)
write('distinct.csv','edition window omit paired offdiag mean_rotated difference', reduced)
