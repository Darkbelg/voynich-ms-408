"""Score the actual old guide rectangles for the 41 independently inspected revisions."""
from inventory import *
from rank import labels
import sys
src=sources()
folds={int(d['scan']):d['fold'] for d in read('design/folds.tsv')}
def prepare():
    prior=Path('../alternation/cups')
    angles=angledata()
    seq=[]
    with open('inputs/old.txt','w') as stream,open('inputs/old-labels.tsv','w') as ys:
        for report,path in [('results/decisions.tsv','results/start.tsv'),('recheck/results/verdicts.tsv','recheck/design/book.tsv')]:
            records=load(prior/path)
            index=collections.defaultdict(list)
            for m in records:index[m['ink']].append(m)
            for row in read(prior/report):
                if row['action']!='revised':continue
                ms=[m for id in dict.fromkeys(row['ids'].split()) for m in index[id]]
                assert [m['ink'] for m in ms]==row['ids'].split()
                i=len(seq)+30001
                after=row['current']
                if report.startswith('results'):after='+'.join('G2' if c=='=' else 'G296' for c in after)
                seq.append(dict(id=i,ink=row['ink'],prior='+'.join(m['code'] for m in ms),current=after,scan=row['scan']))
                for j,marks in enumerate([ms]+[[m] for m in ms]):
                    d=key(marks,angles)
                    print(d['scan'],i,j,d['cx'],d['cy'],d['w'],d['h'],d['angle'],src[d['scan']]['file'],file=stream)
                    print(i,j,d['scan'],folds[d['scan']],-1,sep='\t',file=ys)
    assert len(seq)==41
    save('design/known.tsv',seq)
def assess():
    allvotes=read('inputs/combined-votes.tsv')
    earlier=read('results/votes.tsv')
    assert allvotes[:len(earlier)]==earlier
    old=collections.defaultdict(list)
    for v in allvotes[len(earlier):]:old[v['site']].append(v)
    out=[]
    for d in read('design/known.tsv'):
        g=old[d['id']]
        a,b=d['prior'],d['current']
        best=labels[int(g[0]['image'])]
        parts='+'.join(labels[int(v['image'])] for v in g[1:])
        assert len(g)==len(a.split('+'))+1
        modes=['span' if best!=a else '', 'guide' if parts!=a else '']
        out.append(dict(**d,span=best,individual=parts,share=g[0]['share'],flag=int(any(modes)),
                        recovered=int(b in [best,parts]),available=int(b in labels)))
    save('results/known.tsv',out)
    print('earlier revisions',len(out),'challenged',sum(d['flag'] for d in out),'recovered',sum(d['recovered'] for d in out),'representable by full model',sum(d['available'] for d in out))
    print('missed',[(d['ink'],d['prior'],d['current']) for d in out if not d['flag']])
if __name__=='__main__':
    if len(sys.argv)>1:assess()
    else:prepare()
