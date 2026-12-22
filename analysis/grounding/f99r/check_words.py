"""Look up four neighbouring f99r records, including one-substitution parallels."""
import json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from study import corpus,read,save,ROOT
here=Path(__file__).resolve().parent
panels=list(read(ROOT.parent/'plant-label-index/herbal.csv',','))
scans=set(int(r['scan']) for r in panels)
book=corpus(sorted(scans|{175}))
def panel(w):
    return ' '.join(r['folio'] for r in panels if int(r['scan'])==w.n and int(r['left'])<=w.x<int(r['right']) and int(r['top'])<=w.y<int(r['bottom']))
rows=[]
for num in [17510201,17510301,17510401,17511201]:
    w=book[175][num]
    for n in sorted(scans):
        for v in book[n].values():
            if not panel(v):continue
            if len(v.seq)==len(w.seq) and '?' not in v.seq:
                changes=sum(a!=b for a,b in zip(w.seq,v.seq))
                if changes<=1:
                    rows.append(dict(seed=num,folio=panel(v),substitutions=changes,**v.details()))
            elif len(v.seq)>len(w.seq) and any(v.seq[i:i+len(w.seq)]==w.seq for i in range(len(v.seq)-len(w.seq)+1)):
                rows.append(dict(seed=num,folio=panel(v),substitutions='embedded',**v.details()))
    print(num,w.seq,[(d,len([r for r in rows if r['seed']==num and r['substitutions']==d])) for d in (0,1,'embedded')])
save(here/'words.tsv',rows)
v=book[81][8101004]
print(v.details())
assert v.seq==('G64','G57','G54','G57','?','G9')
assert not any(r['seed']==17510301 and r['run']==v.r for r in rows)
for target in [book[175][17510301],book[175][17510201]]:
    xs=[w for n in scans for w in book[n].values() if w.seq==target.seq and panel(w)]
    print(target.seq,[(panel(x),x.r) for x in xs])

# Keep the signs on each card tied to the book, including multi-part forms.
readings={}
for run in [book[175][17510301],v,book[66][6600801]]:
    signs=[]
    counts=Counter()
    for m in run.items:
        ink=int(m[2])
        counts[ink]+=1
        part=counts[ink]
        # In the old index the second box covered both the slant and return.
        source=81010022 if ink==81010021 and part>1 else ink
        signs.append(dict(ink=source,part=part,code=m[4] or m[3],sign=m[5],tentative=m[6]=='1'))
    readings[run.items[0][2]]=signs
(here/'signs.js').write_text('const readings='+json.dumps(readings,ensure_ascii=False,indent=2)+';\n')
