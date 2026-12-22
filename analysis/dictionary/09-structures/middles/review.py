from assemble import *
d={}
for r in read(M/'corrections.tsv'):
 i=int(r['id'])
 assert 1<=i<=27542 and i not in d and all(r.values())
 d[i]=r
(M/'corrections.js').write_text('const interiorReview='+save(d)+';\n')
