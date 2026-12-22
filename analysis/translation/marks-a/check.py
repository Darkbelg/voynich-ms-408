"""Check the frozen observations, sources and current assignment."""
import csv
import hashlib
from pathlib import Path
import math
import re
import subprocess

here=Path(__file__).resolve().parent
repo=here.parents[2]
current=repo/'analysis/dictionary/10-review/visual/symbols/current'
subprocess.run(['sha256sum','--check','first.sha256','guides.sha256'],cwd=here,check=True)
def rows(path, delimiter='\t'):
    with path.open(newline='') as f:
        yield from csv.DictReader(f,delimiter=delimiter)

source=next(r for r in rows(repo/'index.csv',',') if r['order']=='125')
assert hashlib.sha256((repo/source['file']).read_bytes()).hexdigest()==source['sha256']
assert source['yale_original_url'] in (here/'README.md').read_text()
counts=[]
for r in rows(here/'initial.tsv'):
    if not r['strip_x_at_sample_y']: continue
    y=int(r['strip_y'])
    xs=list(map(int,r['strip_x_at_sample_y'].split()))
    coords=r['original_xy_approx'].split()
    if r['feature'].isdigit(): counts.append(len(xs))
    for x,point in zip(xs,coords,strict=True):
        u,v=map(int,point.split(','))
        assert abs(1450+(x-178)*math.cos(math.pi/6)+(y+289)/2-u)<1
        assert abs(1220-(x-178)/2+(y+289)*math.cos(math.pi/6)-v)<1
assert counts==[4,4,4,5,5,4]
locs=[r for r in rows(current/'locations.tsv') if r['ink']=='125025001']
assert len(locs)==1 and locs[0]['status']=='open' and locs[0]['box']=='1475 1288 2001 1668'
assert not any(locs[0][field] for field in ('aliases','part','variant','code'))
assert any(r['ink']=='125025001' for r in rows(current/'held.tsv'))
assert any(r['ink']=='125025001' for r in rows(current/'words.tsv'))
assert any(r['code']=='G8' for r in rows(current/'key.tsv'))
for p in here.glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if not path.startswith('https://'):
            assert (here/path.split('#')[0]).is_file(),path
print('Image, coordinate conversion and local links verified. 125025001 remains open.')
