"""How often would a single-site guess survive hiding the number of sites?"""
from ..model import HERE,book,rows,RESERVE,PARTS,Counter,table,write
folder=HERE/'completion'
targets=list(table(folder/'targets.tsv'))
omit=PARTS|{129,130}|{int(t['scan']) for t in targets}
widths={}
observations=[]
for s,rr in rows(book()).items():
    for row in rr:
        if row.kind!='line' or row.bad: continue
        for i,left in enumerate(row.sites):
            if left.last!=75:continue
            for j in range(i+1,min(i+5,len(row.sites)-1)):
                right,shaft=row.sites[j:j+2]
                if left.seg!=shaft.seg or (right.first,shaft.first)!=(87,3):continue
                gap=right.box[0]-left.box[2]
                if s in omit:
                    for t in targets:
                        if int(t['first'])==left.ink and int(t['last'])==shaft.ink:widths[t['ink']]=gap
                    continue
                mid=tuple(a.codes for a in row.sites[i+1:j])
                if not all(mid):continue
                category='empty' if not mid else 'G1' if mid==((1,),) else 'one_other' if len(mid)==1 else 'several'
                observations.append((s,gap,category))
result=[]
for t in targets:
    ref=widths[t['ink']]
    for name in ['development','reserve']:
        c=Counter(k for s,d,k in observations if abs(d-ref)<=8 and (s in RESERVE)==(name=='reserve'))
        result.append(dict(ink=t['ink'],span=ref,sample=name,**{k:c[k] for k in ('empty','G1','one_other','several')}))
write(folder/'widths.tsv',result)
