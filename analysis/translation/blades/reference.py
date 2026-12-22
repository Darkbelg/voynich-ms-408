"""Post-selection sensitivity. Ordinary four-position groups are not independent."""
from ear import *
def ordered(ll,mode):
    pairs=defaultdict(list)
    segments=[]
    for l in ll:
        for i,u in enumerate(units([l],mode)):
            segments.append((u,stretch(u) if clean(u) else ()))
    for i,(u,a) in enumerate(segments):
        if len(a)<3:continue
        for j in range(i+1,min(i+18,len(segments))):
            v,b=segments[j]
            if v[0].line>u[0].line+1:break
            if len(b)<3 or a==b:continue
            if j+1<len(segments) and segments[j+1][0][0].line==v[0].line and segments[j+1][1]:
                head=segments[j+1][1][0]
            else:head=''
            pairs[a,b].append((j-i-1,head,u,v))
    return pairs
def run(pp):
    dr,refs,texts=landmarks(pp)
    hist=sorted(k for k in texts if k.startswith('H') and k not in ('H050','H078','H082','H087','H120'))
    pharm=sorted(k for k in texts if '/' in k)
    sample=[];cluster=[];total=[]
    for mode in ('index','trial'):
        left={k:ordered(texts[k],mode) for k in hist}
        right={k:ordered(texts[k],mode) for k in pharm}
        for a,b in product(hist,pharm):
            if texts[a][0][0].scan==texts[b][0][0].scan:continue
            x,y=left[a],right[b]
            seen=Counter()
            for pair in sorted(x.keys()&y.keys()):
                for (i,p,c,d),(j,q,e,f) in product(x[pair],y[pair]):
                    if i>10 or not 1<=j-i<=6:continue
                    seen['additional']+=1
                    if p and p==q:
                        seen['head']+=1
                        if j-i==5:seen['five']+=1
                        if i==4 and j==9:seen['same']+=1
                        if pair==(milk,('G57','G8','G9')) and p=='G75':seen['target']+=1
                        cluster.append(dict(mode=mode,a=a,b=b,gap_a=i,gap_b=j,after=p,anchor1=string(pair[0]),anchor2=string(pair[1]),
                                 first=addr(c),last=addr(d),first2=addr(e),last2=addr(f)))
            sample.append(dict(mode=mode,a=a,b=b,**{k:seen[k] for k in ('additional','head','five','same','target')}))
        for kind,g in [('all',[r for r in sample if r['mode']==mode]),('daisy',[r for r in sample if r['mode']==mode and r['a']=='H119']),
                       ('cowslip',[r for r in sample if r['mode']==mode and r['b']=='178/2'])]:
            total.append(dict(mode=mode,kind=kind,trials=len(g),**{k:sum(r[k]>0 for r in g) for k in ('additional','head','five','same','target')}))
    put('reference',sample);put('reference-ink',cluster);put('reference-count',total)
if __name__=='__main__':run(pages())
