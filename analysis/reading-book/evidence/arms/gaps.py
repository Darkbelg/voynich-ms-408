"""New pairs challenged by refitting the model in corrected order."""
from .compare import base,correct,DIR,table,write
from ..decisions import assign
from ..inspection.apply import reports
from random import Random

def main():
    ps=correct(base())
    rs=assign(ps)
    hits=reports()
    rng=Random(198)
    fresh=[]
    controls=[]
    for s,rr in rs.items():
        for row in rr:
            for a,b,role,l,r in row.contexts():
                dec,grade,_=ps[s-1]['evidence'][a.idx]
                k=s,row.n,a.ink,b.ink if b else None
                if k in hits:
                    hits.pop(k)
                    continue
                if role!='line': continue
                item=dict(scan=s,row=row.n,left=a.ink,right=b.ink,x=(a.box[2]+b.box[0])//2,
                     y=(a.box[1]+a.box[3]+b.box[1]+b.box[3])//4,left_center=(a.box[0]+a.box[2])//2,right_center=(b.box[0]+b.box[2])//2)
                if (dec=='space')!=(a.reason in ('clear','possible')):
                    fresh.append(item)
                elif grade in ('strong','joined') and a.codes and b.codes:
                    controls.append(item)
    assert not hits and len(fresh)==22
    for late,name in [(False,'early'),(True,'late')]:
        targets=[r for r in fresh if (r['scan']>=159)==late]
        checks=[rng.choice([x for x in controls if x['scan']==t['scan']]) for t in rng.sample(targets,6)]
        write(DIR/(name+'.tsv'),sorted(targets+checks,key=lambda r:tuple(r.values())))
if __name__=='__main__':main()
