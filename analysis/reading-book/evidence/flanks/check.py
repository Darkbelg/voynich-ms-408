"""Reconcile the raw independent packets and the three follow-up comparisons."""
from .prepare import SAMPLES,OUT,book,rows,write,HERE
from ..model import table
from ..distances.find import full,gap,ROOT
from ..cupend.check import packet
from collections import Counter
import csv,hashlib,sys
def collect(ps,partial=False):
    byink={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    data={}
    for batch in SAMPLES:
        if partial and any(not (OUT/batch/filename).exists() for filename in ['1.tsv','2.tsv']):continue
        for ink,(loc,u,v) in packet(OUT/batch).items():
            assert ink not in data,ink
            r,a=byink[ink]
            p=ps[r.s-1]
            assert loc['file']==p['source'] and a.box==tuple(map(int,loc['box'].split()))
            i=r.sites.index(a)
            b=r.sites[i+1] if i<len(r.sites)-1 else None
            data[ink]=dict(batch=batch,scan=r.s,folio=p['label'],row=r.n,ink=ink,part=a.part,box=loc['box'],book=full(a),
                first=u['reading'],second=v['reading'],gap1=u['gap'],gap2=v['gap'],px1=u['px'],px2=v['px'],
                interval=gap(a,b) if b and b.seg==a.seg else '')
    if not partial:
        write(OUT/'observations.tsv',list(data.values()))
        sources=[]
        ids={t['scan'] for t in data.values()}
        with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
            for t in csv.DictReader(f):
                if int(t['order']) not in ids:continue
                src=ROOT/t['file']
                with src.open('rb') as img:assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
                sources.append(dict(t,local=str(src)))
        assert len(sources)==len(ids)
        write(OUT/'sources.tsv',sources)
    return data,byink
def code(t):
    return ''.join(z[0] if z!='close' else 'n' for z in [t['gap1'],t['gap2']]) if t else '--'
def px(t):
    return '/'.join(t[k] for k in ('px1','px2')) if t else '-'
def triples(data,partial):
    for group,path,field in [('parallel',HERE/'insideentry/parallel.tsv','window'),('witness',HERE/'sameend/witnesses.tsv','sites')]:
        sub=[]
        for t in table(path):
            ids=list(map(int,t[field].split(',')))
            if partial and any(i not in data for i in ids):continue
            u=[data[i] for i in ids]
            row=dict(scan=t['scan'],row=t['row'],start=ids[0],end=ids[-1],sites=t[field],second=code(u[1]),middle=code(u[5]),
                     second_px=px(u[1]),middle_px=px(u[5]),last=code(u[-1]),tip1=u[8]['first'],tip2=u[8]['second'],tenth1=u[9]['first'],tenth2=u[9]['second'])
            for k in ('1','2'):
                row['gaps'+k]=' '.join(x['gap'+k] for x in u)
                row['px'+k]=' '.join(x['px'+k] for x in u)
            sub.append(row)
            print(group,ids[0],*list(row.values())[5:14])
        if not partial:write(OUT/(group+'.tsv'),sub)
def doubled(data,partial):
    sub=[]
    for t in table(OUT/'doubles.tsv'):
        if t['missing']:continue
        ids=[int(t['prior'] or 0)]+list(map(int,t['ink'].split()))
        if partial and any(i and i not in data for i in ids):continue
        v=[data[i] if i else None for i in ids]
        codes=[code(u) for u in v]
        pattern=' '.join(codes)
        measures=' '.join(px(u) for u in v)
        order=all(int(v[2]['px'+k])>max(int(v[i]['px'+k]) for i in (1,3)) for k in '12')
        exact=all(u['first']==u['second']=='G64' for u in v[1::2]) and all(u[j] in ['G57+G8+G8+G9'+e for e in ('','a','b')] for u in v[2::2] for j in ('first','second'))
        isolated=codes==['cc','nn','cc','nn','cc'] and bool(t['next'])
        sub.append(dict(scan=t['scan'],row=t['row'],start=t['first'],last=t['last'],pattern=pattern,measurements=measures,
                        wider=int(order),clear=int(codes[2]=='cc'),isolated=int(isolated),exact=int(exact),both=int(exact and isolated)))
        print(t['first'],pattern,measures,int(order),int(exact))
    if not partial:write(OUT/'double-readings.tsv',sub)
    print(len(sub),{k:sum(t[k] for t in sub) for k in ('wider','clear','isolated','exact','both')})
if __name__=='__main__':
    partial='--partial' in sys.argv
    data,_=collect(book(),partial)
    print(len(data),len(set(t['scan'] for t in data.values())))
    triples(data,partial)
    doubled(data,partial)

