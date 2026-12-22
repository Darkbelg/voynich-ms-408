from corpus import *
import search
from labels import assigned
R=D/'results'
W19='G87 G54 G5 G296 G64 G75 G1 G87 G3a G296 G64 G75 G1 G87 G3a G296 G296 G64 G75'
more=[dict(id='W19',query=W19),dict(id='W19R',query=' '.join(W19.split()[:6]+W19.split()[12:]+W19.split()[6:12]))]
def main():
    rr=load(True)
    fixed=search.queries
    search.queries=more
    search.out=R/'water'
    search.out.mkdir(exist_ok=True)
    search.summary(rr)
    search.queries=fixed
    print(len(rr),sum(len(r.m) for r in rr),Counter(r.k for r in rr),len(set(r.s for r in rr)),sum(len(r.groups) for r in rr),sum(r.base.count('?') for r in rr))
    xs=read(R/'examples.tsv')+read(R/'water/examples.tsv')
    clear=[x for x in xs if x['status'] in ('exact','open-query') and x['tentative']=='0' and ',' not in x['strict_diff']]
    contexts=[];stars=[];rootscores=[];entries=[];tandem=[]
    for sample in ['fit','holdout']:
        z=[r for r in rr if (r.s in HOLD)==(sample=='holdout')]
        g=defaultdict(list)
        for x in clear:
            if x['sample']==sample:g[x['id'],x['domain']].append(x)
        for d in sorted(set(r.d for r in rr)):
            u=[r for r in z if r.d==d]
            if not u:continue
            for q in fixed+more:
                a=g[q['id'],d]
                contexts.append(dict(id=q['id'],sample=sample,domain=d,positions=sum(len(r.m) for r in u),rows=len(u),hits=len(a),pages=len(set(x['scan'] for x in a)),trial=sum(x['trial']=='1' for x in a),group=sum(bool(x['group']) for x in a),labels=sum(r.k=='label' for r in u),label_hits=sum(x['kind']=='label' and x['entire']=='1' for x in a),rings=sum(x['kind']=='ring' for x in a),line_initial=sum(x['offset']=='0' and x['kind']=='line' for x in a)))
        seq={q['id']:tuple(q['query'].split()) for q in fixed}
        for key in ['TK','TP','TF','CF']:
            t=seq[key]
            for cat in ['star','plain','top','herbal-top','herbal-other','ingredient']:
                p=[r for r in z if r.k=='line' and cat==(('top' if r.n==1 else ('star' if r.star else 'plain')) if r.d=='stars' else ('herbal-top' if r.n==1 else 'herbal-other') if r.d=='herbal' else r.d)]
                starts=[r for r in p if r.strict[:len(t)]==t and ok(r,0,len(t))]
                inside=sum(1 for r in p for j in range(1,len(r.m)-len(t)+1) if r.strict[j:j+len(t)]==t and ok(r,j,j+len(t)))
                stars.append(dict(id=key,sample=sample,type=cat,lines=len(p),hits=len(starts),pages=len(set(r.s for r in starts)),page_ids=','.join(map(str,sorted(set(r.s for r in starts)))),trial_start=sum((0,len(t)) in r.trial for r in starts),internal=inside))
                if key=='TK':
                    for r in p:entries.append(dict(type=cat,**r.at(0,1)))
        cls={r['id']:r['class'] for r in read(D/'classes.tsv')}
        lab=[x for x in assigned(z) if x['assigned']=='close' and '?' not in x['actual'] and not x['tentative']]
        cnt=Counter(cls[x['object']] for x in lab)
        for key in ['RT','RU','RL']:
            t=seq[key]
            for pooled in [0,1]:
                alg=lambda x:tuple(map(norm,x)) if pooled else tuple(x)
                good=[x for x in lab if any(alg(x['actual'].split()[j:j+len(t)])==alg(t) for j in range(len(x['actual'].split())-len(t)+1))]
                rootscores.append(dict(id=key,sample=sample,fold=pooled,roots=cnt['root'],other=len(lab)-cnt['root'],on_root=sum(cls[x['object']]=='root' for x in good),on_other=sum(cls[x['object']]!='root' for x in good),objects=' '.join(x['object'] for x in good)))
        for key in ['UN','WA']:
            t=seq[key]
            n=len(t)
            for r in z:
                for j in range(len(r.m)-2*n+1):
                    if r.strict[j:j+n*2]==t*2 and ok(r,j,j+2*n):
                        tandem.append(dict(id=key,both_trial=int((j,j+n) in r.trial and (j+n,j+2*n) in r.trial),**r.at(j,j+2*n)))
    for name,l in [('contexts',contexts),('stars',stars),('roots',rootscores),('entries',entries),('tandem',tandem)]:table(R/(name+'.tsv'),l)
    from math import comb
    for sample in ['fit','holdout']:
        e=[x for x in entries if x['type'] in ['star','plain'] and x['sample']==sample]
        dist=[1.0]
        for s in sorted(set(x['scan'] for x in e)):
            b=[x for x in e if x['scan']==s]
            N=len(b);K=sum(x['type']=='star' for x in b);n=sum(x['actual']=='G7b' and x['tentative']==0 for x in b)
            new=[0.]*(len(dist)+n)
            for i in range(n+1):
                for j,pr in enumerate(dist):new[i+j]+=pr*(comb(K,i)*comb(N-K,n-i)/comb(N,n))
            dist=new
        obs=sum(x['actual']=='G7b' and x['tentative']==0 and x['type']=='star' for x in e)
        print(sample,obs,'page-conditioned expected',sum(i*p for i,p in enumerate(dist)),'tail',sum(dist[obs:]))
if __name__=='__main__':main()
