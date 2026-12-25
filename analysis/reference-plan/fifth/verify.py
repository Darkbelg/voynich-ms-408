"""Check the evidence links, recorded readings and reported totals."""
from pathlib import Path
import csv, hashlib, re
from urllib.parse import unquote
d=Path(__file__).resolve().parent
def read(name):
    with open(d/name) as f:return list(csv.DictReader(f,delimiter='\t'))
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
count=0
for p in [*d.rglob('*.md'),d/'index.html']:
    for x in re.findall(r'\]\(([^)]+)\)' if p.suffix=='.md' else r'(?:src|href)="([^"]+)"',p.read_text()):
        u=x.split('#')[0].strip()
        if u and not u.startswith(('https://','http://')):
            assert (p.parent/unquote(u)).exists(),(p,u)
            count+=1
print(count,'local links')
from collections import Counter
import struct
for r in read('sources.tsv'):assert digest(d/r['local'])==r['sha256']
for r in read('sites.tsv'):
    assert (d/'ink'/(r['detail']+'.png')).exists()
for p in (d/'ink').glob('*-line.png'):
    assert struct.unpack('>II',p.read_bytes()[16:24])==(260,134)
assert len(list((d/'readers').glob('*.md')))==46
assert [r['cups'] for r in read('clock/rays.tsv') if r['set']=='inner']==list('0123')
assert [r['second'] for r in read('replication/sites.tsv') if r['scan']=='126' and int(r['segment']) in (53,60,67,74)]==list('0122')
assert Counter(r['second'] for r in read('replication/sites.tsv'))=={'':44,'0':24,'1':17,'2':10}
qr=[r for r in read('replication/summaries.tsv') if r['mode']=='second' and r['probe']=='quarter']
assert (len(qr),sum(int(r['attempts']) for r in qr),sum(int(r['complete']) for r in qr))==(9,20,4)
assert [r['exact'] for r in read('placement.tsv') if r['test'].endswith('-second')]==['4','8']
assert [r['windows'] for r in read('order.tsv')]==['28','283','58','445']
assert len(read('intervals.tsv'))==37
assert [r['exact_on_rim'] for r in read('words.tsv') if r['exact_on_rim']]==['124030010']
assert [r['outside_scan'] for r in read('words.tsv') if r['item']=='124040001']==['204']
cases=[r for r in read('ordinary.tsv') if r['before']=='G87' and r['after']=='G64 G75']
assert Counter(r['cups'] for r in cases)=={'0':2,'1':247,'2':191,'3':13}
assert [r['cups'] for r in cases if r['scan']=='138' and r['line']=='7']==list('2121')
assert [r['pairs'] for r in read('pairs.tsv')]==['13','4','4','4','12','4','4','4']
assert not any(r['scan'] in ('124','138') for r in read('follow.tsv'))
print('Verified',len(read('sources.tsv')),'original scans,',len(read('sites.tsv')),'locations, 46 reports, both wheels and counts in ordinary lines')
# The working book covers more sites than the set of locally mounted TIFFs.
# No missing source is allowed for material linked as a local photograph.
existing=set()
for ledger in d.rglob('sources.tsv'):
    for row in read(ledger):
        path=(ledger.parent/(row.get('local') or row['path'])).resolve()
        if path.is_file():
            if path not in existing:assert digest(path)==row['sha256'],path
            existing.add(path)
        else:
            assert row.get('checked')=='0' or row.get('state')=='unextracted in local checkout' or row.get('present')=='False',path
assert [r['first']+r['next'] for r in read('follow.tsv') if r['mode']=='index' and r['scan']=='193' and r['first']!=r['next']]==['12','21']
top=Path(__file__).resolve().parents[3]
for item in ['HYPOTHESES.md',*list((top/'analysis/section-questions').glob('*.md'))]:
    source=top/item
    for target in re.findall(r'\]\(([^)]+)\)',source.read_text()):
        if 'reference-plan/fifth/' in target:
            assert (source.parent/target.split('#')[0]).exists(),target
assert {p.name for p in (d/'readers').glob('*.md')}==set(re.findall(r'\(readers/([^)]+\.md)\)',(d/'readers.md').read_text()))
print('Verified',len(existing),'distinct local source files across all study ledgers and all links to the study from the register and questions')
