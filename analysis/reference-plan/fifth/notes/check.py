"""Recheck the f66r pair and the boundaries that make it rare."""
from pathlib import Path
import sys,csv,hashlib
from collections import Counter
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
words={int(r['word']):r for r in c.rows(c.VIS/'words.tsv')}
source={int(r['order']):r for r in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
scope={*range(3,181),*range(183,195)}
A=('G64','G13.2')
B=('G2','G3','G75')
q=A+B
sites=[]; bounds=[]; slots=[]; doubled=[]; related=[]
def out(ms):
    return ' '.join(x.strict+('?' if not x.certain else '')+(' /' if x.after else '') for x in ms).strip(' /')
def certain(ms):return all(m.certain for m in ms)
def cuts(ms):return ' '.join(str(i) for i,m in enumerate(ms,1) if m.after)
def rec(ms):
    x=ms[0]
    return dict(scan=x.scan,folio=source[x.scan]['yale_label'],row=x.line,kind=x.kind,old=int(x.scan in scope and x.kind=='line'),ink=c.addr(ms),box=c.boxes(ms),pattern=out(ms),start=int(x.before),end=int(ms[-1].after),cuts=cuts(ms))
for s,ll in book.items():
    for line in ll:
        for i,m in enumerate(line):
            if m.base!='G64' or i+4>len(line):continue
            u=line[i:i+4]
            if c.seq(u,False)!=('G64','G13','G2','G3') or not certain(u):continue
            v=line[i:i+5]
            sites.append(dict(**rec(v),prefix=int(c.seq(u)==q[:4]),strict=int(c.seq(v)==q and certain(v)),trial=' '.join(str(j) for j,m in enumerate(v,1) if m.trial!='none'),prev=out(line[max(i-6,0):i]),next=out(line[i+5:i+10])))
        if not line or line[0].kind!='line': continue
        for mode in ('index','trial'):
            runs=list(c.units([line],mode))
            for i,run in enumerate(runs):
                if not certain(run):continue
                l=runs[i-1] if i>0 else []
                r=runs[i+1] if i+1<len(runs) else []
                if c.seq(run)==B:
                    bounds.append(dict(mode=mode,**rec(run),before=out(l),after=out(r),after_A=int(c.seq(l)==A and certain(l))))
                if c.seq(run)==A and len(r)>=2 and c.seq(r,False)[:2]==B[:2]:
                    slots.append(dict(mode=mode,**rec(run+r),right=out(r),exact=int(c.seq(r)==B and certain(r)),previous=out(l)))
                if c.seq(run)==A and c.seq(l)==A and certain(l):
                    doubled.append(dict(mode=mode,**rec(l+run),previous=out(runs[i-2]) if i>=2 else '',following=out(r)))
                if c.seq(run,False)==B:
                    related.append(dict(mode=mode,**rec(run),previous=out(l),before13=int(c.seq(l,False)==('G64','G13') and certain(l))))
for name,rows in [('sites',sites),('boundaries',bounds),('slots',slots),('double',doubled),('related',related)]:
    c.save(d/(name+'.tsv'),rows)
    print(name,len(rows))
print('same before 5',Counter((s['kind'],s['strict'],s['old']) for s in sites if s['prefix']))
for m in ['index','trial']:
    print(m,Counter(r['after_A'] for r in bounds if r['mode']==m),Counter(r['exact'] for r in slots if r['mode']==m))
    print('looser',Counter(r['before13'] for r in related if r['mode']==m))
rows=[]
for s in sorted({r['scan'] for r in sites+bounds+slots+doubled+related}):
    r=source[s];p=a.parent/r['file']
    if p.exists():
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    rows.append(dict(scan=s,original=r['yale_original_url'],local='../../../../'+r['file'],institution=r['institution'],version=r['image_id'],retrieved=r['retrieved'],sha256=r['sha256'],checked=int(p.exists())))
c.save(d/'sources.tsv',rows)
