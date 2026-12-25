"""Exploratory extension of two reported windows. No fresh visual assignment."""
from test import pages, c, table
def get(i,n):
    for line in pages[i//1000000]:
        for j,m in enumerate(line):
            if m.ink==i:return line[j:j+n]
known=[get(i,20) for i in [173002015,177003010,162008002,195027009]]
out=[]
for d in (True,False):
    assert c.seq(known[0],d)[:18]==c.seq(known[1],d)[:18]
    for k in (12,18):
        want=c.seq(known[0],d)[:k]
        for s,ll in pages.items():
            for line in ll:
                if line[0].kind!='line':continue
                q=c.seq(line,d)
                for j in range(len(q)-k+1):
                    if q[j:j+k]!=want:continue
                    mm=line[j:j+k]
                    if not all(m.certain for m in mm):continue
                    out.append(dict(detail=int(d),length=k,scan=s,line=mm[0].line,ink=c.addr(mm),box=c.boxes(mm),first=int(mm[0].before),last=int(mm[-1].after),cuts=' '.join(str(i) for i,m in enumerate(mm,1) if m.after),previous=line[j-1].strict if j else '',following=line[j+k].strict if len(q)>j+k else ''))
table('extension',out)
