"""Exploratory follow-up. Look for consecutive matching runs and try disconfirming cases."""
from prose import *
def tandem(ws,firm=False):
    for w in ws:
        v=runs.get(w.r+1)
        if v is None or (v.segment,v.n)!=(w.segment,w.n) or panel(v)!=panel(w):continue
        if not (ok(w) and ok(v)) or min(len(w.seq),len(v.seq))<3:continue
        if firm and (not w.strict or not v.strict):continue
        yield w,v
def key(a,b):return a.seq,b.seq
def linked(ws,firm=False):
    z=defaultdict(list)
    for w,v in tandem(ws,firm):z[key(w,v)].append((w,v))
    return z
def ids2(ps):return ' '.join(f'{a.r}+{b.r}' for a,b in ps)
if __name__=='__main__':
    found=[]
    for firm in [False,True]:
        D={p:linked(large[p],firm) for p in pages}
        scores={}
        for i in pairs:
            s=linked(adjacent(i),firm)
            scores[i]={}
            for p in pages:
                common=sorted(D[p].keys() & s.keys())
                scores[i][p]=int(bool(common))
                for q in common:
                    found.append(dict(drawing=i,page=p[1],scan=p[0],firm=int(firm),saved=int(p==target(i)),length=sum(map(len,q)),signs=' '.join(map(outline,q)),seq=' / '.join(map(fmt,q)),small=ids2(s[q]),large=ids2(D[p][q])))
        print(shuffle('firm' if firm else 'loose',scores,list(pairs),'two consecutive'))
    save('consecutive.tsv',found)
    q=key(runs[3600902],runs[3600903])
    print('exact',ids2(linked(runs.values())[q]))
    def simplify(seq):return tuple(t for x in seq for t in (['G296','G296'] if x=='G2' else [x]))
    print('pooled',ids2((a,b) for a,b in tandem(runs.values()) if simplify(a.seq)==simplify(b.seq)==simplify(q[0])))
    print('top by length',sorted(((x['length'],x['drawing'],x['page'],x['signs']) for x in found if not x['firm']),reverse=True)[:12])

