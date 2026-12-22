"""Exploratory paired passage comparison. Run here with Python 3. No archived code imported."""
import csv, gzip, re
from collections import defaultdict
from pathlib import Path

src=Path('../../bouchard-overlap/originals/research/2026-11-18-noms-dans-les-notices/historique/source.wiki.gz')
latin={}
queries=[]
with gzip.open(src,'rt') as f:
    for n,line in enumerate(f,1):
        m=re.match(r'==([IVXL]+)\.\s+(.+)\.==',line)
        if m:
            ident,title=m.groups()
            if ident in latin: ident+="-bis"  # V repeated for Plantago
            latin[ident]=[]
            if 51<=len(latin)<=68:
                queries.append((ident,n,title,ident))
            continue
        if not latin: continue
        body=re.sub(r'{{[^}]*}}|<[^>]*>','',line)
        if body.strip():
            assert not re.search(r'[{}\[\]<>]',body),line
            latin[ident].append((n,body.strip()))
assert len(latin)==77 and len(queries)==18
def ms(edition):
    q=[(x['case'],x['line'],x['query'],x['target']) for x in csv.DictReader(open('../03-plants/recurrence.csv'))
       if x['edition']==edition and x['case'].startswith('P') and x['case']!='P30']
    assert len(q)==18
    pages=defaultdict(list)
    herbs=set()
    for n,line in enumerate(Path('../../../handoff/sources/'+edition+'-n.txt').read_text().splitlines(),1):
        h=re.match(r'^<(f\w+)>.*\$I=H\b',line)
        if h: herbs.add(h[1])
        m=re.match(r'^<(f\w+)\.\d+,.P0>\s+(.*)',line)
        if m and m[1] in herbs:
            body=re.sub(r'<%>|<\$>','',m[2])
            pages[m[1]].append((n,re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',body)))
    assert len(pages)==128
    return q,pages

with open('matches.csv','w',newline='') as detail,open('comparison.csv','w',newline='') as summary:
    d,s=csv.writer(detail),csv.writer(summary)
    d.writerow('edition window rule case label_line label target search target_line matched_text pool_hits all_matching_destinations'.split())
    s.writerow('edition pool_size window rule pairs_hit unique_correct off_pair_hits_of_306 mean_hits_rotated distinct_queries_missing distinct_queries_total'.split())
    for name,q,pages in [('Latin',queries,latin)]+[(ed,*ms(ed)) for ed in ('ZL3b','IT2a')]:
        def join(t):
            return re.sub(r'[^a-zë]','',t.lower()) if name=='Latin' else re.sub('[.,]','',t)
        for window,portion in [('all',slice(None)),('first2',slice(2)),('later',slice(2,None))]:
            for rule,cut in [('full',slice(None)),('drop2',slice(-2)),('first4',slice(4)),('last4',slice(-4,None))]:
                success=unique=off=0
                missing=set()
                for i,(case,n,label,target) in enumerate(q):
                    key=join(label)[cut]
                    hits={}
                    for p,lines in pages.items():
                        for line_no,t in lines[portion]:
                            if key in join(t):
                                hits[p]=(line_no,t)
                                break
                    success+=target in hits
                    unique+=target in hits and len(hits)==1
                    off+=sum(other in hits for j,(*_,other) in enumerate(q) if j!=i)
                    if not hits: missing.add(join(label))
                    d.writerow([name,window,rule,case,n,label,target,key,*hits.get(target,('','')),len(hits),' '.join(hits)])
                s.writerow([name,len(pages),window,rule,success,unique,off,round(off/17,2),len(missing),len({join(x[2]) for x in q})])
