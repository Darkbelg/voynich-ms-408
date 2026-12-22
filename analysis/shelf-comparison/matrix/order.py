"""Adapted from ../../shelf-study/matrix/order.py for 13 new witnesses."""
import run
import numpy as np
from screen import OUT,Y,P,BOOKS,table,rows
import gzip

REPS=499
rng=np.random.default_rng(20261221)
with gzip.open(OUT/'scores.tsv.gz','rt') as f:
    assert f.readline().rstrip().split('\t')[1:]==[p['id']+'-'+p['view'] for p in P]
    raw=[s.rstrip().split('\t') for s in f]
    assert [s[0] for s in raw]==[y['id'] for y in Y]
    matrix=np.asarray([s[1:] for s in raw],dtype=float)
    assert matrix.shape==(372,2517) and np.isfinite(matrix).all()


def rank(score,axis):
    return np.argsort(np.argsort(-score,axis,kind='stable'),axis,kind='stable')+1


def compare(section):
    ii=[i for i,y in enumerate(Y) if y['id'][0]==section]
    pages=[Y[i] for i in ii]
    def edges(a,b):
        if section=='H':
            return int(b['scan'])==1+int(a['scan'])
        return a['folio']==b['folio'] and int(b['id'][1:])==int(a['id'][1:])+1
    centers=[i for i in range(1,len(ii)-1)
             if edges(pages[i-1],pages[i]) and edges(pages[i],pages[i+1])]
    perms=np.stack([np.arange(len(ii))]+[rng.permutation(len(ii)) for _ in range(REPS)])
    stats=[]
    tests=[]
    for book in BOOKS:
        jj=[i for i,p in enumerate(P) if p['id']==book]
        if len(jj)<3:
            continue
        scores=matrix[np.ix_(ii,jj)]
        forward=rank(scores,1)
        reverse=rank(scores,0)
        loss=np.maximum(forward/len(jj),reverse/len(ii)).astype('f')
        # Prune centre pairs outside top 1/5 in either direction.
        # Such a triple can never win if a better one than .2 exists.
        limit=.2
        k=max(1,int(len(jj)*limit))
        # keep top k in the forward direction (includes all possible winners).
        indices=np.argsort(forward,axis=1)[:,:k]
        centre=perms[:,centers]
        c=indices[centre]
        current=loss[centre[:,:,None],c]
        prev=perms[:,np.asarray(centers)-1,None]
        nxt=perms[:,np.asarray(centers)+1,None]
        best=np.ones(len(perms))
        info=None
        for step in (1,2,-1,-2):
            valid=(c>=abs(step)) & (c+abs(step)<len(jj))
            v1=loss[prev,(c-step)%len(jj)]
            v2=loss[nxt,(c+step)%len(jj)]
            errors=np.where(valid,np.maximum(current,np.maximum(v1,v2)),1)
            i,j=np.unravel_index(errors[0].argmin(),errors.shape[1:])
            if errors[0,i,j]<best[0]:
                info=centers[i],c[0,i,j],step
            best=np.minimum(best,errors.min((1,2)))
        assert np.all(best<=limit+1e-6), (section,book,best.max())
        idx,view,step=info
        triples=[(idx+t,view+t*step) for t in (-1,0,1)]
        stats.append([book,len(centers),step,' '.join(pages[i]['id'] for i,j in triples),
                      ' '.join(str(j+1) for i,j in triples),
                      ' '.join(str(forward[i,j]) for i,j in triples),
                      ' '.join(str(reverse[i,j]) for i,j in triples)])
        tests.append(best)
    best_all=np.stack(tests).min(axis=0)
    for r,best in zip(stats,tests):
        yield [section]+r+[f'{best[0]:.5f}',f'{np.median(best[1:]):.5f}',
                           int((best[1:]<=best[0]).sum()),int((best_all[1:]<=best[0]).sum()),REPS]


if __name__=='__main__':
    table('order.tsv','section book eligible_centres step yale views book_ranks section_ranks worst_fraction shuffle_median same_or_better any_book_as_good shuffles',
          list(compare('H'))+list(compare('F')))
