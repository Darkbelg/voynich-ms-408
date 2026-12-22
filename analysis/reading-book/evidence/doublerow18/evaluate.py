"""Automatic left-edge check against predictions saved before new visual reports."""
from .select import O,table,write,ROOT
from hashlib import sha256
from collections import Counter
import re
def run():
    assert sha256((O/'forecasts.tsv').read_bytes()).hexdigest()=='5bb9c124d7d0e2d332782ca6f519a2abd91255bc893cb98cdf1c2974de271ddf'
    calls={t['ink']:t for t in table(O/'forecasts.tsv') if t['form']=='?' and t['mode']=='book'}
    old={t['ink']:t for t in table(ROOT/'analysis/parallel/review/open.tsv')}
    obs=list(table(O/'observations.tsv'))
    out=[]
    models=('local','cut','fourth','same','inside','size','joint')
    for j in range(2,len(obs),5):
        t=obs[j]
        assert t['book']=='?'
        a=calls.pop(t['ink'])
        x=int(t['box'].split()[0])
        earlier=old[t['ink']]
        r=dict(area=t['area'],scan=t['scan'],row=t['row'],ink=t['ink'],box=t['box'],split=a['split'],case=a['case'],earlier=earlier['note'],condition=earlier['condition'])
        for k in ('1','2'):
            for z in ('reading','x'):
                r[z+k]=t[z+k]
            for offset,p in [(-1,'before'),(0,'after')]:
                for f in ('gap','px'):r[p+'_'+f+k]=obs[j+offset][f+k] if obs[j+offset]['use'+k]=='1' else ''
        u,v=[r['reading'+k] for k in ('1','2')]
        a1,b1=u.strip('[]'),v.strip('[]')
        stem=lambda s:re.sub('([0-9])[abu]$',r'\1',s)
        clear=bool(re.fullmatch(r'G\d+[abu]?',a1)) and all(abs(x-int(r['x'+k] or -999))<=12 for k in ('1','2'))
        r['state']='unseated' if not clear else 'firm' if u==v==a1 and not u.endswith('u') else 'suggested' if a1==b1 else 'variant' if stem(a1)==stem(b1) else 'different'
        for k in models:
            r[k]=a[k+'guess']
            r[k+'_agree']=int(a1==r[k]) if r['state'] in ('firm','suggested') else ''
            r[k+'_stem']=int(stem(a1)==stem(r[k])) if r['state'] in ('firm','suggested','variant') else ''
        out.append(r)
    assert len(out)==27 and not calls
    write(O/'reading-check.tsv',out)
    print(Counter(t['state'] for t in out))
    for labels,key in [(('firm',),'agree'),(('firm','suggested'),'agree'),(('firm','suggested','variant'),'stem')]:
        u=[t for t in out if t['state'] in labels]
        print(labels,key,len(u),{k:sum(t[k+'_'+key] for t in u) for k in models})
if __name__=='__main__':run()
