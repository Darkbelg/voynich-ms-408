"""Look for equally selective single groups. Relax spaces at the inspected locations."""
from positions import *
import subprocess, tempfile
forms=defaultdict(set)
for r in bands:
    if r['use']=='1':forms[r['signs']].add(r['panel'])
p={'f71v','f72r1'}
both={k:v for k,v in forms.items() if v>=p}
save('bull-groups.tsv',[dict(signs=k,panels=' '.join(sorted(v)),bulls_only=int(p==v),
    occurrences=slist(find(k,bands)),other_book_hits=len(find(k,known))-len(find(k,bands))) for k,v in both.items()])
only={k for k,v in both.items() if p==v}
assert only=={B,'▲■●▲◈✦◈'}
# This comparison uses inspected windows only as an alternative to exact run positions.
other=next(k for k in only if k!=B)
detail=[]
for g in index.values():
    seq=[(x,r) for r in g for x in (r['signs'] if r['use']=='1' else '?')]
    start=len(seq)
    if g[0]['band']:seq+=seq[:len(other)-1]
    line=''.join(x for x,r in seq)
    for i in range(start):
        if line.startswith(other,i):
            group=[next(rr)[1] for w,rr in groupby(seq[i:i+len(other)],key=lambda x:x[1]['run'])]
            detail.append(dict(panel=group[0]['panel'],runs=slist(group),groups=join(group,'signs'),ink=join(group,'ink'),gap=' '.join(r['after'] for r in group[:-1]),boxes=' / '.join(r['box'] for r in group)))
save('other-bull-group.tsv',detail)
dest=here/'controls'
dest.mkdir(exist_ok=True)
def v(*args):subprocess.run(['vips', *map(str,args)],check=True)
for scan,x,y,angle,panel in [(130,1550,1200,33,'f71v'),(130,3175,1996,183,'f72r1'),(125,1466,2292,66,'f69r'),(129,533,1149,314,'f71r'),(133,581,2430,223,'f73r')]:
    with tempfile.TemporaryDirectory() as work:
        crop=Path(work)/'crop.v'
        rot=Path(work)/'rot.v'
        v('crop',next((repo/'images').glob(str(scan)+'_*.tif')),crop,x-325,y-325,650,650)
        v('rotate',crop,rot,(-angle)%360)
        v('smartcrop',rot,dest/(panel+'.png'),570,292,'--interesting','centre')
# Every distinct selection of the seven original rows, with alternatives resolved both ways.
sets={frozenset(r['terms'].split(' + ')):r for r in rows(here/'sets.tsv')}
allsets=[]
for n in range(1,8):
    for seq in combinations(families[:-1],n):
        choices=list(product(*(f.split(' or ') for f in seq)))
        subset=[sets[frozenset(v)] for v in choices]
        allsets.append(dict(rows=' + '.join(seq),terms=n,variants=len(choices),orders=len(choices)*factorial(n),
              compounds=' | '.join(k['terms']+' ['+k['as_compound_errors']+']' for k in subset),
              alternative_senses=' | '.join(k['terms']+' ['+k['alternative_senses_errors']+']' for k in subset),
              source_order=' / '.join(k['direct_orders'] for k in subset if k['direct_orders'])))
save('original-sets.tsv',allsets)
print('shared/exclusive',len(both),only,'crossings',len(detail),'row sets',len(allsets))
