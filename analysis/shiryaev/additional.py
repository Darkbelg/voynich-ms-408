"""Additional checks after seeing rates. No changes to the visual book."""
from measure import *
from predict import report
def masked():
    # Match the unresolved-cup filter used in ../cup-audit/corpus.py.
    old={x for r in read('../alternation/cups/recheck/results/verdicts.tsv') if r['action']=='open' for x in r['ids'].split()}
    decided={r['site'] for r in read('../cup-audit/results/verdicts.tsv') if r['outcome']=='revised'}
    decided.update(r['site'] for r in read('../cup-audit/results/observations.tsv') if r['case']=='support')
    return old|{x for r in read('../cup-audit/design/sites.tsv') if r['site'] not in decided for x in r['ids'].split()}
def check_csv():
    x=list(csv.DictReader(open('originals/fork/comparaisons-2026-12/masquage.csv')))
    for r in x:
        if r['A']:assert math.isclose(float(r['A']),mean(float(r['A_'+str(i)]) for i in [1701,1702,1703]),abs_tol=1e-10)
    dev=[r for r in x if r['split']=='development' and r['A']]
    t=(min(float(r['A']) for r in dev if r['family']=='meaningless_copy')+
       max(float(r['A']) for r in dev if r['family'] in ('prose','morphology','verse')))/2
    for family in sorted({r['family'] for r in x}):
        rows=[r for r in x if r['split']=='evaluation' and r['family']==family]
        nums=[float(r['A']) for r in rows if r['A']]
        yield dict(family=family,records=len(rows),scored=len(nums),mean=round(mean(nums),6) if nums else '',
                   cutoff=round(t,10),positive=sum(a>=t for a in nums))
def detail(rows,policy):
    pools=defaultdict(list)
    for n,row,s,i,win in four(rows):
        a,b,c,d=[r.g for r in win]
        if min(map(len,[a,b,c,d]))>=3:
            pools['all'].append((a,b,c,d))
            if len({a,b,c,d})==4:pools['distinct'].append((a,b,c,d))
            if all(x[:2]!=('G1','G87') for x in [a,b,c,d]):pools['without_G1_G87'].append((a,b,c,d))
            if c[:2]!=b[:2] and c[:2]!=a[:2]:pools['both_differ_from_previous'].append((a,b,c,d))
    for label,seq in pools.items():
        for k in [1,2,3]:
            hits=Counter(show(w[-1][:2]) for w in seq if w[-1][:2]==w[-1-k][:2] and w[-1]!=w[-1-k])
            yield dict(policy=policy,pool=label,back=k,total=len(seq),prefix_matches=sum(hits.values()),
                       leading=','.join(f'{a} {b}' for a,b in hits.most_common(5)))
def main():
    save('catalogue-check',check_csv())
    marks=data()
    disputed=masked()
    strict=segments(marks,'book')
    for runs in strict.values():
        for r in runs:
            if disputed.intersection(r.inks):r.g=()
    save('cup-mask',bysection(strict,'masked'))
    save('cup-patterns',patterns(strict,'masked')[0])
    out=[];hits=[]
    for policy in ['book','join','clear','masked']:
        rows=segments(marks,policy) if policy!='masked' else strict
        hits.extend(detail(rows,policy))
        if policy=='masked':
            out.extend(report(rows,'masked'))
        for ls in rows.values():
            for r in ls:r.g=r.g[:2]
        out.extend(report(rows,policy+'-open'))
    save('openings',hits)
    save('more-prediction',out)
if __name__=='__main__':main()

