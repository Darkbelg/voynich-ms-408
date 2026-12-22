from writing import *
# Retrospective specificity of Bouchard's published proposal. Preserve the editorial boundaries.
z,t=[hits(ed,'dar',None) for ed in ('ZL3b','IT2a')]
rows=[]
for f in faces:
 locs=sorted(l for l in z.keys()&t.keys() if l.split('.')[0]==f)
 rows.append(dict(face=f,paragraphs=bool(lines['ZL3b',f] and lines['IT2a',f]),shared_loci=len(locs),where=' '.join(f'{l}({z[l]}/{t[l]})' for l in locs),nominated_for=' '.join(sorted(set(x for (x,y),e in edges.items() if x in ['212','213'] and grade(e)!='foil' and nodes[y]['folio']==f)))))
save('component.csv',rows)
print(sum(r['paragraphs'] for r in rows),sum(bool(r['shared_loci']) for r in rows))
for r in rows:
 if r['nominated_for']:print(r)
