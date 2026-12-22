"""Look for paired emblem names anywhere in the circular writing. No chosen start angle."""
from pathlib import Path
import csv, subprocess, json, itertools, collections
here=Path(__file__).resolve().parent
panels=[
 (127,'70v2','Pisces','March','Two fish',2010,1740,1020,[(1,13),(14,23),(24,30)]),
 (128,'70v1','Aries','April','Dark ram',1670,1660,810,[(1,11),(12,18)]),
 (129,'71r','Aries','April','Pale ram',1290,1735,820,[(1,12),(13,21),(22,26)]),
 (130,'71v','Taurus','May','Pale bull',1445,1410,700,[(1,9),(20,26),(32,36)]),
 (130,'72r1','Taurus','May','Red bull',3220,1390,700,[(38,46),(58,67),(73,77)]),
 (130,'72r2','Gemini','June','Pair joining hands',5135,1410,670,[(85,95),(111,124),(134,141)]),
 (130,'72r3','Cancer','July','Two crustaceans',7010,1450,590,[(143,157),(176,191),(205,217),(225,231)]),
 (131,'72v3','Leo','August','Lion',2290,1770,860,[(1,23),(43,59),(72,81)]),
 (131,'72v2','Virgo','September','Figure with a star',4600,1770,860,[(83,103),(122,135),(148,155)]),
 (132,'72v1','Libra','October','Scales',1670,1695,790,[(1,15),(16,25),(26,31)]),
 (133,'73r','Scorpio','November','Curled-tail animal',1250,1730,820,[(1,11),(12,18),(19,24)]),
 (134,'73v','Sagittarius','December','Crossbow archer',1670,1707,835,[(1,10),(11,17),(18,24)])]
def rows(file):
    with open(file) as f: yield from csv.DictReader(f,delimiter='\t')
months=collections.defaultdict(list)
for r in rows(here/'../../parallel/review/scope/locations.tsv'):
    if r['category']=='Month label' and 127<=int(r['scan'])<=134:months[int(r['run'])].append(r)
def bounds(rects):return [op(row[i] for row in rects) for i,op in enumerate((min,min,max,max))]
parts=collections.defaultdict(list)
for row in subprocess.check_output(['node',str(here.parent/'display.cjs'),*map(str,range(127,135))],text=True).splitlines():
    m=row.split('\t')
    parts[int(m[1])].append(m)
rings=[[] for p in panels]
for r in rows(here/'../../dictionary/10-review/visual/symbols/words.tsv'):
    n,s,w=int(r['scan']),int(r['segment']),int(r['word'])
    if n<127 or n>134:continue
    for i,p in enumerate(panels):
        if n!=p[0]:continue
        for k,(a,b) in enumerate(p[-1]):
            if not a<=s<=b:continue
            pp=parts[w]
            if not pp:continue
            flags=' '.join(x for x in [r['features'],r['span']] if x)
            known=not flags and all(m[3]!='?' and m[6]=='0' and m[11]=='0' for m in pp)
            rings[i].append(dict(scan=n,folio=p[1],sign=p[2],band=k+1,innermost=int(k==len(p[-1])-1),segment=s,run=w,
                signs=''.join(m[5] for m in pp),codes=' '.join(m[4] or m[3] for m in pp),known=int(known),
                gaps=r['before']+' '+r['after'],box=r['box'],rotation=r['rotation'],ink=' '.join(m[2] for m in pp)))
if __name__=='__main__':
    for i,(p,items,(id,notes)) in enumerate(zip(panels,rings,sorted(months.items()),strict=True)):
        print(p[1],p[2],id, bounds([[int(r[a]) for a in ('left','top','right','bottom')] for r in notes]),len(items), ' '.join(r['signs'] for r in items if r['innermost']))
    for pool in ['inner','any','firm']:
        sets=[{r['codes'] for r in group if r['known'] and (pool!='inner' or r['innermost']) and (pool!='firm' or 'possible' not in r['gaps'])} for group in rings]
        for j in [1,3]:
            print(pool,panels[j][2], len(sets[j]),len(sets[j+1]))
            for code in sorted(sets[j]&sets[j+1]):
                print(code, [panels[i][1] for i,v in enumerate(sets) if code in v])
