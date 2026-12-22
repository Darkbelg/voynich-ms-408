"""Reconcile open cases only after freezing both independent photographic records."""
from .check import packet,OUT,ROOT,book,rows,table,write,Counter,csv,hashlib
def main():
    ps=book()
    index={(r.s,a.ink):(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    held={(int(t['scan']),int(t['ink'])):t for t in table(ROOT/'analysis/parallel/review/open.tsv') if t['ink'].isdigit()}
    test={(int(t['scan']),int(t['ink'])):t for t in table(OUT/'mask.tsv') if not t['x'] and t['guess']}
    packets={}
    answers=[]
    observations=[]
    ids=set()
    for item in table(OUT/'unread.tsv'):
        batch=item['batch']
        if batch not in packets:packets[batch]=packet(OUT/batch)
        scan=int(item['scan'])
        ids.add(scan)
        p=ps[scan-1]
        key=scan,int(item['ink'])
        t=test.pop(key)
        r,target=index[key]
        i=r.sites.index(target)
        sites=r.sites[max(0,i-3):i+3]
        assert [sites[0].ink,sites[-1].ink]==[int(item[k]) for k in ('first','last')]
        for a in sites:
            loc,u,v=packets[batch].pop(a.ink)
            assert a.box==tuple(map(int,loc['box'].split())) and loc['file']==p['source']
            rec=dict(batch=batch,scan=scan,folio=p['label'],row=r.n,target=item['ink'],ink=a.ink,part=a.part,box=loc['box'],
                     assigned=' '.join(m[2] or m[1] for m in a.ms),first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],
                     previous=held.get((scan,a.ink),{}).get('note',''))
            observations.append(rec)
            if a==target:
                guess='G'+t['guess']
                hits=sum(q['reading'].strip('[]')==guess for q in (u,v))
                firm=sum(q['reading']==guess for q in (u,v))
                answers.append(dict(rec,sample=t['sample'],guess=guess,interval=t['gap'],right=t['y'],matches=hits,firm=firm,report1=u['observation'],report2=v['observation']))
                print(t['sample'],scan,a.ink,t['gap'],guess,u['reading'],v['reading'],hits,firm)
    assert not test and not any(packets.values()) and len(answers)==33 and len(observations)==193
    write(OUT/'probe-answers.tsv',answers)
    write(OUT/'probe-sites.tsv',observations)
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            if int(t['order']) not in ids:continue
            src=ROOT/t['file']
            with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(ids)
    write(OUT/'probe-sources.tsv',sources)
    print(len(ids),Counter((t['guess'],t['matches'],t['firm']) for t in answers))
if __name__=='__main__':main()
