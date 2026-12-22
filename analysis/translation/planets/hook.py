"""Directional reading alternatives on the same book, no correction to the source."""
from herbs import *
from dataclasses import replace
from orders import whole
def alter(l):
    changes={121103003:'G87',121103004:'G63',121103008:'G63',121090011:'G87',121090012:'G63'}
    return [replace(m,base=changes[m.ink],strict=changes[m.ink]) if m.ink in changes else m for m in l]
def main():
    pp=pages()
    forms=set()
    for mid in ['G87 G63','G57 G54','G87 G54']:
        base=('G75 G3 '+mid+' G64 G13.2 G87').split()
        for ending in ['G63','G54']:
            for n in [3,4,5,6,7,8]:
                for start in [0,1]:
                    if n-start>=3:forms.add(tuple((base+[ending])[start:n]))
    table=[];extract=[]
    for amendment in (0,1):
        for style in ('index_codes','tips_pooled','all_variants'):
            targets=sorted(set(tuple(v.split('.')[0] for v in q) if style=='all_variants' else q for q in forms))
            counts=defaultdict(Counter)
            for s,ll in pp.items():
                for raw in ll:
                    l=alter(raw) if amendment else raw
                    z=tuple(m.base if style=='all_variants' or style=='tips_pooled' and m.base=='G3' else m.strict for m in l)
                    for i in range(len(l)):
                        if z[i] not in ('G75','G3'):continue
                        for n in range(3,min(len(l)-i,8)+1):
                            q=z[i:i+n]
                            if q not in targets:continue
                            j=i+n;u=l[i:j]
                            if not clean(u):continue
                            a=whole(l,i,j,'index');b=whole(l,i,j,'trial')
                            counts[q].update(dict(total=1,index=a,trial=b,other=int(s not in [121,178])))
                            extract.append(dict(amended=amendment,style=style,query=string(q),index=a,trial=b,
                               earlier=string(seq(l[max(0,i-5):i])),later=string(seq(l[j:j+5])),
                               cuts=string(str(k+1) for k,m in enumerate(u) if m.after),**location(u)))
            for q in targets:
                c=counts[q]
                table.append(dict(amended=amendment,style=style,query=string(q),total=c['total'],elsewhere=c['other'],index=c['index'],trial=c['trial']))
    save(D/'hook.tsv',table)
    save(D/'hook-ink.tsv',extract)
if __name__=='__main__':main()
