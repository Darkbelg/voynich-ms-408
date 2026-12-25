"""Find the same position in two passages without selecting on scan or row number."""
from collections import defaultdict, Counter
import itertools,re
from contexts import B,meta,key,save,book,c,a,d
from functools import lru_cache
src={int(x['order']):x for x in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
vs={int(x['word']):x for x in c.rows(c.VIS/'words.tsv')}
# Reserve "same leaf" for single-sided ordinary folio labels, not parts of a foldout.
def folio(s):
    return re.fullmatch(r'(\d+)([rv])',src[s]['yale_label'])
def opposite(s,t):
    f,g=folio(s),folio(t)
    return bool(f and g and f[1]==g[1] and f[2]!=g[2])
def solid(r):
    return all(vs[z[0].word]['before'] in ('clear','start') and vs[z[-1].word]['after'] in ('clear','end') for z in r)
def plain():
    for s,ll in B.items():
        for l in ll:
            if l and l[0].kind=='line':yield list(c.units([l]))
def certain(g):
    return g[0][0].before and g[-1][-1].after and all(m.certain and m.seg==g[0][0].seg for r in g for m in r)
def hit(r):
    if not r:return ''
    return ' '.join(map(str,[r[0].scan,r[0].line,r[0].ink,r[-1].ink]))
def stamp(g):return [g[0][0].scan,g[0][0].line,g[0][0].ink,g[-1][-1].ink,int(solid(g)),c.boxes(sum(g,[])),' / '.join(' '.join(c.seq(z)) for z in g)]
def rowscan():
    windows=defaultdict(list)
    for u in plain():
        for i in range(len(u)-2):
            h=u[i:i+3]
            if not certain(h):continue
            for j in range(3):
                if not meta(h[j]):continue
                prefix,n=meta(h[j])
                pattern=book(h[:j])+((str(prefix),),)+book(h[j+1:])
                windows[(j,prefix,pattern)].append((n,h))
    return windows
w=rowscan()
hits=[]
for (j,p,pat),g in w.items():
 for (n,x),(m,y) in itertools.combinations(g,2):
    if n==m:continue
    s=x[0][0].scan;t=y[0][0].scan
    if s==t:continue
    same=int(x[0][0].line==y[0][0].line)
    hits.append([j+1,p,int(opposite(s,t)),same,*stamp(x),*stamp(y)])
save('triples','slot triangle opposite same_row '+' '.join(k+i for i in ['_a','_b'] for k in 'scan row start end firm box assignments'.split()),hits)
print('differ by one cup',len(hits), Counter((u[2],u[3]) for u in hits))
for u in hits:
 if u[2] and u[3]:print('paired',u)
# Preserve complete outside groups. Count occurrences of the common suffix immediately after the target, whether complete or embedded.
end=('G5','G296','G64','G75')
items=[];sums=[];C=Counter()
for u in plain():
 for j,(r,q) in enumerate(zip(u,u[1:])):
    if not meta(r) or not certain([r,q]):continue
    p,n=meta(r);s=r[0].scan
    for test in ['all','outside']:
        if test=='outside' and s in (138,142,153,154,193,194):continue
        for cond,ok in [('whole',key(q)==end),('suffix',key(q)[-4:]==end),('either',key(q) in (end,('G87','G54')+end))]:
            C[(test,p,n,cond,s,'cases')]+=1
            if ok:C[(test,p,n,cond,s,'hits')]+=1
    if key(q)[-4:]==end:items.append([p,n,s,r[0].line,r[0].ink,q[0].ink,q[-1].ink,int(solid([r,q])),c.boxes(r+q),' '.join(key(q))])
for test,p,cond in itertools.product(['all','outside'],[0,1],['whole','suffix','either']):
  def val(n,s,k):return C[test,p,n,cond,s,k]
  def total(n,k):return sum(val(n,s,k) for s in B)
  cases=[s for s in B if all(val(n,s,'cases') for n in (1,2))]
  compare=[val(2,s,'hits')*val(1,s,'cases')-val(1,s,'hits')*val(2,s,'cases') for s in cases]
  sums.append([test,p,cond,*[total(n,k) for n in (1,2) for k in ['hits','cases']],len(cases),sum(x>0 for x in compare),sum(x<0 for x in compare),sum(x==0 for x in compare)])
save('suffix','triangle cups scan row target extra_start extra_end clear box extra',items)
save('frequency','set triangle test one_hits one_total two_hits two_total scans two_higher one_higher tied',sums)
print(sums)
for l in plain():
 if l and l[0][0].scan in [193,194] and l[0][0].line==31:
    print(' '.join(str(x[0].ink)+':'+','.join(c.seq(x)) for x in l))
def family(p,n):
 return ('G1',)*p+('G87','G3')+('G296',)*n+('G64','G75')
A=family(1,1);B2=family(1,2);C=family(0,1)
restore=[];opp=Counter()
for u in plain():
 for j,(x,y) in enumerate(zip(u,u[1:])):
    if not certain([x,y]):continue
    for side,ok,k in [('after',(key(x) in (A,B2) and key(y)==C),j+2),('before',(key(x)==C and key(y)==A),j-1),('base',(key(y)==C and key(x) not in (A,B2)),j+2)]:
        if not ok:continue
        z=u[k] if k>=0 and k<len(u) else None
        if z and not certain([z,x,y] if k<j else [x,y,z]):z=None
        h=0 if not z else (int(key(z)==A) if side!='before' else int(key(z) in (A,B2)))
        q=x[0]
        if q.scan not in [193,194]:opp[(side,'outside',h if z else -1)]+=1
        else:opp[(side,'f108',h if z else -1)]+=1
        restore.append([side,q.scan,q.line,q.ink,y[0].ink,z[0].ink if z else '',h if z else '',' '.join(c.seq(x)),' '.join(c.seq(y)),' '.join(c.seq(z)) if z else ''])
save('restore','task scan line left right query hit first_group second_group completion',restore)
print(opp)
diff=Counter()
for t in hits:
 def width(box):
    x,y,v,w=map(int,box.split());return v-x
 diff[abs(width(t[9])-width(t[16]))]+=1
print('width',sorted(diff.items())[:12])
