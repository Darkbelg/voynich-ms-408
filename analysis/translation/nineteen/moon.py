"""An alternative to the proposed fern word, tested on both signs of each month."""
from powder import *

def main():
    pp=pages()
    h=sample(pp)
    T,_,_=library()
    for r in rows(HERE/'labels/register.tsv'):
        if r['id'] not in ['F126','F231','F220','F116']:continue
        ww=set(map(int,r['words'].split()))
        h[r['id']]=select(pp[int(r['scan'])],lambda m:m.word in ww)
    for k in ('121','130','face','paragraph'):
        for p in ('Moon','Sun'):
            h[k+p]=T[k+p]
    for z in signs:h['ring'+z]=T['ring'+z]
    term=('G87','G3','G296','G296','G87','G63')
    results=[];sites=[]
    for style in ('strict','tips'):
        Q={'all':term,**{f'{side}{i}':term[:i] if side=='first' else term[-i:]
              for i in [3,4,5] for side in ['first','last']}}
        for k,ll in h.items():
            n=defaultdict(Counter)
            for w,u,i,full in matches(ll,style,Q.values()):
                l=next(l for l in ll if l[0].ink==u[0].ink or any(m.ink==u[0].ink for m in l))
                for q,v in Q.items():
                    if v!=w:continue
                    a={mode:whole(l,i,i+len(u),mode) for mode in ('index','trial')}
                    n[q].update(dict(any=1,**a))
                    sites.append(dict(style=style,query=q,**a,**coord(k,u,style)))
            for q,v in Q.items():
                results.append(dict(style=style,place=k,query=q,code=string(v),
                    **{a:n[q][a] for a in ('any','index','trial')}))
    savefile('moon',results)
    savefile('moon-sites',sites)

if __name__=='__main__':main()
