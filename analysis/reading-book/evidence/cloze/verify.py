"""Reconcile two independent counts and produce inspectable reader and scan indexes."""
import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def table(path):
    with (HERE / path).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write(path, rows):
    with (HERE / path).open('w', encoding='utf-8', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def scores():
    columns = {'length': 'common', 'two': 'near', 'four': 'full'}
    results = {(r['sample'], r['method'], r['task']): r for r in table('results.tsv')
               if r['subset'] == 'all' and r['method'] in ('trial', 'physical')}
    pending = {(k, v) for k in results for v in columns}
    assert len(pending) == 24
    for row in table('independent/recount.tsv'):
        key = (row['test'].replace('reserved', 'reserve'), row['training'],
               {'length': 'whole', 'length_and_endpoints': 'middle'}[row['given']])
        pending.remove((key, row['model']))
        other = results[key]
        assert other['n'] == row['test_n']
        assert int(other['seen']) + int(row['unseen']) == int(other['n'])
        assert abs(float(other[columns[row['model']]]) - float(row['hits'])) <= .00051
    assert not pending


def check_order(path, ids):
    assert [r['ink'] for r in table(path)] == ids, path


def readers():
    leads = {r['ink']: r for r in table('restore.tsv') if r['status'] == 'unknown'}
    bowls = {r['ink']: r for r in table('../bowls/sites.tsv') if r['scan'] != '146'}
    assert len(leads) == 10 and len(bowls) == 22
    with (ROOT / 'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        scans = {r['file']: r for r in csv.DictReader(f)}
    checked, sources, pairs = set(), [], []
    for batch in ('early', 'late', 'set0', 'set1', 'set2', 'ink', '../restarts/ink'):
        folder = HERE / batch
        locations = table(folder / 'locations.tsv')
        ids = [r['ink'] for r in locations]
        assert len(ids) == len(set(ids))
        for r in locations:
            src = scans[r['file']]
            file = ROOT / src['file']
            if file not in checked:
                assert hashlib.sha256(file.read_bytes()).hexdigest() == src['sha256']
                checked.add(file)
            box = r.get('box') or ' '.join(r[k] for k in ('left','top','right','bottom'))
            x, y, right, bottom = map(int, box.split())
            assert 0 <= x < right <= int(src['width']) and 0 <= y < bottom <= int(src['height'])
            sources.append(dict(batch=folder.resolve().relative_to(HERE.parent), scan=src['order'],
                                ink=r['ink'], box=box, file=file, **{k: src[k] for k in
                                ('yale_label','image_id','institution','yale_original_url','retrieved','sha256')}))
        if batch.endswith('ink'):
            for reader in ('a.tsv', 'b.tsv'):
                if batch == 'ink':
                    check_order(folder / reader, ids)
                else:
                    spans = table(folder / reader)
                    assert [str(i) for t in spans for i in range(int(t['first']), int(t['last'])+1)] == ids
            continue
        for name in ('1-raw','2-raw','1-read','2-read','private','compare'):
            check_order(folder / (name + '.tsv'), ids)
        for t in table(folder / 'compare.tsv'):
            if t['role'] != 'target':
                continue
            if batch in ('early','late'):
                m = leads.pop(t['ink'])
                total = sum(int(m[c]) for c in ('same','empty','multi','other'))
                top = int(m['same'])
                t.update(test='span', prediction=m['guess'], support=top, total=total,
                         passes_width=int(top >= 5 and 5*top >= 4*total))
            else:
                m = bowls.pop(t['ink'])
                t.update(test='two gaps', prediction=m['gap10_mode'], support=m['gap10_top'],
                         total=m['gap10_count'], passes_width='')
            pairs.append(dict(batch=batch, **t))
    assert not leads and not bowls
    write('paired.tsv', pairs)
    write('sources.tsv', sources)
    print('24 independent scores,', len(pairs), 'targets,', len(sources),
          'review locations and', len(checked), 'Yale originals checked.')


if __name__ == '__main__':
    scores()
    readers()
