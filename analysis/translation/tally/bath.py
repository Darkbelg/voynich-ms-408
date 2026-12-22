"""Two drinks, with two uses of the same 'or' in the first and one weight choice in the second."""
from compare import *
def anchors(q,i):
    # Return possibilities for each word containing a count, retaining its base separately.
    for j,k in enumerate(q[i]):
        if k.startswith('G13.') and k[4] in '12':
            yield int(k[4]),q[i][:j],q[i][j+1:],j
def starts(q,i):
    # Return the longest repeated initiation that changes immediately afterwards.
    best=(0,0,0,0)
    for b in range(max(2,i-8),i-2):
        for a in range(max(0,i-60),b-1):
            t=0
            while b+t<i and a+t<b and q[b+t] and q[a+t]==q[b+t]:t+=1
            if t<2 or b+t>=i or a+t>=b or not q[b+t] or not q[a+t] or q[a+t]==q[b+t]:continue
            n=sum(len(u) for u in q[b:b+t])
            if n>=6:best=max(best,(n,t,a,b))
    return best
def tag(a,b):
    if a==b==('G63',):return 'hook'
    if a==b==():return 'bare'
    if {a,b}=={('G63',),()}:return 'single'
    return 'same' if a==b else 'other'
def main(pp):
    allrows=[];sites=[];count=Counter();strict=Counter()
    herb={int(r['scan']) for id,r in plants().items() if id.startswith('H')}
    for mode in ('index','trial'):
        for s,w,q in groups(pp,mode):
            z=zone(s,herb)
            for i in range(len(w)):
                for n,a,r,m in anchors(q,i):
                    for j in range(i+1,min(i+4,len(w))):
                        if not all(q[i+1:j]):continue
                        for nn,b,rr,mm in anchors(q,j):
                            seq=str(n)+str(nn)
                            what=tag(a,b)
                            focus=i+2==j
                            sep=q[i+1] if focus else ()
                            earlier=[k for k in range(max(i-45,1),i-1) if sep and q[k]==sep and q[k-1] and q[k+1]]
                            later=[k for k in range(j+2,min(j+13,len(q)-1)) if sep and q[k]==sep and q[k-1] and q[k+1]]
                            both=[k for k in earlier if k+2 in earlier and q[k-1]!=q[k+1]!=q[k+3] and q[k-1]!=q[k+3]]
                            length,t,A,B=starts(q,i)
                            pure=not r and not rr
                            key=(mode,z,what,seq,j-i-1,'end' if pure else 'inside')
                            count[key]+=1
                            if pure and length and any(A+t<k<B-2 for k in both):strict[key]+=1
                            allrows.append(dict(mode=mode,zone=z,form=what,step=seq,between=j-i-1,end=int(pure),
                                same_end=int(r==rr),at_start=int(not a and not b),before=string(a),after=string(r),
                                second=string(b),second_end=string(rr),separator=string(sep),
                                earlier=len(earlier),double=len(both),later=len(later),lead=length,
                                intro=int(length and any(A+t<k<B-2 for k in both)),
                                first=addr(sum(w[A:A+t],[])),next=addr(sum(w[B:B+t],[])),
                                first_ink=w[i][m].ink,second_ink=w[j][mm].ink,**loc(sum(w[i:j+1],[]))))
    for k,n in sorted(count.items()):
        mode,z,kind,step,gap,style=k
        sites.append(dict(mode=mode,zone=z,form=kind,step=step,between=gap,style=style,pairs=n,full=strict[k]))
    put('choices',allrows);put('orders',sites)
    # Continuous writing without word breaks, retaining intervening position counts.
    data=[]
    for s,ll in pp.items():
        w=[m for l in ll if l[0].kind=='line' for m in l]
        sites=[i for i,m in enumerate(w) if slant(m) in (1,2) and i and w[i-1].base=='G63' and w[i-1].certain]
        for i,j in combinations(sites,2):
            if j-i>13 or not ok(w[i-1:j+1]):continue
            data.append(dict(zone=zone(s,herb),step=str(slant(w[i]))+str(slant(w[j])),gap=j-i-2,
                         body=string(code(w[i+1:j-1])),**loc(w[i-1:j+1])))
    put('continuous',data)
if __name__=='__main__': main(pages())
