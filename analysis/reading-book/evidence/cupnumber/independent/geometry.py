"""Outer coordinates only. Run python3 -B geometry.py."""
from check import model, OUT, groupby, Counter
from statistics import median, mean
import json

FRAMES = {
    ((1,), (87,), (3,), (296,), (64,), (75,)): 1,
    ((1,), (87,), (3,), (296,), (296,), (64,), (75,)): 2,
    ((1,), (87,), (3,), (296,296), (64,), (75,)): 2,
}


def sample():
    pages = model.book()
    source = {p['scan']: p for p in pages}
    data = []
    for s, rows in model.rows(pages).items():
        if s in model.PARTS | {129,130} or not 3 <= s <= 206:
            continue
        rings = [x.box[2]-x.box[0] for r in rows for x in r.sites if x.codes==(87,)]
        for row in rows:
            if row.kind != 'line' or row.bad:
                continue
            for seg, block in groupby(row.sites, lambda x:x.seg):
                block = list(block)
                codes = tuple(x.codes for x in block)
                for i, c in enumerate(codes):
                    if c != (1,):
                        continue
                    for frame, k in FRAMES.items():
                        if codes[i:i+len(frame)] != frame:
                            continue
                        group = block[i:i+len(frame)]
                        outer = group[:3] + group[-2:]
                        record = dict(scan=s, row=row.n, seg=seg, fold=model.fold(s),
                                  folio=source[s]['label'], ink=group[0].ink, k=k,
                                  shared=int((296,296) in frame), ring=median(rings),
                                  variant=group[2].ms[0][2],
                                  records=json.dumps([x.ms for x in group],separators=(',',':')))
                        data.append((record, features([x.box for x in outer], record['ring'])))
    return data


def features(boxes, ring):
    a,b,c,d,e=boxes
    w=d[0]-c[0]
    f=dict(raw=w, page=w/ring, span=w/(c[2]-b[0]), ring=ring)
    for name,box in zip('abcde',boxes):
        f[name+'w']=box[2]-box[0]
        f[name+'h']=box[3]-box[1]
    for name,x,y in [('ab',a,b),('bc',b,c),('de',d,e)]:
        f[name]=y[0]-x[2]
    return f


def residual(train, columns):
    """Fit common linear width adjustments after subtracting class means."""
    groups = [[x for y,x in train if y['k']==k] for k in (1,2)]
    vectors = []
    for group in groups:
        keys = columns+['raw']
        averages = {c:mean(x[c] for x in group) for c in keys}
        vectors.extend([x[c]-averages[c] for c in keys] for x in group)
    cols = list(zip(*vectors))
    a = [[sum(x*y for x,y in zip(u,v)) for v in cols] for u in cols[:-1]]
    for i, row in enumerate(a):
        diagonal = row[i]
        a[i]=[x/diagonal for x in row]
        for j in range(len(a)):
            if i!=j:
                a[j]=[x-y*a[j][i] for x,y in zip(a[j],a[i])]
    return {col: -row[-1] for col,row in zip(columns,a)}


def adjusted(x, weights):
    return x['raw']+sum(x[col]*weight for col,weight in weights.items())


def fixed(label, x):
    if label=='shift':
        return x['raw'] - .75*x['cw'] + .5*x['dw']
    return x[label]


def classify(train, test, score):
    m1,m2 = (median(score(f) for d,f in train if d['k']==k) for k in (1,2))
    t = (m1+m2)/2
    values = [score(f) for d,f in test]
    predictions = [1+int(v>t) for v in values]
    hits = sum(pred==d['k'] for (d,f),pred in zip(test,predictions))
    return dict(median1=m1,median2=m2,cut=t,hits=hits,n=len(test)), values, predictions


def comparison(data, labels):
    out=[]
    for sample in ['development','reserve']:
        rows = [r for r in data if (r['fold']==0)==(sample=='reserve')]
        for label in labels:
            records=[]
            for a in rows:
                if a['k']!=1:
                    continue
                for b in rows:
                    if b['scan']!=a['scan'] or b['k']!=2:
                        continue
                    s = (b[label]>a[label])-(b[label]<a[label])
                    order = 'one_above' if a['row']<b['row'] else 'two_above' if a['row']>b['row'] else 'same_row'
                    records.append((a['scan'], order, s))
            for order in ['all','one_above','two_above','same_row']:
                sel=[(scan,s) for scan,o,s in records if order=='all' or o==order]
                scans={scan for scan,_ in sel}
                counts=Counter(s for scan,s in sel)
                out.append(dict(sample=sample,measure=label,order=order,n=len(sel),scans=len(scans),
                                win=counts[1],tie=counts[0],loss=counts[-1],
                                score=counts[1]+.5*counts[0],
                                macro=mean(mean((s+1)/2 for scan,s in sel if scan==t) for t in scans) if scans else ''))
    return out


def development(data):
    # Reproduce all alternatives screened on the development scans.
    terms=['cw dw','cw dw bc de','cw dw ch dh','cw dw ch dh bc de',
           'cw dw ch dh bc de bw','cw dw ch dh bc de bw bh ah aw eh ew ab ring']
    results=[]
    for fold in range(1,7):
        train=[(d,x) for d,x in data if d['fold'] not in (0,fold)]
        test=[(d,x) for d,x in data if d['fold']==fold]
        for c in (0,.5,2/3,.75,1):
            for d in (0,.25,.5):
                score=lambda x:x['raw']-c*x['cw']+d*x['dw']
                r,_,_=classify(train,test,score)
                results.append(dict(fold=fold, method='fixed', g3=c, g64=d, coefficients='', **r))
        for cols in terms:
            w=residual(train,cols.split())
            r,_,_=classify(train,test,lambda x:adjusted(x,w))
            results.append(dict(fold=fold,method=cols,g3='',g64='',coefficients=json.dumps(w),**r))
    model.write(OUT/'geometry-screen.tsv',results)


def main():
    data=sample()
    development(data)
    scores=[]
    labels=['raw','page','span','shift']
    for fold in range(7):
        train=[(d,x) for d,x in data if d['fold'] not in (0,fold)]
        test=[(d,x) for d,x in data if d['fold']==fold]
        for label in labels:
            r,values,predictions=classify(train,test,lambda x:fixed(label,x))
            scores.append(dict(fold=fold,measure=label,**r))
            for (record,_),value,pred in zip(test,values,predictions):
                record[label]=value
                record[label+'_pred']=pred
    flat=[d for d,x in data]
    assert len({(d['scan'],d['ink']) for d in flat})==len(flat)
    model.write(OUT/'geometry-cases.tsv',flat)
    model.write(OUT/'geometry-scores.tsv',scores)
    model.write(OUT/'geometry-order.tsv',comparison(flat,labels))


if __name__=='__main__':
    main()
