"""Reconcile the shuffled pair audit, retaining both individual readings."""
from detail import selected
from eyes import agree
from corpus import *
def observations(s):
    data=[d for part in s for d in read(READ/f'detail-{part}.tsv')]
    m={(d['panel'],d['tile']):d for d in data}
    assert len(data)==len(m)==80
    return m
def reconcile():
    A,B=observations('ac'),observations('bd')
    for d in read(ROOT/'design/detail-key.tsv'):
        key=d['panel'],d['tile']
        d['model_count']=d.pop('count')
        a=A[key];b=B[key]
        readings={k:agree(a,b,k) for k in ['shafts','count','bar']}
        yield dict(**d,**{s+'_'+k:v[k] for s,v in [('a',a),('b',b)] for k in ['shafts','count','bar','observation']},
            **readings,match_shaft=int(readings['shafts']==('1' if d['code']=='G7' else '2')),
            match_count=int(readings['count']==d['cups']),match_link=int(readings['bar']==('yes' if d['linked']=='1' else 'no')))
def main():
    run(['sha256sum','-c','--quiet','design/check.sha256'])
    data=list(reconcile())
    save(OUT/'details.tsv',data)
    sites={(int(d['pair']),d['side']):d for d in data if d['side']!='-'}
    pairs=[]
    for i,p in enumerate(selected(),1):
        a,b=sites[i,'a'],sites[i,'b']
        assert a['ink']==p['a_ink'] and b['ink']==p['b_ink']
        shafts=a['match_shaft']*b['match_shaft']
        counts=a['match_count']*b['match_count']
        bars=a['match_link']*b['match_link']
        pairs.append(dict(pair=i,**p,shafts=shafts,counts=counts,bars=bars,strict=shafts*counts*bars,
            reversed=int(shafts and counts and a['bar']=='no' and b['bar']=='yes'),
            **{s+'_'+k:d[k] for s,d in [('a',a),('b',b)] for k in ['panel','tile','shafts','count','bar']}))
    save(OUT/'audit.tsv',pairs)
    print('shafts, counts, bars',Counter((p['shafts'],p['counts'],p['bars']) for p in pairs))
    print('full',Counter((p['direction'],p['strict']) for p in pairs))
    print('shaft+count',Counter((p['direction'],p['shafts']*p['counts']) for p in pairs))
    print('strict',Counter((p['sample'],p['direction']) for p in pairs if p['strict']))
    print('locations',Counter((d['match_shaft'],d['match_count'],d['match_link']) for d in sites.values()))
    for p in pairs:
        print(p['pair'],p['scan'],p['direction'],p['strict'],*(p[s+'_'+k] for s in 'ab' for k in ('shafts','count','bar')))
if __name__=='__main__':main()
