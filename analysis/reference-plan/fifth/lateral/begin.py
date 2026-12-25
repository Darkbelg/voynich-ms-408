"""Follow-up to ordered query, measuring coincidence of two first run hits."""
from order import *
things=defaultdict(list); first=defaultdict(list);q=[]
for s in range(3,207):
    for line in book[s]:
      if not line or line[0].kind!='line':continue
      for g in c.units([line]):
        if not all(m.certain and m.seg<900 for m in g):continue
        k=c.seq(g,False)
        if s==3 and len(k)>=4 and k[-1]=='G75':q.append(k)
        if s<=4:continue
        things[k].append(g)
        if line[0].line==1 and g[0].ink==line[0].ink:first[k].append(g)
target=tuple('G3 G5 G87 G64 G75'.split()); pre=target[:-2]+('G75',)
tab=[]
for k in things:
    if k[:3]!=pre[:3] and k!=tuple('G3 G87 G64 G13'.split()):continue
    for g in things[k]:
        tab.append(dict(scan=g[0].scan,row=g[0].line,ink=c.addr(g),box=c.boxes(g),started=int(g in first[k]),form=' '.join(k),original=' '.join(c.seq(g,True))))
c.save(d/'similar.tsv',tab)
for k in [pre,target]:
    print(k,len(things[k]),len(first[k]),[c.addr(g) for g in things[k]])
print('same start',[(k,len(things[k]),len(first[k])) for k in things if k[:3]==pre[:3]])
print('duplicates',[(k,len(first[k])) for k in first if len(first[k])>=2 and len(k)>=4])
print('all queries',len(q),len(set(q)))
print('other matches',[(k,len(first[k])) for k in first if len(first[k])>=2 and any(k[:len(t)-1]==t[:-1] and len(k)>len(t) for t in q)])
print('starts',len(first),sum(len(f) for f in first.values()))
