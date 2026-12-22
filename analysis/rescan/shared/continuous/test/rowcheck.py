"""All same-row comparisons for the two common endings."""
from pathlib import Path
import csv, collections, importlib.util
d=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('reference',d/'../../plates.py')
mod=importlib.util.module_from_spec(s)
s.loader.exec_module(mod)
pairs=collections.defaultdict(list)
for r in csv.DictReader(open(d/'broader.tsv'),delimiter='\t'):
    if r['ending'] in ('G75','G64 G75') and r['form'] in ('two free','three barred'):
        pairs[(int(r['scan']),r['row'],r['prefix'],r['ending'])].append(r)
(d/'rows').mkdir(exist_ok=True)
with open(d/'rows.tsv','w') as f:
    print('scan','row','run','first','last','coordinates','image','crop',sep='\t',file=f)
    for (n,num,*_),records in pairs.items():
        if len(set(r['form'] for r in records))<2:continue
        for r in records:
            x,y,u,v=map(int,r['box'].split())
            crop=(x-87,y-59,u+87,v+59)
            loc='rows/'+r['first']+'.png'
            print(n,num,r['run'],r['first'],r['last'],r['box'],loc,' '.join(map(str,crop)),sep='\t',file=f)
            mod.detail(n,str(d/loc[:-4]),crop)
