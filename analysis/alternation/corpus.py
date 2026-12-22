"""Find tall constructions on mapped physical rows without using editorial word spaces."""
from collections import Counter,defaultdict
import re,csv,json,math,subprocess
from pathlib import Path
from statistics import median
from types import SimpleNamespace as Obj
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'
READ=ROOT/'readers'
PAR=ROOT.parent/'parallel'
SECTIONS={'fit':list(range(183,195)),'transfer':[*range(115,121),*range(159,183)],
          'early':list(range(3,114)),'anatomy':list(range(135,155)),'late':[*range(197,201),205],'example':[195]}
SCANS={n:k for k,ns in SECTIONS.items() for n in ns}
FACES={int(r['order']):r for r in csv.DictReader(open(ROOT.parents[1]/'index.csv'))}
def read(f):
    with open(f) as stream:yield from csv.DictReader(stream,delimiter='\t')
def save(f,data):
    data=list(data)
    if not data:raise ValueError(f)
    with open(f,'w') as stream:
        writer=csv.DictWriter(stream,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader();writer.writerows(data)
def run(cmd):return subprocess.check_output(cmd,cwd=ROOT,text=True)
def leaves(ns):
    occupied=set();n=0
    for s in sorted(set(ns),key=lambda s:(len(re.findall(r'\d+',FACES[int(s)]['yale_label'])),int(s))):
        numbers=set(re.findall(r'\d+',FACES[int(s)]['yale_label']))
        if not numbers&occupied:
            n+=1;occupied.update(numbers)
    return n
def load(*,live=False):
    run(['sha256sum','-c','--quiet','design/current.sha256'])
    rows=json.loads((PAR/'lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    # Replay the original masked test without feeding its corrections back into
    # the sample. The comparison gallery uses the current edition instead.
    if live:
        raw=run(['node',str(ROOT.parent/'grounding/display.cjs'),*map(str,sorted(SCANS))])
    else:
        scans=set(SCANS)-{195}
        with (ROOT/'cups/results/start.tsv').open() as f:
            raw=''.join(line for line in f if int(line.partition('\t')[0]) in scans)
        raw+=(ROOT/'design/pre-division-195.tsv').read_text()
    runs=defaultdict(list);uses=Counter()
    for line in raw.splitlines():
        n,w,ink,g,v,s,d,l,t,r,b,feature=line.split('\t')
        uses[ink]+=1
        runs[int(n),int(w)].append(Obj(id=ink,w=w,c=g if d==feature=='0' else '?',label=g+'?' if d=='1' else g,variant=v,s=s,
            l=int(l),t=int(t),r=int(r),b=int(b),y=(int(t)+int(b))/2,part=uses[ink]))
    data={}
    for n in SCANS:
        for i,words in sorted(rows[str(n)]['rows'].items(),key=lambda z:int(z[0])):
            m=[a for w in words for a in runs[n,w]]
            assert m
            row=Obj(n=n,i=int(i),m=m,left=min(a.l for a in m),right=max(a.r for a in m),
                    y=median(a.y for a in (m[1:6] or m[:1])),prev=data.get((n,int(i)-1)))
            data[n,int(i)]=row
    return data,uses
CUPS={'G2':2,'G5':2,'G296':1}
TALL={'G3','G7','G4','G6'}
def events(row,uses,policy='local'):
    n=row.n;m=row.m;p=row.prev
    expanded=bool(p and row.right-row.left>=900 and 35<=row.y-p.y<=110 and abs(row.left-p.left)<=120 and
                  row.right-p.right>=.15*(row.right-row.left))
    for j,a in enumerate(m):
        if a.c not in TALL:continue
        zone='top' if p is None else 'open' if a.l>=p.right+60 else 'under'
        def continuous(i):
            return policy=='flat' or (m[i].w==a.w if policy=='run' else m[i].l-m[i-1].r<=40)
        k=j+1
        while k<len(m) and m[k].c in CUPS and continuous(k):k+=1
        part=m[j+1:k]
        stop='end' if k==len(m) else 'gap' if not continuous(k) else m[k].c
        # A visible edge or large gap delimits the cluster, but exclude those without a named next guide for primary tests.
        named=stop not in ('end','gap','?')
        linked=any(b.c!='G296' for b in part)
        shape=''.join('o' if b.c=='G296' else '=' if b.c=='G2' else '^' for b in part)
        shared=any(uses[b.id]>1 for b in m[j:k])
        count=sum(CUPS[b.c] for b in part)
        yield dict(sample=SCANS[n],scan=n,folio=FACES[n]['yale_label'],row=row.i,place=j+1,ink=a.id,part=a.part,
            x=a.l,y=round(median([z.y for z in m[j+1:j+4]] or [a.y]),1),code=a.c,zone=zone,expanded=int(expanded),
            initial=int(j==0),before=m[j-1].c if j else 'start',after=stop,pattern=shape,cups=count,linked=int(linked),
            firstlink=int(bool(part and part[0].c!='G296')),shared=int(shared),known=int(named),
            sequence=' '.join(b.c for b in m[j:k]),ids=' '.join(b.id for b in m[j:k]),
            width=a.r-a.l,extreme=round(a.l-p.right) if p else '')
def build():
    data,uses=load()
    for policy in ('local','flat','run'):
        obs=[d for r in data.values() for d in events(r,uses,policy)]
        save(OUT/f'{policy}.tsv',obs)
        print(policy,len(obs))
    save(ROOT/'sources.tsv',(r for r in read(ROOT.parent/'grounding/sources.tsv') if int(r['order']) in SCANS))
if __name__=='__main__':build()
