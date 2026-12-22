from .base import *
from itertools import product
from math import sqrt

def parts(items,fn):
    d=defaultdict(list)
    for t in items:d[fn(t)].append(t)
    return d.items()
def pool(t):
    return {'7':'strips','0':'reserve'}.get(t['panel'],'development')
def read(t):
    a=t['answer']=='1'
    def credit(f):return (1+(1 if a else -1)*int(t[f]))/2
    return credit('independent'),credit('pair')
def tidy(z):
    return {k:round(v,5) if isinstance(v,float) else v for k,v in z.items()}
def cuts():
    scores=[]
    data=list(table(OUT/'cuts.tsv'))
    for (cut,p),z in parts(data,lambda t:(t['cut'],pool(t))):
        for name,gg in [('all',z),('both',[t for t in z if t['both']=='1']),('attested',[t for t in z if t['known']!='0']),('neither',[t for t in z if t['known']=='0']),*parts(z,lambda t:t['position'])]:
            if not gg:continue
            u,v=zip(*(read(t) for t in gg))
            wins=sum(i>j for i,j in zip(u,v))
            losses=sum(i<j for i,j in zip(u,v))
            scans=[mean(i-j for i,j in map(read,g)) for _,g in parts(gg,lambda t:t['scan'])]
            scores.append(tidy(dict(cut=cut,panel=p,subset=name,n=len(gg),scans=len(scans),after=sum(t['answer']=='1' for t in gg),full=sum(u),pair=sum(v),fullrate=mean(u),pairrate=mean(v),wins=wins,losses=losses,gain=mean(scans),up=sum(x>0 for x in scans),down=sum(x<0 for x in scans))))
    write(OUT/'cut-scores.tsv',scores)

def masks():
    data=list(table(OUT/'answers.tsv'))
    old={(t['first'],t['last']) for t in table(HERE/'unused16/masks.tsv')}
    strips=[]
    for t in data:
        if t['panel']!='7':continue
        a,b=(t['first'],t['left']) if t['target']=='L' else (t['right'],t['last'])
        strips.append(dict(from_ink=a,to_ink=b,old=int((a,b) in old),**t))
    if strips:write(OUT/'strips.tsv',strips)
    scores=[]
    for p,z in parts(data,pool):
        for direction,g in [('both',z),*parts(z,lambda t:t['target'])]:
            # One per row from first eligible question in reading order, independent of answers.
            once=[q[0] for _,q in parts(g,lambda t:(t['scan'],t['row']))]
            for subset,h in [('all',g),('first',once),('both',[t for t in g if t['both']=='1']),('equal',[t for t in g if int(t['shared'])>=2]),('ends',[t for t in g if int(t['ends_n'])>=2]),('ends_both',[t for t in g if t['ends_both']=='1'])]:
                if not h:continue
                prefix='ends_' if subset.startswith('ends') else ''
                sums={k:sum(float(t[prefix+k]) for t in h) for k in ['apart','together','freq','neighbours','joint','links','oracle']}
                diff=[mean(float(t[prefix+'links'])-float(t[prefix+'freq']) for t in v) for _,v in parts(h,lambda t:t['scan'])]
                scores.append(tidy(dict(panel=p,method=direction,subset=subset,n=len(h),scans=len(diff),available=sum(int(t['available']) for t in h),**sums,gain=mean(diff),up=sum(x>0 for x in diff),down=sum(x<0 for x in diff))))
    write(OUT/'mask-scores.tsv',scores)

def readings():
    by={t['ink']:t for t in table(OUT/'observations.tsv') if int(t['scan']) in NEW}
    out=[]
    for t in table(OUT/'predicted.tsv'):
        r=by[t['ink']]
        assert r['use1']==r['use2']=='1'
        a,b=r['gap1'],r['gap2']
        dx=[float(r['px'+j]) for j in ('1','2') if r['px'+j]!='?']
        out.append(dict(**t,area=r['area'],one=a,two=b,lo=min(dx) if dx else '',hi=max(dx) if dx else '',consensus=a if a==b else '',grade=r['grade'],form=r['book']))
    write(OUT/'visual.tsv',out)
    scores=[]
    for p,z in [('all',out),*parts(out,lambda t:t['scan'])]:
        for sample,h in [('four',[t for t in z if t['four']]),('known',[t for t in z if t['pair']]),('all',z)]:
            methods={'book':lambda t:int(t['trial']=='space'),'boxes':lambda t:int(int(t['px'])>=15)}
            if sample!='all':methods.update(pair=lambda t:float(t['pair']),whole=lambda t:float(t['whole']))
            if sample=='four':methods.update(four=lambda t:float(t['four']))
            for view in ('consensus','one','two'):
                a=[t for t in h if t[view]=='clear']
                b=[t for t in h if t[view]=='close']
                for method,fn in methods.items():
                    def call(t):return .5+sign(fn(t)-.5)*.5
                    hits=sum(map(call,a))
                    false=sum(map(call,b))
                    rank=[.5+sign(fn(t)-fn(u))*.5 for t,u in product(a,b) if t['segment']==u['segment']]
                    scores.append(tidy(dict(scan=p,sample=sample,view=view,method=method,clear=len(a),close=len(b),hit=hits,false=false,correct=hits+len(b)-false,balanced=(hits/len(a)+1-false/len(b))/2,n_pairs=len(rank),rank=mean(rank))))
    write(OUT/'visual-scores.tsv',scores)
if __name__=='__main__':cuts();masks();readings()
