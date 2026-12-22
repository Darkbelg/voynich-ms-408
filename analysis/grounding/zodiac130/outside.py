"""Find firm whole-run matches in previously indexed illustrated plant pages."""
from count import slots,here,write
from collections import defaultdict
import sys
sys.path.insert(0,str(here.parent))
from study import corpus, INDEX
# Consecutive early botanical section, excluding opening and missing leaves.
book=corpus(range(4,114))
target=defaultdict(list)
for r in slots:
    if r['known'] and len(r['refs'].split())==1:
        target[r['groups']].append(r['refs'])
out=[]
for n,words in book.items():
    for w in words.values():
        key=' '.join(m[4] or m[3] for m in w.items)
        if key in target and w.strict and '?' not in w.seq:
            out.append(dict(labels=' '.join(target[key]),folio=INDEX[n]['yale_label'],**w.details()))
write('elsewhere.tsv',out)
print(len(target),len(set(r['labels'] for r in out)),len(out),len(set(r['scan'] for r in out)))
for k,vs in target.items():
    if len(vs)>1:
        xs=[(r['folio'],r['run'],r['ink']) for r in out if r['labels']==' '.join(vs)]
        print(k,vs,len(xs),xs[:2])
