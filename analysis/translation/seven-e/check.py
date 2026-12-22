"""Align saved observations with the visual book and verify local sources."""
from pathlib import Path
import csv, hashlib, subprocess, json

here = Path(__file__).resolve().parent
root = here.parents[2]
current = root/'analysis/dictionary/10-review/visual/symbols/current'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')


def save(name, rows):
    with (here/name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


assert digest(here/'first.md') == (here/'first.sha256').read_text().split()[0]
src = [s for s in read(root/'analysis/dictionary/10-review/corpus/sources.csv') if s['order'] in ('130','161')]
assert len(src)==2
for s in src:
    s['file'] = '../../../'+s['file']
    assert digest(here/s['file']) == s['sha256']
save('sources.tsv',src)

first = {
    'A': (161101001,'G87 G3b G87 G63 G2 G296 G3b G75'),
    'B': (161102001,'G87 G63 G57 G54'),
    'C': (161103001,'G87 G63 G57 G54 G64'),
    'D': (161104001,'G87 G54 G64 G57 G63'),
    'wheel': (130222001,'G87 G63 G57 G54'),
}
choices = {start+i:(k,g) for k,(start,groups) in first.items() for i,g in enumerate(groups.split())}
loc = {int(r['ink']):r for r in read(current/'locations.tsv') if int(r['ink']) in choices}
runs = {r['word']:r for r in read(current/'words.tsv') if r['word'] in {v['word'] for v in loc.values()}}
out = subprocess.check_output(['node','analysis/parallel/inventory.cjs','--mode','parts','161','130'], cwd=root, text=True)
marks = {m['id']:m for m in map(json.loads,out.splitlines()) if m['id'] in choices}
rows = []
for i,(k,g) in choices.items():
    r,m = loc[i],marks[i]
    run = runs[r['word']]
    assert r['code'] == m['code'] == g.rstrip('b')
    assert i in map(int,run['ink'].split())
    rows.append(dict(cluster=k, scan=r['scan'], folio=r['folio'], ink=i, box=r['box'],
                     photo_choice=g, book=m['code'], variant=m['variant'], aliases=r['aliases'],
                     tentative=r['tentative'], part=m['part'], status=m['status'], run=m['word'],
                     before_run=run['before'], after_run=run['after'], book_note=r['note'],
                     viewer=f"../../reading-book/index.html#{r['scan']}/{i}/0"))
assert len(rows) == 26 and len(runs) == 5
save('mapping.tsv',rows)
print('Verified',len(src),'sources,',len(rows),'positions,',len(runs),'runs.')
