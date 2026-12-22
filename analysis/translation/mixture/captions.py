"""Test the order of the preselected recipe ingredients using current book rows."""
from sequence import *
from itertools import product
patterns={
    'lily':'G87 G3 G87 G54','lily_pref':'G1 G87 G3 G87 G54','lily_long':'G64 G57 G8 G63 G5 G3 G75',
    'strawberry':'G57 G63 G87 G799','next':'G87 G63 G57 G63 G57 G799',
    'hook':'G64 G57 G63','lobes':'G64 G57 G64','eye':'G64 G57 G799','slant':'G64 G57 G8 G799',
    'F113':'G64 G87 G54 G64 G57 G799','F024':'G87 G54 G64 G57 G799','F003':'G87 G54 G64 G57 G63',
    'F030':'G63 G57 G54 G64 G57 G799','F113_start':'G64 G87 G54','F113_without_tip':'G64 G87 G54 G64 G57',
    'plantain':'G64 G5 G296 G75','plantain_short':'G5 G296 G75','poppy':'G2 G87 G3 G75',
    'F110':'G87 G3 G57 G54','F109':'G87 G3 G296 G2 G75','F111':'G87 G3 G296 G87 G64 G87 G63',
    'F112':'G87 G54 G3 G75','F179_hook':'G87 G63 G57 G63 G57 G63','berry_hook':'G57 G63 G87 G63',
    'berry_cross':'G57 G63 G87 G54','berry_pocket':'G57 G63 G87 G75','berry_lobes':'G57 G63 G87 G64'}
forms={k:tuple(v.split()) for k,v in patterns.items()}
lookup={v:k for k,v in forms.items()}
assert len(lookup)==len(forms)
def h_context():
    d=plants()
    seen=set()
    for k,r in d.items():
        if not k.startswith('H'):continue
        s=int(r['scan'])
        if s in seen and s not in (164,170):continue
        seen.add(s)
        yield k
def main():
    pp=pages()
    h=herbal(pp,plants())
    herb={id(m):k for k in h_context() for l in h[k] for m in l}
    ss={}
    for x in rows(HERE/'formulas/stars.tsv'):
        if x['rule']=='group' and x['pooled']=='0':
            for n in range(int(x['start']),int(x['end'])+1):
                ss[int(x['scan']),n]=x['scan']+'-'+x['start']
    names=list(h_context())+['179','180']+sorted(set(ss.values()))
    assert len(names)==129+2+261
    hits=[]
    for scan,ll in pp.items():
        for l in ll:
            if not l:continue
            s=l[0].line
            block=ss.get((scan,s),'') if l[0].kind=='line' else ''
            if scan in (179,180) and s<=10 and l[0].kind=='line':block=str(scan)
            for i,m in enumerate(l):
                for size in range(3,8):
                    if i+size>len(l):break
                    mm=l[i:i+size]
                    end=mm[-1]
                    if not all(g.certain for g in mm):break
                    q=seq(mm,False)
                    tag=lookup.get(q)
                    if not tag:continue
                    trial=(not i or l[i-1].trial!='none') and (i+size==len(l) or end.trial!='none') and all(g.trial=='none' for g in mm[:-1])
                    dest=herb.get(id(m),block)
                    if dest!=herb.get(id(end),block):continue
                    hits.append(dict(name=tag,context=dest,kind=m.kind,scan=scan,line=s,left=i,right=i+size,remain=len(l)-i-size,
                        strict=int(seq(mm)==forms[tag]),unit=int(m.word==end.word and m.before and end.after),trial=int(trial),
                        bounded=int(m.before and end.after),ink=addr(mm),box=boxes(mm),codes=' '.join(seq(mm))))
    output('ink',hits)
    verify(hits,names,h)
def verify(hits,names,h):
    tallies=[];orders=[]
    for strict,mode in product((1,0),('unit','trial','bounded','row')):
        by=defaultdict(list)
        for r in hits:
            if r['context'] and r['kind']=='line' and r['strict']>=strict and r.get(mode,1):
                by[r['context'],r['name']].append(r)
        for k in names:
            tallies.append(dict(context=k,strict=strict,mode=mode,**{tag:len(by[k,tag]) for tag in forms}))
        for left in ('lily','lily_pref','lily_long'):
            for right in ('strawberry','berry_hook','berry_lobes','berry_pocket','berry_cross'):
                for direction in ('forward','reverse'):
                    ab=(left,right) if direction=='forward' else (right,left)
                    def before(a,b):
                        return a['line']<b['line'] or (a['line']==b['line'] and a['right']<=b['left'])
                    for k in names:
                        for a,b in product(by[k,ab[0]],by[k,ab[1]]):
                            if not before(a,b):continue
                            extra=[p for tag in ('next','hook','lobes','eye','slant','F113','F024','F003','F179_hook') for p in by[k,tag] if before(b,p)]
                            orders.append(dict(context=k,strict=strict,mode=mode,direction=direction,lily=left,berry=right,
                                first=a['ink'],second=b['ink'],after=' / '.join(r['name']+' '+r['ink'] for r in extra)))
    output('counts',tallies)
    output('ordered',orders,keys='context strict mode direction lily berry first second after'.split())
    three=[]
    for mode in ('index','trial'):
        groups={k:Counter(seq(u) for u in units(h[k],mode) if u[0].kind=='line' and all(m.certain for m in u) and len(u)==3) for k in h_context()}
        for q,n in groups['H108'].most_common():
            three.append(dict(mode=mode,query=' '.join(q),here=n,other=sum(c[q] for k,c in groups.items() if k!='H108'),
                other_panels=sum(bool(c[q]) for k,c in groups.items() if k!='H108'),as_many=sum(c[q]>=n for k,c in groups.items() if k!='H108'),
                more=sum(c[q]>n for c in groups.values()),highest=max(c[q] for c in groups.values())))
    output('triples',three)
if __name__=='__main__':main()
