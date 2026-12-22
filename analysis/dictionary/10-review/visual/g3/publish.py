"""Combine independent left-tip observations. Unexamined G3s have no entry."""
from collections import Counter
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parents[3]

def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def publish():
    records = {}
    def add(ink, scan, box, left, source):
        assert left in ('R','N','P','?','-')
        code = {'N':'G3a', 'R':'G3b'}.get(left, 'G3u')
        row = dict(ink=ink, scan=scan, box=box, code=code, left=left)
        if ink in records:
            previous = records[ink]
            assert all(previous[k] == v for k,v in row.items()), (previous, row)
            source = previous['source'] + '+' + source
        records[ink] = dict(**row, source=source)
    for path, source, votes in [
        ('grounding/left-loop/merged.tsv','left-loop',('a','b')),
        ('dictionary/10-review/visual/g3/canisters.tsv','canisters',('a','b')),
        ('interchange/heads/scored.tsv','heads',('left_1','left_2'))]:
        for r in read(ANALYSIS/path):
            a,b = (r[key][0] for key in votes)
            assert r['left']==(a if a==b else '-')
            add(r['ink'], r['scan'], r['box'], r['left'], source)
    for r in read(HERE/'examples.tsv'):
        box = ' '.join(r[k] for k in ('left','top','right','bottom'))
        add(r['ink'], r['scan'], box, {'G3a':'N','G3b':'R'}[r['code']], 'guide')
    rows = sorted(records.values(),key=lambda r:(int(r['scan']),int(r['ink'])))
    with (HERE/'catalogue.tsv').open('w') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(len(rows),Counter(r['code'] for r in rows))

if __name__=='__main__':
    publish()
