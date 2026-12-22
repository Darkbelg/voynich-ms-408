import csv,collections
from pathlib import Path
idx={int(r['order']):r for r in csv.DictReader(open('../../../../index.csv'))}
allowed=set(range(119,127))|set(range(133,145))|set(range(151,178))|set(range(184,195))|set(range(201,214))
def bb(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
old={(int(r['scan']),r['box']):bb(r) for r in csv.DictReader(open('../../08-concordance/mapping/groups.csv')) if int(r['scan']) in allowed}
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))
def save(name,rows):
 with open(name+'.tsv','w') as f:
    print(*rows[0],file=f,sep='\t')
    for r in sorted(rows,key=lambda r:int(r['scan'])):
        assert len(r)==len(rows[0]) and all(r.values()),r
        print(*r.values(),file=f,sep='\t')
rv=[r for p in sorted(Path('raw').glob('?-review.tsv')) for r in read(p)]
assert len(rv)==len(allowed) and {int(r['scan']) for r in rv}==allowed
for r in rv:
 n=int(r['scan'])
 if n==157:
    r['outstanding']=r['outstanding'].replace('Left panel repeats scan 155.','Left panel has different opening rows from 155.')
    r['checked']+=' Added two partial rows on the underlying sheet and both numeral groups.'
 if n==155:r['outstanding']=r['outstanding'].replace('Side sliver and folio number left outside main text.','Side fragments and number indexed separately. Upper left pattern unclear.')
 if n==156:r['checked']+=' Also recovered the low group between G40.7 and M20.'
 if n==126:r['checked']+=' Consolidated crosswise detections at right blue tip and reboxed second arc.'
ed=[r for p in sorted(Path('raw').glob('?-edits.tsv')) for r in read(p)]
ed.extend(r for r in read('raw/lead-edits.tsv') if r['scan'] in ('155','157') or (r['scan']=='156' and r['replaces']=='-') or (r['scan']=='126' and 'G67.' not in r['replaces']))
for r in ed:
 if r['scan']=='160' and r['replaces']=='G15.1':r['replaces']='G14.1 G15.1'
 if r['scan']=='176' and r['replaces']=='G17.2':r['replaces']='G17.2 G15.1 G16.3'
used={};groups=collections.Counter();actions=collections.Counter();seen=set()
for r in ed:
 n=int(r['scan']);a,b,c,d=bb(r);act=r['action'];ks=r['replaces']
 assert n in allowed and 0<=a<c<=int(idx[n]['width']) and 0<=b<d<=int(idx[n]['height']) and r['turn'] in ['0','90','180','270'] and act in ['draw','exclude'],r
 assert (n,bb(r)) not in seen,r
 seen.add((n,bb(r)))
 if act=='exclude':assert old[n,ks]==bb(r),r
 if ks!='-':
    for k in ks.split():
        assert (n,k) in old,r
        assert used.setdefault((n,k),(ks,act))==(ks,act),r
    groups[n,ks]+=1
 actions['new' if ks=='-' else act]+=1
print(len(rv),len(ed),len(old),len(used),len(old)-len(used)+actions['draw']+actions['new'],actions,'scans',len(set(r['scan'] for r in ed)),'multiple outputs',sum(v>1 for v in groups.values()),'multiple inputs',sum(' ' in k for n,k in groups))
save('review',rv);save('edits',ed)
