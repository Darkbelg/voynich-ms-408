"""Evaluate the previously recorded word 'head' as a proxy on untouched contexts."""
from variants import *
from math import comb
from statistics import median
def run():
    pp=pages()
    d=plants(); inv=herbal(pp,d)
    mapping={id(m):k for k in h_context() for l in inv[k] for m in l}
    alias=defaultdict(list)
    for k,ll in inv.items():
        p=next((mapping[id(m)] for l in ll for m in l if id(m) in mapping),None)
        if p:alias[p].append(k)
    cases={'H065','H066','H108'}
    rest=set(h_context())-cases
    assert len(rest)==126
    targets={k:forms[k] for k in ('F003','F024','F113','eye','hook')}
    targets.update(cross=('G87','G54','G64','G57','G54'),tail=('G64','G57','G54'),
                   base=('G87','G54','G64','G57'),F025=('G87','G3','G87','G54','G64','G75'))
    hits=[];gaps=[];rates=[];flags=[]
    for scan,ll in pp.items():
        for l in ll:
            if not l:continue
            for i,m in enumerate(l):
                if m.base not in ('G64','G87'):continue
                for name,q in targets.items():
                    n=len(q)
                    if m.strict!=q[0] or i+n>len(l):continue
                    mm=l[i:i+n];end=mm[-1]
                    if not all(x.certain for x in mm) or seq(mm)!=q:continue
                    site=mapping.get(id(m),'')
                    if site!=mapping.get(id(end),''):continue
                    unit=int(m.word==end.word and m.before and end.after)
                    trial=int((not i or l[i-1].trial!='none') and (i+n==len(l) or end.trial!='none') and all(x.trial=='none' for x in mm[:-1]))
                    hits.append(dict(tag=name,scan=scan,context=site,kind=m.kind,line=m.line,edge=int(i+n==len(l)),unit=unit,trial=trial,ink=addr(mm),box=boxes(mm)))
                    if name in ('F024','F003','cross'):
                        gaps.append(dict(tag=name,scan=scan,first=m.ink,unit=unit,trial=trial,split=int(mm[1].after),
                            paired=int(m.before and mm[1].after and mm[0].word==mm[1].word and mm[2].word==mm[-1].word and end.after),
                            delta=mm[2].box[0]-mm[1].box[2],boxes=' / '.join(boxes([x]) for x in mm)))
    output('heads-ink',hits)
    output('gaps',gaps)
    for mode in ('unit','trial','row'):
        for name in targets:
            sub=[r for r in hits if r['tag']==name and r.get(mode,1) and r['kind']=='line']
            s={r['scan'] for r in sub}
            shared=lambda tag:sorted(s&{r['scan'] for r in hits if r['tag']==tag and r.get(mode,1) and r['kind']=='line'})
            rates.append(dict(mode=mode,name=name,n=len(sub),edge=sum(r['edge'] for r in sub),scans=len(s),
                              with_F024=' '.join(map(str,shared('F024'))),with_F003=' '.join(map(str,shared('F003')))))
    output('edges',rates)
    scores=[]
    def tail(N,K,n,v):
        return sum(comb(K,i)*comb(N-K,n-i) for i in range(v,min(K,n)+1))/comb(N,n)
    for fields in (['features'],['features','detail']):
        contains={k for k in h_context() if any(re.search(r'\bheads?\b',d[a][fld],re.I) for a in alias[k] for fld in fields)}
        positive=rest&contains
        for k in sorted(h_context()):
            flags.append(dict(included='+'.join(fields),context=k,drawings=' '.join(alias[k]),reserved=int(k in rest),head=int(k in contains)))
        for mode in ('unit','trial','row'):
            for tag in [*targets,'pooled','short','longer']:
                names={'pooled':['F003','F024','cross'],'short':['eye','tail','hook'],'longer':['F113','F003','F024','cross']}.get(tag,[tag])
                pages1={r['context'] for r in hits if r['kind']=='line' and r['tag'] in names and r.get(mode,1)}
                result=pages1&rest
                scores.append(dict(description='+'.join(fields),mode=mode,tag=tag,discovered=' '.join(sorted(cases&pages1)),positive=len(positive),
                         other=len(rest-positive),hit=len(positive&result),other_hit=len(result-positive),
                         p=round(tail(len(rest),len(positive),len(result),len(positive&result)),6),target_hits=' '.join(sorted(positive&result)),others=' '.join(sorted(result-positive))))
    output('heads-drawings',flags)
    output('heads-test',scores)
if __name__=='__main__':run()
