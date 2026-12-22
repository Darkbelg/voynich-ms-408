from .predict import *
from random import Random
def interval(lst):
    rng=Random(195)
    z=sorted(sum(rng.choices(lst,k=len(lst))) for _ in range(3000))
    return z[75],z[2924]
def main():
    stats=[];checks=[];holes=[];family=[];cluster=[]
    for mask in [False,True]:
        for d in ['forward','reverse']:
            sums=defaultdict(Counter)
            keys=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
            leafs=defaultdict(Counter)
            for rec in read(d,mask):
                y=rec['answer']
                if y=='?':
                    holes.append(dict(direction=d,mask=int(mask),**rec))
                    continue
                ctx=rec['context'].split()
                if mask:ctx=neutral(ctx)
                hit=[int(rec['guess'+k]==y) for k in '1234']
                gain=hit[3]-hit[1]
                bits=float(rec['log4'])-float(rec['log2'])
                tag=d,int(mask),'reserve' if rec['band']=='0' else 'development'
                for ref,kind in [('book',rec['book']),('px',rec['px']),('any','all')]:
                    k=(*tag,ref,kind)
                    c=sums[k]
                    c['n']+=1;c['changed']+=rec['guess2']!=rec['guess4']
                    for j in range(4):c['hit'+str(j+1)]+=hit[j]
                    c['better']+=gain>0;c['worse']+=gain<0;c['bits']+=bits
                    leafs[k][leaf(int(rec['scan']))]+=gain
                    if kind in ('whole','split'):keys[(*tag,ref)][' '.join(ctx[-3:])][kind].append((gain,bits))
                if rec['book']=='whole' and rec['px']=='whole' and gain:family.append(dict(direction=d,mask=int(mask),gain=gain,**rec))
            for k,c in sums.items():
                lo,hi=interval(list(leafs[k].values()))
                v=dict(zip(('direction','mask','set','basis','kind'),k))
                stats.append(dict(v,**c,delta=c['hit4']-c['hit2'],low=lo,high=hi,average=round(c['bits']/c['n'],6)))
                for l,g in leafs[k].items():cluster.append(dict(v,leaf=l,net=g))
            for k,groups in keys.items():
                good=[z for z in groups.values() if len(z)==2]
                for kind in ['whole','split']:
                    q=[z[kind] for z in good]
                    checks.append(dict(zip(('direction','mask','set','basis'),k),kind=kind,contexts=len(q),n=sum(map(len,q)),
                        gain=round(mean(mean(a for a,b in u) for u in q),6),bits=round(mean(mean(b for a,b in u) for u in q),6)))
    write(OUT/'scores.tsv',stats)
    write(OUT/'matched.tsv',checks)
    write(OUT/'leaves.tsv',cluster)
    write(OUT/'holes.tsv',holes)
    write(OUT/'changed.tsv',family)
if __name__=='__main__':main()

