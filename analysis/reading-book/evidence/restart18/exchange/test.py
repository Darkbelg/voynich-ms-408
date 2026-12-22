"""Reproduce the two ordered-pair controls for reading-book edition 17."""
from pathlib import Path
from collections import Counter, defaultdict
from functools import lru_cache
import csv, sys, hashlib
from itertools import combinations
HERE=Path(__file__).resolve().parent
E=HERE.parents[1]
sys.path.insert(0,str(E.parent))
from evidence.restart18.base import edition, rows, full, gap
from evidence.model import table,write

def dot(a,b):
    if len(a)>len(b): return dot(b,a)
    return sum(c*b[k] for k,c in a.items())

def marginal(a,b,c,d):
    # A and C are the first words in two sampled pairs. B and D are second words.
    # A=D and B=C, with A != B. Distinct slots in one pool require distinct draws.
    denominator=a.total()*b.total()*(c.total()-int(c is a))*(d.total()-int(d is b))
    same=sum(a[x]*b[x]*c[x]*d[x] for x in min((a,b,c,d),key=len))
    return (dot(a,d)*dot(b,c)-same)/denominator
def paired(a,b):
    return sum(n*b[y,x] for (x,y),n in a.items() if x!=y)/(a.total()*(b.total()-int(a is b)))

def data():
    sites={t['ink']:t for t in table(E/'fresh18/sites.tsv')}
    words={}
    for mode in ('book','px'):
        words[mode]={t['first']:t for t in table(HERE.parent/(mode+'.tsv')) if t['left'] and t['right']}
    for mode,data in words.items():
        other=words['px' if mode=='book' else 'book']
        for k,r in data.items():
            r['both']=int(k in other and all(r[n]==other[k][n] for n in ('cut','last')))
            for f in ('packet','mask','review'):
                r[f]=max(int(sites[i][f]) for i in r['inks'].split())
    return words
def detail(a,b):
    return {f+str(i):t[f] for i,t in enumerate((a,b),1) for f in ('scan','folio','row','role','prev','first','cut','second','last','after','left','right','A','B','n','m','box','gaps','middle','both','packet','mask','review','open','prior')}
def search(mode,rr):
    K=('scan','left','right')
    pages=defaultdict(list)
    for t in rr.values():pages[t['scan']].append(t)
    @lru_cache(None)
    def pool(scan,role,n,f=''):
        if role=='AB':
            return Counter((t['A'],t['B']) for t in pages[scan] if t['n']==n and t['m']==f)
        nkey,fkey=('n','left') if role=='A' else ('m','right')
        return Counter(t[role] for t in pages[scan] if t[nkey]==n and (not f or t[fkey]==f))
    def pools(t):
        s,n,m=t['scan'],t['n'],t['m']
        return pool(s,'A',n),pool(s,'B',m),pool(s,'A',n,t['left']),pool(s,'B',m,t['right']),pool(s,'AB',n,m)
    same=Counter()
    out=[]
    reversals=[]
    for scan,v in pages.items():
        for a,b in combinations(v,2):
            if a['row']==b['row']:continue
            large=min(int(a['m']),int(a['n']))>=2
            frame=all(a[f]==b[f] for f in K)
            if frame and a['n']==b['n'] and a['m']==b['m']:
                same['total',large]+=1
                same['repeat',large]+=int(a['A']!=a['B'] and a['A']==b['A'] and a['B']==b['B'])
            if a['n']!=b['m'] or a['m']!=b['n']: continue
            rev=int(a['A']!=a['B'] and a['A']==b['B'] and a['B']==b['A'])
            if rev:reversals.append(dict(mode=mode,frame=int(frame),large=int(large),**detail(a,b)))
            if not frame:continue
            u,vv,p,q,g=pools(a)
            x,y,r,s,h=pools(b)
            z=dict(mode=mode,frame=1,large=int(large),reverse=rev,loose=marginal(u,vv,x,y),
                   oneflank=marginal(p,q,r,s),intact=paired(g,h),
                   pools=' '.join(str(t.total()) for t in (u,vv,x,y,p,q,r,s,g,h)),
                   **detail(a,b))
            out.append(z)
    write(HERE/(mode+'-questions.tsv'),out)
    write(HERE/(mode+'-reversals.tsv'),reversals)
    print(mode, 'repeats',same, 'disregard flanks',Counter((t['frame'],t['large']) for t in reversals))
    for t in out:
        if t['reverse']:print(mode,t['scan1'],t['first1'],t['first2'],t['pools'],t['loose'],t['oneflank'],t['intact'])
    groups={'large':lambda t:t['large'],'short':lambda t:not t['large'],
       'both':lambda t:t['large'] and t['both1'] and t['both2'],
       'centres':lambda t:t['large'] and min(int(t['middle1']),int(t['middle2']))>=15,
       'no_packet':lambda t:t['large'] and not(t['packet1'] or t['packet2']),
       'no_mask':lambda t:t['large'] and not(t['mask1'] or t['mask2']),
       'no_review':lambda t:t['large'] and not(t['prior1']=='1' or t['prior2']=='1' or t['review1'] or t['review2']),
       'continuous':lambda t:t['large'] and t['role1']==t['role2']=='other',
       'reserve':lambda t:t['large'] and rr[t['first1']]['band']=='0',
       'other_pages':lambda t:t['large'] and t['scan1']!='29'}
    for lab,cond in groups.items():
        a=[t for t in out if cond(t)]
        def summarize(k):
            return {k:round(sum(t[k] for t in a),6),k+'_movable':sum(0<t[k]<1 for t in a),k+'_fixed':sum(t[k]==1 for t in a)}
        yield dict(mode=mode,sample=lab,questions=len(a),pages=len({t['scan1'] for t in a}),reverse=sum(t['reverse'] for t in a),
                   **summarize('loose'),**summarize('oneflank'),**summarize('intact'))
def context():
    cases=[t for m in ['book','px'] for t in table(HERE/(m+'-questions.tsv')) if t['reverse']=='1']
    keys={int(t['first'+i]) for t in cases for i in ['1','2']}
    ps=edition()
    out=[]
    for scan,rr in rows(ps).items():
        p=ps[scan-1]
        for r in rr:
            u=r.sites
            for i,t in enumerate(u):
                if t.ink not in keys:continue
                for a in u[max(0,i-13):i+18]:
                    out.append(dict(first=t.ink,scan=scan,row=r.n,seg=a.seg,ink=a.ink,assignment=full(a),box=' '.join(map(str,a.box)),mark=p['evidence'][a.idx][0]))
    write(HERE/'context.tsv',out)
    wider=[]
    for t in cases:
        frames=[]
        for i in ('1','2'):
            neighbours=[r for r in out if r['first']==int(t['first'+i])]
            l=next(j for j,r in enumerate(neighbours) if r['ink']==int(t['first'+i]))
            h=next(j for j,r in enumerate(neighbours) if r['ink']==int(t['last'+i]))
            frames.append(([r['assignment'] for r in neighbours[:l]][::-1],[r['assignment'] for r in neighbours[h+1:]]))
        def common(k):
            a,b=frames[0][k],frames[1][k]
            return next((i for i,(u,v) in enumerate(zip(a,b)) if u!=v or '?' in u),min(len(a),len(b)))
        wider.append(dict(mode=t['mode'],scan=t['scan1'],folio=t['folio1'],first1=t['first1'],first2=t['first2'],leftInRow=common(0),rightInRow=common(1)))
    write(HERE/'wider.tsv',wider)
    scans={t['scan1'] for t in cases}
    sources=[r for r in table(E/'fresh18/scans.tsv') if r['scan'] in scans]
    for r in sources:
        with open(r['local'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    write(HERE/'sources.tsv',sources)
if __name__=='__main__':
    write(HERE/'scores.tsv',[t for m,rr in data().items() for t in search(m,rr)])
    context()
