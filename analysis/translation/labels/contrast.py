"""Leave each complete scan out. Refit the pair selection in every permutation."""
from base import *
from random import Random
from collections import Counter,defaultdict
from statistics import mean
regs=list(rows(here/'register.tsv'))
data=[r for r in regs if r['status']=='clear' and not r['open'] and r['part']!='unclear']
def mask(ids):return sum(1<<j for j in ids)
def score(classes,folds,features):
    out=[]
    for scan,test in folds.items():
        train=(1<<len(data))-1-test
        c=(classes&train).bit_count()
        d=train.bit_count()-c
        if not c or not d:continue
        def value(feature):
            v=features[feature]&train
            return (v&classes).bit_count()*(c+d)-v.bit_count()*c
        key=max(features,key=value)
        yes=features[key]&test
        out.append(dict(scan=scan,feature=key,training_difference=round(value(key)/(c*d),5),
                        positives=(test&classes).bit_count(),controls=(test&~classes).bit_count(),
                        positive_hits=(yes&classes).bit_count(),control_hits=(yes&~classes).bit_count()))
    P,N,H,F=(sum(x[k] for x in out) for k in ('positives','controls','positive_hits','control_hits'))
    return out,H/P-F/N
by_scan={s:[j for j,r in enumerate(data) if r['scan']==s] for s in scans}
folds={s:mask(ix) for s,ix in by_scan.items() if ix}
tests=[];details=[]; multi=[]
for typ in ['start','end','any']:
    featmap=defaultdict(list)
    for i,r in enumerate(data):
        a=r['codes'].split()
        pairs=[join(p) for p in zip(a,a[1:])]
        for item in set(pairs[:1] if typ=='start' else pairs[-1:] if typ=='end' else pairs):featmap[item].append(i)
    features={f:mask(featmap[f]) for f in sorted(featmap)}
    for part in ('root','leaf','mixed'):
        rng=Random(408)
        ids=[j for j,r in enumerate(data) if r['part']==part]
        result,obs=score(mask(ids),folds,features)
        details.extend(dict(part=part,position=typ,**r) for r in result)
        ids_per_scan={s:len(set(ids)&set(ix)) for s,ix in by_scan.items()}
        null=[]
        for _ in range(999):
            shuffled=mask(j for s,n in ids_per_scan.items() if n for j in rng.sample(by_scan[s],n))
            null.append(score(shuffled,folds,features)[1])
        tests.append(dict(part=part,position=typ,n=len(ids),controls=len(data)-len(ids),
                        hits=sum(r['positive_hits'] for r in result),false_positives=sum(r['control_hits'] for r in result),
                        difference=round(obs,5),mean_shuffle=round(mean(null),5),geq=(sum(x>=obs-1e-10 for x in null)+1)/1000))
save('part-controls.tsv',tests)
save('part-folds.tsv',details)
print('data',Counter(r['part'] for r in data),'tentative',sum(bool(r['tentative']) for r in data))
valid={r['label_id']:r for r in regs if r['status']=='clear' and not r['open']}
q=list(rows(here/'queries.tsv'))
for row in q:
    if row['role']!='component':continue
    parent=row['label_id'].split('.')[0]
    if parent not in valid:continue
    repeats=[]
    for r in q:
        if r['label_id'].split('.')[0]==parent or r['label_id'].split('.')[0] not in valid:continue
        if r['codes']==row['codes']:repeats.append(r['drawings']+' '+valid[r['label_id'].split('.')[0]]['part'])
    multi.append(dict(id=row['drawings'],part=valid[parent]['part'],component=row['label_id'],codes=row['codes'],whole=row['whole'],
                      inside=row['inside'],other_clear_captions_or_components=' | '.join(repeats)))
save('components.tsv',multi)
