"""Exploratory follow-up. Keep separate from predictions."""
from measure import *
import gzip
def score():
    cmds=[dict(id=k,query=next(x['actual'] for x in read(R/'placements.tsv') if x['first']==v)) for k,v in [('L10','181119001'),('L4','180108001')]]
    rr=load(True)
    search.queries=cmds
    search.out=R/'post'
    search.out.mkdir(exist_ok=True)
    search.summary(rr)
    z=[x for x in read(R/'placements.tsv') if x['assigned'] not in ['vessel','edge'] and '?' not in x['actual'] and x['tentative']=='0']
    src={x['first']:x for x in z}
    with gzip.open(R/'plant-hits.tsv.gz','rt') as f:
        hits=[x for x in csv.DictReader(f,delimiter='\t') if x['source'] in src]
    stats=[]
    for limit in [1,4,5,6,7,8,9,10]:
        for pure in [False,True]:
            arr=[x for x in z if len(x['actual'].split())>=limit]
            ids={x['first'] for x in arr}
            a=[x for x in hits if x['source'] in ids and (not pure or x['domain']=='herbal')]
            for method,b in [('all',arr),('literal',[x for x in a if not x['strict_diff']]),('intact',[x for x in a if not x['strict_diff'] and x['trial']=='1' and x['group']]),('one',[x for x in a if ',' not in x['strict_diff']]),('base',[x for x in a if not x['base_diff']]),('base_one',a)]:
                found={x['first'] if method=='all' else x['source'] for x in b}
                stats.append(dict(length=limit,pure=int(pure),rule=method,label_rows=len(found),distinct=len(set(src[key]['actual'] for key in found)),source_target_pairs=len(b)))
    table(R/'distinct.tsv',stats)
    # Precise location of each matched sign with its unmodified surrounding runs.
    links=[]
    for x in read(R/'examples.tsv')+read(R/'water/examples.tsv')+read(R/'post/examples.tsv'):
        if x['status']!='exact' or x['id'] not in ('RV','W19','L10','NV','NH','NN','VL','FR'):continue
        r=next(r for r in rr if r.s==int(x['scan']) and r.n==int(x['row']) and x['kind']==r.k and str(r.m[int(x['offset'])][0])==x['first'])
        j=int(x['offset']);k=j+len(x['actual'].split())
        a=[(u,v) for u,v in r.groups if u<k and v>j]
        starts=a[0][0]==j;ends=a[-1][1]==k
        links.append(dict(id=x['id'],scan=r.s,row=r.n,kind=r.k,first=x['first'],last=x['last'],part=x['part'],lastpart=x['lastpart'],box=x['box'],runs=len(a),left=int(starts),right=int(ends),all_trial=int(starts and ends and all(t in r.trial for t in a)),lengths=','.join(str(v-u) for u,v in a),ink_gaps=','.join(str(r.m[u][5][0]-r.m[u-1][5][2]) for u in range(j+1,k)),before=slug(r.strict[max(0,j-4):j]),after=slug(r.strict[k:k+4])))
    table(R/'passages.tsv',links)
if __name__=='__main__':score()
