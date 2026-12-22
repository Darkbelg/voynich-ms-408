"""Cross-check finished outputs. No model or selection code is imported."""
import csv
import gzip
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compare(published, replica, known):
    mine = {}
    for r in csv.DictReader(replica, delimiter='\t'):
        start = r['first' if r['side'] == 'right' else 'last']
        n = r['length'] if r['task'] != 'next' else '3'
        key = (r['side'], start, n, r['train'], r['task'])
        assert key not in mine
        mine[key] = r
    rows = 0
    predictions = 0
    for p in csv.DictReader(published, delimiter='\t'):
        rows += 1
        for prefix, train in (('', 'other'), ('strict', 'restricted')):
            task = dict(gap='mask', free='next')[p['test']]
            key = p['side'], p['start'], p['n'], train
            r = mine.pop((*key, task))
            for field in ('scan', 'leaf', 'reserve', 'k', 'far'):
                assert p[field] == r[field], (key, field, p[field], r[field])
            assert p['full'] == r['all3'], (key, 'full')
            if known:
                assert p['actual'] == r['truth'], key
            baseline = mine.pop((*key, 'given')) if task == 'mask' else r
            for src, dst, item in (('three','fixed3',r), ('exact','exact',r),
                                  ('back','backoff5',r), ('fixed','fixed3',baseline)):
                predictions += 1
                for a, b in (('', 'guess'), ('N','n'), ('Votes','votes'), ('D','d')):
                    expected = p[prefix+src+a]
                    found = item[dst+'_'+b]
                    assert expected == found, (key, task, src, b, expected, found)
    assert not mine, len(mine)
    print(rows, 'rows and', predictions, 'predictions agree')


if __name__ == '__main__':
    with gzip.open(HERE/'known.tsv.gz', 'rt') as f, open(HERE.parent/'flank22/test.tsv') as g:
        compare(g, f, True)
    with open(HERE/'unknown.tsv') as f, open(HERE.parent/'flank22/predicted.tsv') as g:
        compare(g, f, False)
