"""Recount the selected f1r echoes in the current book. Run with python3 -B."""
from pathlib import Path
from collections import Counter
import csv, sys, hashlib
from PIL import Image
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
source={int(r['order']):r for r in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
anchors={(int(r['scan']),int(r['ink'])) for r in c.rows(a/'reading-book/layout/anchors.tsv') if r['decision']=='end'}
after={int(r['word']):r['after'] for r in c.rows(c.VIS/'words.tsv')}
def save(filename,table):
    with (d/filename).open('w',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=table[0], delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(table)
def good(r):
    return r and all(m.certain for m in r)
def seq(r):
    return c.seq(r) if good(r) else ()
# Query sites, before and after each red mark.
current={r[0].ink:r for r in c.units(book[3])}
pairs=[(212,219),(291,300)]
summary=[]; nearby=[]; page=[]
for n,(i,j) in enumerate(pairs):
    x,y=seq(current[i]),seq(current[j])
    tail=x[x.index('G64'):]
    assert tail==y[1:]
    def what(r):
        q=seq(r)
        if q==x: return 'right'
        if q==y: return 'left'
        if q[-len(tail):]==tail: return 'other ending'
        return ''
    for area in ['opening','elsewhere']:
        counts=Counter()
        for s,lines in book.items():
            if (s==3)!=(area=='opening'):continue
            prev=[]
            for ll in lines:
                if not ll or ll[0].kind!='line' or any(m.seg>=900 for m in ll):
                    prev=[]; continue
                rr=list(c.units([ll]))
                tags=[what(r) for r in rr]
                for k,r in enumerate(rr):
                    label=tags[k]
                    if good(r):
                        counts['runs']+=1
                        if k==0:counts['starts']+=1
                    if label:
                        counts[label]+=1
                        if k==0: counts[label+' start']+=1
                        if len(seq(r))<=len(tail)+1:
                            counts['short ending']+=1
                            if k==0:counts['short start']+=1
                        if area=='opening':
                            page.append(dict(query=i,line=r[0].line,place=k+1,kind=label,ink=c.addr(r),box=c.boxes(r),following=after[r[-1].word]))
                for group,other,kind in [(rr,rr,'inside'),(prev,rr,'next')]:
                    for k,r in enumerate(group):
                        t=what(r)
                        if t not in ('right','left'):continue
                        if kind=='next':
                            if other[0][0].line!=r[0].line+1:continue
                            targets=[(j2,p) for j2,p in enumerate(other) if tags[j2]]
                        else:
                            targets=[(j2,p) for j2,p in enumerate(other) if tags[j2] and j2>k]
                        for pos,p in targets:
                            v=what(p)
                            if v not in ('right','left'):continue
                            test='opposite' if t!=v else 'same'
                            counts[kind+' '+test]+=1
                            if kind=='next' and pos==0:counts['opening '+test]+=1
                            if kind=='next' and pos==0 and (s,group[-1][-1].ink) in anchors:
                                counts['break '+test]+=1
                            nearby.append(dict(query=i,scan=s,folio=source[s]['yale_label'],relation=kind,boundary=int(kind=='next' and (s,group[-1][-1].ink) in anchors),first=t,row=r[0].line,place=k+1,ink=c.addr(r),box=c.boxes(r),second=v,row2=p[0].line,place2=pos+1,ink2=c.addr(p),box2=c.boxes(p)))
                prev=rr
        summary.append(dict(query=i,area=area,**{f:counts[f] for f in ['runs','starts','right','right start','left','left start','other ending','other ending start','short ending','short start','inside same','inside opposite','next same','next opposite','opening same','opening opposite','break same','break opposite']}))
save('counts.tsv',summary)
save('pairs.tsv',nearby)
save('opening.tsv',page)
save('sources.tsv',[source[s] for s in sorted({3}|{r['scan'] for r in nearby})])
src=source[3]; path=a.parent/src['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==src['sha256']
with Image.open(path) as im:
    im.resize((1486,1883)).save(d/'page.png')
    for f,b in [('first',(430,704,2450,1170)),('second',(430,1140,2450,1680)),('third',(430,2070,2450,2630)),('fourth',(430,2790,2450,3150))]:
        im.crop(b).save(d/(f+'.png'))
# Exploratory comparison. Among all paired rows, identify every interior run
# sharing at least two final positions with the next opening, with at most
# one sign before each suffix. Require a different initial.
groupstats=Counter()
records=[]
for s,lines in book.items():
    for ll,nn in zip(lines,lines[1:]):
        if not ll or not nn or any(m.seg>=900 or m.kind!='line' for m in ll+nn):continue
        if nn[0].line!=ll[0].line+1:continue
        target=next(c.units([nn]))
        prev=list(c.units([ll]))
        for k,r in enumerate(prev[1:],1):
            space=min(m.box[0] for m in r)-max(m.box[2] for m in prev[k-1])
            gap='wide' if space>150 else 'ordinary'
            area='f1r' if s==3 else 'other'
            if not (good(r) and good(target)):continue
            u,v=seq(r),seq(target)
            change=any(len(u[b:])>=2 and u[b:]==v[e:] and u!=v for b in (0,1) for e in (0,1))
            end=(s,ll[-1].ink) in anchors
            groupstats[(area,gap,end,change)]+=1
            if change or (s==3 and gap=='wide'):
                records.append(dict(scan=s,row=r[0].line,end=int(end),space=space,run=c.addr(r),nextstart=c.addr(target),echo=int(change),box=c.boxes(r),box2=c.boxes(target)))
save('comparisons.tsv',records)
save('distribution.tsv',[dict(place=k[0],space=k[1],end=int(k[2]),echo=int(k[3]),count=v) for k,v in sorted(groupstats.items())])
save('sources.tsv',[source[s] for s in sorted({3,53,64}|{r['scan'] for r in nearby})])
for s,b in [(53,(300,650,2100,1020)),(64,(540,1370,2450,1800)),(3,(435,1520,2020,2140))]:
    src=source[s]; path=a.parent/src['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==src['sha256']
    with Image.open(path) as im: im.crop(b).save(d/f'control{s}.png')
