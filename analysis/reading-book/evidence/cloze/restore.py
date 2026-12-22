"""Reproduce the shortlist and test the one-site assumption on measured intervals."""
from .test import *
from ..model import table

def index(blocks):
    sizes=defaultdict(list)
    for block in blocks:
        s,row,a,*_=block
        if sample(s)!='train':continue
        for i,j in bounds(block,'physical'):
            if not all(value(a[i-2:j+2])):continue
            for z in range(i,j+1):
                for v in range(z,min(j,z+3)+1):
                    width=a[v].box[0]-a[z-1].box[2]
                    sizes[value(a[i:z]),value(a[v:j])].append((width,value(a[z:v])))
    return sizes
def restore(blocks):
    sizes=index(blocks)
    traces={int(t['ink']):t for t in table(HERE/'leads.tsv')}
    comparisons=[]
    for missing in (False,True):
        for s,row,a,i,j,near,full,y in eligible(blocks,missing):
            for z in range(i,j):
                if missing and a[z].ink not in traces:continue
                widths=sizes[y[:z-i],y[z-i+1:]]
                width=a[z+1].box[0]-a[z-1].box[2]
                candidates=Counter(v for d,v in widths if len(v)==1)
                if not candidates:continue
                count=max(candidates.values())
                if count<10 or 5*count<4*candidates.total():continue
                guess=candidates.most_common(1)[0][0]
                if missing:
                    t=traces.pop(a[z].ink)
                    assert int(t['count'])==count and int(t['total'])==candidates.total()
                nearby=Counter('same' if v==guess else 'empty' if not v else 'other' if len(v)==1 else 'multi'
                               for d,v in widths if abs(d-width)<=10)
                comparisons.append(dict(sample=sample(s),status='unknown' if missing else 'assigned',
                          ink=a[z].ink,scan=s,row=row.n,first=a[i].ink,last=a[j-1].ink,length=j-i,pos=z-i+1,
                          span=width,guess='+'.join(f'G{k}' for k in guess[0]),support=count,
                          possible=candidates.total(),same=nearby['same'],empty=nearby['empty'],other=nearby['other'],
                          multi=nearby['multi'],hit='' if missing else int(guess==(a[z].codes,))))
    write(HERE/'restore.tsv',comparisons)
    for sp in ('reserve','second'):
        q=[r for r in comparisons if r['status']=='assigned' and r['sample']==sp]
        strict=[r for r in q if r['same']>=5 and r['same']>=4*(r['empty']+r['other']+r['multi'])]
        print(sp,len(q),sum(r['hit'] for r in q),len(strict),sum(r['hit'] for r in strict))
if __name__=='__main__':restore(list(chunks(book())))
