"""Exploratory bound from the plant team's page search. No new transcription."""
from pathlib import Path
import collections,csv,re
rows=list(csv.DictReader(Path('03-plants/recurrence.csv').open()))
def back(p):
    m=re.fullmatch(r'(f\d+)([rv])\d*',p)
    return m[1]+('r' if m[2]=='v' else 'v')
def bare(p):return re.sub(r'([rv])\d+$',r'\1',p)
with open('reassign.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['edition','scope','source','cases','label_as_edited','proposed','any_H','any_of_proposed_pages','other_side_of_its_own_leaf_number'])
    for ed in ['ZL3b','IT2a']:
        selected=[r for r in rows if r['edition']==ed and r['case'].startswith('P') and r['case']!='P30']
        assert len(selected)==18
        pages=set(r['target'] for r in selected)
        print(ed,len(pages),'distinct proposed page IDs')
        for scope in ['strict','joined']:
            count=collections.Counter()
            for src in dict.fromkeys(r['source'] for r in selected):
                group=[r for r in selected if r['source']==src]
                r=group[0];proposed={v['target'] for v in group}
                every={v.split('.')[0] for v in r['all_'+scope+'_lines'].split()}
                assert len(every)==int(r[scope+'_faces'])
                choices=every & pages
                opposite={p for p in every if bare(p) in {back(q) for q in proposed}}
                fields=[proposed,every,choices,opposite]
                w.writerow([ed,scope,src,' '.join(v['case'] for v in group),r['query']]+[' '.join(sorted(a)) for a in fields])
                for k,v in zip(['sources','any','proposed_pool','opposite'],fields):count[k]+=bool(v)
                if choices or opposite:print(' ',scope,src,r['query'],choices,opposite)
            print(scope,count)
