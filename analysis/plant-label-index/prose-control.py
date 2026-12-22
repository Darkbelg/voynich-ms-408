"""Exploratory panel control of the longer text, after looking at the shared sequences."""
from compare import *
from collections import Counter
import statistics
def groups(ed):
    _,pages=parse(ed)
    return {p:{(x,y,loc) for loc,i,raw,runs in recs for seq in runs for x,y in zip(seq,seq[1:])} for p,recs in pages.items()}
z,t=groups('ZL3b'),groups('IT2a')
g={p:{(x,y) for x,y,loc in z[p]&t[p]} for p in z}
f=Counter(w for p in herbal if p in g for w in g[p])
pairs=sorted({(r['source_folio'],r['target_folio']) for r in read('index.csv') if r['target_folio'] in g})
rows=[]
for i in range(len(pairs)):
 a=b=c=0
 for j,(s,d) in enumerate(pairs):
    both=g[s]&g[pairs[(i+j)%len(pairs)][1]]
    a+=bool(both);b+=len(both);c+=any(f[w]==1 for w in both)
 rows.append(dict(offset=i,matched_pairs=a,different_doublets_summed=b,has_unique_doublet=c))
save('prose-controls.csv',rows)
print(len(pairs),rows[0],{k:round(statistics.mean(r[k] for r in rows[1:]),2) for k in rows[0] if k!='offset'})
for p in ['f99r','f99v']:
 print(p,[(h,sorted('.'.join(b) for b in g[p]&g[h] if f[b]==1)) for h in sorted(herbal) if h in g and any(f[b]==1 for b in g[p]&g[h])][:20])
