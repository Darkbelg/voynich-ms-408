import csv, collections, re
exec(open('recount.py').read().split("rows=list(")[0])
rows=[r for r in csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t') if r['status']=='comparable']
# G13 guide counts
d=collections.Counter()
for r in rows:
    for t in r['ascii'].split():
        m=re.fullmatch(r'\[&#(\.*)\]~?',t)
        if m: d[len(m.group(1))]+=1
print('G13 guide counts (dots):',sorted(d.items()), '-> slants = dots-2')
# runs of G8 and what follows / precedes
k_by_next=collections.defaultdict(collections.Counter); prev_by_next=collections.defaultdict(collections.Counter)
for r in rows:
    t=parse(r['ascii'])
    i=0
    while i<len(t):
        if t[i]=='G8':
            j=i
            while j<len(t) and t[j]=='G8': j+=1
            nxt=t[j] if j<len(t) else '$'; prv=t[i-1] if i else '^'
            k_by_next[nxt][j-i]+=1; prev_by_next[nxt][prv]+=1
            i=j
        else:
            if t[i]=='G9' and (i==0 or t[i-1]!='G8'):
                k_by_next['G9'][0]+=1; prev_by_next['G9'][t[i-1] if i else '^']+=1
            i+=1
for nx in ['G9','G63','G799','G54','G87','$']:
    c=k_by_next[nx]; s=sum(c.values())
    print(f'slant groups followed by {nx}: n={s}', ' '.join(f'k={k}:{v} ({100*v/s:.0f}%)' for k,v in sorted(c.items())), '| preceded by', prev_by_next[nx].most_common(3))
print('--- slant groups by preceding sign and following sign')
tab=collections.defaultdict(collections.Counter)
for r in rows:
    t=parse(r['ascii']); i=0
    while i<len(t):
        if t[i]=='G8':
            j=i
            while j<len(t) and t[j]=='G8': j+=1
            prv=t[i-1] if i else '^'; nxt=t[j] if j<len(t) else '$'
            tab[(prv,nxt)][j-i]+=1; i=j
        else: i+=1
for (p,nx),c in sorted(tab.items(),key=lambda x:-sum(x[1].values()))[:14]:
    s=sum(c.values()); print(f'{p:>5} G8^k {nx:<5} n={s:4d}', ' '.join(f'k{k}:{v}' for k,v in sorted(c.items())))
