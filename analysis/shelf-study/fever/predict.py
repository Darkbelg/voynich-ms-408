from search import *
rows=c.load()
blocks,inverse=stream(rows)
hits=scan(blocks,inverse)
out=[]
for key,h in hits.items():
    if ns(h)<2:continue
    for s,b,pos,frame,parallel in h:
        for index,j in enumerate(pos):
            r,i,e=blocks[b][2][j]
            out.append(dict(hypothesis='-'.join(map(str,key)),primary=int(any(t[-1] for t in h)),frame=frame,parallel=int(parallel),role=['F1','F2','N','A','V'][index],base=c.slug(inverse[key[[0,0,1,2,3][index]]]),**r.at(i,e)))
c.table(D/'training.tsv',out)
