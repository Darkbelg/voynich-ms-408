from wash import *
def contrasts(single=False):
    d=plants()
    source=list(rows(D/'medical.tsv'))
    contexts={r['context']:int(r['n']) for r in source if r['context'].startswith('H') and r['context'] not in ('H051','H079','H083','H087','H119')}
    full={k for k in contexts if k in d and 'plant' in d[k]}
    if single:
        full-={'H050','H078','H082','H086','H120'}
    def classified(term):
        f=next(r for r in rows(HERE/'properties.tsv') if r['property']==term)
        return {k for k in full if f[str(d[k]['plant'])]=='attested'}
    # H119 and H120 share a leaf. Other multi-plant pages are likewise counted once.
    promote=classified('bring on menstruation')
    # Include the single shared page offered for teasel explicitly. There are no separate large-page controls for stopping.
    assert not classified('stop menstruation') and d['H087']['plant']==45
    assert 'H086' not in promote
    arrest={'H087'}
    plans={'ease':({'H004','H040'},full-{'H004','H040'}),
      'labour':({'H004','H040','H132'},full-{'H004','H040','H132'}),
      'menses':(promote,arrest)}
    if single:del plans['menses']
    print('full',len(full),len(promote),len(arrest))
    ix={(r['mode'],int(r['strict']),r['codes'],r['context']):r for r in source}
    probes=list(rows(D/'divided.tsv'))
    summary=[]
    for category,(tag,control) in plans.items():
        key='first' if category=='menses' else 'second'
        specific='end' if category=='menses' else 'start'
        forms=sorted({r[k] for r in probes if r['source']=='Pliny' for k in (key,'compound')})
        candidates=sorted(control)
        def closest(x):return sorted(candidates,key=lambda k:(abs(math.log(contexts[k]/contexts[x])),k))[:8]
        for mode,strict,s,kind in itertools.product(('index','trial'),(1,0),forms,(specific,'whole','any')):
            def row(k):return ix[mode,strict,s,k]
            def n(k):return int(row(k)[kind])
            def den(k):return int(row(k)['n' if kind=='any' else 'units'])
            def rate(sample):return sum(n(k) for k in sample)/sum(den(k) for k in sample)
            base=rate(tag)
            if category!='menses':
                comparable=[rate(p) for p in itertools.product(*(closest(k) for k in sorted(tag))) if len(set(p))==len(tag)]
            else:comparable=[]
            tail=sum(t>=base for t in comparable)
            summary.append(dict(subject=category,codes=s,mode=mode,strict=strict,place=kind,
                tag=display_names(tag,n),other=display_names(control,n),tag_hits=sum(n(k) for k in tag),
                tag_units=sum(den(k) for k in tag),other_hits=sum(n(k) for k in control),other_units=sum(den(k) for k in control),
                rate=round(base*1000,3),compare=round(rate(control)*1000,3),
                ge=tail,alternatives=len(comparable),
                adjusted=min(1,(1+tail)*len(forms)*12/(1+len(comparable))) if comparable else ''))
    out('delivery-single' if single else 'delivery',summary)
def display_names(v,n):
    return ' '.join(k+'='+str(n(k)) for k in sorted(v))
if __name__=='__main__':
    contrasts()
    contrasts(True)
