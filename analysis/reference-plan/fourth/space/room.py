"""Estimate room from other lines only, before the ending under test."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
import csv, sys
D = Path(__file__).resolve().parent
A = D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c

stars = {(int(r['scan']), int(r['row'])) for r in c.rows(A/'reading-book/evidence/succession/alignment.tsv')}
words = {int(r['word']): r for r in c.rows(c.VIS/'words.tsv') if 183<=int(r['scan'])<=205}
pages = c.pages()
lines = {(s,l[0].line):l for s,ll in pages.items() if s in {i for i,j in stars} for l in ll if l and l[0].kind=='line'}
wrap = {(s,n) for s,n in lines if (s,n+1) in lines and (s,n+1) not in stars}
def end(l):
    return max(m.box[2] for m in l)
def near(s,n):
    neighbours = sorted([j for i,j in wrap if i==s and j!=n], key=lambda j:(abs(j-n),j))[:8]
    if len(neighbours)<8:return
    edges = sorted(end(lines[s,j]) for j in neighbours)
    scale = median(b.box[0]-a.box[0] for j in neighbours for a,b in zip(lines[s,j],lines[s,j][1:]) if not a.after)
    return edges[5],scale,neighbours,edges
def runs():
    for (s,n),l in lines.items():
        local = near(s,n)
        if not local:continue
        edge,scale,neighbours,edges=local
        units=list(c.units([l]))
        for i,u in enumerate(units):
            if len(u)<3 or not all(m.certain for m in u): continue
            w=words[u[0].word]
            yield dict(s=s,n=n,u=u,q=c.seq(u),last=(i==len(units)-1),wrap=(s,n) in wrap,edge=edge,scale=scale,near=neighbours,edges=edges,firm=w['before'] in ('clear','start') and w['after'] in ('clear','end'),left=units[i-1] if i and all(m.certain for m in units[i-1]) else [])
data=list(runs())

def pairs(kmin=3):
    prefix=defaultdict(list)
    for r in data:
        for k in range(kmin,len(r['q'])):
            if (r['edge']-end(r['u'][:k]))/r['scale']<=8: prefix[r['q'][:k]].append(r)
    for h,rr in prefix.items():
        for r in rr:
            if len(r['q'])!=len(h)+1:continue
            for b in rr:
                if r['q'][-1]==b['q'][len(h)] or (r['s'],r['n'])==(b['s'],b['n']):continue
                yield h,r,b

def write(name,items):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)

def room(h,r):
    return r['edge']-end(r['u'][:len(h)])

def position(h,r):
    return room(h,r)/r['scale']

def context(r):
    s,n=r['s'],r['n']
    following=next(c.units([lines[s,n+1]]),[]) if r['last'] and (s,n+1) in lines else []
    return dict(scan=s,line=n,ink=c.addr(r['u']),box=c.boxes(r['u']),firm=int(r['firm']),
        forms=' '.join(r['q']),previous=c.addr(r['left']),prior_forms=' '.join(c.seq(r['left'])),
        next_forms=' '.join(c.seq(following)),scale=r['scale'],edge=r['edge'],
        neighbours=' '.join(map(str,r['near'])),sorted_edges=' '.join(map(str,r['edges'])))
def record(h,r,b):
    row=dict(base=' '.join(h),short_px=room(h,r),other_px=room(h,b),
        short_less=int(position(h,r)<position(h,b)),same_scan=int(r['s']==b['s']),
        same_left=int(bool(r['left']) and c.seq(r['left'])==c.seq(b['left'])))
    for k,t in [('short',r),('other',b)]:
        row.update({k+'_'+key:v for key,v in context(t).items()})
    return row

def main():
    print(len(lines),len(wrap))
    ps=list(pairs(2))
    results=[]
    main=[]
    for label,test in [
        ('edge',lambda r:r['wrap'] and r['last']),
        ('firm',lambda r:r['wrap'] and r['last'] and r['firm']),
        ('near',lambda r:r['wrap']),
        ('all_last',lambda r:r['last']),
        ('two',lambda r:r['wrap'] and r['last']),
        ('tight',lambda r:r['wrap'] and r['last']),
        ('median',lambda r:r['wrap'] and r['last']),
        ('start',lambda r:r['wrap'] and r['last'])]:
        pool=[(h,r,b) for h,r,b in ps if test(r) and test(b) and len(h)>=(2 if label=='two' else 3)
             and (label!='tight' or max(position(h,r),position(h,b))<=5)]
        def score(h,r):
            if label=='median':return (median(r['edges'])-end(r['u'][:len(h)]))/r['scale']
            if label=='start':return (r['edge']-r['u'][0].box[0])/r['scale']
            return position(h,r)
        for char in ('G75','G799','G54','G63','G13'):
            sample=[(h,r,b) for h,r,b in pool if r['q'][-1].split('.')[0]==char]
            if label=='edge' and char=='G75':
                main=[record(h,r,b) for h,r,b in sample if len(b['q'])>len(h)+1]
            for group,criterion in [
                ('long',lambda q:len(q)>1),
                ('different',lambda q:len(q)>1 and q[-1]!=char),
                ('three_plus',lambda q:len(q)>=3 and q[-1]!=char),
                ('single_excluding_G13',lambda q:len(q)==1 and not q[0].startswith('G13')),
                ('G57 G799',lambda q:q==('G57','G799')),
                ('G87 G63',lambda q:q==('G87','G63'))]:
                for split in ('same','cross'):
                    z=[(h,r,b) for h,r,b in sample if (r['s']==b['s'])==(split=='same') and criterion(b['q'][len(h):])]
                    diffs=[score(h,b)-score(h,r) for h,r,b in z]
                    by=defaultdict(list)
                    for (h,r,b),diff in zip(z,diffs): by[h].append(diff)
                    results.append(dict(sample=label,short=char,other=group,scan=split,pairs=len(z),
                        less=sum(d>0 for d in diffs),equal=sum(d==0 for d in diffs),bases=len(by),
                        positive_median_bases=sum(median(ds)>0 for ds in by.values()),
                        short_sites=len({r['u'][0].word for h,r,b in z}),other_sites=len({b['u'][0].word for h,r,b in z}),
                        same_left=sum(bool(r['left']) and c.seq(r['left'])==c.seq(b['left']) for h,r,b in z),
                        median_step_difference=round(median(diffs),3) if z else ''))
    write('pairs',main)
    write('context',[r for r in main if r['same_left']])
    write('summary',results)
    widths=defaultdict(list)
    for r in data:
        if r['last'] and r['wrap']:
            widths[r['q'][-1].split('.')[0]].append(end(r['u'])-end(r['u'][:-1]))
    write('widths',[dict(code=k,n=len(v),median_px=median(v)) for k,v in sorted(widths.items())])

    # Inspect the longer alternatives available at each of the two selected bases.
    bases={r['base'] for r in main if r['same_left'] and not r['other_forms'].endswith('G75')}
    subset=[]
    for h in sorted(bases):
        for r in data:
            k=len(h.split())
            if r['wrap'] and r['last'] and ' '.join(r['q'][:k])==h and len(r['q'])>k and position(h.split(),r)<=8:
                subset.append(dict(base=h,ending=' '.join(r['q'][k:]),room=room(h.split(),r),**context(r)))
    write('alternatives',subset)

# Revisit the two endings in any two whole consecutive runs, even away from edges.
def transfer():
    choices=defaultdict(lambda:defaultdict(list))
    for (s,n),l in lines.items():
        units=list(c.units([l]))
        for i in range(1,len(units)):
            p,u=units[i-1:i+1]
            if not all(m.certain for m in p+u):continue
            q=c.seq(u)
            for k,tail in [(1,('G75',)),(2,('G57','G799'))]:
                if len(q)>=3+k and q[-k:]==tail:
                    choices[c.seq(p),q[:-k]][k].append((s,n,i==len(units)-1,p,u))
    result=[]
    for (left,h),sides in choices.items():
        if len(sides)<2:continue
        for k,sites in sides.items():
            for s,n,last,p,u in sites:
                result.append(dict(left=' '.join(left),base=' '.join(h),length=k,scan=s,line=n,last=int(last),
                                   ink=c.addr(p+u),box=c.boxes(p+u),gap=words[u[0].word]['before']))
    write('transfer',result)
def baseline():
    result=[]
    for tail in [('G75',), ('G57','G799'), ('G87','G63'), ('G64','G75')]:
        rr=[r for r in data if len(r['q'])>=3+len(tail) and r['q'][-len(tail):]==tail and r['left']]
        result.append(dict(ending=' '.join(tail),eligible=len(rr),last=sum(r['last'] for r in rr)))
    write('baseline',result)

if __name__=='__main__':
    main()
    transfer()
    baseline()
