from .predict import *
def material(ps):
    corpus=[];queries=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                w=neutral(tuple(full(a) if a.codes else '' for a in u))
                d=[gap(a,b) for a,b in pairwise(u)]
                for k in (5,11):
                    for i in range(len(u)+1-k):
                        t=w[i:i+k]
                        if not all(t) or not all(-25<=g<=150 for g in d[i:i+k-1]):continue
                        if k==5:corpus.append((panel(s),t));continue
                        a=u[i+5]
                        def mark(l,r):return ('L' if l else 'R') if l!=r else ('both' if l else 'none')
                        book=mark(*[p['evidence'][m.idx][0]=='space' for m in u[i+4:i+6]])
                        l,h=d[i+4:i+6]
                        queries.append((panel(s),t,dict(scan=s,row=r.n,ink=a.ink,prev=u[i+4].ink,next=u[i+6].ink,first=u[i].ink,last=u[i+10].ink,box=box(u[i:i+11]),band=panel(s),book=book,px=mark(l>=15,h>=15),left=l,right=h)))
    return corpus,queries
def fit(corpus,band,reverse,vocab):
    counts=defaultdict(Counter)
    for b,t in corpus:
        if b in (0,band):continue
        if reverse:t=t[::-1]
        for k in range(5):counts[t[k:4]][t[4]]+=1
    @lru_cache(maxsize=50000)
    def score(w):
        p=(counts[()][w[-1]]+1)/(counts[()].total()+len(vocab))
        out=[]
        for i in range(3,-1,-1):
            c=counts.get(w[i:4])
            if c:p=(c[w[4]]+4*p)/(c.total()+4)
            if i in (0,3):out.append(math.log2(p))
        return out
    return score
def main():
    corpus,queries=material(edition())
    vocab={w for _,t in corpus for w in t}
    print(len(vocab),len(corpus),len(queries),flush=True)
    stats=defaultdict(Counter)
    def pref(x):return '=' if abs(x)<=1e-10 else 'L' if x>0 else 'R'
    with gzip.open(OUT/'divisions.tsv.gz','wt',compresslevel=3) as f:
        out=None
        for b in range(7):
            forward,reverse=[fit(corpus,b,k,vocab) for k in (False,True)]
            for band,t,r in queries:
                if b!=band:continue
                def score(i):return [(a+c)/2 for a,c in zip(forward(t[i-4:i+1]),reverse(t[i-1:i+4][::-1]))]
                l,h=score(5),score(6)
                r.update(context=text(t),short=pref(h[0]-l[0]),long=pref(h[1]-l[1]),widest=pref(r['left']-r['right']),short_diff=h[0]-l[0],long_diff=h[1]-l[1])
                if not out:
                    out=csv.DictWriter(f,fieldnames=r,delimiter='\t',lineterminator='\n');out.writeheader()
                out.writerow(r)
                for ref in ('book','px','both'):
                    if ref=='both' and r['book']!=r['px']:continue
                    target=r['book' if ref=='both' else ref]
                    if target not in ('L','R'):continue
                    c=stats[('reserve' if not b else 'development',ref)]
                    c['n']+=1
                    for k in ('short','long','widest'):c[k]+=.5 if r[k]=='=' else int(r[k]==target)
            forward.cache_clear();reverse.cache_clear()
    write(OUT/'division-scores.tsv',[dict(sample=k[0],reference=k[1],**v) for k,v in stats.items()])
if __name__=='__main__':main()

