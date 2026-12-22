from .find import *
from ..cupend.check import packet
import csv,hashlib
from statistics import median
def main():
    ps=book()
    rs=rows(ps)
    byink={(r.s,a.ink):(r,a) for rr in rs.values() for r in rr for a in r.sites}
    ids=set()
    obs={}
    positions=[]
    cases=[]
    exposure={int(t['ink']) for fn in ('observations','probe-sites','parallel-observations') for t in table(HERE/'cupend'/(fn+'.tsv'))}
    measures={t['left']:t for t in table(OUT/'place.tsv')}
    for t in table(OUT/'sample.tsv'):
        batch=t['batch']
        if batch not in obs:
            obs[batch]={}
            for k,(loc,u,v) in packet(OUT/batch).items():
                s=int(Path(loc['file']).name.split('_')[0])
                ids.add(s)
                p=ps[s-1]
                r,a=byink[s,k]
                assert tuple(map(int,loc['box'].split()))==a.box and loc['file']==p['source']
                z=dict(batch=batch,scan=s,folio=p['label'],row=r.n,ink=k,part=a.part,box=loc['box'],book=full(a),
                       first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],prior_cupend=int(k in exposure))
                assert z['first'] and z['second']
                positions.append(z)
                obs[batch][k]=z
        z=obs[batch][int(t['ink'])]
        assert str(z['row'])==t['row'] and str(z['scan'])==t['scan']
        if t['source'] not in ('interval','optical'):continue
        m=measures[t['ink']]
        r=obs[batch][int(m['right'])]
        forms=(z['first'],z['second'],r['first'],r['second'])
        cases.append(dict(z,other=r['ink'],right1=r['first'],right2=r['second'],firm=int(forms==('G75','G75','G64','G64')),
           source=t['source'],split=m['split'],group=m['group'],kind=m['kind'],gap=m['gap'],px=m['px'],status=m['status'],
           edge=m['edge'],following=m['following_sites'],outcome=m['outcome'],prior=m['prior'],variant=m['variant']))
    assert len(positions)==len({t['ink'] for t in positions})
    write(OUT/'observations.tsv',positions)
    write(OUT/'paired.tsv',cases)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in ids:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(ids)
    write(OUT/'sources.tsv',sources)
    print(len(positions),len(ids),len(cases),sum(t['prior_cupend'] for t in positions))
    for group in ('earlier','additional','optical'):
        for k in ('close','mid','wide'):
            q=[t for t in cases if (t['group'] if t['source']=='interval' else 'optical')==group and t['kind']==k]
            if not q:continue
            print(group,k,len(q),sum(t['firm'] for t in q),Counter((t['gap1'],t['gap2']) for t in q),Counter(t['outcome'] for t in q))
    for q in (cases,[t for t in cases if not t['prior_cupend']],[t for t in cases if t['kind']=='close']):
        q=[t for t in q if t['status']=='stable' and t['px1'].isdigit() and t['px2'].isdigit()]
        print(len(q),[median(abs(float(t[metric])-(int(t['px1'])+int(t['px2']))/2) for t in q) for metric in ('gap','px')])
if __name__=='__main__':main()
