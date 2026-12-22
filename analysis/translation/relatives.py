"""Indexed run comparisons beyond complete matches. Each line stands alone."""
from corpus import *
from pairs import compare
from functools import lru_cache

def entries(lines,strict):
    tab=defaultdict(lambda:defaultdict(dict))
    def add(rule,key,codes,mm):
        tab[rule][key].setdefault(codes,mm)
    count=0
    for line in lines:
        if not line or line[0].kind!='line': continue
        prev=None
        for mm in units([line]):
            count+=1
            if not all(m.certain for m in mm) or not(mm[0].before and mm[-1].after):
                prev=None
                continue
            q=seq(mm,strict)
            if count<=2 and len(q)>=3: add('introduction',q,q,mm)
            if len(q)>=4:
                add('prefix',q[:3],q,mm)
                add('ending',q[-3:],q,mm)
                add('full',q,q,mm)
                if len(q)>=5:
                    for j in range(len(q)):
                        cut=q[:j]+q[j+1:]
                        add('substitution',(j,cut),q,mm)
                        add('shorter',cut,q,mm)
            if prev:
                p=seq(prev,strict)
                if len(p)>=2 and len(q)>=2 and len(p)+len(q)>=6:
                    add('adjacent',(p,q),p+q,prev+mm)
                    if p!=q:add('flip',(q,p),p+q,prev+mm)
            prev=mm
    return tab

def matches(x,y):
    results=defaultdict(dict)
    for name,l,r in [('introduction','introduction','introduction'),('prefix','prefix','prefix'),
        ('ending','ending','ending'),('edit','substitution','substitution'),('edit','shorter','full'),
        ('edit','full','shorter'),('adjacent','adjacent','adjacent'),('reversed','adjacent','flip')]:
        for key in sorted(x[l].keys() & y[r].keys()):
            for a,left in x[l][key].items():
                for b,right in y[r][key].items():
                    if name in ('edit','prefix','ending') and a==b:continue
                    results[name][a,b]=left,right
    return results

def run(h,pp,dr):
    extra={}
    for k,s,i,j in [('F153+162',178,10,19),('F198',180,1,10),('F205',180,24,28),('V38',180,19,23)]:
        extra[k]=select(pp[s],lambda m:i<=m.seg<=j and m.kind=='line')
    extras=[('H010','F153+162'),('H089','F153+162'),('H121','F153+162'),
        ('F198','F205'),('H011','F198'),('H011','F205'),('H072','V38'),('H001','V38')]
    plan=list(compare(h,dr))+[(99,a,b,[]) for a,b in extras]
    output=[]; detail=[]; labels=[]
    for strict in (True,False):
        idx={k:entries(l,strict) for k,l in (h|extra).items()}
        @lru_cache(None)
        def totals(a,b):
            return {k:len(v) for k,v in matches(idx[a],idx[b]).items()}
        for i,a,b,ctrl in plan:
            tests=matches(idx[a],idx[b])
            for role in ('introduction','prefix','ending','edit','adjacent','reversed'):
                nn=len(tests[role])
                n=sum(totals(x,y).get(role,0)>=nn for x,y in ctrl)
                output.append(dict(a=a,b=b,comparison='repeat' if i<8 else 'family' if i==8 else 'mixed' if i==99 else 'other',
                    strict=int(strict),role=role,forms=nn,matched=len(ctrl),as_many=n if ctrl else '',
                    rank=(1+n)/(1+len(ctrl)) if ctrl else ''))
                for (aa,bb),(u,v) in sorted(tests[role].items()):
                    detail.append(dict(a=a,b=b,strict=int(strict),role=role,
                        left=' '.join(aa),right=' '.join(bb),ink_a=addr(u),ink_b=addr(v),
                        box_a=boxes(u),box_b=boxes(v),cuts_a=' '.join(str(j+1) for j,m in enumerate(u) if m.after),
                        cuts_b=' '.join(str(j+1) for j,m in enumerate(v) if m.after)))
        for k,r,lines in [('F133','H051',h['H051']),('F173','F150',extra['F153+162'])]:
            label=next(m for m in rows(HERE/'labels/register.tsv') if m['id']==k)
            mm=[m for ll in pp[int(label['scan'])] for m in ll if m.word in set(map(int,label['words'].split()))]
            q=seq(mm,strict)
            for role in ('exact','changed','missing','added','prefix','ending'):
                hits=[]
                for l in lines:
                    n=len(q)+{'missing':-1,'added':1}.get(role,0)
                    if role in ('prefix','ending'):n=len(q)-1
                    for j in range(len(l)-n+1):
                        z=l[j:j+n]
                        if not all(m.certain for m in z):continue
                        t=seq(z,strict)
                        if (role=='exact' and q==t or role=='changed' and sum(a!=b for a,b in zip(q,t))==1
                            or role=='added' and any(t[:a]+t[a+1:]==q for a in range(n))
                            or role=='missing' and any(q[:a]+q[a+1:]==t for a in range(len(q)))
                            or role=='prefix' and t==q[:-1] or role=='ending' and t==q[1:]):
                            hits.append(z)
                labels.append(dict(label=k,target=r,strict=int(strict),mode=role,codes=' '.join(q),hits=len(hits),
                    bounded=sum(m[0].before and m[-1].after for m in hits),ink=' / '.join(map(addr,hits))))
        for a,b in extras:
            for q in sorted(idx[a]['full'].keys() & idx[b]['full'].keys()):
                labels.append(dict(label=a,target=b,strict=int(strict),mode='whole',codes=' '.join(q),
                    hits=1,bounded=1,ink=' / '.join(addr(idx[k]['full'][q][q]) for k in (a,b))))
    save('relatives.tsv',output)
    save('relative-examples.tsv',detail)
    save('ingredients.tsv',labels)
if __name__=='__main__':
    dr=plants()
    pp=pages()
    run(herbal(pp,dr),pp,dr)
