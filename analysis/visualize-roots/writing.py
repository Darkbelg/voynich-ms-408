"""Measure label reuse on the pre-existing two-way image nominations."""
import csv,json
from pathlib import Path
here=Path(__file__).resolve().parent
a=json.loads((here/'atlas.js').read_text()[12:].strip(' ;\n'))
checks=[]
for i,edges in a['prior'].items():
    for h,edge in edges.items():
        if edge['level'] not in ('both','short'):continue
        obs=a['ink'][i]
        runs=obs['runs']
        hits=obs['hits'].get(h,[])
        single=len(runs)==1
        eligible=single and obs['place']=='clear' and all(m[0]!='?' and not m[3] for m in runs[0]['signs'])
        strict=eligible and runs[0]['strict']
        checks.append(dict(drawing=i,source=a['entries'][i]['folio'],target=h,plant=a['entries'][h]['folio'],
            placement=obs['place'],runs=len(runs),eligible=int(eligible),matches=len(hits) if eligible else '',
            strict=int(strict),strict_matches=sum(hit['strict'] for hit in hits) if strict else '',
            source_ink=runs[0]['ink'] if single else '',target_ink=' '.join(str(hit['ink']) for hit in hits),
            link='index.html#'+i+'/'+h+'/writing'))
with (here/'writing.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=checks[0].keys(),delimiter='\t',lineterminator='\n')
    out.writeheader();out.writerows(sorted(checks,key=lambda r:(int(r['drawing']),r['target'])))
for trial,key in [('eligible','matches'),('strict','strict_matches')]:
    rows=[r for r in checks if r[trial]]
    print(trial,len(rows),'of',len(checks),'pairs involving',len(set(r['drawing'] for r in rows)),'drawings')
    print('panel hits',[(r['drawing'],r['plant'],r[key]) for r in rows if r[key]])
