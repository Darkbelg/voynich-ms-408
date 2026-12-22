"""Link all fourteen numerical parallels to the readers' reports in ordinal position."""
from .check import paired,OUT,ROOT
from ..model import book,rows,table,write
from collections import Counter
import csv,hashlib
def main():
    ps=book()
    rs=rows(ps)
    addr={(s,t.ink):(r,i) for s,rr in rs.items() for r in rr for i,t in enumerate(r.sites)}
    items={int(t['target']):t for fname in ['selection','copies'] for t in table(OUT/(fname+'.tsv'))}
    observations=[]
    summary=[]
    matched=set()
    for entry in table(OUT/'parallel.tsv'):
        start=int(entry['first'])
        batch=items[start]['batch']
        packet=paired(batch)
        s=int(entry['scan'])
        r,i=addr[s,start]
        p=ps[s-1]
        assert int(entry['middle'])>int(entry['max_other'])
        assert entry['local']==str(ROOT/p['source'])
        seq=r.sites[i:i+10]
        records=[]
        for j,t in enumerate(seq):
            loc,u,v=packet[t.ink]
            assert t.box==tuple(map(int,loc['box'].split())) and loc['file']==p['source']
            assert (s,t.ink) not in matched
            matched.add((s,t.ink))
            records.append(dict(batch=batch,scan=s,row=r.n,target=start,place=j+1,ink=t.ink,part=t.part,box=loc['box'],
                                assigned=' '.join(m[2] or m[1] for m in t.ms),first=u['reading'],second=v['reading'],
                                vote1=u['gap'],vote2=v['gap'],px1=u['px'],px2=v['px'],decision=p['evidence'][t.idx][0],strength=p['evidence'][t.idx][1]))
        observations.extend(records)
        data=dict(scan=s,row=r.n,first=start,cut=seq[4].ink,decision=records[4]['decision'],strength=records[4]['strength'])
        for n in ('1','2'):
            assert all(t['px'+n].isdigit() for t in records[:-1])
            gaps=[int(t['px'+n]) for t in records[:-1]]
            data['width'+n]=gaps[4]
            data['other'+n]=max(gaps[:4]+gaps[5:])
            data['cut'+n]=records[4]['vote'+n]
            data['wide'+n]=' '.join(str(t['place']) for t in records[:-1] if t['vote'+n]=='clear')
        summary.append(data)
    assert len(summary)==14
    write(OUT/'comparison.tsv',summary)
    write(OUT/'aligned.tsv',observations)
    print(Counter((z['cut1'],z['cut2']) for z in summary))
    print(sum(z['width1']>z['other1'] and z['width2']>z['other2'] for z in summary))
    for k in ('selection','copies'):
        for t in table(OUT/(k+'.tsv')):
            r,i=addr[int(t['scan']),int(t['target'])]
            packet=paired(t['batch'])
            for a in r.sites:
                if int(t['first'])<=a.ink<=int(t['last']):
                    loc,u,v=packet[a.ink]
                    assert loc['file']==ps[r.s-1]['source'] and a.box==tuple(map(int,loc['box'].split()))
                    if k=='copies':
                        d,g,n=ps[r.s-1]['evidence'][a.idx]
                        if (d=='space' and 'clear' not in (u['gap'],v['gap'])) or (d=='none' and u['gap']==v['gap']=='clear'):
                            print(a.ink,d,g,u['gap'],v['gap'],u['px'],v['px'])
if __name__=='__main__':main()
