"""Independent witnesses drop the fern. Does the proposed pair recur without it?"""
from powder import *
def main():
    pp=pages()
    h=sample(pp)
    ss=defaultdict(list)
    for r in rows(HERE.parent/'sentences/intervals.tsv'):
        if r['rule']=='excess':
            s=int(r['scan'])
            ss[s,r['start']]=[l for l in pp[s] if l[0].kind=='line' and int(r['start'])<=l[0].line<=int(r['end'])]
    runs={m.ink:u for ll in pp.values() for u in units(ll) for m in u}
    cyp=seq(runs[178113001]+runs[178113004])
    names={'fern':seq(runs[178012005]),'extra':tuple('G87 G3 G296 G296 G87 G63'.split()),
           'wormwood':seq(runs[172013009]),'loop':('G87','G3b','G13.2'),'short':('G87','G3a','G13.1'),
           'loose':('G87','G3a','G296','G8','G8','G9'),'cypress':cyp,'cy1':cyp[:3],'cy2':cyp[3:],
           'plantain':L,'long':('G64',)+L,'vervain':('G87','G7a','G2','G87','G54'),
           'strawberry':seq(runs[179105001]),'ivy':tuple('G64 G57 G8 G63 G2 G87 G64 G75'.split())}
    for n in range(5):names['cup'+str(n)]=('G2',)+('G296',)*n+('G64','G75')
    names['free']=('G87','G3a')+names['fern'][2:]
    names['freeExtra']=('G87','G3a')+names['extra'][2:]
    assert names['cup2']==seq(runs[196042021]) and names['wormwood']==seq(runs[196042026])
    freq=[];hits=[];totals=[];orders=[];twins=[];counts=[];double=[];cases=[]
    extended={k:('H' if k.startswith('H') else 'F') for k in h}
    for mode in ('index','trial'):
        for style in ('strict','tips','pooled'):
            meta=dict(mode=mode,style=style)
            def fix(w):
                return tuple('G3' if style!='strict' and c in ('G3a','G3b','G3u') else
                    'G13' if style=='pooled' and c.startswith('G13.') else
                    'G7' if style=='pooled' and c.startswith('G7') and c!='G75' and c!='G799' else c for c in w)
            tags={k:fix(w) for k,w in names.items()}
            pool=set(tags.values())
            vocab=defaultdict(set)
            for k,ll in h.items():
                for u in units(ll,mode):
                    if clean(u):vocab[encode(u,style)].add(k)
            tally=Counter();pairs1=Counter();matrix=Counter()
            grouped=defaultdict(list)
            for k in ['cup'+str(n) for n in range(5)]+['plantain','long']:grouped[tags[k]].append(k)
            variants=defaultdict(list)
            for k in ['wormwood','loop','short','loose']:variants[tags[k]].append(k)
            def scan(ll,cross=False):
                us=list(units(ll,mode))
                z=[encode(u,style) if clean(u) else () for u in us]
                def g(i):return z[i] if 0<=i<len(z) else ()
                for i,w in enumerate(z):
                    if not w:continue
                    if not cross:
                        tally[w]+=1
                        if style=='strict' and g(i+1) and len(w)==len(g(i+1)) and sum(m.base=='G3' for m in us[i])==1:
                            b=g(i+1);j=next(ii for ii,m in enumerate(us[i]) if m.base=='G3')
                            if w[:j]+w[j+1:]==b[:j]+b[j+1:] and us[i+1][j].base=='G3' and len(w)>=2:
                                target=int(fix(w[:j]+('G3a',)+w[j+1:])==names['wormwood'])
                                matrix[target,w[j],b[j]]+=1
                                twins.append(dict(mode=mode,target=target,one=w[j],two=b[j],**location(us[i]+us[i+1])))
                        if w==tags['cup1'] and g(i+1)==w:
                            double.append(dict(**meta,before=string(g(i-1)),after=string(g(i+2)),**location(us[i]+us[i+1])))
                    if w not in grouped:continue
                    for off in (-2,-1,1,2):
                        if g(i+off) not in variants:continue
                        j=i+off;lo=min(i,j);hi=max(i,j)
                        if (us[lo][0].line!=us[hi][0].line)!=cross:continue
                        if not all(z[lo:hi+1]):continue
                        left=z[max(0,lo-6):lo];right=z[hi+1:hi+7]
                        def nearby(terms):return string(k for k in ['fern','extra','cypress','cy1','cy2','plantain','long','vervain','strawberry'] if tags[k] in terms)
                        for a,b in product(grouped[w],variants[z[j]]):
                            pairs1[a,b,off]+=1
                            hits.append(dict(**meta,mint=a,last=b,offset=off,cross=int(cross),before=nearby(left),after=nearby(right),
                               prior=' | '.join(map(string,left)),following=' | '.join(map(string,right)),
                               same_left=int(bool(g(lo-1)) and g(lo-1)==g(hi-1)),same_right=int(bool(g(hi+1)) and g(lo+1)==g(hi+1)),
                               **location(sum(us[lo:hi+1],[]))))
            window=Counter()
            for s,ll in pp.items():
                for l in ll:
                    scan([l])
                    if mode!='index':continue
                    z=encode(l,style)
                    for i,v in enumerate(z):
                        for n in (3,4,5,6,7,8,9,10):
                            w=z[i:i+n]
                            if len(w)!=n:break
                            if w in pool and clean(l[i:i+n]):window[w]+=1
                        for q in (tags['wormwood'],tags['short'],tags['loose']):
                            for key in ('cup1','cup2','cup3'):
                                if v not in (q[0],tags[key][0]):continue
                                for x in (tags[key]+q,q+tags[key]):
                                    if z[i:i+len(x)]==x and clean(l[i:i+len(x)]):
                                        cases.append(dict(style=style,query=key,sequence=string(x),**location(l[i:i+len(x)])))
            for ll in ss.values():scan(ll,True)
            for k,w in tags.items():
                v=vocab[w]
                freq.append(dict(**meta,name=k,query=string(w),count=tally[w],windows=window[w] if mode=='index' else '',
                   herbs=sum(extended[p]=='H' for p in v),panels=sum(extended[p]=='F' for p in v),targets=string(p for p in (A,B,C) if p in v),places=string(sorted(v))))
            for a,b in product([*['cup'+str(n) for n in range(5)],'plantain','long'],['wormwood','loop','short','loose']):
                totals.append(dict(**meta,mint=a,last=b,forward=pairs1[a,b,1],reverse=pairs1[a,b,-1],
                    with_link=pairs1[a,b,2],reverse_link=pairs1[a,b,-2]))
            if style=='strict':
                for (target,x,y),v in sorted(matrix.items()):counts.append(dict(mode=mode,target=target,left=x,right=y,n=v))
    for k,t in [('doses',hits),('dose-counts',totals),('dose-words',freq),('twins',twins),('same-tips',counts),('twice',double),('unbroken',cases)]:savefile(k,t)
if __name__=='__main__':main()
