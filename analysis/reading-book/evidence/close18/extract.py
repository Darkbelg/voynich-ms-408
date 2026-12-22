from ..carry17.base import HERE,book,rows,table,write,BAN,panel,ROOT,box,full,gap,bounds,text,eligible
from hashlib import sha256
from collections import Counter,defaultdict
from itertools import pairwise
from pathlib import Path
import csv
O=Path(__file__).parent
def source():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121':return book()
    from ..carry.previous import pages
    return pages('edition17')
def exposures():
    vis={(t['scan'],i) for t in table(HERE/'unused16/rows.tsv') for i in t['packet_ids'].split()}
    vis.update((t['scan'],t['ink']) for name in ('slot16','carry17') for t in table(HERE/f'{name}/observations.tsv'))
    vis.update((t['scan'],i) for t in table(HERE/'carry17/tips/observations.tsv') for i in t['inks'].split())
    older={(t['scan'],t['first'],t['last']) for name in ('hidden/prediction','hidden/new-prediction','carry17/predictions') for t in table(HERE/(name+'.tsv'))}
    older.update((t['scan'],t['first'],t['left']) if t['target']=='L' else (t['scan'],t['right'],t['last']) for t in table(HERE/'slot16/answers.tsv'))
    older.update((t['scan'],*t['target'].split()[0].split('-')) for t in table(HERE/'blindend/sites.tsv'))
    return vis,older
def extract(ps,mode,vis,older):
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not r.next or not eligible(r,p) or not eligible(r.next,p):continue
            u=r.sites
            end,grade,_=p['evidence'][u[-1].idx]
            role='end' if end=='stop' else 'wrap'
            d=[999]+[gap(a,b) for a,b in pairwise(u)]
            cuts=[i for i in range(1,len(u)) if (p['evidence'][u[i-1].idx][0]=='space' if mode=='book' else d[i]>=15)]+[len(u)]
            for i,j,k in zip(cuts,cuts[1:],cuts[2:]):
                if not (2<=j-i<=7 and 2<=k-j<=7):continue
                if not all(-25<=g<=150 for g in d[i:k]) or not all(a.codes for a in u[i:k]):continue
                a,b=u[i:j],u[j:k]
                f,g=text(map(full,a)),text(map(full,b))
                def masked(x):return int((str(s),str(x[0].ink),str(x[-1].ink)) in older)
                cls=role if k==len(u) else ('sim'+role if k==cuts[-2] else 'inner')
                yield dict(mode=mode,scan=s,folio=p['label'],band=panel(s),row=r.n,kind=cls,edge=end,grade=grade,reason=u[-1].reason,
                    first=a[0].ink,cut=a[-1].ink,next=b[0].ink,last=b[-1].ink,A=f,B=g,start=box(a),finish=box(b),width=bounds(b),
                    left=d[i],between=d[j],after=d[k] if k<len(u) else '',gaps=text(map(str,d[i:k])),inks=text(str(v.ink) for v in u[i:k]),
                    bases=int(any(p['evidence'][v.idx][1]=='open' for v in u[i:k-1])),packet=text(str(v.ink) for v in u[i:k] if (str(s),str(v.ink)) in vis),
                    priorA=masked(a),priorB=masked(b),short=int(len(u)<=20),n=len(u),local=str(ROOT/p['source']),yale=p['yale'])
if __name__=='__main__':
    ps=source()
    vis,older=exposures()
    scanned=set()
    for mode in ('book','px'):
        data=list(extract(ps,mode,vis,older))
        write(O/(mode+'.tsv'),data)
        scanned.update(z['scan'] for z in data)
        print(mode,len(data),Counter((t['kind'],t['band']==0) for t in data))
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        links=[dict(t,local=str(ROOT/t['file'])) for t in csv.DictReader(f) if int(t['order']) in set(range(3,207))-BAN]
    assert {int(t['order']) for t in links} == set(range(3,207))-BAN >= scanned
    for t in links:
        assert Path(t['local']).stat().st_size==int(t['bytes'])
        assert sha256(Path(t['local']).read_bytes()).hexdigest()==t['sha256']
    write(O/'sources.tsv',links)
