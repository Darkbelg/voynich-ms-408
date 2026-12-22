"""Reconcile the archived gap reviews. Run directly from any directory."""
import csv
import gzip
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from math import comb
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
BEFORE = HERE.parent / 'arms/before.js.gz'
DIGEST = '87a079f54c10efcd0dd80f9c777924f6a84040bf00dbb552d5ceee053b8bdea4'


def table(path):
    with (HERE / path).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


@cache
def packet(batch):
    locations, one, two = [table(Path(batch) / name) for name in ('locations.tsv', '1.tsv', '2.tsv')]
    data = {}
    for loc, a, b in zip(locations, one, two, strict=True):
        assert loc['ink'] == a['ink'] == b['ink'] and loc['ink'] not in data
        data[loc['ink']] = loc, a, b
    return data


def review(cut):
    data = packet(cut['batch'])
    ink, right = cut['ink'], cut['next']
    loc, a, b = data[ink]
    nxt, r, s = data[right]
    assert list(data)[list(data).index(ink) + 1] == right and loc['file'] == nxt['file']
    assert {a['gap'], b['gap']} <= {'clear', 'close', 'doubtful'}
    outcome = a['gap'] if a['gap'] == b['gap'] else 'split'
    return dict(pair=cut['pair'], kind=cut['kind'], batch=cut['batch'], scan=cut['scan'],
                folio=cut['folio'], row=cut['row'], ink=ink, part=cut['part'], next=right,
                file=loc['file'], box=loc['box'], next_box=nxt['box'],
                g_left=cut['g_left'], g_right=cut['g_right'], earlier=cut['earlier'],
                trial=cut['trial'], box_px=cut['px'],
                left1=a['reading'], right1=r['reading'], gap1=a['gap'], px1=a['px'],
                left2=b['reading'], right2=s['reading'], gap2=b['gap'], px2=b['px'],
                outcome=outcome, mean_px=(int(a['px']) + int(b['px'])) / 2)


def pairs():
    with gzip.open(BEFORE) as f:
        assert sha256(f.read()).hexdigest() == DIGEST
    audit = {r['ink']: r for r in table('audit/cuts.tsv')}
    groups = defaultdict(dict)
    seen = set()
    for cut in table('controls.tsv'):
        assert all(cut[k] == v for k, v in audit[cut['ink']].items())
        assert (cut['scan'], cut['row']) not in seen
        seen.add((cut['scan'], cut['row']))
        assert (cut['kind'] == 'target') == (cut['joint'] == '1')
        group = groups[cut['pair']]
        assert cut['kind'] not in group
        group[cut['kind']] = review(cut)
    assert {g['target']['ink'] for g in groups.values()} == {k for k, v in audit.items() if v['joint'] == '1'}
    for g in groups.values():
        t, c = g['target'], g.get('control')
        t.update(matched='no', paired_outcomes='unmatched', target_minus_control_px='')
        if c:
            assert all(t[k] == c[k] for k in ('g_left', 'g_right'))
            for row in (t, c):
                row.update(matched='yes', paired_outcomes=t['outcome'] + '/' + c['outcome'],
                           target_minus_control_px=t['mean_px'] - c['mean_px'])
        yield t, c


def summarize(name, sample):
    targets, controls = zip(*sample)
    print(name, len(sample), 'pairs')
    for arm in (targets, controls):
        print(arm[0]['kind'], Counter(r['outcome'] for r in arm),
              'any clear', sum('clear' in (r['gap1'], r['gap2']) for r in arm))
    print('target/control', Counter(t['paired_outcomes'] for t in targets))
    delta = [t['target_minus_control_px'] for t in targets]
    print('median difference', median(delta), 'wider/tied/narrower',
          sum(d > 0 for d in delta), delta.count(0), sum(d < 0 for d in delta))
    # Conditional two-sided sign test for discordance in unanimous clear calls.
    x = sum(t['outcome'] == 'clear' and c['outcome'] != 'clear' for t, c in sample)
    y = sum(c['outcome'] == 'clear' and t['outcome'] != 'clear' for t, c in sample)
    p = min(1, 2 * sum(comb(x+y, k) for k in range(min(x, y)+1)) / 2**(x+y))
    print('unanimous clear target only/control only', x, y, 'exact p', p)


def main():
    all_pairs = list(pairs())
    matched = [(t, c) for t, c in all_pairs if c]
    assert len(all_pairs) == 22 and len(matched) == 20
    records = [row for pair in all_pairs for row in pair if row]
    with (HERE / 'ink-results.tsv').open('w', encoding='utf-8') as f:
        out = csv.DictWriter(f, fieldnames=records[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(records)
    print('all targets', Counter(t['outcome'] for t, _ in all_pairs))
    print('unmatched', [(t['pair'], t['ink'], t['outcome']) for t, c in all_pairs if not c])
    print('reader calls', Counter((r['gap1'], r['gap2']) for r in records))
    summarize('all', matched)
    summarize('through 134', [(t, c) for t, c in matched if int(t['scan']) <= 134])
    summarize('after 134', [(t, c) for t, c in matched if int(t['scan']) > 134])
    summarize('same scan', [(t, c) for t, c in matched if t['scan'] == c['scan']])
    summarize('both unmarked', [(t, c) for t, c in matched if t['trial'] == c['trial'] == 'none'])
    summarize('both resolved', [(t, c) for t, c in matched if 'split' not in (t['outcome'], c['outcome'])])


if __name__ == '__main__':
    main()
