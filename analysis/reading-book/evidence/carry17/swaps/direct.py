"""Recompute the reserve check in floating point using explicit mixtures."""
from predict_check import ROOT,read,save
from math import log2,fsum,isclose
from collections import Counter,defaultdict

def main():
    computed={(q['mode'],q['scan'],q['first']):q for q in read('swaps/reserve.tsv')}
    for mode in ('book','px'):
        head={(r['scan'],r['row']):r['word'].split() for r in read(mode+'-heads.tsv')}
        def marks(t):
            if t['head']=='0':return []
            w=head[t['scan'],t['head']]
            return [(k,' '.join(w[s])) for k,s in enumerate([slice(1),slice(2),slice(-1,None),slice(-2,None),slice(None)])]
        def flanks(t):return [(t['left'],None),(None,t['right']),(t['left'],t['right'])]
        data=list(read(mode+'-groups.tsv'))
        for size in map(str,range(2,8)):
            rows=[q for q in data if q['length']==size]
            buckets=defaultdict(Counter)
            widths=defaultdict(set)
            for t in rows:
                if t['band']=='0':continue
                widths[int(t['width'])].add(t['word'])
                for k in [(),*flanks(t),*marks(t)]:buckets[k][t['word']]+=1
            den=Counter({k:v.total() for k,v in buckets.items()})
            for t in rows:
                if t['band']!='0' or t['head']=='0':continue
                pool={v for width,words in widths.items() if abs(width-int(t['width']))<=15 for v in words}
                record=computed.pop((mode,t['scan'],t['first']))
                assert len(pool)==int(record['pool']) and (t['word'] in pool)==int(record['available'])
                L,R,J=flanks(t)
                features=marks(t)
                values={k:{} for k in ['base','flank','opening']}
                for v in pool:
                    def shrink(key,prior):
                        return (buckets[key][v]+20*prior)/(den[key]+20)
                    f=buckets[()][v]/den[()]
                    both=shrink(J,(shrink(L,f)+shrink(R,f))/2)
                    conditional=fsum(shrink(k,f)*both/f for k in features)/5
                    for k,s in zip(values,(f,both,conditional)):values[k][v]=s
                for k,ct in values.items():
                    best=max(ct.values(),default=0)
                    winners=sorted(v for v in pool if isclose(best,ct[v],rel_tol=1e-13))
                    assert '|'.join(winners)==record[k+'_guess']
                    assert float(record[k])==int(t['word'] in winners)/max(1,len(winners))
                    if t['word'] in pool:
                        score=log2(ct[t['word']]/fsum(ct.values()))
                        assert abs(score-float(record[k+'_log2']))<1e-12
                    else:assert record[k+'_log2']==''
        print(mode,'verified')
    assert not computed
if __name__=='__main__':main()
