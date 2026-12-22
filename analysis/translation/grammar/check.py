"""Offline references, source integrity, ledger totals and research claims."""
from pathlib import Path
import csv,gzip,re,hashlib,collections
from test import HERE,table
for f in ('README.md','prediction.md','methods.md','index.html'):
    text=(HERE/f).read_text()
    for url in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',text):
        path=''.join(url).split('#')[0]
        if path.startswith('https://'):continue
        assert (HERE/path).exists(),(f,path)
assert hashlib.sha256((HERE/'prediction.md').read_bytes()).hexdigest()==(HERE/'prediction.sha256').read_text().split()[0]
entry=next(table(HERE.parents[1]/'recipe-parallels/roots/sources.tsv'))
assert hashlib.sha256((HERE.parents[1]/'recipe-parallels/roots'/entry['path']).read_bytes()).hexdigest()==entry['sha256']
for r in table(HERE/'windows.tsv'):
    assert (HERE/r['source']).exists() and (HERE/r['crop']).exists()
assert len(list(table(HERE/'placements.tsv')))==238
assert not any(r['both_local']=='1' for r in table(HERE/'pairs.tsv'))
assert any(r['set']=='reserve' and r['placement']=='clear' and r['first']=='ring' and r['division']=='index' and r['query']=='triangle' and r['drawings']=='70 84 177 234' and r['tied_or_better']=='12' for r in table(HERE/'scores.tsv'))
with gzip.open(HERE/'variants.tsv.gz','rt') as f:
    next(f); counts=collections.Counter(line.split('\t',1)[0] for line in f)
for row in table(HERE/'queries.tsv'):
    assert counts[row['id']]==int(row['all'])
    if row['focus']=='133':assert row['prose_f27r']=='0'
print('Local files, predictions and query totals checked.')
