"""Revisit ambiguous boundaries without changing any reading in the book."""
from pathlib import Path
import random,csv,hashlib
d=Path(__file__).resolve().parent
a=d.parents[2]
v=a/'dictionary/10-review/visual'
p=a/'parallel/review'
def read(q,sep='\t'):
    with open(q) as f:return list(csv.DictReader(f,delimiter=sep))
def save(name,fields,rows):
    with open(d/name,'w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)
queue=[r for r in read(p/'queue.tsv') if int(r['ink']) in (61004029,197011028,197011029)]
assert len(queue)==3
save('selection.tsv',' '.join(queue[0]),[list(r.values()) for r in queue])
img={r['order']:r['file'] for r in read(a.parent/'index.csv',',')}
loc=read(v/'symbols/current/locations.tsv')
priv=[];mixed=[]
for scan in ['61','197']:
    eligible=[r for r in loc if r['word']==next(q['run'] for q in queue if q['scan']==scan)]
    controls=random.Random(408+int(scan)).sample([r['ink'] for r in eligible if r['code'] and r['tentative']=='0'],1)
    for r in eligible:
        if r['ink'] in controls or not r['code']:
            priv.append([scan,r['word'],r['ink'],'control' if r['code'] else 'held',r['code']])
            mixed.append([img[scan],r['ink'],*r['box'].split()])
save('locations.tsv','file ink left top right bottom',mixed)
save('private.tsv','scan run ink role previous',priv)
save('guide.tsv','path sha256',[(q.relative_to(a.parent),hashlib.sha256(q.read_bytes()).hexdigest()) for g in [v/'reader-guide',p/'late-guide'] for q in (g/'definitions.tsv',g/'key.png',g/'variants.png') if q.is_file()])
