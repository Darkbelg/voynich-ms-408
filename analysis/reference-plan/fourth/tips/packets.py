"""Anonymous left-tip packets. Right edge hides endings, not shaft loops."""
from pathlib import Path
import csv, subprocess, random
p=Path(__file__).resolve().parent
def read(path,delimiter='\t'):
    with open(path) as f:return list(csv.DictReader(f,delimiter=delimiter))
root=p.parents[3]
imgs={r["order"]:root/r['file'] for r in read(root/'index.csv',',')}
loc={r['ink']:r for r in read(root/'analysis/dictionary/10-review/visual/symbols/current/locations.tsv')}
selected=[r[k] for r in read(p/'selected.tsv') for k in ('long_shaft','short_shaft')]
random.Random(408).shuffle(selected)
with (p/'reveal.tsv').open('w') as f:
    print('item','ink','box','panel',sep='\t',file=f)
    for k,i in enumerate(selected):
        r=loc[i]
        x,y,u,v=map(int,r['box'].split())
        a=max(x-170,0)
        t=max(0,y-105)
        item=chr(65+k)
        print(item,i,r['box'],f'{a} {t} {u+5} {v+100}',sep='\t',file=f)
        subprocess.run(['vips','crop',imgs[r['scan']],p/(item+'.png'),*map(str,[a,t,u+5-a,v+100-t])],check=True)
