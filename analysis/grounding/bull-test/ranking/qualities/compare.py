"""Rebuild plant-panel comparisons using the Python 3 standard library."""
from collections import defaultdict
import csv
from hashlib import sha256
from math import comb
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
RUNS = '../runs.tsv'
CANDIDATES = '../../../../qualities/candidates.csv'
FORMS = {'A': '▲■✦▼▼▷', 'B': '▲■◆▲◈'}
# Positive scores point towards the proposed quality.
OUTCOMES = {'cold': ('heat', -1), 'dry': ('moisture', -1), 'joint': ('cold dry', 1)}


def read(path):
    with (HERE / path).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t' if path.endswith('.tsv') else ',')


def save(name, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        out.writeheader()
        for row in rows:
            out.writerow({k: round(v, 6) if isinstance(v, float) else v for k, v in row.items()})


def score(drawings, outcome, mode):
    """Normalize visual weights by drawing, then pool usable evidence on a panel."""
    key, sign = OUTCOMES[outcome]
    num = den = 0
    for candidates in drawings.values():
        weights = [float(c['visual']) if mode == 'all' else int(c['rank'] == '1')
                   for c in candidates]
        for c, w in zip(candidates, weights):
            if c[key] and w:
                support = w * float(c[key + ' support']) / sum(weights)
                num += sign * float(c[key]) * support
                den += support
    return num / den if den else None


def build():
    plants = defaultdict(lambda: defaultdict(list))
    for c in read(CANDIDATES):
        if not c['drawing'].startswith('#'):
            plants[c['folio']][c['drawing']].append(c)
    assert len(plants) == 129 and sum(map(len, plants.values())) == 134
    by_panel = defaultdict(list)
    previous = None
    for r in read(RUNS):
        if r['use'] != '1' or r['section'] != 'plant':
            previous = None  # Never bridge an excluded run.
            continue
        if previous and previous['panel'] == r['panel']:
            assert (previous['signs'], r['signs']) != (FORMS['A'], FORMS['B']), 'Check new adjacent pair'
        by_panel[r['panel']].append(r)
        previous = r
    assert by_panel.keys() == plants.keys(), by_panel.keys() ^ plants.keys()
    rows = []
    for panel, runs in by_panel.items():
        scans = {int(r['scan']) for r in runs}
        assert len(scans) == 1
        scan = scans.pop()
        drawings = plants[panel]
        row = dict(panel=panel, scan=scan, drawings=len(drawings), eligible=len(runs),
                   leaders=' | '.join(c['taxon'] for g in drawings.values() for c in g if c['rank'] == '1'))
        for label, signs in FORMS.items():
            hits = [(i, r) for i, r in enumerate(runs) if r['signs'] == signs]
            row[label] = len(hits)
            row[label+'_firm'] = sum(r['firm'] == '1' for i, r in hits)
            row[label+'_opening'] = sum(4 * i < len(runs) for i, r in hits)
            row[label+'_runs'] = ' '.join(r['run'] for i, r in hits)
        for mode in ('all', 'lead'):
            for outcome in OUTCOMES:
                row[mode+'_'+outcome] = score(drawings, outcome, mode)
        rows.append(row)
    return rows


def stratum(r):
    # Consecutive 32-scan blocks starting with scan 1 and powers of two in length.
    return (r['scan'] - 1) // 32, r['eligible'].bit_length()


def compare(group, contrast, mode, outcome, edge, panels):
    key = mode + '_' + outcome
    threshold = .5 if outcome == 'joint' else 0
    cells = defaultdict(lambda: [[], []])
    for r in panels:
        val = r[key]
        a, b = bool(r['A'+edge]), bool(r['B'+edge])
        if val is None or (contrast == 'B only vs A only' and a == b):
            continue
        present = {'A': a, 'B': b, 'both': a and b, 'B only vs A only': b}[contrast]
        cells[stratum(r)][int(present)].append(val)

    result = dict(sample=group, rule=edge[1:] or 'eligible', model=mode, form=contrast, quality=outcome)
    for i, label in ((1, 'with'), (0, 'without')):
        vals = [v for pair in cells.values() for v in pair[i]]
        result[label+'_n'] = len(vals)
        result[label+'_positive'] = sum(v > threshold for v in vals)
        result[label+'_mean'] = mean(vals) if vals else None
        result[label+'_any_joint'] = sum(v > 0 for v in vals) if outcome == 'joint' else None

    # Each exposed panel contributes one vote and its controls' mean contributes the other.
    dist = {0: 1}
    n_pos = with_n = without_n = expected = 0
    for controls, hits in cells.values():
        if not controls or not hits:
            continue
        n, m = len(controls), len(hits)
        x = sum(v > threshold for v in hits)
        y = sum(v > threshold for v in controls)
        n_pos += x
        with_n += m
        without_n += n
        expected += m * y / n
        # Exact one-sided null reference, conditioning on margins in each stratum.
        # Overlapping botanical references and leaves weaken exchangeability.
        counts = defaultdict(int)
        for k in range(max(0, x+y-n), min(m, x+y)+1):
            ways = comb(m, k) * comb(n, x+y-k)
            for total, weight in dist.items():
                counts[total+k] += weight * ways
        dist = counts
    result.update(matched_with=with_n, matched_without=without_n, matched_positive=n_pos,
                  expected_from_controls=expected if with_n else None,
                  matched_difference=(n_pos-expected)/with_n if with_n else None,
                  upper_tail=sum(v for k, v in dist.items() if k >= n_pos) / sum(dist.values()) if with_n else None)
    return result


if __name__ == '__main__':
    rows = build()
    save('plants.tsv', rows)
    checks = []
    for name, sample, mode, edge in [
        ('plant', rows, 'all', ''), ('plant', rows, 'lead', ''),
        ('plant', rows, 'all', '_firm'), ('plant', rows, 'all', '_opening'),
        ('single', [r for r in rows if r['drawings'] == 1], 'all', ''),
        ('early', [r for r in rows if 4 <= r['scan'] <= 113], 'all', '')]:
        print(name, mode, edge, len(sample), sum(r['eligible'] for r in sample),
              [(sum(r[k+edge] for r in sample), sum(bool(r[k+edge]) for r in sample)) for k in FORMS],
              sum(bool(r['A'+edge] and r['B'+edge]) for r in sample))
        for contrast in ('A', 'B', 'both', 'B only vs A only'):
            for outcome in OUTCOMES:
                checks.append(compare(name, contrast, mode, outcome, edge, sample))
    save('comparisons.tsv', checks)
    (HERE / 'inputs.sha256').write_text(''.join(f'{sha256((HERE / rel).read_bytes()).hexdigest()}  {rel}\n'
        for rel in (RUNS, CANDIDATES)))
