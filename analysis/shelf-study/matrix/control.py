"""Use two of the fifteen shelf books to test whether the same screen can find repeats."""
import numpy as np
from screen import Y,P,prepare,table,compare_windows
from concurrent.futures import ProcessPoolExecutor


def run():
    ix=[i+len(Y) for i,p in enumerate(P) if p['id'] in ('canon408','ljs46')]
    n=sum(p['id']=='canon408' for p in P)
    with ProcessPoolExecutor(4) as pool:
        recs=[r[0] for r in pool.map(prepare,ix,chunksize=15)]
    score=compare_windows(recs,n)
    reverse=1+np.argsort(np.argsort(-score,axis=0,kind='stable'),axis=0,kind='stable')
    data=[]
    for i,ranked in enumerate(np.argsort(-score,axis=1,kind='stable')):
        j=ranked[0]
        data.append([i+1,j+1,reverse[i,j],f'{score[i,j]:.6f}'])
    table('control.tsv','canon408_view best_ljs46_view reverse_rank score',data)


if __name__=='__main__':
    run()
