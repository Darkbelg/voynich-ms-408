"""Check all recorded candidate pairs, crossing scores and summaries."""
from pathlib import Path
import gzip
import csv

HERE = Path(__file__).resolve().parent


def read(path):
    with (gzip.open(path,'rt') if path.suffix=='.gz' else path.open()) as f:
        yield from csv.DictReader(f,delimiter='\t')


def key(t):
    return t['scan'],t['row'],t['ink']


ours = {}
for r in read(HERE/'division.tsv.gz'):
    assert key(r) not in ours
    ours[key(r)] = r
n = len(ours)
errors = [0.,0.]
for t in read(HERE.parent/'divisions.tsv.gz'):
    r = ours.pop(key(t))
    for k in ['band','left','right']:
        assert r[k]==t[k],(k,key(t))
    for k in ['book','px']:
        assert r[k]==('=' if t[k] in ('none','both') else t[k]),(k,key(t))
    for a,b in [('geometry','widest'),('side1','short'),('side4','long')]:
        assert r[a]==t[b],(a,key(t))
    for j,(a,b) in enumerate([('diff1','short_diff'),('diff4','long_diff')]):
        errors[j] = max(errors[j],abs(float(r[a])-float(t[b])))
assert not ours
assert max(errors)<=1.e-10, errors
summaries = {(r['set'],r['ref']):r for r in read(HERE/'division-scores.tsv')}
m = len(summaries)
for t in read(HERE.parent/'division-scores.tsv'):
    r = summaries.pop((t['sample'],{'both':'agree'}.get(t['reference'],t['reference'])))
    for a,b in [('n','n'),('geometry','widest'),('depth1','short'),('depth4','long')]:
        assert float(r[a])==float(t[b]),(a,t)
assert not summaries
with (HERE/'division-agreement.tsv').open('w') as f:
    out = csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow(['checkedPositions','checkedSummaries','maxShortAbsError','maxLongAbsError'])
    out.writerow([n,m,*errors])
print(n,m,errors)
