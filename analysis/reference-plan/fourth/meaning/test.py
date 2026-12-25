"""Look up the second D60 group in independently classified scenes."""
from pathlib import Path
from statistics import mean
import sys
D = Path(__file__).resolve().parent
T = D.parents[2] / "translation"
sys.path.insert(0,str(T))
import corpus as c
book = c.pages()
words = {int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
captions = {int(r['run']) for r in c.rows(T/'outlets/captions.tsv')}
classes = {int(r['scan']): r['class'] for r in c.rows(T/'baths/scans.tsv') if 135 <= int(r['scan']) <=154}
for r in c.rows(T/'baths/matched.tsv'):
    if int(r['target']) in (12,113,32,172):
        classes[int(r['target'])]='bath_plant'
        classes[int(r['control'])]='other_plant'
for scan in range(183,206):
    classes[scan]='star'
target = ('G2','G296','G296','G75')
summary, pages, sites = [], [], []
for s, group in classes.items():
    pairs=[]
    for line in book[s]:
        if not line or line[0].kind!='line' or any(m.word in captions for m in line):
            continue
        for g in c.units([line]):
            if not all(m.certain for m in g):continue
            r=words[g[0].word]
            firm='possible' not in (r['before'],r['after'])
            hit=c.seq(g,False)==target
            pairs.append((hit,firm))
            if hit:
                sites.append(dict(scan=s,group=group,folio=r['folio'],ink=c.addr(g),box=c.boxes(g),before=r['before'],after=r['after'],variants=' '.join(c.seq(g,True)),aliases='|'.join(' '.join(map(str,m.aliases)) for m in g)))
    for flag in (0,1):
        a=[hit for hit,firm in pairs if not flag or firm]
        pages.append(dict(group=group,scan=s,firm=flag,hits=sum(a),runs=len(a),rate_per_1000=1000*mean(a) if a else ""))
for flag in (0,1):
    for group in dict.fromkeys(classes.values()):
        rows=[r for r in pages if r['group']==group and r["firm"]==flag and r["runs"]]
        summary.append(dict(group=group,firm=flag,pages=len(rows),positive=sum(r['hits']>0 for r in rows),hits=sum(r['hits'] for r in rows),runs=sum(r['runs'] for r in rows),mean_per_1000=round(mean(r['rate_per_1000'] for r in rows),3)))
for name,rows in [('summary',summary),('pages',pages),('sites',sites)]:
    c.save(D/(name+'.tsv'),rows)

# Post hoc. On f57r five runs intervene between the rival water group and
# the target, crossing one line break. Preserve this maximum for both orders.
water=('G5','G296','G75')
captions.update(int(z) for w in c.rows(T/'labels/queries.tsv') for z in w['words'].split())
for r in c.rows(T/'baths/scans.tsv'):
    if 'single_plants' in r['class']:
        classes.setdefault(int(r['scan']),'other_herbal')
for s in (161,162,163,164,*range(175,183)):
    classes[s]='ingredient'
near,totals=[],[]
from collections import Counter
for k in ('figures','ingredient','herbal','star','seed'):
    counts=Counter()
    for s,grp in classes.items():
        bucket='seed' if s==113 else 'figures' if 135<=s<=154 else grp if grp in ('ingredient','star') else 'herbal'
        if k!=bucket:continue
        row=[]
        for i,line in enumerate(book[s]):
            if not line or line[0].kind!='line' or any(m.word in captions or (s==164 and m.box[0]>=2990) for m in line):
                row=[]
                continue
            for g in c.units([line]):
                if not all(m.certain for m in g):
                    row=[]
                    continue
                q=c.seq(g,False)
                counts['runs']+=1
                if q in (water,target):
                    counts['previous' if q==water else 'four']+=1
                    for j,(index,a) in enumerate(reversed(row[-6:])):
                        if i-index>1:break
                        if c.seq(a,False)!=(target if q==water else water):continue
                        name='forward' if q==target else 'reverse'
                        counts[name]+=1
                        near.append(dict(scan=s,group=bucket,order=name,between=j,wrap=i-index,first=c.addr(a),firstbox=c.boxes(a),second=c.addr(g),secondbox=c.boxes(g)))
                row.append((i,g))
    totals.append(dict(group=k,**{name:counts[name] for name in ('runs','previous','four','forward','reverse')}))
c.save(D/'near.tsv',near)
c.save(D/'totals.tsv',totals)
