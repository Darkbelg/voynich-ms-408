"""Look up the proposed change on f82r, and count common competitors across all pool panels."""
from pathlib import Path
import sys, csv
from collections import Counter, defaultdict
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
def table(name,head,rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split())
        out.writerows(rows)
short=('G75',)
long=('G87','G63')
opening=('G87','G3','G296','G296')
rows=[];counts=defaultdict(Counter)
panels=range(135,155)
captions={int(w['run']) for w in c.rows(A/'translation/outlets/captions.tsv')}
for scan in panels:
    for line in book[scan]:
      labelled=any(m.word in captions for m in line)
      for mm in c.units([line]):
        if not all(m.certain for m in mm):continue
        row=words[mm[0].word]
        q=c.seq(mm,False)
        if q[:4]!=opening:continue
        suffix=q[4:]
        firm=int('possible' not in (row['before'],row['after']))
        kind='caption_row' if labelled else mm[0].kind
        rows.append((scan,kind,mm[0].line,c.addr(mm),c.boxes(mm),mm[1].strict,' '.join(suffix),row['before'],row['after'],firm))
        if kind!='line': continue
        counts[suffix][scan,0]+=1
        counts[suffix][scan,1]+=firm
table('sites','scan kind row ink box tip ending before after firm', rows)
table('endings','ending firm_only sites sites149 other_scans other_scans_with_at_least_as_many examples',[
    (' '.join(s),f,sum(h[x,f] for x in panels),h[149,f],sum(h[x,f]>0 for x in panels if x!=149),sum(h[x,f]>=h[149,f] for x in panels if x!=149),' '.join(f'{x}={h[x,f]}' for x in panels if h[x,f]))
    for s,h in sorted(counts.items(), key=lambda it:-sum(it[1][x,0] for x in panels)) for f in (0,1)])
