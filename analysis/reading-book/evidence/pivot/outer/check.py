"""Verify the independent readings of the exceptional interval and two controls."""
from ..check import ROOT, OUT, paired
from ...model import book,rows,table,write
import csv,hashlib
def main():
    ps=book()
    targets={41,48}
    assert not targets.intersection(int(r['order']) for r in table(OUT/'sources.tsv'))
    rs=rows(ps)
    addr={a.ink:(r,a) for s in targets for r in rs[s] for a in r.sites}
    packet=paired('outer')
    assert len(packet)==33
    obs=[]
    for ink,(loc,u,v) in packet.items():
        r,a=addr[ink]
        p=ps[r.s-1]
        assert p['source']==loc['file'] and a.box==tuple(map(int,loc['box'].split()))
        obs.append(dict(scan=r.s,row=r.n,ink=ink,box=loc['box'],assigned=' '.join(t[2] or t[1] for t in a.ms),
                        first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],
                        decision=p['evidence'][a.idx][0],grade=p['evidence'][a.idx][1]))
    assert [t['last'] for t in table(OUT/'extension.tsv') if t['target']==t['right']=='1']==['48012017']
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in targets:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==2
    write(OUT/'outer/sources.tsv',sources)
    write(OUT/'outer/observations.tsv',obs)
if __name__=='__main__':main()
