"""Exploratory search for two- and three-fold repeats independent of proposed run boundaries."""
from measure import *
def raw_segments(rows,marks):
    for (n,row,s),ls in rows.items():
        v=[]
        for r in ls:
            if not r.g:
                v.append(('',None,None))
                continue
            for j,t in enumerate(marks[r.w]):
                v.append((t[3],t[2],r.before if not j else ''))
        yield n,row,s,v
def search(rows,marks):
    for n,row,s,v in raw_segments(rows,marks):
        g=[a for a,_,_ in v]
        for k in range(3,17):
            for i in range(len(v)-2*k+1):
                a=g[i:i+k]
                if '' in a or a!=g[i+k:i+2*k]:continue
                if any(k%d==0 and a==a[:d]*(k//d) for d in range(1,k)):continue
                if i and g[i-1]==g[i+k-1]:continue
                length=2*k
                while i+length<len(g) and g[i+length]==g[i+length-k]:length+=1
                yield dict(scan=n,folio=pages[n]['folio'],row=row,part=s,first=v[i][1],last=v[i+length-1][1],
                    offset=i+1,unit_length=k,copies=length//k,extra=length%k,unit=show(a),total=length,
                    breaks=' '.join(str(j+1)+'-'+v[i+j][2] for j in range(length) if v[i+j][2]))
if __name__=='__main__':
    m=data()
    save('continuous',search(segments(m,'book'),m))
