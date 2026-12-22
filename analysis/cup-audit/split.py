from inventory import *
import re
sites=read('design/sites.tsv')
guides=read('design/guides.tsv')
groups=['G296','G2','G2+G296','G296+G296','G2+G296+G296','G296+G296+G296']
src=sources()
print([(i,d['yale_label']) for i,d in src.items() if not re.fullmatch(r'\d+[rv]',d['yale_label'])])
print(collections.Counter(d['yale_label'] for d in src.values()).most_common(10))
# Hold scans showing the same numbered leaf together, including the back.
component={}
for n,d in sorted(src.items()):
    leaves=set(re.findall(r'\d+',d['yale_label']))
    label=n
    related={component[q] for q,f in src.items() if q<n and leaves.intersection(re.findall(r'\d+',f['yale_label']))}
    if related:
        label=min(related)
        for q,j in component.items():
            if j in related:component[q]=label
    component[n]=label
save('design/folds.tsv',(dict(scan=n,folio=src[n]['yale_label'],component=j,fold=j%5) for n,j in sorted(component.items())))
lookup={(int(d['site']),int(d.get('ordinal','0'))):d for d in sites+guides}
assert len(lookup)==54608
with open('inputs/labels.tsv','w') as f,open('results/visual.tsv') as visual:
    for row in csv.reader(visual,delimiter='\t'):
        site,ordinal,n=map(int,row[:3])
        d=lookup.pop((site,ordinal))
        assert int(d['scan'])==n
        pat=d['pattern']
        print(site,ordinal,n,component[n]%5,groups.index(pat) if pat in groups else -1,sep='\t',file=f)
assert not lookup
