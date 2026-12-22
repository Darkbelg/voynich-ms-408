"""Fixed comparisons of recurring phrases without presuming word boundaries."""
from collections import Counter,defaultdict
from pathlib import Path
from types import SimpleNamespace as Record
import csv, subprocess, json
ROOT=Path(__file__).resolve().parent
RES=ROOT/'results'
DES=ROOT/'design'
BLOCK=ROOT.parent/'blocks'
def read(path):
    with open(path) as f: yield from csv.DictReader(f,delimiter='\t')
def save(file,rows):
    rows=list(rows)
    assert rows,file
    with open(file,'w') as f:
        out=csv.DictWriter(f,delimiter='\t',fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
def verify(what):subprocess.run(['sha256sum','-c','--quiet',DES/what],cwd=ROOT,check=True)
verify('inputs.sha256')
rows={}
for line in read(BLOCK/'tests/lines.tsv'):
    n=int(line['scan']);i=int(line['row'])
    rows[n,i]=Record(n=n,i=i,folio=line['folio'],leaf=line['folio'][:-1],marks=tuple(line['groups'].split()),
        ink=line['ink'].split(),star=int(line['star']),ok=int(line['eligible']),stage='fit' if n<195 else 'check')
for r in rows.values(): r.next=rows.get((r.n,r.i+1))
def eligible(stage):return [r for r in rows.values() if r.stage==stage and r.ok]
families={'strict':{'G7'},'cross':{'G7','G6'},'broad':{'G7','G3','G4','G6'}}
def first(r,model,method):
    return r.marks[0] in families[model] and (method!='prefix' or r.marks[1:2]==('G2',))
def window(r,method):
    if method=='next':
        if not r.next or not r.next.ok or r.next.star:return
        return r.next,0,1
    if method=='immediate':return r,1,2
    return r,3,17
def options(r,method):
    w=window(r,method)
    if w is None:return
    q,start,stop=w
    if len(q.marks)<start+4:return
    return [(j,q.marks[j:j+4]) for j in range(start,min(stop,len(q.marks)-3))]
def select():
    choices={}
    for method in ['immediate','variable','prefix','next']:
        freq=Counter()
        for r in eligible('fit'):
            if r.star and first(r,'strict',method):
                freq.update({k for j,k in (options(r,method) or []) if '?' not in k})
        k=min(freq,key=lambda k:(-freq[k],k))
        choices[method]=list(k)
        print(method,k,freq[k])
    p=DES/'choices.json'
    if p.exists():assert json.loads(p.read_text())==choices
    else:p.write_text(json.dumps(choices,indent=2)+'\n')
if __name__=='__main__':select()
