"""Development only. Exact parallel captions and phrase opportunities in the pharmaceutical set."""
from collections import defaultdict, Counter
from itertools import combinations
import re,csv
def group(locus):
    return re.match('f[0-9]+',locus)[0]
with open('local/inputs.tsv') as f: rows=list(csv.DictReader(f,delimiter='\t'))
for ed in ('ZL3b','IT2a'):
    texts=[r for r in rows if r['edition']==ed]
    print(ed,'numbered leaves',sorted({group(r['locus']) for r in texts}))
    for mode in ('split','join'):
        labels=defaultdict(set)
        pairs=defaultdict(lambda:defaultdict(set))
        for r in texts:
            page=group(r['locus'])
            s=re.sub('^<![^>]+>','',r['raw']).replace(',','.' if mode=='split' else '')
            if r['kind']=='Lf':
                if re.fullmatch('[a-z]+(?:[.][a-z]+)*',s):
                    labels[page].add(s.replace('.',''))
            else:
                for span in re.split('<[^>]*>',s):
                    g=span.split('.')
                    for a,b,c in zip(g,g[1:],g[2:]):
                        if re.fullmatch("[a-z']+",a+b+c) and min(len(a),len(b),len(c)):
                            pairs[a,b][page].add(c)
        seen=defaultdict(set)
        for page in labels:
            for a,b in combinations(sorted(labels[page]),2): seen[a,b].add(page)
        print(mode,'caption pairs, number of leaves',sorted(Counter(map(len,seen.values())).items()))
        print('repeated caption pairs',[(k,sorted(v)) for k,v in sorted(seen.items()) if len(v)>1])
        print('whole XY with >=2 Z per leaf',sorted(Counter(sum(len(z)>=2 for z in v.values()) for v in pairs.values()).items()))
        print('on multiple leaves',[(k,{p:sorted(z) for p,z in v.items() if len(z)>=2}) for k,v in sorted(pairs.items()) if sum(len(z)>=2 for z in v.values())>=2])
