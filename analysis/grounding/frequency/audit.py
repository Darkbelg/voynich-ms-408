"""Audit the saved outputs independently of the comparison code."""
from pathlib import Path
import csv,collections,re,hashlib
base=Path(__file__).parent
def read(n):
    with open(base/n) as f:return list(csv.DictReader(f,delimiter='\t'))
groups=read('groups.tsv')
positions=read('locations.tsv')
sky=read('sky-register.tsv')
pages=read('pages.tsv')
old=read('edge-register.tsv')
inventory=read('../../dictionary/10-review/visual/symbols/words.tsv')
assert len(sky)==3251 and len(old)==69
assert set(z['run'] for z in sky)|set(z['word'] for z in old)=={z['word'] for z in inventory if 121<=int(z['scan'])<=134}
assert len({r['panel'] for r in pages if r['section']=='plant'})==129
assert len({r['scan'] for r in pages if r['section']=='plant'})==126
assert len(positions)==len({r['run'] for r in positions})==23978
assert len(groups)==len({r['signs'] for r in groups})==1296
assert sum(bool(int(r['plant'])) for r in groups)==528
assert sum(int(r['sky_and_zodiac']) for r in groups if int(r['plant']))==1984
assert sum(int(r['sky_and_zodiac']) for r in groups)==2830
assert sum(int(r['plant'])>0 and int(r['elsewhere'])==0 for r in groups)==83
sections='sky zodiac plant jars baths final diagrams other'.split()
counts=collections.Counter((r['signs'],r['section']) for r in positions)
for r in groups:
    assert all(int(r[s])==counts[r['signs'],s] for s in sections)
assert all((base.parent/r['file']).exists() for r in read('../sources.tsv'))
assert all((base/f"../../parallel/plates/{int(r['scan']):03d}.jpg").exists() for r in positions)
for filename in base.glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',filename.read_text()):
        if path.startswith('https://'):continue
        assert (base/path.split('#')[0]).exists(),(filename,path)
for r in read('../sources.tsv'):
    if int(r['order']) in [3,44,46,101,106,123,124,125,127,130,138,139,169,170,171,176,196,201]:
        with open(base.parent/r['file'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
print('Verified projection coverage, frequencies, panels, local paths and illustrated source digests.')
