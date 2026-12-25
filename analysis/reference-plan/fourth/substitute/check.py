"""Look for G57 G63 and G75 sharing environments on different bases."""
import csv, sys
from pathlib import Path
from collections import defaultdict, Counter
D = Path(__file__).resolve().parent
A = D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
seed=('G1','G87','G3')
long=('G57','G63')
short=('G75',)
def triples():
    for scan,ll in book.items():
        for line in ll:
            runs=list(c.units([line]))
            for a,b,d in zip(runs,runs[1:],runs[2:]):
                if all(m.certain for m in a+b+d):
                    yield a,b,d
def dif(x,y):
    if x==y:return 0
    if len(x)==len(y):return sum(u!=v for u,v in zip(x,y))
    if len(y)>len(x):x,y=y,x
    return 1 if any(x[:i]+x[i+1:]==y for i in range(len(x))) else 2
def shape(t,strict=False):
    return tuple(c.seq(mm,strict) for mm in t)
def ids(t):
    return tuple(mm[0].ink for mm in t)
def firm(t):
    return all('possible' not in (words[mm[0].word]['before'],words[mm[0].word]['after']) for mm in t)
tr=list(triples())
def report():
    left=defaultdict(list)
    right=defaultdict(list)
    for t in tr:
        x,b,y=shape(t)
        if b[-1:]==short and b[:-1]:
            left[b[:-1],x].append(t)
            right[b[:-1],y].append(t)
    for t in tr:
        x,b,y=shape(t)
        if b[-2:]!=long or not b[:-2]:continue
        k=b[:-2]
        for u in left[k,x]+[v for v in right[k,y] if shape(v)[0]!=x]:
            w,_,z=shape(u)
            delta=dif(x,w)+dif(y,z)
            if delta<=1:
                yield k,t,u,delta

def table(name,rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def other(k,s):
    return k!=seed and s not in (190,204)

def addresses():
    rows=[]
    for k,t,u,n in report():
        a,b,d=shape(t,True)
        x,y,z=shape(u,True)
        s,r=t[1][0].scan,u[1][0].scan
        strict=(dif(a,x)+dif(d,z)<=n and b[:-2]==y[:-1])
        rows.append(dict(edits=n,strict=int(strict),other=int(other(k,s) and other(k,r)),different_scan=int(s!=r),
                         both_firm=int(firm(t) and firm(u)),base=' '.join(k),
                         long_ink=c.addr(sum(t,[])),short_ink=c.addr(sum(u,[])),
                         long_box=c.boxes(sum(t,[])),short_box=c.boxes(sum(u,[])),
                         long_reading=' | '.join(' '.join(mm) for mm in (a,b,d)),
                         short_reading=' | '.join(' '.join(mm) for mm in (x,y,z))))
    rows.sort(key=lambda m:(m['edits'],-m['other'],-m['strict']))
    table('matches',rows)
    print(Counter((r['edits'],r['strict'],r['both_firm']) for r in rows if r['other'] and r['different_scan']))

def direction():
    panels=defaultdict(set)
    for m in c.rows(c.VIS/'locations.tsv'):
        panels[int(m['ink'])].add(m['panels'])
    out=[]
    for clear in (0,1):
        for scan,ll in book.items():
            pos=defaultdict(lambda:defaultdict(list))
            for i,mm in enumerate(c.units(ll)):
                if mm[0].kind!='line' or not all(v.certain for v in mm) or clear and not firm((mm,)):continue
                q=c.seq(mm)
                n=1 if q[-1:]==short else 2 if q[-2:]==long else 0
                if not n or len(q)<=n or not other(c.seq(mm,False)[:-n],scan): continue
                p=set().union(*(panels[m.ink] for m in mm))
                if len(p)!=1 or not next(iter(p)).isdigit():continue
                pos[next(iter(p)),q[:-n]][n].append((i,mm))
            for (p,k),g in pos.items():
                if not g[1] or not g[2]: continue
                out.append(dict(clear=clear,scan=scan,panel=p,base=' '.join(k),nlong=len(g[2]),nshort=len(g[1]),
                                long_first=int(g[2][0][0]<g[1][0][0]),long_ink=c.addr(g[2][0][1]),short_ink=c.addr(g[1][0][1])))
    table('order',out)
    print(Counter((r['clear'],r['long_first']) for r in out if r['nlong']==r['nshort']==1))
    print(Counter((r['clear'],r['long_first']) for r in out if r['nlong']==r['nshort']==1 and len(r['base'].split())>=3))

def rivals(strict):
    # For each observed two-place suffix against the single G75, enumerate
    # comparisons using the same opening, including those with no common flank.
    bybase=defaultdict(lambda:defaultdict(list))
    for t in tr:
        s=t[1][0].scan
        x,b,y=shape(t,strict)
        for n in (1,2):
            if len(b)<=n or not other(c.seq(t[1],False)[:-n],s):continue
            if n==1 and b[-1:]!=short:continue
            bybase[b[:-n]][b[-n:]].append((s,x,y,firm(t)))
    measures=defaultdict(Counter)
    examples=defaultdict(set)
    # Condition on scan and base. Shuffle the suffix labels among the eligible
    # centres within each stratum, holding the book's flank records fixed.
    for k,forms in bybase.items():
        small=forms.get(short)
        if not small:continue
        for ending,big in forms.items():
            if ending==short:continue
            row=measures[ending]
            row['bases']+=1
            byscan=defaultdict(Counter)
            for s,x,y,f in big+small:byscan[s][x,y]+=1
            B=Counter(s for s,*_ in big)
            S=Counter(s for s,*_ in small)
            total=B+S
            row['pairs']+=len(small)*len(big)-sum(B[s]*S[s] for s in B)
            ls=defaultdict(list)
            rs=defaultdict(list)
            for s,x,y,f in small:
                ls[x].append((s,y,f))
                rs[y].append((s,x,f))
            for s,x,y,f in big:
                for r,z,g in ls[x]:
                    if r==s:continue
                    if y==z:
                        row['exact']+=1
                        examples[ending].add(k)
                        row['firm']+=f and g
                        row['base3']+=len(k)>=3
                        row['max_shared']=max(row['max_shared'],len(x+y+k))
                    elif dif(y,z)==1: row['near']+=1
                for r,w,g in rs[y]:
                    if r!=s and dif(x,w)==1:row['near']+=1
            # Expected count over all ordered cross-scan pairs that share flanks.
            repeat=defaultdict(list)
            for s,frames in byscan.items():
                for xy,m in frames.items():repeat[xy].append((s,m))
            for strata in repeat.values():
                for s,m in strata:
                    for r,n in strata:
                        if s!=r:row['expected']+=m*n*B[s]*S[r]/(total[s]*total[r])
    out=[]
    for end,row in sorted(measures.items(),key=lambda z:-z[1]['pairs']):
        out.append(dict(ending=' '.join(end),matching_bases=len(examples[end]),**{
            k:round(row[k],4) for k in 'bases pairs exact expected near firm base3 max_shared'.split()}))
    table('strict' if strict else 'pooled',out)

if __name__=='__main__':
    addresses()
    direction()
    rivals(True)
    rivals(False)

def extensions():
    # Keep stretching complete shared runs on each side. Compare every
    # one-position versus two-position ending, not just the target.
    by=defaultdict(list)
    for scan,ll in book.items():
        if scan in (190,204): continue
        for line in ll:
            runs=list(c.units([line]))
            seqs=[c.seq(mm) if all(m.certain for m in mm) else None for mm in runs]
            for i,b in enumerate(seqs[1:-1],1):
                if not (b and seqs[i-1] and seqs[i+1]):continue
                for n in (1,2):
                    if len(b)<=n or c.seq(runs[i],False)[:-n]==seed:continue
                    by[seqs[i-1],b[:-n],seqs[i+1]].append((b[-n:],i,runs,seqs))
    out=[]
    for (_,k,_),items in by.items():
        for h,i,r,q in items:
            if len(h)!=2: continue
            for j,m,s,v in items:
                if len(j)!=1 or r[i][0].scan==s[m][0].scan:continue
                a=b=1
                while a<min(i,m) and q[i-a-1] and q[i-a-1]==v[m-a-1]:a+=1
                while b+1<min(len(q)-i,len(v)-m) and q[i+b+1] and q[i+b+1]==v[m+b+1]:b+=1
                t=sum(r[i-a:i+b+1],[]); u=sum(s[m-a:m+b+1],[])
                out.append(dict(shared=len(t)-2,left_runs=a,right_runs=b,base=' '.join(k),long=' '.join(h),
                                short=' '.join(j),long_ink=c.addr(t),short_ink=c.addr(u),long_box=c.boxes(t),short_box=c.boxes(u)))
    out.sort(key=lambda r:-r['shared'])
    table('extensions',out)
    print(len(out),sum(r['short']=='G75' for r in out))
if __name__=='__main__':extensions()
