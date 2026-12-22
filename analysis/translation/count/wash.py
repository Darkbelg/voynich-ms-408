from diagram import *
def terms():
    targets={}
    for r in rows(D/'divided.tsv'):
        for field in ('first','second','compound'):
            s=tuple(r[field].split())
            targets[s]=1
    return sorted(targets)
def counts(pp):
    forms=terms()
    labels={int(r['scan']):r['class'].split() for r in rows(HERE/'baths/scans.tsv')}
    locations=[];table=[]
    def record(ll,k):
        for mode in ('index','trial'):
            hits=Counter()
            sizes=Counter()
            for l in ll:
                if not l:continue
                xx=list(units([l],mode))
                sizes['units']+=len(xx)
                sizes['n']+=len(l)
                starts={id(u[0]) for u in xx};ends={id(u[-1]) for u in xx}
                for i,m in enumerate(l):
                    for n in (2,3,4,5,6):
                        z=l[i:i+n]
                        if len(z)!=n or seq(z,False) not in forms or not all(a.certain for a in z):continue
                        before=id(m) in starts;after=id(z[-1]) in ends
                        inside=not any(id(a) in starts for a in z[1:])
                        flags=dict(whole=before and after and inside,start=before and inside,end=after and inside,
                                   crossing=not inside,any=True)
                        locations.append(dict(mode=mode,context=k,scan=m.scan,ink=addr(z),box=boxes(z),
                            base=' '.join(seq(z,False)),strict=' '.join(seq(z)),
                            **{k:int(v) for k,v in flags.items()}))
                        for st in (1,0):
                            if st and seq(z) not in forms:continue
                            for name,hit in flags.items():
                                if hit:hits[st,seq(z,False),name]+=1
            for strict,f in itertools.product((1,0),forms):
                table.append(dict(context=k,mode=mode,strict=strict,codes=' '.join(f),n=sizes['n'],units=sizes['units'],
                    **{a:hits[strict,f,a] for a in ('whole','start','end','crossing','any')}))
    for k,ll in herbal(pp,plants()).items():record(ll,k)
    for scan,ll in pp.items():record(ll,str(scan))
    out('medical',table);out('medical-sites',locations)
    washes=[]
    for group in ('pools_early','individual_early','pools_reserved','individual_reserved','uterine_bath_plants','uterine_controls','stars','figures'):
        scans={str(s) for s,v in labels.items() if group in v or group=='figures' and 135<=s<=154}
        rr=[r for r in table if r['context'] in scans]
        assert scans
        for st,mode,f in itertools.product((1,0),('index','trial'),forms):
            z=[r for r in rr if r['strict']==st and r['mode']==mode and r['codes']==' '.join(f)]
            assert len(z)==len(scans)
            washes.append(dict(group=group,strict=st,mode=mode,codes=' '.join(f),pages=len(scans),
                **{k:sum(r[k] for r in z) for k in ('units','n','whole','start','end','crossing','any')},
                **{k+'_sites':' '.join(r['context'] for r in z if r[k]) for k in ('whole','start','end','any')}))
    out('wash',washes)
if __name__=='__main__':counts(pages())
