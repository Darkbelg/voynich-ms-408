"""Cross-check the report and offline paths against the generated files."""
from measure import *
import re
from urllib.parse import unquote
for p in [Path('README.md'),Path('methods.md'),Path('plan.md'),Path('index.html'),*Path('readers').glob('*.md')]:
    links=re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',p.read_text())
    for item in links:
        s=unquote(''.join(item))
        if s.startswith(('https:','http:','#')):continue
        ref=(p.parent/s.split('#')[0].split('?')[0])
        assert ref.is_file(),(p,ref)
for row in read('sources.tsv'):
    p=Path(row['local_path'])
    with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==row['sha256']
rates=read('results/rates.tsv')
for policy in ('book','join','clear','full'):
    part=[r for r in rates if r['policy']==policy]
    total=part[0]
    for k in list(total)[2:]:
        assert sum(int(x[k]) for x in part if x['sample'].isdigit())==int(total[k])
    assert int(total['ABAB'])==sum(r['policy']==policy and r['split']=='0' and r['k']=='4' and r['kind']=='alt' for r in read('results/matches.tsv'))
for row in read('results/shuffle.tsv'):
    ref=next(r for r in rates if r['policy']==row['policy'] and r['sample']=='all')
    if row['measure'] in ref:assert int(ref[row['measure']])==int(row['observed'])
pred=read('results/predictions.tsv')
assert len(pred)==len({r['run'] for r in pred})==19034
assert [sum(d[k]==d['target'] for d in pred) for k in ('mode','adapted','two_back')]==[783,785,291]
assert sum(d['mode']!=d['adapted'] for d in pred)==195
assert all(int(d['fold'])==fold(int(d['scan'])) for d in pred)
assert all(float(d['bits_gain'])<1 for d in read('results/prediction.tsv') if d['fold']=='all')
assert [r['row'] for r in read('results/seven-guides.tsv') if r['scan']=='200']==['10','21','45','47']
assert len(read('results/seven-guides.tsv'))==10
assert all((p.parent/(p.stem+'-'+i+'.md')).exists() for p in Path('readers').glob('*.tsv') for i in 'ab')
assert len(list(Path('readers').glob('*.tsv')))==6
assert [r['scan'] for r in read('results/aligned-pairs.tsv') if r['above']=='2']==['170','200']
print('Verified links, hashes, packet coverage, window counts, shuffles, predictions and examples.')
