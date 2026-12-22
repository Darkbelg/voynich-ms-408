from .find import *
from ..cupend.check import packet
import csv,hashlib
from statistics import median
def main():
    ps=book()
    rs=rows(ps)
    byink={(r.s,a.ink):(r,a) for rr in rs.values() for r in rr for a in r.sites}
    ids=set()
    obs={}
    positions=[]
    cases=[]
    exposure={int(t['ink']) for t in table(OUT/'observations.tsv')}
    measures={t['left']:t for t in table(OUT/'place.tsv')}
    for t in table(OUT/'series.tsv'):
        batch=t['batch']
        if batch not in obs:
            obs[batch]={}
            for k,(loc,u,v) in packet(OUT/batch).items():
                s=int(Path(loc['file']).name.split('_')[0])
                ids.add(s)
                p=ps[s-1]
                r,a=byink[s,k]
                assert tuple(map(int,loc['box'].split()))==a.box and loc['file']==p['source']
                z=dict(batch=batch,scan=s,folio=p['label'],row=r.n,ink=k,part=a.part,box=loc['box'],book=full(a),
                       first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],previous=int(k in exposure))
                assert z['first'] and z['second']
                positions.append(z)
                obs[batch][k]=z
        z=obs[batch][int(t['ink'])]
        assert str(z['row'])==t['row'] and str(z['scan'])==t['scan']
    assert len(positions)==len({t['ink'] for t in positions})
    write(OUT/'series-observations.tsv',positions)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in ids:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(ids)
    write(OUT/'series-sources.tsv',sources)
    print(len(positions),len(ids),sum(t['previous'] for t in positions))
    for t in table(OUT/'alternation.tsv'):
        s=int(t['scan'])
        r,a=byink[s,int(t['first'])]
        i=r.sites.index(a)
        j=i+int(t['length'])
        batch=next(v for v in obs.values() if a.ink in v)
        info=dict(scan=s,first=a.ink,last=t['last'],length=t['length'],direction_box=t['direction'])
        for k in ('1','2'):
            sites=r.sites[i:j]
            equal=[batch[x.ink]['first' if k=='1' else 'second'] for x in sites]
            info['firm'+k]=int(all(q==full(x) for q,x in zip(equal,sites)))
            info['allow'+k]=int(all(q.strip('[]')==full(x) for q,x in zip(equal,sites)))
            dx=[batch[x.ink]['px'+k] for x in sites[:-1]]
            def width(code):
                vals=[int(d) for d,x in zip(dx,sites) if x.codes==(code,) and d.isdigit()]
                return median(vals) if vals else None
            g,h=width(75),width(64)
            info['px'+k]=' '.join(dx)
            info['direction'+k]=g-h if g!=None and h!=None else ''
            info['before'+k]=batch[r.sites[i-1].ink]['gap'+k] if i else 'edge'
            info['after'+k]=batch[sites[-1].ink]['gap'+k]
        cases.append(info)
    write(OUT/'series-results.tsv',cases)
    for mode in ('all','firm','allow'):
        q=[r for r in cases if mode=='all' or (r[mode+'1'] and r[mode+'2'])]
        print(mode,len(q),Counter(tuple((d>0)-(d<0) if d!='' else None for d in [r['direction1'],r['direction2']]) for r in q))
    print(Counter((t['before1'],t['before2'],t['after1'],t['after2']) for t in cases))
if __name__=='__main__':main()
