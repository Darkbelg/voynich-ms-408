"""One-to-one nearest overlapping boxes on f1v. Anchor groups from the manual pass."""
from search import *
def evaluation(folder,n=4):
    data=np.load(folder/f'{n:03}.npz')
    b,p,meta=data['b'],data['p'],data['meta']
    truth=annotations(n)
    gold=truth[:,:4] @ np.array([[1,0,1,0],[0,1,0,1],[-.5,0,.5,0],[0,-.5,0,.5]])*3
    inter=(np.minimum(b[:,None,2:],gold[None,:,2:])-np.maximum(b[:,None,:2],gold[None,:,:2])).clip(min=0).prod(2)
    iou=inter/((b[:,2:]-b[:,:2]).prod(1)[:,None]+(gold[:,2:]-gold[:,:2]).prod(1)[None,:]-inter)
    j=iou.argmax(1)
    ok=iou.max(1)>=.4
    for g in [*range(C),-1]:
        mask=p.argmax(1)==g if g>=0 else np.ones(len(b),bool)
        correct=(truth[j,-1]==p.argmax(1))&ok
        def count(s):
            m=mask&s
            return str(len(set(j[correct&m])))+'/'+str(sum(m))
        print(names[g] if g>=0 else 'All',sum(truth[:,-1]==g) if g>=0 else len(truth),*[count((p.max(1)>=s)&(meta[:,3]>=2)) for s in [.20,.40,.50,.60,.70,.80]],count(True))
if __name__=='__main__':evaluation(Path(sys.argv[1]))
