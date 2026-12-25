"""Follow-up to the regional comparison, after identifying F021 in the opening extracts."""
from test import ROOT,sources,corpus,real_words,save
from rank import point,columns,scales
import math,statistics,unicodedata as ud
def plain(w):
    return tuple(c for t in w for c in ud.normalize('NFD',t.replace('ſ','s')) if ud.category(c)[0]!='M')
def main():
    selected={r['id']:r for r in corpus.rows(ROOT/'alps/comparison.tsv') if r['scope']=='core' and r['primary']=='1' and r['whole']}
    known={r['id']:r for f in ('features.tsv','alps/metrics.tsv') for r in corpus.rows(ROOT/f)}
    refs=list(sources())
    for name in ('ref','books','czech','latin'):
        refs.extend(dict(r,folder='alps/'+name) for r in corpus.rows(ROOT/'alps'/name/'works.tsv'))
    refs={r['id']:r for r in refs}
    def v(r): return tuple(float(r[k])/scale for k,scale in zip(columns,scales))
    samples=[v(r) for r in corpus.rows(ROOT.parent/'handmer/nearest/features.tsv')
             if r['sample'].startswith('lines_') and r['signs']=='whole_tags']
    out=[]
    for k,r in selected.items():
        ws=list(real_words(refs[k]))
        new_id=k.replace('diplomatic','expanded').replace('1488_printed','1488_joined')
        ed=list(real_words(refs[new_id]))
        for label,p in [('start',v(known[k])),('end',point(ws[-5000:])[0]),('edited',v(known[new_id])),
                        ('simplified',point([plain(w) for w in ed[:5000]])[0])]:
            for label2,sl in [('all',slice(None)),('groups',slice(7)),('inside',slice(7,None))]:
                ds=[math.dist(vv[sl],p[sl]) for vv in samples]
                if (label,label2)==('start','all'): assert round(statistics.mean(ds),5)==float(r['whole'])
                out.append(dict(id=k,area=r['area'],n=len(ws),overlap=max(0,10000-len(ws)) if label=='end' else 0,
                            treatment=label,block=label2,mean=round(statistics.mean(ds),5),
                            **{'window'+str(i):round(d,5) for i,d in enumerate(ds,1)}))
    save('alps/robust',out)
    for t in ('start','end','edited','simplified'):
        for block in ('all','groups','inside'):
            print(t,block,sorted((r['mean'],r['id']) for r in out if r['treatment']==t and r['block']==block)[:3])
if __name__=='__main__': main()
