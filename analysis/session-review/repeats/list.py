"""Generate a clickable concordance, with the two settings shown first."""
import csv
from collections import defaultdict
from pathlib import Path
here=Path(__file__).resolve().parent
def read(name):
    with (here/name).open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def linked(d):
    return f"[{d['panel']}.{d['row']} · {d['first']}](../../parallel/index.html?lines#{d['scan']}/0/{d['first']}/1)"
groups=defaultdict(list)
for d in read('five-seven.tsv'):
    groups[d['signs']].append(d)
def cross(ds):
    return {'vessel','late'} <= {d['region'] for d in ds}
def rank(t):
    return (not cross(groups[t]),-len(groups[t]),t)
assert len(groups)==95 and sum(cross(ds) for ds in groups.values())==4
with (here/'examples.md').open('w') as f:
    def line(text=''):print(text,file=f)
    line('# The 95 recurring sequences')
    line()
    line('[How they were counted](README.md) · [All locations and original pixel boxes](five-seven.tsv) · [Local colour scans and Yale links](../../grounding/sources.tsv)')
    line()
    line('The first four connect a page with vessels to the late text. For these four the last column asks if **that connection** survives masking disputed cups. For the others it asks if any two separate leaf groups remain. Each link gives the panel, physical row and first ink number. A single ID can represent several guides. The space shown here follows the widest internal gap in the index at both sites.')
    line()
    line('| # | Five and seven | Qualifying locations | Two examples | Survives |')
    line('|---|---|---:|---|---|')
    for num,t in enumerate(sorted(groups,key=rank),1):
        ds=groups[t]
        pairs=[(x,y) for x in ds for y in ds if x['leaf_group']!=y['leaf_group'] and (not cross(ds) or (x['region'],y['region'])==('vessel','late'))]
        x,y=max(pairs,key=lambda p:(all(d['strict']=='1' for d in p),all(d['single_segment']=='1' and d['intact_ids']=='1' for d in p),sum(int(d['left_edge'])+int(d['right_edge']) for d in p)))
        verdict='yes' if x['strict']==y['strict']=='1' else 'no'
        line(f"| {num} | {t[:5]}　{t[5:]} | {len(ds)} | {linked(x)} and {linked(y)} | {verdict} |")
