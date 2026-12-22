"""Check the frozen scores against both measured widths, including doubtful gaps."""
from .base import *
from itertools import combinations

def main():
    v=list(table(OUT/'visual.tsv'))
    obs={t['ink']:t for t in table(OUT/'observations.tsv')}
    out=[]
    for group in ('pair','four'):
        z=[t for t in v if t[group] and all(obs[t['ink']]['px'+k] not in ('','?') for k in ('1','2'))]
        pairs=[(a,b) for a,b in combinations(z,2) if a['segment']==b['segment']]
        for minimum in (1,10):
            for reader in ('1','2','both'):
                def diff(a,b):
                    return mean(float(obs[a['ink']]['px'+k])-float(obs[b['ink']]['px'+k]) for k in ('12' if reader=='both' else reader))
                comparisons=[(a,b,sign(d)) for a,b in pairs if abs(d:=diff(a,b))>=minimum]
                for key in ('px','pair','whole','four'):
                    if key=='four' and group=='pair':continue
                    credits=[.5+.5*sgn*sign(float(a[key])-float(b[key])) for a,b,sgn in comparisons]
                    out.append(dict(sample=group,n=len(z),reader=reader,minimum=minimum,method=key,comparisons=len(credits),credit=sum(credits),rate=round(mean(credits),5)))
    write(OUT/'distances.tsv',out)
    both=[t for t in table(OUT/'control/trials.tsv') if t['panel']=='strips' and t['target']=='R']
    report=[]
    for t in both:
        a,b=obs[str(int(t['x'])-1)],obs[t['x']]
        assert a['use1']==a['use2']==b['use1']==b['use2']=='1'
        assert (a['gap1'] if a['gap1']==a['gap2'] else '')==t['before']
        def difference(k):
            return float(b['px'+k])-float(a['px'+k])
        report.append(dict(ink=t['x'],box_direction=2*int(t['answer'])-1,reader1=difference('1'),reader2=difference('2'),clear_close=t['confirmed'],pair=t['cut_pair'],full=t['cut_full']))
    write(OUT/'width-check.tsv',report)
    for k in ('reader1','reader2'):
        print(k,Counter(sign(t['box_direction']*t[k]) for t in report))
    print('both wider',sum(all(t['box_direction']*t[k]>0 for k in ('reader1','reader2')) for t in report))
if __name__=='__main__':main()
