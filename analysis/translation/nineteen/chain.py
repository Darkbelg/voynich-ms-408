"""Test whether two names can be read without using a common descent twice."""
from transfer import *
L=('G5','G296','G75')
R=('G75','G3','G2','G87','G64','G75')
def main():
    pp=pages()
    h,_,_,_=data()
    full=herbal(pp,plants())
    for k in ['F042','F169']:
        p=next(r for r in rows(HERE/'drawings.tsv') if r['id']==k)
        ws=set(map(int,next(r for r in rows(HERE/'contexts.tsv') if r['context']==p['context'])['words'].split()))
        full[k]=select(pp[int(p['scan'])],lambda m:m.word in ws)
    first={k:next(l for l in ll if l[0].kind=='line') for k,ll in h.items() if any(l[0].kind=='line' for l in ll)}
    keep='H013 H020 H132 H047 H103 H059 H120 H009 H114 F042 H109 H129 H019 H057 F169 H061 H086 H119'.split()
    mapping=defaultdict(set)
    for k,ll in full.items():
        for l in ll:
            for m in l:mapping[m.word].add(k)
    W=L+R[1:]
    labels={'two':L+R,'one':W,'zero':L[:-1]+R[1:],'reverse':R+L,'longtwo':('G64',)+L+R,
            'longone':('G64',)+W,'longzero':('G64',)+L[:-1]+R[1:],'longreverse':R+('G64',)+L,
            'plantain':L,'long':('G64',)+L,'comfrey':R}
    for j in range(1,len(W)):
        for name,w in [('head',W[:j]),('tail',W[j:])]:
            if len(w)>=2:labels[name+str(j)]=w
    sizes=sorted(set(map(len,labels.values())))
    wanted=set(labels.values())
    records=[];neighbors=[];sites=[];edges=[];starters=[];score=[]
    for style in ('strict','tips','pooled'):
        seen=defaultdict(list)
        counts=defaultdict(Counter)
        origins=defaultdict(set)
        for scan,ll in pp.items():
            for ix,l in enumerate(ll):
                z=encode(l,style)
                for i in range(len(l)):
                    for n in sizes:
                        j=i+n
                        if j>len(l):break
                        q=z[i:j]
                        if q not in wanted:continue
                        u=l[i:j]
                        if not clean(u):continue
                        names=mapping[u[0].word]&mapping[u[-1].word]
                        modes=dict(index=whole(l,i,j,'index'),trial=whole(l,i,j,'trial'),window=1)
                        for m,b in modes.items():
                            if b:
                                counts[m,q][l[0].kind]+=1
                                origins[m,q].update(names)
                        if q in (L,R,('G64',)+L):seen[scan,ix,q].append((i,j,u,names,modes))
                        if n>=7 or q==W[3:] and (modes['index'] or names&set(keep)):
                            sites.append(dict(style=style,query=string(q),context=string(sorted(names)),kind=l[0].kind,**modes,
                                cuts=string(str(r+1) for r,x in enumerate(u) if x.after),trial_cuts=string(str(r+1) for r,x in enumerate(u) if x.trial!='none'),
                                prior=string(z[max(0,i-5):i]),next=string(z[j:j+5]),**location(u)))
                        if q==W:
                            for j1 in range(1,len(W)):
                                edges.append(dict(style=style,context=string(sorted(names)),cut=j1,ink=addr(u),index=int(u[j1-1].after),
                                     trial=u[j1-1].trial,left=string(z[i:i+j1]),right=string(z[i+j1:j])))
        for name,q in labels.items():
            for mode in ('index','trial','window'):
                s=origins[mode,q];c=counts[mode,q]
                records.append(dict(style=style,name=name,query=string(q),mode=mode,total=sum(c.values()),lines=c['line'],plants=len(h.keys()&s),
                                predicted=string(k for k in keep if k in s)))
        for (s,x,a),v in list(seen.items()):
            if a==R:continue
            for y in range(x-1,x+2):
                for ((i,j,u,hu,mu),(f,g,t,ht,mt)) in product(v,seen.get((s,y,R),[])):
                    overlap=max(0,min(j,g)-max(i,f)) if x==y else 0
                    neighbors.append(dict(style=style,scan=s,same=int(x==y),context=string(sorted(hu&ht)),query=string(a),
                      order='plantain_first' if (x,i)<(y,f) else 'comfrey_first',overlap=overlap,apart=(max(i,f)-min(j,g) if x==y else ''),
                      index=int(mu['index'] and mt['index']),trial=int(mu['trial'] and mt['trial']),
                      left=addr(u),right=addr(t),boxA=boxes(u),boxB=boxes(t),kindA=u[0].kind,kindB=t[0].kind))
        for mode in ('window','index','trial'):
            groups=defaultdict(set)
            for k,l in first.items():
                z=encode(l,style)
                for i in range(len(l)-7):
                    q=z[i:i+8]
                    u=l[i:i+8]
                    if not clean(u):continue
                    if mode=='index' and (not u[0].before or not u[-1].after):continue
                    if mode=='trial' and (i and l[i-1].trial=='none' or i+8<len(l) and u[-1].trial=='none'):continue
                    groups[q].add(k)
            paired=set()
            for q,v in sorted(groups.items()):
                if len(v)<2:continue
                paired.update(combinations(sorted(v),2))
                starters.append(dict(style=style,mode=mode,query=string(q),hits=len(v),herbs=string(sorted(v)),target=int(q==W)))
            score.append(dict(style=style,mode=mode,leaves=len(first),pairs=len(first)*(len(first)-1)//2,with_eight=len(paired),target=string(sorted(groups[W]))))
    for f,v in [('chain',records),('neighbors',neighbors),('chain-ink',sites),('cuts',edges),('first',starters),('first-controls',score)]:savefile(f,v)
if __name__=='__main__':main()
