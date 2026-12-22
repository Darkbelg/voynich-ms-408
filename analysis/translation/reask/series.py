"""Try the two dose and duration predictions in tally/bath.md."""
from choices import *
def series(pp):
    entry=intervals()
    chains=[];sites=[];dur=[];books=[]
    for mode in ('index','trial'):
        frames=defaultdict(list)
        for s,w,q in groups(pp,mode):
            def span(i,j):
                return 0<=i<=j<len(w) and all(q[i:j+1]) and (s<183 or w[i][0].line==w[j][0].line or (
                   (s,w[i][0].line) in entry and entry[s,w[i][0].line]==entry.get((s,w[j][0].line))))
            for i,k in enumerate(q):
                if not k:continue
                for kind,n in [('slants',count(k)),('cups',k.count('G296'))]:
                    if n is None or n<3:continue
                    rec=dict(mode=mode,method=kind,n=n,framed=int(span(i-1,i+1)),**locations(w[i-1:i+2] if span(i-1,i+1) else [w[i]]))
                    sites.append(rec)
                    if span(i-1,i+1):
                        frames[kind,q[i-1],q[i+1]].append((n,k,rec))
                if not span(i,i+1):continue
                for rule,steps in [('alternate',(2,)),('variable',(2,3))]:
                    def walk(ix):
                        a=ix[-1]
                        options=[a+d for d in steps if span(i,a+d+1) and q[a+d]==k]
                        for b in options:yield from walk(ix+[b])
                        if not options and len(ix)>1:yield ix
                    for ix in walk([i]):
                        j=ix[-1]
                        offsets=ix+[j+2]
                        terms=[q[a+1:b] for a,b in zip(ix,offsets[1:])]
                        unique=len({tuple(t) for t in terms})
                        counts=[count(t[-1]) for t in terms]
                        same=len({t[-1][:-1] for t in terms})==1
                        chains.append(dict(mode=mode,rule=rule,n=len(ix),distinct=unique,carrier=string(k),
                               terms=' / '.join(' + '.join(map(string,t)) for t in terms),
                               slants=' '.join('-' if x is None else str(x) for x in counts),fixed=int(same),
                               **locations(w[i:j+2])))
        for (kind,a,b),hits in frames.items():
            for n,k,x in hits:
                for m,l,y in hits:
                    if n!=3 or m!=4:continue
                    dur.append(dict(mode=mode,method=kind,before=string(a),after=string(b),
                                    same_base=int([v for v in k if v!='G296']==[v for v in l if v!='G296']),
                                    three=x['ink'],four=y['ink']))
        for l in pp[179]:
            for u in units([l],mode):
                books.append(dict(mode=mode,near=int(any(179953001<=m.ink<=179954005 for m in u)),**loc(u)))
    store('series',chains);store('duration',sites);store('ivy',books)
    store('duration-pairs',dur,['mode','method','before','after','same_base','three','four'])
if __name__=='__main__':series(pages())
