from common import *
from dataclasses import replace
R='G87 G7a G2 G87 G54'.split()
Z2=('G64','G75')
DASH=121096005
def fix(m):
    return replace(m,base='G54',strict='G54') if m.ink==DASH else m
def windows(x):
    pp=pages()
    for lines in pp.values():
        for l in lines:
            if x and l[0].ink==121096001:l=list(map(fix,l))
            yield l
def whole(l,i,j,mode):
    cut=lambda r: (l[r].after if mode=='index' else l[r].trial!='none')
    return int((not i or cut(i-1)) and (j==len(l) or cut(j-1)) and not any(cut(r) for r in range(i,j-1)))
def prefix(u):
    return ' '.join(seq(u))
def main():
    hits=[];results=[];controls=[];reversals=[]
    pp=pages()
    for x,strict in product([0,1],[1,0]):
        w=tuple(R if strict else [v.rstrip('a') for v in R])
        meta=dict(alternative=x,strict=strict)
        counts=Counter()
        ents={k:(Counter(),defaultdict(list),defaultdict(list)) for k in ('index','trial')}
        for ll in pp.values():
            for l in ll:
                if x and l[0].ink==121096001:l=list(map(fix,l))
                text=seq(l,strict)
                for i in range(len(text)-4):
                    if text[i:i+5]!=w:continue
                    u=l[i:i+5]
                    prev=text[max(0,i-2):i];nxt=text[i+5:i+7]
                    a=i-2 if prev==Z2 else i
                    b=i+7 if nxt==Z2 else i+5
                    hit=dict(**meta,kind=u[0].kind,**location(u),before=prefix(l[max(i-6,0):i]),after=prefix(l[i+5:i+11]),
                             left=int(prev==Z2),right=int(nxt==Z2),context=addr(l[a:b]))
                    if clean(u):
                        counts['all']+=1
                        counts['before']+=int(prev==Z2 and clean(l[a:i]))
                        counts['after']+=int(nxt==Z2 and clean(l[i+5:b]))
                    for mode in ents:
                        good=whole(l,i,i+5,mode)
                        hit[mode]=good
                        if clean(u):counts[mode]+=good
                    hits.append(hit)
                for mode,(c,before,after) in ents.items():
                    us=list(units([l],mode))
                    words=[seq(t,strict) if clean(t) else () for t in us]
                    c.update(t for t in words if t)
                    for j,(a,b) in enumerate(zip(words,words[1:])):
                        if len(a)==2 and len(b)>=5:before[a,b].append(us[j]+us[j+1])
                        if len(a)>=5 and len(b)==2:after[b,a].append(us[j]+us[j+1])
        for mode,(c,before,after) in ents.items():
            first=set(before);last=set(after)
            for a,b in sorted(first&last):
                for which,ls in [('before',before[a,b]),('after',after[a,b])]:
                    for u in ls:reversals.append(dict(**meta,unit=mode,short=string(a),long=string(b),
                        n_short=c[a],n_long=c[b],direction=which,**location(u)))
            near=lambda a,b: c[b]/2<=c[a]<=2*c[b]
            for f in ('all','short','long','both','fixed_short','target'):
                def keep(a,b):
                    return dict(all=True,short=near(a,Z2),long=near(b,w),both=near(a,Z2) and near(b,w),
                                fixed_short=a==Z2,target=a==Z2 and b==w)[f]
                controls.append(dict(**meta,unit=mode,filter=f,n_short=c[Z2],n_long=c[w],
                      before=sum(keep(a,b) for a,b in first),after=sum(keep(a,b) for a,b in last),
                      exchanged=sum(keep(a,b) for a,b in first&last)))
        results.append(dict(**meta,**{k:counts[k] for k in ('all','before','after','index','trial')}))
    for f,items in [('orders',hits),('orders-summary',results),('order-controls',controls),('exchanges',reversals)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()
