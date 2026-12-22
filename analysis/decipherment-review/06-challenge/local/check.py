"""Recompute the Lf-to-P0 screen from the two offline editions."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parents[3] / 'handoff/sources'
PANELS = 'f88r f88v f89r1 f89r2 f89v2 f89v1 f99r f99v f100r f100v f101v f102r1 f102r2 f102v2 f102v1'.split()
SEEN = {'f99r', 'f99v'}
EDITIONS = ('ZL3b', 'IT2a')
MODES = ('exact', 'joined', 'joined_firm')
VALID = re.compile('[a-z]+(?:[.,][a-z]+)*')


def write(name, columns, rows):
    with (HERE / name).open('w', newline='') as target:
        writer = csv.writer(target, delimiter='\t', lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def key(s, mode):
    return s if mode == 'exact' else re.sub('[.,]', '', s)


def panel(locus):
    return locus.split('.')[0]


def spans(raw, mode):
    # Break on paragraph markup, interruption signs and recorded gaps/tears.
    for segment in re.split(r'<(?:%|\$|-|!gap[^>]*|!tear)>', raw):
        segment = segment.strip('.,')
        parts = re.split('([.,])', segment)
        for i in range(0, len(parts), 2):
            if mode == 'joined_firm' and i and parts[i-1] == ',':
                continue
            for j in range(i, len(parts), 2):
                if not re.fullmatch('[a-z]+', parts[j]):
                    break
                if mode == 'joined_firm' and j+1 < len(parts) and parts[j+1] == ',':
                    continue
                yield ''.join(parts[i:j+1])


def load(edition):
    labels, lines = {}, {}
    raw_rows = []
    counts = defaultdict(Counter)
    with (SOURCES / (edition + '-n.txt')).open() as source:
        for n, line in enumerate(source, 1):
            m = re.fullmatch(r'<(f\d+[rv]\d*\.\d+),.(Lf|P0)>\s+(.+)', line.rstrip())
            if not m or panel(m[1]) not in PANELS:
                continue
            locus, kind, raw = m.groups()
            page = panel(locus)
            counts[page][kind] += 1
            if kind == 'Lf':
                cleaned = re.sub(r'^<!\d+[a-z]?>', '', raw)
                if VALID.fullmatch(cleaned):
                    labels[locus] = cleaned
                    counts[page]['valid'] += 1
                    status = 'eligible'
                else:
                    status = 'interruption' if '<->' in cleaned else 'nonliteral'
            else:
                lines[locus] = raw
                counts[page]['single'] += sum(bool(re.fullmatch('[a-z]+', s)) for s in spans(raw, 'exact'))
                status = 'search'
            raw_rows.append([edition, n, locus, kind, status, raw])
    assert all(counts[p]['Lf'] and counts[p]['P0'] for p in PANELS)
    return labels, lines, raw_rows, counts


def index(lines, mode):
    hits = defaultdict(dict)
    for locus, raw in lines.items():
        for span in spans(raw, mode):
            hits[key(span, mode)].setdefault(locus, []).append(span)
    return hits


inputs = {e: load(e) for e in EDITIONS}
write('inputs.tsv', 'edition source_line locus kind status raw', (r for _, _, rows, _ in inputs.values() for r in rows))
write('size.tsv', 'edition panel Lf eligible P0 plain_groups',
      ([e, p, *[c[p][k] for k in ('Lf', 'valid', 'P0', 'single')]] for e, (_, _, _, c) in inputs.items() for p in PANELS))
matches, summary, controls, pairs = [], [], [], []
z, t = EDITIONS
for mode in MODES:
    variants = {}
    for e, (labels, lines, _, _) in inputs.items():
        lookup = index(lines, mode)
        variants[e] = {}
        for loc, label in labels.items():
            hits = lookup.get(key(label, mode), {})
            variants[e][loc] = set(hits)
            matches.append([mode, e, loc, label, len({panel(h) for h in hits}),
                            ' '.join(h + '=' + ','.join(v) for h,v in hits.items())])
    agreed = {}
    for loc, hz in variants[z].items():
        if loc not in variants[t]:
            continue
        label = key(inputs[z][0][loc], 'joined')
        if label != key(inputs[t][0][loc], 'joined'):
            continue
        ht = variants[t][loc]
        common = hz & ht
        possible = {panel(h) for h in hz | ht}
        agreed[loc] = common
        pairs.append([mode, loc, label, ' '.join(sorted(common)), ' '.join(sorted(possible)),
                      int(any(panel(h) == panel(loc) for h in common)), int(bool(common) and possible == {panel(loc)})])
    variants['both'] = agreed
    for e, row in variants.items():
        for sample in ['all', 'outside99']:
            group = [loc for loc in row if sample == 'all' or panel(loc) not in SEEN]
            any_hit = local = exclusive = 0
            for loc in group:
                pages = {panel(h) for h in row[loc]}
                possible = pages if e != 'both' else {panel(h) for h in variants[z][loc] | variants[t][loc]}
                any_hit += bool(pages)
                local += panel(loc) in pages
                exclusive += bool(pages) and possible == {panel(loc)}
            summary.append([mode, e, sample, len(group), any_hit, local, exclusive])
            if e != 'both':
                continue
            # Rotate targets inside each subset. Competitors still include all 15.
            order = [p for p in PANELS if sample == 'all' or p not in SEEN]
            for offset in range(len(order)):
                shifted = dict(zip(order, order[offset:] + order[:offset]))
                assigned, unique = [], []
                for loc in group:
                    target = shifted[panel(loc)]
                    if any(panel(h) == target for h in row[loc]):
                        assigned.append(loc)
                        if all(panel(h) == target for h in variants[z][loc] | variants[t][loc]):
                            unique.append(loc)
                controls.append([mode, sample, offset, len(assigned), len(unique), ' '.join(assigned), ' '.join(unique)])
write('labels.tsv', 'mode edition locus label panels matches', matches)
write('pairs.tsv', 'mode locus joined same_lines union_panels local unique', pairs)
write('summary.tsv', 'mode edition sample eligible anywhere local unique', summary)
write('controls.tsv', 'mode sample shift local unique local_loci unique_loci', controls)
