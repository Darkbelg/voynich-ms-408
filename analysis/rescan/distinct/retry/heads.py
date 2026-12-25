"""Retrospective check against both earlier drawing codings."""
import csv, hashlib
from pathlib import Path
from collections import Counter
from math import comb
h=Path(__file__).resolve().parent
inputs={}
def read(path):
    p=(h/path).resolve()
    inputs[str(p.relative_to(h.parents[3]))]=hashlib.sha256(p.read_bytes()).hexdigest()
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(file,header,rows):
    with (h/file).open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split());writer.writerows(rows)
figs={z['id']:z['folio'] for z in read('../../../herbal-index/voynich.tsv')}
panels=[z['folio'] for z in read('../../shared/panels.tsv') if z['section']=='H']
parts={r['part']:set(r['plant_list'].split()) for r in read('component.tsv')}
a=parts['bull'];b=parts['ramEnd']
together={r['plant'] for r in read('adjacent.tsv') if r['ending']=='ramEnd' and r['caption']=='F073' and r['triangle']=='0' and r['plant']}
mixed={r['panel'] for r in read('mixed.tsv')}
cases={'four':a,'three':b,'four_only':a-b,'three_only':b-a,'both':a&b,'other_order_or_separated':(a&b)-together,'neither':set(panels)-a-b,'adjacent':together,'any_seven':mixed}
yes=read('../../../translation/colour-pages.tsv')
results=[];detail=[]
for color in ('blue','red'):
    readers={who:{figs[z['id']]:z['colour'] for z in yes if z['reader']==who and z['property']==color} for who in ('flowers','petals')}
    assert all(set(r)==set(panels) for r in readers.values())
    agree={p:readers['flowers'][p] if readers['petals'][p]==readers['flowers'][p] else 'unclear' for p in panels}
    for p in panels:detail.append([p,color,readers['flowers'][p],readers['petals'][p],agree[p],' '.join(l for l,S in cases.items() if p in S)])
    for who,r in {**readers,'agreement':agree}.items():
        positive={p for p in panels if r[p]=='yes'}
        for label,S in cases.items():
            n=len(S); k=len(S&positive)
            fraction=sum(comb(len(positive),t)*comb(len(panels)-len(positive),n-t) for t in range(k,n+1))/comb(len(panels),n)
            results.append([color,who,label,n,k,sum(r[p]=='unclear' for p in S),len(positive)-k,len(panels)-n,round(fraction,5)])
save('heads.tsv','colour reader passage panels positive unclear remaining_positive remaining_panels random_subset_at_least_as_many',results)
save('paint.tsv','panel colour flowers petals agreement passages',detail)
save('head-inputs.tsv','path sha256',sorted(inputs.items()))
