"""Follow-up to D6. Repeat the earlier exact spelling test with regional German controls."""
import sys
from test import ROOT,save,corpus,real_words
sys.path.insert(0,str(ROOT.parent/'cicada3301-kig'))
import check

def main():
    selection={r['id'] for r in corpus.rows(ROOT/'alps/comparison.tsv') if r['area'] in ('bavarian','bohemian_moravian')}
    out=[]
    for f in ['ref','alps/ref']:
        for r in corpus.rows(ROOT/f/'works.tsv'):
            if r['id'] not in selection: continue
            w=[''.join(t) for t in real_words(dict(r,folder=f))]
            k=r['id']
            blocks=[(i//200,w[i:i+10]) for i in range(0,len(w),10)]
            check.totals(k,[b for _,b in blocks])
            check.near(k,blocks,True)
            row=check.TABLES['contacts'][-1]
            left=check.TABLES['neighbours'][-4:-2]
            out.append(dict(row,hits=sum(x['top_five'] for x in left),eligible=sum(x['eligible'] for x in left),
                all_dem_dem=sum(x==y=='dem' for x,y in zip(w,w[1:])),
                with_deme=sum(x in ('dem','deme') and y in ('dem','deme') for x,y in zip(w,w[1:]))))
    save('alps/articles',out)
    save('alps/predecessors',check.TABLES['neighbours'])
    assert len(out)==72
    for layer in ('diplomatic','expanded','editorial','marked'):
        sub=[r for r in out if r['sample'].endswith(layer)]
        print(layer,{k:round(sum(r[k] for r in sub),2) for k in ('runs','dem','pairs','expected','dem_dem','dem_dem_expected','hits','eligible')})
        print('closest pair ratios',sorted((round(r['pairs']/r['expected'],3),r['sample']) for r in sub if r['expected'])[-3:])
        print('lowest left',sorted((round(r['hits']/r['eligible'],3),r['sample']) for r in sub if r['eligible']>=20)[:2])
if __name__=='__main__': main()
