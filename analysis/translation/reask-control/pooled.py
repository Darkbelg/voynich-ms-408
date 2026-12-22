"""Sensitivity to the previous bath search's G3 tip pooling. No other change."""
import control as m

def key(u):
    return tuple('G3' if x.base=='G3' else x.strict for x in u) if all(x.certain for x in u) else ()

def run():
    pp = m.c.pages()
    m.key = key
    old = list(m.c.rows(m.D.parent / 'tally/choices.tsv'))
    result = []
    pairs = []
    sites = []
    for i,mode in enumerate(('index','trial')):
        selected,strips,pools,values,_,_ = m.extract(pp,mode)
        assert {r['ink'] for r in selected}=={r['ink'] for r in old if r['mode']==mode and r['end']=='1'
                                              and r['between']=='1' and r['before']==r['second']}
        sites += selected
        for j,region in enumerate(('bath','all')):
            summary,details = m.summarise(mode,strips,pools,values,region,148004019+2*i+j)
            result += summary
            pairs += details
    m.c.save(m.D/'pooled.tsv',result)
    m.c.save(m.D/'pooled-pairs.tsv',pairs)
    m.c.save(m.D/'pooled-sites.tsv',sites)

if __name__=='__main__':
    run()
