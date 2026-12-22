"""Descriptive control after seeing three second-position pairs, with and without initial G64."""
from juice import *
def main():
    pp=pages()
    table=[];examples=[]
    for mode in ('index','trial'):
        for strict in (1,0):
            pairs=defaultdict(list)
            for s,ll in pp.items():
                for l in ll:
                    if not l or l[0].kind!='line': continue
                    us=list(units([l],mode))
                    for i,(p,q) in enumerate(zip(us,us[1:])):
                        if not (len(p)==3 or len(p)==4 and p[0].strict=='G64') or len(q)!=3:continue
                        if not all(m.certain for m in p+q):continue
                        key=(seq(p[-3:],strict),seq(q,strict))
                        pairs[key].append((s,i+1,len(p),len(us),addr(p+q),l[0].line))
            assert len(pairs[b,Y])==3
            for definition in ('all','both','outside'):
                group={k:vv for k,vv in pairs.items() if len(vv)==3 and len({r[0] for r in vv})==3 and
                       (definition=='all' or definition=='both' and len({r[2] for r in vv})==2 or definition=='outside' and all(r[0] not in [25,106,184] for r in vv))}
                for k,vv in group.items():
                    pos=[r[1] for r in vv]
                    if definition=='all':
                        examples.append(dict(mode=mode,strict=strict,first=' '.join(k[0]),second=' '.join(k[1]),slots=' '.join(map(str,pos)),
                          scans=' '.join(str(r[0]) for r in vv),lengths=' '.join(str(r[2]) for r in vv),ink=' / '.join(r[4] for r in vv)))
                table.append(dict(mode=mode,strict=strict,controls=definition,n=len(group),
                    at_second=sum(all(r[1]==2 for r in vv) for vv in group.values()),
                    same=sum(len({r[1] for r in vv})==1 for vv in group.values()),
                    relative_end=sum(len({r[3]-r[1] for r in vv})==1 for vv in group.values())))
    output('slots',table)
    output('slot-pairs',examples)
if __name__=='__main__':main()
