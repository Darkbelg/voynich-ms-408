"""Count recurring group assignments and leave open marks separate."""
from pathlib import Path
import sys, csv
from collections import Counter
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[1]/'handmer'))
from book import collect
words, runs, segments=collect()
selected = {"all":[], "horizontal":[], "f37v_1-5":[], "f103r_1-5":[]}
for (scan,segment),ms in segments.items():
    selected['all'].extend(ms)
    for m in ms:
        if m['line'] is not None:
            selected['horizontal'].append(m)
        if int(scan) in (74,183) and 1<=int(segment)<=5:
            selected['f37v_1-5' if int(scan)==74 else 'f103r_1-5'].append(m)
with (out/'counts.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['sample','resolution','assigned','open','tentative_within_assigned','types','top_10','top_15','top_18','at_least_100','frequency_order'])
    for k,marks in selected.items():
        for level in ['group','variant']:
            forms=[m for m in marks if m['status']=='form']
            c=Counter((m['variant'] if level=='variant' and m['variant'] else m['code']) for m in forms)
            top=lambda n: sum(a for b,a in c.most_common(n))
            row=[k,level,len(forms),sum(m['status']=='open' for m in marks),sum(bool(m['tentative']) for m in forms),len(c),top(10),top(15),top(18),sum(a>=100 for a in c.values()),' '.join(f'{g}={n}' for g,n in c.most_common())]
            print(row[:10],row[10][:260])
            w.writerow(row)
        if k.startswith('f'):
            x,y,r,b=zip(*(m['box'] for m in marks))
            print(k,min(x),min(y),max(r),max(b),marks[0]['id'],marks[-1]['id'])
