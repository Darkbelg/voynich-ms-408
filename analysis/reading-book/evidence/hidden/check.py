"""Align to visible left edges, never to the proposed cuts or sign labels."""
from .predict import *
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
    pred={int(t['ink']):t for t in table(OUT/'sites.tsv')}
    areas=defaultdict(list)
    for i,t in pred.items():areas[t['area']].append(i)
    for z in table(OUT/'extra.tsv'):areas[z['area']]=list(map(int,z['inks'].split()))
    seen=set()
    result,extras=[],[]
    tests=defaultdict(Counter)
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
        answers=[]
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
            if a.ink not in pred or not pred[a.ink]['after']:continue
            u=pred[a.ink]
            calls={k:rec['gap'+k] if rec['use'+k] else 'lost' for k in ('1','2')}
            calls['both']=calls['1'] if calls['1']==calls['2'] else 'different'
            methods=dict(pair=float(u['pair'])>=.5,long=float(u['long'])>=.5,old=u['old']!='-',trial=d=='space',width=int(u['distance'])>=20)
            answers.append((calls,methods))
        for k in ('1','2','both'):
            start=None
            for j,(c,m) in enumerate(answers):
                if c[k] not in ('clear','close'):
                    start=None
                    continue
                for rule,x in m.items():
                    ct=tests[k,rule]
                    ct[('T' if x==(c[k]=='clear') else 'F')+('P' if x else 'N')]+=1
                    if start!=None and c[k]=='clear':
                        ct['groups']+=1
                        ct['exact']+=int(x and answers[start][1][rule] and not any(y[rule] for _,y in answers[start+1:j]))
                if c[k]=='clear':start=j
    write(OUT/'edges.tsv',[dict(reader=k,method=m,**{f:t[f] for f in 'TP FP TN FN groups exact'.split()}) for (k,m),t in tests.items()])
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
    write(OUT/'sources.tsv',sources)
if __name__=='__main__':main()
