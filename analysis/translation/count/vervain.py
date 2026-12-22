from diagram import *
q={
 'first':'G87 G3 G87','hook':'G87 G3 G87 G54','lobes':'G87 G3 G87 G64 G75',
 'marked':'G87 G3 G5 G296 G75','other':'G87 G63 G57 G799',
 'prefix':'G1 G87 G3 G87 G64 G75','raised':'G1 G87 G3 G5 G296 G75',
 'double':'G87 G3 G87 G54 G87 G63 G57 G799','second':'G87 G3 G87 G54 G64 G75',
 'middle':'G1 G87 G3 G5 G296 G75 G1 G87 G3 G87 G64 G75 G1 G87 G3 G5 G296 G75'}
def run(pp):
    d=plants();h=herbal(pp,d)
    forms={k:tuple(v.split()) for k,v in q.items()}
    keys=defaultdict(list)
    for k,f in forms.items():keys[f[0]].append((k,f))
    results=[];totals=[];counts=Counter()
    for s,ll in pp.items():
        for l in ll:
            for i,m in enumerate(l):
                for k,f in keys[m.base]:
                    z=l[i:i+len(f)]
                    if seq(z,False)!=f or not all(a.certain for a in z):continue
                    r=dict(name=k,scan=s,ink=addr(z),box=boxes(z),strict=' '.join(seq(z)),exact=int(seq(z)==f))
                    for mode in ('index','trial'):
                        def gap(a):return a.after if mode=='index' else a.trial!='none'
                        bd=not i or gap(l[i-1])
                        ed=i+len(f)==len(l) or gap(z[-1])
                        cuts=[j+1 for j,t in enumerate(z[:-1]) if gap(t)]
                        r[mode+'_cuts']=' '.join(map(str,cuts))
                        r[mode]=int(bd and ed and cuts=={'middle':[6,12],'double':[4],'second':[4]}.get(k,[]))
                    results.append(r)
    out('vervain-sites',results)
    for name in forms:
        for st in (1,0):
            a=[r for r in results if r['name']==name and (not st or r['exact'])]
            totals.append(dict(name=name,strict=st,any=len(a),index=sum(r['index'] for r in a),trial=sum(r['trial'] for r in a),
                **{'s'+str(s):sum(r['scan']==s for r in a) for s in (7,43,172)}))
    out('vervain',totals)
    controls=[k for k in h if k not in ('H004','H040') and 'plant' in d[k]]
    seen=set()
    keep=[]
    for k in controls:
        scan=int(d[k]['scan'])
        if scan in seen and scan not in (164,170):continue
        keep.append(k);seen.add(scan)
    vehicles(d,h,results,keep,'vehicles')
    single=[k for k in keep if k not in ('H051','H086','H119')]
    vehicles(d,h,results,single,'vehicles-single')
def vehicles(d,h,results,keep,filename):
    herbs={m.ink:k for k in keep for l in h[k] for m in l}
    a=[]
    for p in rows(HERE/'properties.tsv'):
        if p['property'] not in ('juice','water','wine','vinegar'):continue
        yes={k for k in keep if p[str(d[k]['plant'])]=='attested'}
        for st,mode,k in itertools.product((1,0),('index','trial'),('first','hook','lobes','marked','other')):
            hits=Counter(herbs.get(int(r['ink'].split()[0].split('.')[0])) for r in results if
                        r['name']==k and r[mode] and (not st or r['exact']))
            tagged=sum(k in hits for k in yes)
            n=sum(k in hits for k in keep)
            tail=prob(len(keep),n,len(yes),tagged)
            a.append(dict(property=p['property'],strict=st,mode=mode,name=k,tagged=len(yes),found=tagged,
                   other=len(keep)-len(yes),elsewhere=n-tagged,p=tail,adjusted=min(1.,80*tail),
                   positive=' '.join(k for k in keep if k in yes and hits[k]),
                   untagged=' '.join(k for k in keep if k not in yes and hits[k])))
    out(filename,a)
if __name__=='__main__':run(pages())
