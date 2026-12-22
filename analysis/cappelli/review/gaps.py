import csv, collections, re
exec(open('recount.py').read().split("rows=list(")[0])
rows=[r for r in csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t') if r['status']=='comparable']
tab=collections.defaultdict(collections.Counter)
for r in rows:
    t=parse(r['ascii']); tab[t[-1]][r['after'].rstrip('^')]+=1; tab['ALL'][r['after'].rstrip('^')]+=1
for g in ['ALL','G9','G13','G75','G63','G54','G799','G8']:
    c=tab[g]; s=sum(c.values())
    print(f'{g:5} runs={s:6d} after: clear {c["clear"]} ({100*c["clear"]/s:.0f}%) possible {c["possible"]} ({100*c["possible"]/s:.0f}%) line-end {c["end"]} ({100*c["end"]/s:.0f}%)')
