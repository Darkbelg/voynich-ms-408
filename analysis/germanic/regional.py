"""Recheck the Alps–Prague subset on exactly the prior comparison scales."""
from test import ROOT,sources,corpus,real_words,save,stats
from rank import point,columns,scales
import math,statistics,collections

def main():
    loc={r['sig']:r['region'] for r in corpus.rows(ROOT/'alps/ref/regions.tsv')}
    loc.update(F001='bavarian',F007='bavarian',F088='high_alemannic',F091='high_alemannic',
               F096='high_alemannic',F116='swabian',F120='swabian',F137='swabian')
    def region(r):
        if r['folder'].endswith('ref'): return loc.get(r['id'].split('_')[1],'other')
        if r['folder'] in ('alps/czech','alps/books'): return 'Old Czech'
        if r['id']=='latcaroli': return 'uncertain'
        if r['folder']=='alps/latin': return 'Latin'
        return 'other'
    def v(r): return tuple(float(r[k])/scale for k,scale in zip(columns,scales))
    old={r['id']:v(r) for r in corpus.rows(ROOT/'features.tsv')}
    historical={r['id']:r for r in corpus.rows(ROOT/'history.tsv') if r['mode']=='plain'}
    samples={r['sample'][-1]+r['signs'][0]:v(r) for r in corpus.rows(ROOT.parent/'handmer/nearest/features.tsv')
             if r['sample'].startswith('lines_')}
    assert len(samples)==12
    refs=list(sources())
    for name in ('ref','books','czech','latin'):
        refs.extend(dict(r,folder='alps/'+name) for r in corpus.rows(ROOT/'alps'/name/'works.tsv'))
    main_ids={}
    scores,detail,metrics=[],[],[]
    core={'Old Czech','bavarian','bohemian_moravian','Latin'}
    points={}
    for r in refs:
        k=r['id']
        area=region(r)
        scope='core' if area in core else 'edge' if area not in ('other','uncertain') else area
        main_ids.setdefault(r['work'],k)
        if k in historical: a=historical[k]; p=old[k]
        else:
            ws=list(real_words(r))
            a=stats(k,'plain',[(w,None,i,None) for i,w in enumerate(ws)])
            detail.append(a)
            if len(ws)>=5000:
                p,f=point(ws[:5000])
                metrics.append(dict(id=k,**f))
            else: p=None
        row=dict(id=k,area=area,scope=scope,primary=int(k==main_ids[r['work']]),n=a['available'],
                 position=a['position'],pairs=a['pairs'],same=a['same'],near=a['near'],opening=a['opening'],
                 whole='',expanded='',first='',last='',trial_first='',trial_last='',joined_first='',joined_last='')
        if p:
            points[k]=p
            for key,tag in [('whole','w'),('expanded','e')]:
                ds=[math.dist(vv,p) for j,vv in samples.items() if j[-1]==tag]
                row[key]=round(statistics.mean(ds),5)
                for i,d in enumerate(ds): row[tag+str(i+1)]=round(d,5)
            for mode in ('index','trial','joined'):
                for end in ('first','last'):
                    row[('' if mode=='index' else mode+'_')+end]=round(math.dist(old[mode+'_'+end],p),5)
        scores.append(row)
    scores.sort(key=lambda r:r['whole'] or 999)
    save('alps/comparison',scores)
    save('alps/metrics',metrics)
    save('alps/near',detail)
    base={r['id']:r['area'] for r in scores if r['primary'] and r['whole'] and r['scope']=='core'}
    checks=[]
    for k,lab in base.items():
        d,j=min((math.dist(points[k],points[j]),j) for j in base if j!=k)
        checks.append(dict(id=k,area=lab,other=j,other_area=base[j],distance=round(d,4)))
    save('alps/other',checks)
    print(collections.Counter(base.values()),sum(r['area']==r['other_area'] for r in checks))
    for k in ['whole','expanded','first','last','trial_first','trial_last','joined_first','joined_last']:
        print(k,sorted((r[k],r['id']) for r in scores if r['id'] in base)[:3])
if __name__=='__main__': main()
