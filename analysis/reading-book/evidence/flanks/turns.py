"""Do identical opening groups lead into the same second group at new turns?"""
from ..model import book, rows, fold, PARTS, write, trans, distance
from collections import defaultdict, Counter
from pathlib import Path

HERE=Path(__file__).parent

def group(sites,back=False):
    for i,(l,r) in enumerate(zip(sites[:8],sites[1:]),1):
        if not l.codes or l.seg!=r.seg:break
        d=distance(r,l,'line') if back else distance(l,r,'line')
        if 20<=d<=150:
            return sites[:i][::-1] if back else sites[:i]
        if not -25<=d<20:break
    return []

def targets(rs):
    for scan,rr in rs.items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:continue
        for row in rr:
            if row.bad or row.kind!='line':continue
            for i,a in enumerate(row.sites):
                if i+1==len(row.sites):
                    if not trans(row):continue
                    kind='entry' if row.end else 'wrap'
                    right=row.next.sites
                else:
                    right=row.sites[i+1:]
                    if a.seg!=right[0].seg or not 20<=distance(a,right[0],'line')<=150:continue
                    kind='inside'
                left=group(row.sites[:i+1][::-1],True)
                first=group(right)
                second=group(right[len(first):])
                if left and first and second:
                    yield scan,row.n,kind,(left,first,second)

def keys(gs):
    a,b,c=(tuple(s.codes for s in g) for g in gs)
    return dict(first=b,second=c,both=(b,c),all=(a,b,c))

def main():
    pages=book()
    records=list(targets(rows(pages)))
    witnesses=defaultdict(list)
    for scan,n,kind,gs in records:
        if fold(scan) and kind!='inside':
            for field,key in keys(gs).items():
                witnesses[kind,field,key].append((fold(scan),gs[0][-1].ink))
    totals=defaultdict(Counter)
    details=[]
    for scan,n,kind,gs in records:
        f=fold(scan)
        sample='development' if f else 'reserve'
        info=pages[scan-1]
        detail=dict(scan=scan,folio=info['label'],row=n,kind=kind,sample=sample,after=gs[0][-1].ink)
        for tag,g in zip(('left','first','second'),gs):
            detail[tag]=' '.join(str(s.ink) for s in g)
            detail[tag+'_box']=' '.join(str(op(s.box[k] for s in g)) for k,op in enumerate([min,min,max,max]))
        for role in ['entry','wrap']:
            c=totals[sample,kind,role]
            c['tested']+=1
            for field,key in keys(gs).items():
                hits=[str(ink) for band,ink in witnesses[role,field,key] if band!=f]
                c[field]+=bool(hits)
                detail[role+'_'+field]=' '.join(hits)
        detail.update(local=str(HERE.parents[3]/info['source']),yale=info['yale'])
        details.append(detail)
    scores=[dict(sample=s,target=k,training=r,**totals[s,k,r]) for s,k,r in sorted(totals)]
    for data in scores:print(*data.values())
    write(HERE/'turns.tsv',scores)
    write(HERE/'turn-sites.tsv',details)
if __name__=='__main__':main()

