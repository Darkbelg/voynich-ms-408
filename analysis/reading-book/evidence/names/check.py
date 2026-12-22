"""Reproduce the leaf and subject subtotals and post-hoc spacing sensitivity."""
from collections import defaultdict
from statistics import mean
from ..model import table,write,RESERVE
from .test import OUT,load,score,train,matched

def row(name,control,subset,records):
    grouped=defaultdict(list)
    for label,v in records:
        grouped[label].append(v)
    values=[mean(v) for v in grouped.values()]
    return dict(sample=name,control=control,subset=subset,hits=sum(map(len,grouped.values())),
                types=len(grouped),far_type_mean=round(mean(values),5) if values else '',
                above=sum(v>.50001 for v in values),ties=sum(abs(v-.5)<=.00001 for v in values),
                below=sum(v<.49999 for v in values))

def fixed(t):
    return min(t.gaps)>=12>t.inside

def main():
    data,freq=load(True)
    training=[t for t in data if t.scan not in RESERVE]
    output=[]
    for name in ['development','reserve']:
        raw=list(table(OUT/f'{name}.tsv'))
        for control in ['base','gaps','freq','inside','flanks','scan']:
            cases=[t for t in raw if t['control']==control]
            tests=[('all',cases),('root/vessel',[t for t in cases if t['drug']=='1'])]
            if name=='reserve':
                for scan in [191,199]:
                    tests.append((f'{scan}-{scan+1}',[t for t in cases if int(t['scan']) in (scan,scan+1)]))
            for subset,r in tests:
                output.append(row(name,control,subset,[(t['sources'],float(t['far'])) for t in r]))
        # Keep the gaps model frozen. Change only which test comparisons qualify.
        block=lambda t:(t.scan-183)//2
        test=[t for t in data if (t.scan in RESERVE)==(name=='reserve')]
        scores=defaultdict(list)
        for k in sorted({block(t) for t in test}):
            fit=train(list(matched([t for t in training if block(t)!=k],freq,'gaps')),'far')
            leaf=[t for t in test if block(t)==k]
            for design in ['freq','scan','flanks','fixed']:
                pairs=list(matched(leaf,freq,'gaps' if design=='fixed' else design))
                if design=='fixed':
                    pairs=[(t,[c for c in cs if fixed(c)]) for t,cs in pairs if fixed(t) and any(map(fixed,cs))]
                values=score(fit,'far',pairs)
                scores[design].extend((t.source,v) for (t,_),v in zip(pairs,values))
        for design,records in scores.items():
            output.append(row(name,'gaps',f'rescore-{design}',records))
    write(OUT/'checks.tsv',output)

if __name__=='__main__':main()
