from ear import *
def count(pp):
    tab=[];counts=[];close=[]
    for mode in ('index','trial'):
        acc=Counter()
        for s,ll in pp.items():
            prior=[];last=None
            for l in ll:
                if not l or l[0].kind!='line':
                    prior=[];last=None;continue
                if last!=l[0].line-1:prior=[]
                last=l[0].line
                z=word(l)
                starts=span(z,milk)
                occ=[]
                groups=list(units([l],mode))
                head={id(g[0]):i for i,g in enumerate(groups)}
                tail={id(g[-1]):i for i,g in enumerate(groups)}
                ix={id(m):i for i,g in enumerate(groups) for m in g}
                for i in starts:
                    a=l[i:i+3]
                    if clean(a):
                        occ.append((a,ix[id(a[-1])],len(groups),id(a[0]) in head and id(a[-1]) in tail and ix[id(a[0])]==ix[id(a[-1])]))
                for i,a in enumerate(l):
                    if a.base!='G13' or not a.certain:continue
                    if s==93 and mode=='index':close.append(dict(after=string(word(l[i+1:i+4])),**location([a])))
                    if i==len(l)-1 or l[i+1].base!='G75' or not l[i+1].certain:continue
                    b=l[i+1];p=ix[id(a)]
                    cut=id(a) in head and id(b) in head
                    if a.strict=='G13.1':
                        acc['all']+=1
                        if cut:acc['whole']+=1
                    for before,series in [(1,prior),(0,occ)]:
                        for m,j,n,full in series:
                            if not before and m[-1].ink in [w.ink for w in l[i:]]:continue
                            tab.append(dict(mode=mode,slants=a.strict,prev=before,first_whole=int(full),second_whole=int(cut),gap=before*n+p-j-1,first=addr(m),first_box=boxes(m),first_run=string(word(groups[p])),second_run=string(word(groups[ix[id(b)]])),**location([a,b])))
                prior=occ
        counts.append(dict(mode=mode,**acc))
    put('order',tab);put('lengths',counts);put('houseleek',close)
if __name__=='__main__':count(pages())
