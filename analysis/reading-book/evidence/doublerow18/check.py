"""Align to visible left edges, never to the proposed cuts or sign labels."""
from .select import O as OUT,edition,table,rows,full,write,box,defaultdict
from ..cupnumber.check import align
from ..distances.find import ROOT
from types import SimpleNamespace
import hashlib,csv

def main():
    ps=edition()
    idx={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    reports=defaultdict(list)
    for f in sorted(OUT.glob('*/[12].tsv')):
        for t in table(f):
            assert None not in t and all(t.values()),(f,t)
            reports[t['area'],f.stem].append(t)
    areas={z['area']:list(map(int,z['inks'].split())) for stem in ('areas',) for z in table(OUT/(stem+'.tsv'))}
    seen=set()
    result,extras=[],[]
    for name,ids in areas.items():
        sites=[idx[i][1] for i in ids]
        r=idx[ids[0]][0]
        seen.add(r.s)
        matches=[]
        parts=[SimpleNamespace(box=m[5]) for a in sites for m in a.ms]
        for k in ('1','2'):
            raw=reports[name,k]
            assert raw,(name,k)
            match,extra=align(parts,raw)
            matches.append((match,raw))
            extras.extend(dict(reader=k,**t) for t in extra)
        i=-1
        for a in sites:
            i+=len(a.ms)
            p=ps[r.s-1]
            d,g,_=p['evidence'][a.idx]
            rec=dict(area=name,scan=r.s,row=r.n,ink=a.ink,part=a.part,box=box([a]),book=full(a),trial=d,grade=g)
            for k,(m,raw) in enumerate(matches,1):
                for f in ('x','reading','gap','px'):rec[f+str(k)]=m.get(i,{}).get(f,'')
                rec['use'+str(k)]=int(i in m and i+1 in m and raw.index(m[i])+1==raw.index(m[i+1]))
            result.append(rec)
    write(OUT/'observations.tsv',result)
    if extras:write(OUT/'unmatched.tsv',extras)
    print(len(result),len(extras),len(reports),sum(map(len,reports.values())))
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in seen:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(seen)
    write(OUT/'packet-sources.tsv',sources)
if __name__=='__main__':main()
