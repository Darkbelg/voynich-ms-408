import re, collections
RD='./analysis/cappelli/readers'
rank={'close':3,'partial':2,'weak':1}
pair=[l.rstrip('\n').split('\t') for l in open('./analysis/cappelli/work/reader-pairings.tsv')][1:]
mine=[]
kinds=collections.Counter()
for rid in ['R1a','R1b','R2a','R2b','R3a','R3b','R4a','R4b','R5']:
    sec=None
    for l in open(f'{RD}/{rid}.md',encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('#'): sec=l.upper(); continue
        if 'RESEMBL' not in (sec or ''): continue
        f=[x.strip() for x in l.strip().strip('|').split('\t')] if '\t' in l else [x.strip() for x in l.strip().strip('|').split('|')]
        if len(f)<9: continue
        if f[7].lower() not in rank: 
            if re.search(r'\b(close|partial|weak)\b',l): print('ODD',rid,f[5:9])
            continue
        mine.append((rid,f[6],f[7].lower(),f[5]))
        kinds[f[5].lower()]+=1
print(len(mine),len(pair))
# compare
d=collections.Counter((p[0],p[1],p[2]) for p in pair); m=collections.Counter((a,b,c) for a,b,c,_ in mine)
print('diff',(d-m),(m-d))
multi=[x for x in mine if not re.fullmatch(r'[GX]\d+',x[1])]
print('multi-label',multi)
for k,v in kinds.most_common(): print(v,k)
