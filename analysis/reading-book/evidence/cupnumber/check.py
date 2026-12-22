"""Match visual reports by position only. Keep unmatched groups in both directions."""
from .prepare import OUT
from ..model import rows,write,table
from ..distances.find import full,ROOT
from functools import lru_cache
import csv,hashlib,re
from collections import defaultdict

def align(sites,obs):
    @lru_cache(None)
    def solve(i,j):
        if not (i or j):return 0,()
        choices=[]
        def choice(u,v,c):
            score,path=solve(i-u,j-v)
            choices.append((score+c,path+((i-1 if u else None,j-1 if v else None),)))
        if i and j:choice(1,1,abs(sites[i-1].box[0]-int(obs[j-1]['x'])))
        if i:choice(1,0,17)
        if j:choice(0,1,17)
        return min(choices,key=lambda a:a[0])
    path=solve(len(sites),len(obs))[1]
    return {i:obs[j] for i,j in path if i!=None and j!=None},[obs[j] for i,j in path if i==None]

def main():
    from ..carry.previous import pages
    ps=pages('edition11')
    idx={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    reports=defaultdict(list)
    for f in sorted(OUT.glob('*/[12].tsv')):
        for t in table(f):
            assert None not in t and all(t.values()),(f,t)
            reports[t['area'],f.stem].append(t)
    pred={int(t['ink']):t for t in table(OUT/'independent/geometry-cases.tsv') if t['fold']=='0'}
    seen=set()
    result,extras,counts=[],[],[]
    for z in table(OUT/'areas.tsv'):
        name=z['area']
        sites=[idx[int(i)][1] for i in z['inks'].split()]
        r=idx[sites[0].ink][0]
        seen.add(r.s)
        matches=[]
        for k in ('1','2'):
            raw=reports[name,k]
            assert raw,(name,k)
            match,extra=align(sites,raw)
            matches.append(match)
            extras.extend(dict(reader=k,**t) for t in extra)
        for i,a in enumerate(sites):
            p=ps[r.s-1]
            d,g,_=p['evidence'][a.idx]
            rec=dict(area=name,scan=r.s,row=r.n,ink=a.ink,box=' '.join(map(str,a.box)),book=full(a),decision=d,grade=g)
            for k,m in enumerate(matches,1):
                for f in ('x','reading','gap','px'):rec[f+str(k)]=m.get(i,{}).get(f,'')
            result.append(rec)
            if a.ink not in pred or not name.startswith(('maple','nettle','oak','pine','quill','rose','sage','thorn','umber','vine','willow')):continue
            u=pred.pop(a.ink)
            shaft=i+2
            loop=next(j for j in range(shaft+1,len(sites)) if sites[j].codes==(64,))
            row=dict(area=name,first=a.ink,book=u['k'],width=u['shift'],prediction=u['shift_pred'])
            for k in (1,2):
                raw=reports[name,str(k)]
                l=min((j for j,t in enumerate(raw) if re.fullmatch(r'G3[aub]?',t['reading'].strip('[]'))),key=lambda j:abs(int(raw[j]['x'])-sites[shaft].box[0]))
                h=next(j for j in range(l+1,len(raw)) if raw[j]['reading'].strip('[]')=='G64')
                assert l<h
                row['trace'+str(k)]=' '.join(t['reading'] for t in raw[l:h+1])
                row['free'+str(k)]=sum(t['reading'].count('G296') for t in raw[l+1:h])
            counts.append(row)
    assert len(counts)==62 and not pred
    write(OUT/'observations.tsv',result)
    if extras:write(OUT/'unmatched.tsv',extras)
    write(OUT/'counts.tsv',counts)
    print(len(result),len(extras),len(reports),sum(map(len,reports.values())))
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in seen:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(seen)
    write(OUT/'sources.tsv',sources)
if __name__=='__main__':main()

