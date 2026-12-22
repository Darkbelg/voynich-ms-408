"""Align the independent records, without interpreting the readers' sign identifications."""
from ..model import HERE,book,rows,table,write
from .select import GROUPS,OUT
from collections import Counter
import csv,hashlib
ROOT=HERE.parents[2]
def paired(folder):
    data={}
    for loc,u,v in zip(*(table(OUT/folder/name) for name in ('locations.tsv','1.tsv','2.tsv')),strict=True):
        assert loc['ink']==u['ink']==v['ink'] and int(loc['ink']) not in data
        for obs in u,v:assert obs['reading'] and obs['gap'] in ('clear','close','doubtful','lost','edge') and obs['observation'],obs
        data[int(loc['ink'])]=loc,u,v
    return data
def main():
    ps=book()
    rs=rows(ps)
    addr={(s,t.ink):(r,t) for s,rr in rs.items() for r in rr for t in r.sites}
    reports={g:paired(g) for g in GROUPS}
    data=[]
    for item in table(OUT/'selection.tsv'):
        batch=item['batch']
        s=int(item['scan'])
        r,_=addr[s,int(item['target'])]
        assert int(item['row'])==r.n
        for a in r.sites:
            if int(item['first'])<=a.ink<=int(item['last']):
                loc,u,v=reports[batch].pop(a.ink)
                assert ps[s-1]['source']==loc['file'] and a.box==tuple(map(int,loc['box'].split()))
                data.append(dict(batch=batch,scan=s,row=r.n,target=item['target'],ink=a.ink,part=a.part,box=loc['box'],
                                 assigned=' '.join(m[2] or m[1] for m in a.ms),first=u['reading'],second=v['reading'],
                                 gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],basis=a.reason))
    assert len(data)==329 and not any(reports.values())
    write(OUT/'observations.tsv',data)
    scans={z['scan'] for z in data}|{int(t['scan']) for t in table(OUT/'units.tsv')}|{int(t['scan']) for t in table(OUT/'copies.tsv')}
    out=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in scans: continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            out.append(dict(t,local=str(src)))
    assert len(out)==len(scans)
    write(OUT/'sources.tsv',out)
    print(len(out),'photos',len(data),'sites')
if __name__=='__main__':main()
