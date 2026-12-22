"""Locate two-row openings and the similar passage beginnings on f113v."""
from measure import *
from statistics import median

def screen(o,m,where):
    def box_y(ls):
        z=[(int(t[8])+int(t[10]))/2 for r in ls for t in m[r.w]]
        return median(z) if z else -1
    for (n,r),ls in o.items():
        if not all((n,r-i) in o for i in range(4)):continue
        four=[o[n,r-i] for i in range(4)]
        heights=list(map(box_y,four))
        if where and not all(15<=heights[j]-heights[j+1]<=150 and abs(four[j][0].left-four[j+1][0].left)<=250 for j in range(3)):continue
        if not all(len(x)>=2 and x[0].g and x[1].g for x in four):continue
        for d in (1,2,3):
            lower,upper=four[0],four[d]
            if not all(lower[i].g==upper[i].g for i in [0,1]):continue
            yield dict(scan=n,folio=pages[n]['folio'],row=r,above=d,guide1=show(lower[0].g),guide2=show(lower[1].g),
                       first=upper[0].inks[0],second=lower[0].inks[0],upper_break=upper[0].after,lower_break=lower[0].after)
def stars(rows,m):
    flags={(int(x['scan']),int(x['row'])):x['star'] for x in read('../blocks/tests/lines.tsv')}
    prefix=('G7','G87','G54','G57','G8','G8','G9')
    for (n,row,s),ls in rows.items():
        z=[(t[3] if t[6]==t[11]=='0' else '?',t[2],t[1],t[7],t[8],t[9],t[10]) for r in ls for t in m[r.w]]
        for i in range(len(z)-6):
            w=z[i:i+7]
            if tuple(t[0] for t in w)==prefix:
                yield dict(scan=n,folio=pages[n]['folio'],row=row,segment=s,offset=i,star_on_row=flags.get((n,row),''),
                           first=w[0][1],last=w[-1][1],after_G54=index[int(w[2][2])]['after'] if w[2][2]!=w[3][2] else 'internal',
                           next=z[i+7][0] if i+7<len(z) else 'end',box=' '.join(str(f(int(t[k]) for t in w)) for k,f in enumerate([min,min,max,max],3)))
def packet(name,groups,m):
    out=[]
    for n,r,words in groups:
        for t in words:
            out.append(dict(scan=n,row=r,ink=t[2],left=t[7],top=t[8],right=t[9],bottom=t[10]))
    with open('readers/'+name+'.tsv','w') as stream:
        w=csv.DictWriter(stream,fieldnames=out[0],delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(out)
if __name__=='__main__':
    m=data()
    rows=segments(m,'book')
    o=singleton(rows)
    save('opening-pairs',screen(o,m,False))
    save('aligned-pairs',screen(o,m,True))
    save('seven-guides',stars(rows,m))
    def seq(n,r):return [t for b in rows[n,r,0] for t in m[b.w]]
    packet('others',[(193,24,seq(193,24)[:10]),(194,5,seq(194,5)[:10]),(204,1,seq(204,1)[30:44])],m)
    for name,n,r in [('check',198,4),('control',193,32)]:packet(name,[(n,r,seq(n,r))],m)
    packet('first',[(203,r,[t for b in o[203,r][:4] for t in m[b.w]]) for r in (1,2,3)],m)
    packet('stars',[(200,r,seq(200,r)[:10]) for r in (10,13,21,42)],m)
    packet('above',[(n,r,[t for b in o[n,r][:3] for t in m[b.w]]) for n,first in [(170,25),(200,45)] for r in range(first,first+3)],m)
    flags={(int(x['scan']),int(x['row'])):x for x in read('../blocks/tests/lines.tsv')}
    prefix=('G7','G87','G54','G57','G8','G8','G9')
    def contrasts():
        for label in ('all','except_113v','113v'):
            for length in (1,3,7):
                counts=Counter()
                for (n,row),f in flags.items():
                    if label=='except_113v' and n==200 or label=='113v' and n!=200:continue
                    ls=rows[n,row,0]
                    vals=[t[3] if t[6]==t[11]=='0' else '?' for b in ls for t in m[b.w]]
                    if tuple(vals[:length])!=prefix[:length]:continue
                    counts['starts']+=1
                    counts['star']+=int(f['star'])
                    if f['eligible']=='1':
                        counts['eligible']+=1
                        counts['short']+=int(f['after_short'])
                yield dict(sample=label,guides=length,**counts)
    save('starts',contrasts())
