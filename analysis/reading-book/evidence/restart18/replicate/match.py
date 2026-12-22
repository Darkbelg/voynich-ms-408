"""Cross-check independently extracted records, and second implementation."""
from verify import *
def key(r):return r['mode'],r['scan'],r['first']
def load(f,fn=key):
    data=list(table(f))
    d={fn(r):r for r in data}
    assert len(d)==len(data)
    return d
def extraction():
    records=load(OUT/'extracted.tsv')
    matched=0
    for mode in ('book','px'):
        for t in table(OUT.parent/f'{mode}.tsv'):
            row=records.pop(key(t))
            for k,v in row.items():
                target=(t['gaps']+' '+t['end'] if k=='gaps' else t[dict(mark='before',prior='prev',middle='cut').get(k,k)])
                assert v==target,(k,v,target,row)
            matched+=1
    assert not records
    print(matched,'records agree')
if __name__=='__main__':extraction()
def compare():
    questions=load(OUT.parent/'questions.tsv')
    outcomes=load(OUT/'scores.tsv',lambda r:(key(r),r['supply']))
    cuts=load(OUT/'cuts.tsv')
    support=load(OUT/'options.tsv',lambda r:(r['mode'],r['first']))
    assert len(questions)==len(cuts)==len(support)==len(outcomes)//2
    checks=Counter()
    for k,t in questions.items():
        cp=cuts.pop(k)
        opt=support[t['mode'],t['first']]
        for task in TASKS+['gap','size']:
            field={'gap':'max','size':'len'}.get(task,task)
            assert abs(float(cp[field+'_hit'])-float(t[task+'_cut']))<1e-12,(k,task)
            if task in TASKS:
                assert cp[task+'_coverage']==str(int(bool(t[task+'_at']))),(k,task)
                assert t[task+'_supported']==opt['listed']
            if t[task+'_at']:assert cp[field+'_at']==t[task+'_at'],(k,task)
            checks['cuts']+=1
        for supplied in ('0','1'):
            z=outcomes.pop((k,supplied))
            for method in TASKS:
                for role in ('A','B','AB'):
                    name=method+role
                    column=('h_' if supplied=='1' else '')+name
                    assert z[name]==t[column] or float(z[name])==float(t[column]),(k,column)
                    a,b=z[name+'log'],t[column+'log']
                    assert a==b or (a and b and abs(float(a)-float(b))<1e-10),(k,column,a,b)
                    checks['hit']+=1
                    checks['possible_log']+=1
                    checks['finite_log']+=bool(a)
    assert not cuts and not outcomes
    print(len(questions),'targets agree',dict(checks))
if __name__=='__main__':compare()
def compare_winners():
    """Compare every winner set with a direct calculation of integer masses."""
    data=list(table(OUT/'extracted.tsv'))
    tests=list(table(OUT.parent/'questions.tsv'))
    checks=0
    for mode in ('book','px'):
        for band in map(str,range(7)):
            counts=defaultdict(Counter)
            for t in data:
                if t['mode']!=mode or t['band'] in ('0',band):continue
                for field,side in [('A','left'),('B','right')]:
                    k=field,len(t[field].split())
                    for cat in ('freq',t[side],t['role']):
                        counts[k,cat][t[field]]+=1
            @lru_cache(None)
            def best(k,side,task):
                f=counts[k,'freq'];x=counts[k,side];r=counts[k,task]
                m=f.total()
                top={};winners=defaultdict(list)
                for w,v in f.items():
                    a=x[w]*m+20*v
                    num=v if task=='freq' else a if task=='flank' else 20*a+r[w]*m*(x.total()+20)
                    for head in ('',w.split()[0]):
                        if num>top.get(head,0):winners[head]=[];top[head]=num
                        if top[head]==num:winners[head].append(w)
                return {h:'|'.join(sorted(z)) for h,z in winners.items()}
            for t in tests:
                if t['mode']!=mode or t['band']!=band:continue
                for task in TASKS:
                    for part,side in [('A','left'),('B','right')]:
                        m=best((part,len(t[part].split())),t[side],task)
                        for head in ('',t[part].split()[0]):
                            col=('h_' if head else '')+task+part+'guess'
                            assert m.get(head,'')==t[col],(key(t),col)
                            checks+=1
    print(checks,'winner sets agree')
if __name__=='__main__':compare_winners()
