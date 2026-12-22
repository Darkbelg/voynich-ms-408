"""Exploratory follow-up for drawing 93. Count all unambiguous bounded dam spellings."""
from compare import *
hits=[]
for ed in ['ZL3b','IT2a']:
    labs,prose=parse(ed)
    for p,lines in prose.items():
        if p not in herbal:continue
        for loc,i,s,parts in lines:
            raw=s.replace('<%>','').replace('<$>','')
            for m in re.finditer(r'(?:^|[.,]|<->)dam(?=$|[.,]|<->)',raw):
                tail=raw[m.end():]
                edge='line end' if not tail else 'interruption' if tail.startswith('<->') else 'interior'
                hits.append(dict(edition=ed,page=p,locus=loc,line=i,position=edge,raw=s))
    cur=[r for r in hits if r['edition']==ed]
    print(ed,len(cur),Counter(r['position'] for r in cur),Counter(r['page'] for r in cur).most_common(6),Counter(r['page'] for r in cur if r['position']=='interior'))
save('ending.csv',hits)
