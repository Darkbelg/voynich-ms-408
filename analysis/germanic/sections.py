"""Follow-up. Rank the six earlier disjoint book samples and split the two blocks."""
from rank import columns,scales,compare
from test import ROOT,sources,corpus,save
from math import dist,isclose
firsts={}
for r in sources(): firsts.setdefault(r['work'],r['id'])
def vector(r): return [float(r[k])/s for k,s in zip(columns,scales)]
f={r['id']:vector(r) for r in corpus.rows(ROOT/'features.tsv')}
out=[]
for r in corpus.rows(ROOT.parent/'handmer/nearest/features.tsv'):
    if not r['sample'].startswith('lines_'): continue
    v=vector(r)
    if r['sample']=='lines_1':
        key='index_first' if r['signs']=='whole_tags' else 'expanded_first'
        assert all(isclose(a,b) for a,b in zip(v,f[key]))
    row={k:r[k] for k in ('sample','signs','start_word','end_word')}
    for label,sl in [('all',slice(None)),('groups',slice(7)),('inside',slice(7,None))]:
        order=sorted((dist(v[sl],f[k][sl]),k) for k in firsts.values())
        row[label]=order[0][1]
        row[label+'_distance']=round(order[0][0],4)
        if label=='all':
            row['next']=order[1][1]
            row['next_distance']=round(order[1][0],4)
            row['normalised_konrad']=round(dist(v,vector(compare.F[compare.KON,5000])),4)
    out.append(row)
assert len(out)==12
save('sections',out)
