"""Audit turns, repeated sevens and the paired photograph readings."""
from .turns import *
from ..cupend.check import packet
from ..model import table
from .recount.turns import turns as independent
from ..distances.find import ROOT,full
import csv,hashlib

def main():
    ps=book()
    rs=rows(ps)
    test=[(fold(s),k,keys(g)['all']) for s,n,k,g in targets(rs) if k!='inside']
    assert test==list(independent(ps))
    for row in table(HERE/'turns.tsv'):
        if row['target']=='inside':continue
        obs=[(f,t) for f,k,t in test if k==row['target'] and bool(f)==(row['sample']=='development')]
        assert len(obs)==int(row['tested'])
        train=[(f,t) for f,k,t in test if k==row['training'] and f]
        for col,idx in [('first',1),('second',2),('both',slice(1,3)),('all',slice(0,3))]:
            hits=sum(any(g!=f and v[idx]==t[idx] for g,v in train) for f,t in obs)
            assert hits==int(row[col])
    byink={a.ink:(r,a) for rr in rs.values() for r in rr for a in r.sites}
    records={}
    for name in ['early','late','narrow','three']:
        for ink,(loc,a,b) in packet(HERE/'turns'/name).items():
            r,s=byink[ink]
            assert loc['file']==ps[r.s-1]['source'] and tuple(map(int,loc['box'].split()))==s.box
            assert ink not in records
            records[ink]=dict(batch=name,scan=r.s,row=r.n,ink=ink,box=loc['box'],book=full(s),
               first=a['reading'],second=b['reading'],gap1=a['gap'],gap2=b['gap'],px1=a['px'],px2=b['px'])
    write(HERE/'turns/observations.tsv',list(records.values()))
    results=[]
    controls=[]
    seq=tuple((v,) for v in (1,87,3,296,296,64,75))*2
    for scan,rr in rs.items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:continue
        p=ps[scan-1]
        for row in rr:
            if row.bad or row.kind!='line':continue
            for i in range(len(row.sites)-13):
                m=row.sites[i:i+14]
                if m[0].seg!=m[-1].seg or m[6].codes!=(75,) or m[7].codes!=(1,) or not all(a.codes for a in m):continue
                value=tuple(a.codes for a in m)
                ds=[distance(a,b,'line') for a,b in zip(m,m[1:])]
                fixed=sum([value[:7]==seq[:7],value[7:]==seq[7:]])
                controls.append(dict(scan=scan,row=row.n,first=m[0].ink,middle=m[6].ink,last=m[-1].ink,halves=fixed,
                     gap=ds[6],over_adjacent=int(ds[6]>max(ds[5],ds[7])),over_all=int(ds[6]>max(ds[:6]+ds[7:]))))
                if fixed!=2:continue
                d,g,_=p['evidence'][m[6].idx]
                t=records.get(m[6].ink,{})
                if t:assert all(s.ink in records for s in m)
                box=' '.join(str(op(s.box[k] for s in m)) for k,op in enumerate([min,min,max,max]))
                results.append(dict(scan=scan,folio=p['label'],row=row.n,first=m[0].ink,middle=m[6].ink,last=m[-1].ink,
                     gaps=' '.join(map(str,ds)),box=box,space=ds[6],next_largest=max(ds[:6]+ds[7:]),decision=d,grade=g,
                     **{k:t.get(k,'') for k in ('gap1','gap2','px1','px2')},photo=str(ROOT/p['source']),yale=p['yale']))
    write(HERE/'turns/sevens.tsv',results)
    write(HERE/'turns/facing.tsv',controls)
    for k in (0,1,2):
        subset=[t for t in controls if t['halves']==k]
        print(k,len(subset),sum(t['over_adjacent'] for t in subset),sum(t['over_all'] for t in subset))
    print(len(records),len(results),Counter(t['grade'] for t in results),sum(t['space']>t['next_largest'] for t in results))
    src=[]
    scans={t['scan'] for t in results+list(records.values())}
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in scans:continue
            path=ROOT/t['file']
            with path.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            src.append(dict(t,local=str(path)))
    assert len(src)==len(scans)
    write(HERE/'turns/sources.tsv',src)
if __name__=='__main__':main()

