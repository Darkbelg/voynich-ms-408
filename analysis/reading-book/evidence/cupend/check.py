"""Reconcile paired samples with the book, the photographs and earlier readings."""
from .select import OUT,ROOT,book,rows,table,write
from collections import Counter
import csv,hashlib
def packet(path):
    obs={}
    for loc,u,v in zip(*(table(path/f) for f in ('locations.tsv','1.tsv','2.tsv')),strict=True):
        assert loc['ink']==u['ink']==v['ink'] and int(loc['ink']) not in obs
        for t in (u,v):assert t['reading'] and t['gap'] in ('clear','close','doubtful','lost','edge') and t['observation']
        obs[int(u['ink'])]=loc,u,v
    return obs
def main(parallel=False):
    ps=book()
    rs=rows(ps)
    byink={(r.s,a.ink):(r,a) for rr in rs.values() for r in rr for a in r.sites}
    ids=set()
    pairs={}
    records=[]
    prior={t['site']:t for t in table(ROOT/'analysis/cup-audit/results/observations.tsv')}
    audit={(t['scan'],ink):prior[t['site']] for t in table(ROOT/'analysis/cup-audit/design/sites.tsv') if t['site'] in prior for ink in t['ids'].split()}
    prefix='parallel-' if parallel else ''
    for name in (('parallel',) if parallel else ('sample','examples','controls')):
        for item in table(OUT/(name+'.tsv')):
            group=item['batch']
            if group not in pairs:pairs[group]=packet(OUT/group)
            batch=pairs[group]
            scan=int(item['scan'])
            ids.add(scan)
            p=ps[scan-1]
            r,_=byink[scan,int(item['ink'])]
            sites=r.sites+(r.next.sites if r.next and int(item['last'])!=r.sites[-1].ink and item['type']=='end' else [])
            part=sites[next(i for i,a in enumerate(sites) if a.ink==int(item['first'])):1+next(i for i,a in enumerate(sites) if a.ink==int(item['last']))]
            for a in part:
                loc,u,v=batch.pop(a.ink)
                assert a.box==tuple(map(int,loc['box'].split())) and loc['file']==p['source']
                old=audit.get((str(scan),str(a.ink)),{})
                records.append(dict(sample=name,batch=group,scan=scan,row=byink[scan,a.ink][0].n,target=item['ink'],ink=a.ink,part=a.part,box=loc['box'],
                  assigned=' '.join(m[2] or m[1] for m in a.ms),first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],
                  previous_site=old.get('site',''),previous_a=old.get('a_reading',''),previous_b=old.get('b_reading','')))
    assert not any(pairs.values())
    write(OUT/(prefix+'observations.tsv'),records)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in ids:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(ids)
    write(OUT/(prefix+'sources.tsv'),sources)
    print(Counter(t['sample'] for t in records),len(ids))
    if parallel:return
    wide=[r for r in records if r['sample']=='sample' and str(r['ink'])==r['target'] and r['target'] in {e['ink'] for e in table(OUT/'sample.tsv') if e['type']=='wide'}]
    print(Counter((r['gap1'],r['gap2']) for r in wide))
    for t in wide:print(*(t[k] for k in ('ink','first','second','previous_a','previous_b','px1','px2')))
if __name__=='__main__':
    main()
    main(True)
