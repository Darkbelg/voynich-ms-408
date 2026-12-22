from .predict import *
from itertools import product
def main():
    data=list(table(OUT/'questions.tsv'))
    result=[]
    for mode,hold,role,subset in product(('book','px'),('reserve','development'),('stop','turn','join'),('all','space','none','long')):
        g=[t for t in data if t['mode']==mode and t['role']==role and (t['band']=='0')==(hold=='reserve') and (subset=='all' or subset==t['before'] or (subset=='long' and min(int(t['n']),int(t['m']))>1))]
        if not g:continue
        for model in MODELS:
            z=dict(mode=mode,split=hold,role=role,subset=subset,model=model,n=len(g))
            def total(key):return round(sum(float(t[key]) for t in g),5)
            for head in ('','h_'):
                for side in ('A','B','AB'):
                    key=head+model+side
                    logs=[float(t[key+'log']) for t in g if t[key+'log']]
                    z[head+side]=total(key)
                    z[head+side+'_covered']=len(logs)
                    z[head+side+'_bits']=round(mean(logs),5) if logs else ''
            z.update(cut=total(model+'_cut'),widest=total('gap_cut'),lengths=total('size_cut'))
            result.append(z)
    write(OUT/'results.tsv',result)
    judged=[]
    for t in table(OUT/'family.tsv'):
        if not t['question']:continue
        v=dict(ink=t['question'],predicted=t['predicted'],cut=t['cut'],before=t['decision'])
        obs=[a for a in table(OUT/'observations.tsv') if a['area'].startswith('wheat') and a['ink'] in t['inks'].split()]
        assert len(obs)==5
        for i in '12':
            v['label'+i]=next(a['reading'+i] for a in obs if a['ink']==t['question'])
            assert all(a['use'+i]=='1' for a in obs[:-1])
            gaps=[int(a['px'+i]) for a in obs[:-1]]
            v['gaps'+i]=text(list(map(str,gaps)))
            k=t['inks'].split().index(t['cut'])
            v['lead'+i]=gaps[k]-max(gaps[:k]+gaps[k+1:])
        v['firm']=int(v['label1']==v['label2']==v['predicted'])
        v['tentative']=int(v['label1'].strip('[]')==v['label2'].strip('[]')==v['predicted'])
        judged.append(v)
    write(OUT/'judged.tsv',judged)
if __name__=='__main__':main()
