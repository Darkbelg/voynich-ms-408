"""Descriptive comparison of paired quality terms, after seeing the four rays."""
from pathlib import Path
import hashlib,csv
from itertools import product
d=Path(__file__).resolve().parent
a=d.parents[2]
def rows(p,sep='\t'):
    with p.open() as f:return list(csv.DictReader(f,delimiter=sep))
def save(p,keys,data):
    with (d/p).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split());w.writerows(data)
p=a/'claim-review/packets/work/a-31-wind.jpg'
q=next(r for r in rows(a/'manuscript-shelf/sources.tsv') if r['local']=='originals/ljs449/ljs449.pdf')
b=next(r for r in rows(a/'bouchard-overlap/sources.csv',',') if r['local_path'].endswith('/2026-12-14-rose-des-vents/RAPPORT.md'))
assert hashlib.sha256((d/'RAPPORT.txt').read_bytes()).hexdigest()==b['sha256']
save('sources.tsv','path url publisher version date status sha256',[
 ['../../../manuscript-shelf/'+q['local'],q['original_url'],q['institution'],q['version'],'2026-12-24','Restored from original URL. Verified against previous ledger.',q['sha256']],
 ['../../../claim-review/packets/work/'+p.name,'https://ia600805.us.archive.org/27/items/ljs449/ljs449.pdf#page=6','University of Pennsylvania Libraries, Kislak Center','LJS 449, PDF p.6','2026-12-21','Earlier review JPEG. Source digest '+q['sha256'],hashlib.sha256(p.read_bytes()).hexdigest()],
 ['RAPPORT.txt',b['original_url'],b['publisher'],b['commit'],b['retrieval_date'],'extracted from local project archive',b['sha256']]])
r={int(i['segment']):i['codes'].split() for i in rows(d.parent/'clock/rays.tsv') if i['scan']=='124'}
def common(a,b,allow):
    result=[]
    for i,j in product(range(len(a)),range(len(b))):
        k=0
        while i+k<len(a) and j+k<len(b) and (a[i+k]==b[j+k] or (allow and '?' in (a[i+k],b[j+k]))):
            k+=1
        if k:result.append((k,' '.join(a[i:i+k]),' '.join(b[j:j+k])))
    return max(result or [(0,'','')])
out=[]
for mode,items in [('inside',[(32,36),(36,40),(40,44),(44,32)]),('outside',[(33,37),(37,41),(41,45),(45,33)]),('spanning star',[(32,36),(36,40),(40,44),(44,32)]),('intervening arms',[(34,35),(38,39),(42,43),(46,31)])]:
    for s,t in items:
        x,y=r[s],r[t]
        if mode=='spanning star':x=x+r[s+1];y=y+r[t+1]
        k,a0,b0=common(x,y,False)
        out.append([mode,s,t,k,common(x,y,True)[0],a0,b0])
save('pairs.tsv','comparison segment1 segment2 longest wildcard_max portion1 portion2',out)
def pieces(s,mode):
    for t in ((s,s+1) if mode=='either' else (s,)):
        for i in range(len(r[t])-1):
            yield frozenset([(t,i),(t,i+1)]),tuple(r[t][i:i+2])
test=[]
for mode,start in [('inside',32),('outside',33),('either',32)]:
    possibilities=[]
    for s,t in ((start,start+4),(start+4,start+8),(start+8,start+12),(start+12,start)):
        possibilities.append([(i|j,k) for i,k in pieces(s,mode) for j,l in pieces(t,mode) if k==l])
    matches=[p for p in product(*possibilities) if len(set.union(*(set(i) for i,k in p)))==16 and len({k for i,k in p})==4]
    test.append([mode,*[len(p) for p in possibilities],len(matches)])
save('disjoint.tsv','mode NE_SE SE_SW SW_NW NW_NE distinct_disjoint_cycles',test)
def cycles(order):
    choices=[]
    for s,t in zip(order,order[1:]+order[:1]):
        choices.append([(i|j,k) for i,k in pieces(s,'either') for j,l in pieces(t,'either') if k==l])
    return [[','.join(' '.join(k) for i,k in p), ' / '.join(' '.join('%s.%s'%(t,x+1) for t,x in sorted(i)) for i,k in p)] for p in product(*choices) if len(set.union(*(set(i) for i,k in p)))==16 and len({k for i,k in p})==4]
save('cycles.tsv','order pair_IDs segments_and_positions',[[str(order),*x] for order in [(32,36,40,44),(32,36,44,40),(32,40,36,44)] for x in cycles(order)])
