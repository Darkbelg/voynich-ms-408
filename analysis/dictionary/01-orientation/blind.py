"""Coordinates alone for independent follow-up. Run as primary notes become available."""
from pathlib import Path
import csv
root = Path(__file__).parent
dev = {int(r['scan']) for r in csv.DictReader(open(root/'../coordination/development.csv'))}
for target, first, lo, hi in [('d','g',137,157),('e','a',1,35),('f','b',36,70),('g','c',71,107),('h','d',108,120),('i','j',183,213),('j','i',159,182)]:
    path=root/'notes'/f'{first}.txt'
    if not path.exists(): continue
    sites=set()
    pages=set()
    for line in path.read_text().splitlines():
        p=line.split()
        if not p or not p[0].isdigit() or not lo<=int(p[0])<=hi: continue
        if p[1]=='page': pages.add(int(p[0]));continue
        if p[1]=='box' and p[6]!='?' and abs(float(p[6]))<=5 and not any(w in line.lower() for w in ['unclear','uncertain','possible','doubt','faint','clipped','ambiguous']): continue
        if p[1]=='ring':
            x,y,r,h=map(int,p[2:6]); a=r+h
            sites.add((int(p[0]),x-a,y-a,x+a,y+a))
        else: sites.add(tuple(map(int,[p[0],*p[2:6]])))
    missing=(dev&set(range(lo,hi+1)))-pages
    print(target,len(sites),len(missing),'pages outstanding')
    if sites:
        (root/'second'/f'{target}.tsv').write_text('scan\tx0\ty0\tx1\ty1\n'+''.join('\t'.join(map(str,row))+'\n' for row in sorted(sites)))
