"""Exploratory follow-up. Count the complete contexts behind two decisions."""
from .model import *

def test(ps):
    rs=rows(ps)
    result=[]
    for scan,rr in rs.items():
        if scan in PARTS:continue
        for row in rr:
            if row.kind!='line' or row.bad:continue
            for _,seq in groupby(row.sites,key=lambda a:a.seg):
                seq=list(seq)
                for i,a in enumerate(seq):
                    if i==0:continue
                    for pat in [(87,54,87,54),(1,87,3),(87,54),(87,3,75),(1,87,3,75)]:
                        j=i+len(pat)
                        if tuple(m.codes for m in seq[i:j])!=tuple((k,) for k in pat): continue
                        group=seq[i:j]
                        before=distance(seq[i-1],a,'line')
                        after=distance(seq[j-1],seq[j],'line') if j<len(seq) else None
                        d=[distance(x,y,'line') for x,y in zip(group,group[1:])]
                        role='inside' if after!=None else 'edge'
                        nx=seq[j] if after!=None else (row.next.sites[0] if seq[-1]==row.sites[-1] and trans(row) and not row.end else None)
                        result.append(dict(scan=scan,row=row.n,first=a.ink,last=group[-1].ink,form='-'.join(map(str,pat)),
                          before=before,inside=' '.join(map(str,d)),after=after,role=role,
                          following=nx.first if nx else '',next_ink=nx.ink if nx else ''))
    write(HERE/'follow.tsv',result)
    for k in sorted({r['form'] for r in result}):
        rows1=[r for r in result if r['form']==k and r['role']=='inside' and -25<=r['before']<=150 and -25<=r['after']<=150]
        hits=[r for r in rows1 if min(r['before'],r['after'])>=20]
        print(k,len(rows1),len(hits),sum(max(map(int,r['inside'].split()))<20 for r in hits))
        if k=='87-54-87-54':print('midpoint',Counter('wide' if int(r['inside'].split()[1])>=20 else 'close' if int(r['inside'].split()[1])<=6 else 'mid' for r in rows1))
        if k=='1-87-3':
            print('wraps',[(r['scan'],r['row'],r['following']) for r in result if r['form']==k and r['role']=='edge' and r['following']])
            print(Counter(r['following'] for r in rows1))
if __name__=='__main__':test(book())
