"""Verify the reported counts and probe both plant-part terms in the label register."""
import csv, re
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
def read(name):
    with (HERE/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
labels=read('../labels/register.tsv')
def contains(words,query):
    seq=words.split()
    return any(seq[i:i+len(query)]==query for i in range(len(seq)))
def ids(q):return [r['id'] for r in labels if contains(r['codes'],q.split())]
assert ids('G2 G87 G63')==['F034','F038','F044','F115','F116','F133','F143']
assert ids('G2 G57 G799')==[]
assert all(r['part']=='mixed' for r in labels if r['id'] in ids('G2 G87 G63'))
assert len(set(r['label_id'] for r in labels if r['label_id']))==187
controls=[r for r in read('candidates.tsv') if r['division']=='run' and r['early_control']=='1']
close=[r for r in controls if r['close_length']=='1']
assert len(controls)==110 and len(close)==24
assert sum(int(r['AA_B1'])>0 for r in controls)==18
assert sum(int(r['B1_AA'])>0 for r in controls)==15
assert sum(int(r['AA_B1'])>0 for r in close)==5
assert all(r['same_reversal']=='0' for r in read('outcomes.tsv'))
assert not any(int(r['result']) for r in read('alignment.tsv') if r['scan']=='43')
assert Counter(r['pattern'] for r in read('progressions.tsv'))=={'112233':2,'332211':3,'2233':421,'423222':5}
assert [r['scan'] for r in read('unit.tsv') if len(r['pattern'])==10]==['109','143','190']
assert not read('fractions.tsv')
for f in ['README.md','index.html','predictions.md','further.md']:
    for a,b in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',(HERE/f).read_text()):
        p=(a or b).split('#')[0]
        if not p.startswith('http'):assert (HERE/p).exists(),p
for file in HERE.glob('*.tsv'):
    for row in read(file):
        if row.get('local'): assert (HERE/row['local']).exists()
print('Report counts, labels and offline links verified.')
