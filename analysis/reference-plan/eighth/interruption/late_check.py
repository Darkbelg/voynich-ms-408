"""Use the original score and different geometry range on the further held pages."""
import compare as c,late
from geometry import D,rows,save
from collections import Counter
c.sites=late.sites
c.EXCLUDE={31,43}
a=c.frame('late')
counts=Counter()
out=[]
by={int(n):(s,l) for n,(s,l,*_) in enumerate(late.sites(),1)}
for r in rows(D/'late-ink.tsv'):
    if r['plant']!='1' or r['side']!='after' or r['mode']!='width':continue
    s,line=by[int(r['no'])];i=int(r['num'])
    if r['base']=='G3':res='G3'
    elif r['base']=='G75' and i+1<len(line) and line[i+1].certain and line[i+1].base=='G3' and line[i+1].word==line[i].word:res='G75+G3'
    else:res='other'
    counts[r['role'],res]+=1
    out.append(dict(**r,opening=res))
save('late-shafts.tsv',out)
print(counts)
print('All resumed G75',sum(q['base']=='G75' and q['role']=='plant' for q in out))
for group,skip in [('all',set()),('no_overlap',{165,171})]:
    clean=[q for q in out if int(q['scan']) not in skip]
    print(group,Counter((q['role'],q['opening']) for q in clean))
