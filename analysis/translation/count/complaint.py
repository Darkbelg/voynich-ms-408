"""F042 and the complaint named in a historical comparison. No changes to the book."""
from tubers import *
from PIL import Image

def tiers(pp):
    # Same explicit ends and shared straddling paragraphs as paired/test.py.
    scans=sorted({int(r['scan']) for k,r in plants().items() if k.startswith('F')})
    ends=defaultdict(list)
    for r in rows(ROOT/'analysis/reading-book/layout/anchors.tsv'):
        if r['kind']=='line' and r['decision']=='end':ends[int(r['scan'])].append(int(r['row']))
    data=[];sites=[]
    for scan in scans:
        if scan==179:continue
        lo=1
        for hi in sorted(ends[scan]):
            ll=[l for j in range(lo,hi+1) for t in ((179,180) if scan==180 and j<=10 else (scan,))
                for l in pp[t] if l and l[0].kind=='line' and l[0].line==j]
            key=f'{scan}.{lo}-{hi}'
            lo=hi+1
            if not ll:continue
            for mode in ('index','trial'):
                c=Counter();total=0
                for l in ll:
                    ww=list(units([l],mode))
                    total+=len(ww)
                    for i,w in enumerate(ww):
                        for name,q in forms():
                            if not all(m.certain for m in w) or seq(w)!=q:continue
                            c[name]+=1
                            sites.append(dict(tier=key,mode=mode,name=name,scan=w[0].scan,row=w[0].line,
                            ink=addr(w),box=boxes(w),before=addr(ww[i-1]) if i else '',after=addr(ww[i+1]) if i+1<len(ww) else '',
                            from_end=len(ww)-i-1))
                data.append(dict(tier=key,mode=mode,units=total,**{name:c[name] for name,q in forms()}))
    out('complaint-tiers',data);out('complaint-sites',sites)

def test():
    # Keep one page per comparison and distinguish a multi-purpose ointment from a birth complaint.
    d=plants()
    full={k for k in d if 'plant' in d[k] and k.startswith('H') and k not in ('H051','H086','H087','H119','H120')}
    r={(p['context'],p['mode'],p['name']):p for p in rows(D/'tubers.tsv')}
    groups={'after_birth':{'H132','H072'},'ointment':{'H037','H047','H049','H122','H032'},
            'swollen_uncertain':{'H056'}}
    groups['either']=groups['ointment'] | groups['after_birth']
    results=[]
    for mode,(name,q),field in itertools.product(('index','trial'),list(forms()),('whole','edge')):
        if name in ('plantain','short'):continue
        def count(k):return int(r[k,mode,name][field])
        def tot(ks):return sum(int(r[k,mode,name]['units']) for k in ks)
        for group,yes in groups.items():
            assert yes<=full
            no=full-groups['either']-groups['swollen_uncertain']
            hits=[k for k in sorted(yes) if count(k)]
            y=sum(count(k) for k in yes);n=sum(count(k) for k in no)
            p=prob(len(yes|no),sum(count(k)>0 for k in yes|no),len(yes),len(hits))
            results.append(dict(mode=mode,name=name,form=' '.join(q),field=field,history=group,
                 tagged=' '.join(sorted(yes)),found=' '.join(hits),positives=y,units=tot(yes),
                 background=n,other_units=tot(no),test_pages=len(yes),other_pages=len(no),
                 direction=int(y*tot(no)>n*tot(yes)),p=p,adjusted=min(1.,p*112),
                 f94v=count('H128'),cyclamen=count('F237'),buttercup=count('H078')))
    assert len(results)==112
    out('complaint',results)

def photos():
    src={int(r['order']):r for r in rows(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')}
    data=[]
    for scan,name,box in [(50,'plantain',(737,475,2550,881)),(162,'tier',(6000,1800,7020,2410)),
              (74,'double',(719,1770,1595,2250)),(162,'triple',(5490,940,6790,1460)),
              (162,'repeat',(6820,975,8280,1540)),(172,'gap',(600,970,1670,1460)),
              (170,'fan',(950,814,2485,1348)),(182,'cyclamen',(1390,1230,2580,1734)),
              (182,'lower',(1750,2450,2680,2875))]:
        r=src[scan]
        path=ROOT/r['file']
        p=D/'plates'/(name+'.png')
        with Image.open(path) as im:im.crop(box).save(p)
        with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        data.append(dict(plate='plates/'+p.name,scan=scan,source='../../../'+r['file'],url=r['yale_original_url'],
             institution=r['institution'],retrieved=r['retrieved'],sha256=r['sha256'],box=' '.join(map(str,box)),crop_hash=sha))
    out('complaint-photos',data)
if __name__=='__main__':
    test();tiers(pages());photos()
