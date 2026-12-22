"""Visual boundary tests, using only the ordinary colour edition."""
import csv, json, math, sys, subprocess
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
from types import SimpleNamespace as Obj
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
DES=ROOT/'design'
OUT=ROOT/'tests'
P=ROOT.parent/'parallel'
DEV=list(range(183,195))
TEST=[*range(195,202),204,205]
FACES={int(r['order']):r for r in csv.DictReader(open(ROOT.parents[1]/'index.csv'))}
def js(file,prefix):
    return json.loads(file.read_text().removeprefix(prefix).rstrip(';\n'))
MAP=js(P/'lines/map.js','const lineMap=')
def read(file):
    with open(file) as f:
        yield from csv.DictReader(f, delimiter='\t')
def save(file,rows):
    rows=list(rows)
    with open(file,'w') as f:
        if not rows:return
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def pages(scans):
    raw=subprocess.check_output(['node',str(ROOT.parent/'grounding/display.cjs'),*map(str,scans)],text=True)
    words=defaultdict(list)
    for line in raw.splitlines():
        n,w,ink,g,v,s,d,l,t,r,b,feature=line.split('\t')
        m=Obj(id=int(ink),code=g if d==feature=='0' else '?',variant=v,sign=s,doubt=int(d),box=list(map(int,[l,t,r,b])))
        m.h=int(b)-int(t)
        m.y=(int(b)+int(t))/2
        words[int(n),int(w)].append(m)
    result={}
    for n in scans:
        pg={}
        for i,runs in MAP[str(n)]['rows'].items():
            marks=[m for w in runs for m in words[n,w]]
            assert marks
            start=marks[1:6] or marks[:1]
            pg[int(i)]=Obj(n=n,i=int(i),m=marks,x=min(m.box[0] for m in marks),right=max(m.box[2] for m in marks),
                y=median(m.y for m in start),height=marks[0].h/median(m.h for m in start) if len(marks)>=6 else None)
        left=median(row.x for row in pg.values())
        end=sorted(row.right for row in pg.values())[math.ceil(.9*len(pg))-1]
        for i,row in pg.items():
            row.reg=row.x<=left+300
            row.space=(end-row.right)/(end-left)
            row.prev=pg.get(i-1)
            row.ok=row.reg and row.prev is not None and row.prev.reg
        result[n]=pg
    return result

def stars(scans):
    dots=defaultdict(list)
    for f in ROOT.glob('readers/m[1-4][ab].tsv'):
        for r in read(f):
            n=int(r['scan'])
            if n not in scans:continue
            dots[n,f.stem[-1]].append(Obj(x=int(r['x']),y=int(r['y']),c=r['fill'],ok=r['sure']=='yes'))
    pairs={}
    for n in scans:
        a,b=dots[n,'a'],dots[n,'b']
        best=sorted((math.hypot(u.x-v.x,u.y-v.y),i,j) for i,u in enumerate(a) for j,v in enumerate(b) if u.ok and v.ok)
        aa=set();bb=set();matched=[]
        for d,i,j in best:
            if d>35 or i in aa or j in bb:continue
            u,v=a[i],b[j]
            aa.add(i);bb.add(j)
            matched.append(Obj(x=(u.x+v.x)/2,y=(u.y+v.y)/2,c=u.c if u.c==v.c else '?',d=round(d,2),a=u,b=v))
        pairs[n]=sorted(matched,key=lambda m:m.y)
        print(n,len(a),len(b),len(matched),'centres',sum(m.c=='?' for m in matched),'colour disputes')
    return pairs

def align(pg,points,who='mean',shift=0):
    out=[]
    for m in points:
        dot=m if who=='mean' else getattr(m,who)
        d,i=min((abs(row.y-dot.y-shift),i) for i,row in pg.items() if row.reg and row.x>=dot.x-50)
        out.append(i if d<=55 else 0)
    return out

def code(marks,collapse=False):
    if not collapse:return tuple(m.code for m in marks)
    out=[]
    from itertools import groupby
    for _,g in groupby(marks,key=lambda m:m.id):
        part=tuple(m.code for m in g)
        if part[0]=='G57' and part[-1]=='G9' and set(part[1:-1])<={'G8'}:
            part=('G13.'+str(len(part)-2),)
        out.extend(part)
    return tuple(out)
def candidates(row,match,collapse=False):
    s=code(row.m,collapse)
    p=code(row.prev.m,collapse)
    key={'first':s[:1],'distinct':s[:1],'opening':s[:3],'second':s[1:4],'third':s[2:5],'closing':p[-3:],
         'transition':p[-2:]+s[:2]}
    if match=='inside':return {s[j:j+3] for j in range(1,min(9,len(s)-2)+1) if '?' not in s[j:j+3]}
    k=key[match]
    if match=='transition' and min(len(s),len(p))<2:return set()
    length={'first':1,'distinct':1,'transition':4}.get(match,3)
    return {k} if len(k)==length and '?' not in k else set()
def rows(pages,labels):
    return [(r,r.i in labels[n]) for n,pg in pages.items() for r in pg.values() if r.ok]
def select(pages,labels,collapse):
    result={}
    data=rows(pages,labels)
    for match in ['first','distinct','opening','second','third','inside','closing','transition']:
        a,b=Counter(),Counter()
        for row,yes in data:
            (a if yes else b).update(candidates(row,match,collapse))
        if match=='distinct':
            p=sum(y for r,y in data); q=len(data)-p
            choice=min((x for x in a if a[x]>=5),key=lambda x:(b[x]*p-a[x]*q,x))
        else:
            choice=min(a,key=lambda x:(-a[x],x))
        result[match]=choice
        print(match,choice,a[choice],b[choice])
    return result
if __name__=='__main__':
    subprocess.run(['sha256sum','-c','--quiet','design/initial.sha256'],cwd=ROOT,check=True)
    pageset=pages(DEV)
    s=stars(DEV)
    labels={n:align(pg,s[n]) for n,pg in pageset.items()}
    for n,y in labels.items():print(n,len(y),len(set(y)),y.count(0))
    print(len(rows(pageset,labels)),sum(y for r,y in rows(pageset,labels)))
    choices={k:select(pageset,labels,k=='forms') for k in ('parts','forms')}
    file=DES/'choices.json'
    if file.exists():assert json.loads(file.read_text())==json.loads(json.dumps(choices))
    else:file.write_text(json.dumps(choices,indent=2)+'\n')
