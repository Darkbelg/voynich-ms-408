"""Join the paired observations to the published positions. Reproduce the two competing selections."""
from .select import OUT,EXCLUDE
from ..model import book,HERE,table,rows,write
from collections import Counter
import csv,hashlib
ROOT=HERE.parents[2]
def paired(batch):
    result={}
    for t,a,b in zip(*(table(OUT/batch/name) for name in ['locations.tsv','1.tsv','2.tsv']),strict=True):
        assert t['ink']==a['ink']==b['ink'] and int(t['ink']) not in result
        for r in (a,b):assert r['observation'] and r['gap'] in ('clear','close','doubtful','edge','lost'),r
        result[int(t['ink'])]=(t,a,b)
    return result

def main():
    assert len(paired('adjacent'))==22
    ps=book()
    rr=rows(ps)
    sites={t.ink:(r,t) for rs in rr.values() for r in rs for t in r.sites}
    register=list(table(OUT/'selection.tsv'))
    packets={n:paired(n) for n in {t['batch'] for t in register}}
    results=[]
    allsites=[]
    for t in register:
        batch=t['batch']
        n=int(t['target'])
        row,mark=sites[n]
        s=row.s
        p=ps[s-1]
        assert s==int(t['scan']) and row.n==int(t['row'])
        begin,end=int(t['start']),int(t['end'])
        packet=packets[batch]
        here={}
        for a in row.sites:
            if begin<=a.ink<=end:
                loc,u,v=packet.pop(a.ink)
                assert p['source']==loc['file'] and list(a.box)==list(map(int,loc['box'].split()))
                item=dict(batch=batch,target=n,scan=s,row=row.n,ink=a.ink,part=a.part,box=loc['box'],
                          assigned=' '.join(m[2] or m[1] for m in a.ms),first=u['reading'],second=v['reading'],
                          vote1=u['gap'],vote2=v['gap'],px1=u['px'],px2=v['px'],recorded=a.reason)
                allsites.append(item)
                here[a.ink]=item
        if t['kind']=='different':continue
        pos=row.sites.index(mark)
        before,after=row.sites[pos-1],row.sites[pos+1]
        left=here[before.ink]
        right=here[n]
        def vote(x):
            return '/'.join(x['vote'+k]+' '+x['px'+k] for k in ('1','2'))
        def clear(x):return x['vote1']==x['vote2']=='clear'
        side=('both' if clear(right) else 'before') if clear(left) else ('after' if clear(right) else 'neither')
        results.append(dict(scan=s,row=row.n,kind=t['kind'],batch=batch,target=n,
                            follower=after.first,left=vote(left),right=vote(right),side=side,
                            reading1=right['first'],reading2=right['second'],reserve=t['reserve']))
    assert not any(packets.values()) and len(allsites)==303
    write(OUT/'observations.tsv',allsites)
    write(OUT/'paired.tsv',results)
    print(Counter((z['kind'],z['side']) for z in results))
    names={z['local'] for z in register}
    output=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            src=ROOT/t['file']
            if str(src) in names:
                with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
                output.append(dict(t,local=str(src)))
    assert len(names)==len(output)
    write(OUT/'sources.tsv',output)
    # Full target set in the independent study includes overlapping views and rows with internal stops.
    subset={int(z['ink']):z for z in table(OUT/'events.tsv') if z['prev']=='64'}
    edge={}
    for k in ('development','reserve'):
        counts=Counter()
        for z in table(HERE/'pocketedge'/f'{k}-sites.tsv'):
            ink=int(z['ink'])
            if int(z['scan']) in EXCLUDE or sites[ink][0].bad:
                counts[z['width']]+=1
                continue
            assert ink not in edge
            edge[ink]=z
        print('Extra',k,counts)
    assert edge.keys()==subset.keys()
    for ink,z in subset.items():
        t=edge[ink]
        assert [t['d_left'],t['d_right']]==[z['a'],z['b']]
        assert {'close':'neither','alone':'both'}.get(z['side'],z['side'])==t['width']
    print(len(subset),'triples verified')

if __name__=='__main__':main()

