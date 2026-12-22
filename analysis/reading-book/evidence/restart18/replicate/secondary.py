from match import *
from statistics import mean
def prepare():
    data=load(OUT/'extracted.tsv')
    ps=frozen()
    rr=rows(ps)
    positions={str(a.ink):(r,a) for s,v in rr.items() for r in v for a in r.sites}
    fresh={r['ink']:r for r in table(OUT.parents[1]/'fresh18/sites.tsv')}
    def y(a):return sum(a.box[1::2])/2
    for t in table(OUT/'scores.tsv'):
        w=data[key(t)]
        r,a=positions[t['first']]
        z,b=positions[w['prior']]
        shift=y(a)-y(z.sites[0] if r!=z else b)
        close=0<shift<=200 if r!=z else abs(shift)<=75
        alt=data.get(('px' if t['mode']=='book' else 'book',t['scan'],t['first']))
        same=bool(alt and w['middle']==alt['middle'] and w['last']==alt['last'])
        long=min(map(len,split_words(w)))>=2
        fields={col:max(int(fresh[str(s.ink)][col]) for s in r.sites[r.sites.index(a):r.sites.index(positions[w['last']][1])+1]) for col in ('direct','mask','narrative','buffer')}
        rec=dict(**w,**fields,supply=t['supply'],shift=shift,close=int(close),same=int(same),long=int(long),strict=int(long and close and same))
        for model in TASKS+['own']:
            k=t['role'] if model=='own' else model
            rec[model+'A']=float(t[k+'A'])
            rec[model+'B']=float(t[k+'B'])
            rec[model+'AB']=float(t[k+'AB'])
            rec[model+'Mix']=rec[model+'A']*float(t['flankB'])
        yield rec
def main():
    obs=list(prepare())
    stats=[]
    for mode in ('book','px'):
        for panel in ('development','reserve'):
            for role in ('stop','join','turn'):
                for supplied in ('0','1'):
                    rs=[t for t in obs if t['mode']==mode and t['supply']==supplied and (t['band']=='0')==(panel=='reserve') and t['role']==role]
                    for test in ('all','close','same','long','strict'):
                        data=[t for t in rs if test=='all' or t[test]]
                        if not data:continue
                        n=len(data)
                        vals={f:round(sum(t[f] for t in data),5) for f in ('flankA','ownA','flankB','ownB','flankAB','ownAB','ownMix','turnMix','stopMix','joinMix','otherMix')}
                        stats.append(dict(mode=mode,split=panel,role=role,supply=supplied,test=test,n=n,**vals))
    write(OUT/'sensitivity.tsv',stats)
    write(OUT/'inspect.tsv',[t for t in obs if any(t[k]>0 for k in ('ownAB','flankAB','ownMix','turnMix'))])
if __name__=='__main__':main()
