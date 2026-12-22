"""Ordered material in two independently matched passages, with a possible insertion."""
from primrose import *
def material(ll,mode,style):
    sep=defaultdict(list);same=defaultdict(list);touch=defaultdict(list); windows=defaultdict(list)
    for l in ll:
        v=[(c,i) for i,m in enumerate(l) for c in encode([m],style)]
        z=tuple(a for a,_ in v)
        for i in range(len(v)-3):
            if clean(l[v[i][1]:v[i+3][1]+1]):windows[z[i:i+4]].append((z,i,l,v))
    rows1=[list(units([l],mode)) for l in ll]
    for line,U in enumerate(rows1):
        more=[]
        if line+1<len(ll) and ll[line+1][0].line==ll[line][0].line+1:more=rows1[line+1]
        run=U+more
        z=[encode(u,style) if clean(u) else () for u in run]
        for i,a in enumerate(z[:len(U)]):
            if len(a)<3:continue
            for j in range(i+1,min(i+18,len(run))):
                b=z[j]
                if len(b)<3:continue
                gap=j-i-1
                adj=[z[q] if 0<=q<len(z) else () for q in (i-1,i+1,j-1,j+1,j-2)]
                rec=(gap,run[i],run[j],adj,j>=len(U))
                if not gap and j<len(U):touch[a,b].append(rec)
                if a==b:same[a].append(rec)
                else:sep[a,b].append(rec)
    return sep,same,touch,windows
def compare(c,d,info,occ):
    first,words,adj,win=c
    sec,twice,match,other=d
    maxlen=0;good=set();near=set();tight=set();reps=set();exact=set();prior=set();prior2=set()
    def log(kind,x,y,extra=''):
        if occ is None:return
        a1,a2=x[1:3];b1,b2=y[1:3]
        occ.append(dict(**info,kind=kind,gap1=x[0],gap2=y[0],across1=int(x[4]),across2=int(y[4]),added=extra,
            a=addr(a1),b=addr(a2),c=addr(b1),d=addr(b2),box_a=boxes(a1),box_b=boxes(a2) if a2 else '',box_c=boxes(b1),box_d=boxes(b2) if b2 else '',
            details=' / '.join(string(seq(t)) for t in (a1,a2,b1,b2))))
    for k in sorted(first.keys()&sec.keys()):
        for x,y in product(first[k],sec[k]):
            if x[0]>10 or not 1<=y[0]-x[0]<=6:continue
            good.add(k)
            if not (x[4] or y[4]):tight.add(k)
            shared=[i for i,(a,b) in enumerate(zip(x[3][:4],y[3][:4])) if len(a)>1 and a==b]
            if shared:near.add(k)
            log('separated',x,y,' '.join(map(str,shared)))
    for k in sorted(words.keys()&twice.keys()):
        for x,y in product(words[k],twice[k]):
            if abs(x[0]-6)>1 or abs(y[0]-11)>1:continue
            reps.add(k)
            if x[0]==6 and y[0]==11:exact.add(k)
            hits=[i for i in [2,4] if len(x[3][i])>=2 and x[3][i]==y[3][i]]
            if hits:prior.add(k)
            if len(hits)==2:prior2.add(k)
            log('literal',x,y,' '.join(map(str,hits)))
    for k in sorted(adj.keys()&match.keys()):
        for x,y in product(adj[k],match[k]):log('adjacent',x,y)
    spans=[]
    for k in sorted(win.keys()&other.keys()):
        for (p,i,l,v),(q,j,r,w) in product(win[k],other[k]):
            n=4
            while i+n<len(p) and j+n<len(q) and p[i+n]==q[j+n] and l[v[i+n][1]].certain and r[w[j+n][1]].certain:n+=1
            if n>maxlen:maxlen=n;spans=[]
            if n==maxlen and occ is not None:
                spans.append((l[v[i][1]:v[i+n-1][1]+1],r[w[j][1]:w[j+n-1][1]+1]))
    for x,y in spans:log('longest',(0,x,[],[],False),(0,y,[],[],False))
    return dict(**info,pairs=len(good),longest=max([len(a)+len(b) for a,b in good]+[0]),same_line=len(tight),extra=len(near),
        adj=len(adj.keys()&match.keys()),window=maxlen,exact=len(exact),loose=len(reps),prior=len(prior),two=len(prior2))
def test(pp):
    dr,refs,texts=landmarks(pp)
    base='H119'
    n=sum(map(len,texts[base]))
    h=[k for k,ll in texts.items() if k.startswith('H') and k not in ('H050','H078','H082','H087','H120',base) and .75*n<=sum(map(len,ll))<=1.25*n]
    f=[k for k in texts if '/' in k and k!='178/2']
    out=[];occ=[];ranks=[]
    for mode,style in product(['index','trial'],styles):
        lib={k:material(texts[k],mode,style) for k in h+f+[base,'178/2','V18']}
        for target in ['178/2','V18']:
            for sample,checks in [('herbal',[(j,target) for j in h]),('ingredient',[(base,j) for j in f if j!='164/1' or target!='V18'])]:
                def score(k,l,key,report=None):
                    v=compare(lib[k],lib[l],dict(mode=mode,style=style,test=target,sample=key,a_panel=k,b_panel=l),report)
                    if report is not None or key!='main':out.append(v)
                    return v
                row=score(base,target,'main',occ if sample=='herbal' else None)
                vals=[score(k,l,sample) for k,l in checks]
                ranks.append(dict(mode=mode,style=style,test=target,sample=sample,n=len(vals),
                    **{k:sum(r[k]>=row[k] for r in vals) for k in list(row)[6:]}))
    put('drop',out);put('drop-ink',occ);put('drop-controls',ranks)
if __name__=='__main__':test(pages())
