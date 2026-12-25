"""Count all assignments of the observed f1r openings to prospective lines."""
from pathlib import Path
import itertools,sys
from collections import Counter
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'fourth/full'))
import find as f
c=f.c
def paths(s,mode):
    return {l[0].line:list(c.units([l],mode)) for l in f.book[s] if l and not any(m.kind!='line' or m.seg>=900 for m in l)}
def variant(g,form):
    a=[]
    for m in g:
        if not m.certain: a.append(None)
        elif form=='expanded' and m.base=='G13':
            a.extend([t[1] or t[0] for t in m.components])
        else:a.append(m.base if form=='broad' and m.base!='G13' else m.strict)
    return tuple(a)
def agrees(g,h,form):
    a,b=variant(g,form),variant(h,form)
    if a==b or None in a or None in b:return False
    return any(len(a[i:])>=2 and a[i:]==b[j:] for i in (0,1) for j in (0,1))
def matching(u,v,form):
    if form=='edge':
        h=v[0]
        if not all(m.certain for m in h):return []
        body=sum(u[1:],[])
        # A prospective source need not end at a recorded break. Keep the two changes at most one sign apart.
        return [body[i:i+n] for i in range(len(body)) for n in range(max(2,len(h)-1),len(h)+2)
                if i+n<=len(body) and agrees(body[i:i+n],h,'book')]
    return [g for g in u[1:] if agrees(g,v[0],form)]
out=[];opts=[];totals=[];same=[]
for mode,form in [('index','book'),('trial','book'),('index','broad'),('index','expanded'),('index','edge')]:
    lines=paths(3,mode)
    for targets in ((8,10,12,14),(5,8,10,12,14)):
        choices=tuple(j+1 for j in targets)
        ways=Counter()
        for i in targets:
            for j in lines:
                if i==j:continue
                g=matching(lines[i],lines[j],form)
                if len(targets)==5:
                    opts.append(dict(mode=mode,form=form,row=i,opening=j,sources=len(g),
                                  ink=' / '.join(c.addr(v) for v in g),target=c.addr(lines[j][0])))
                ways[i,j]=int(bool(g))
        counts=Counter(sum(ways[i,j] for i,j in zip(targets,perm)) for perm in itertools.permutations(choices))
        out.append(dict(mode=mode,form=form,n=len(choices),correct=sum(ways[i,j] for i,j in zip(targets,choices)),
              positions=' '.join(str(i) for i in targets if ways[i,i+1]),peak=max(counts),at_peak=counts[max(counts)],all=sum(counts.values()),other_openings=' / '.join(' '.join(str(j) for j in lines if j!=i+1 and ways[i,j]) or '-' for i in targets)))
    cnt=Counter()
    for s in f.book:
        ln=paths(s,mode)
        hit={k:bool(matching(ln[k],ln[k+1],form)) for k in ln if k+1 in ln}
        for k in ln:
            if all(j in ln for j in range(k,k+8)):
                score=sum(hit[j] for j in range(k,k+8,2))
                if s!=3:cnt[score]+=1
                if score>=3 or (s==3 and k==8):same.append(dict(mode=mode,form=form,scan=s,row=k,score=score,places=' '.join(str(j) for j in range(k,k+8,2) if hit[j])))
    totals.append(dict(mode=mode,form=form,n=sum(cnt.values()),**{f'get{i}':cnt[i] for i in range(5)}))
for name,rows in [('order',out),('candidates',opts),('sensitivity',totals),('best',same)]:c.save(d/(name+'.tsv'),rows)
