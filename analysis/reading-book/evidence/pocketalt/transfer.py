"""From analysis/reading-book run python3 -B -m evidence.pocketalt.transfer."""
from itertools import groupby, product
from statistics import mean
from math import sqrt
from ..model import Site, RESERVE, PARTS, book, distance, write
from .test import OUT, KEY

def sample():
    for p in book():
        s = p['scan']
        if s in PARTS | {129,130,140,146,152}: continue
        seen = set()
        for n,k,runs in p['lines']:
            if k != 'line': continue
            # Discard word boundaries and all judgments, retaining segment membership.
            ink = ((seg,m) for _,seg,_,_,_,ms in runs for m in ms)
            row = []
            for (seg,idx),ms in groupby(ink, key=lambda a:(a[0],a[1][0])):
                assert idx not in seen
                seen.add(idx)
                row.append(Site([m for _,m in ms],seg,0))
            for _,g in groupby(row,key=lambda a:a.seg):
                g = list(g)
                for i,(t,u) in enumerate(zip(g,g[1:])):
                    if not t.codes or not u.codes: continue
                    length = 0
                    while length<=i and length<6 and g[i-length].codes==KEY[-length-1]:
                        length += 1
                    is13 = u.first==57 and u.last==9 and all(a==8 for a in u.codes[1:-1])
                    outcome = 13 if is13 else 75 if u.codes==(75,) else 0
                    if not length and not outcome: continue
                    before = distance(t,u,'line')
                    after = distance(u,g[i+2],'line') if i+2<len(g) else None
                    first = i-max(length,1)+1
                    box = [fn(a.box[j] for a in g[first:i+3]) for j,fn in enumerate([min,min,max,max])]
                    yield dict(scan=s, region=int(s>=183)+int(s>=195), reserve=int(s in RESERVE),
                               folio=p['label'],line=n,length=length, first=g[first].ink,last=t.ink,
                               variant=g[i-3].ms[0][2] if length>=4 else '', successor=u.ink,
                               outcome=outcome, parts=' '.join(map(str,u.codes)), before=before,after=after,
                               strict=int(-25<=before<=6 and after is not None and 20<=after<=150),
                               box=' '.join(map(str,box)),local=str(OUT.parents[3]/p['source']),yale=p['yale'])

def tally(data):
    a = sum(x['outcome']==13 for x in data)
    b = sum(x['outcome']==75 for x in data)
    return a,b

def stats(data):
    a,b = tally(data)
    n = a+b
    if n:
        z = 1.96
        half = z*sqrt(a*b/n+z*z/4)
        limits = [round((a+z*z/2+k*half)/(n+z*z),4) for k in (-1,1)]
    else: limits = ['','']
    return dict(assigned=len(data),G13=a,G75=b,strict13=sum(x['outcome']==13 and x['strict'] for x in data),
                strict75=sum(x['outcome']==75 and x['strict'] for x in data),
                fraction=round(a/n,4) if n else '',low=limits[0],high=limits[1])

def rate(data):
    a,b = tally(data)
    return (a+1)/(a+b+2)

def run():
    data=list(sample())
    res = [x for x in data if x['reserve']]
    dev = [x for x in data if not x['reserve']]
    write(OUT/'reserve-sites.tsv',[x for x in res if x['length']>=4 or (x['length']>=2 and x['outcome']==13)])
    tables=[]
    tests={str(i): (lambda x,i=i:x['length']>=i) for i in range(1,7)}
    tests.update(any=lambda x:True,other64=lambda x:1<=x['length']<4,pair=lambda x:2<=x['length']<4)
    for name,d in [('dev',dev),('reserve',res)]:
        for unit in ['all',0,1,2]+([191,192,199,200] if name=='reserve' else []):
            z=[x for x in d if unit=='all' or x['scan']==unit or x['region']==unit]
            for label,check in tests.items():
                sample_data=[x for x in z if check(x)]
                t=dict(dataset=name,group=unit,context=label,**stats(sample_data))
                if label=='any': t['assigned']=''
                tables.append(t)
    write(OUT/'frequencies.tsv',tables)
    for test in (4,6):
        hold=[x for x in res if x['length']>=test and x['outcome']]
        print('target',test,'n',len(hold),'G13 G75',tally(hold),'Brier pooled, regional')
        for k in range(1,test+1):
            fit=[x for x in dev if x['length']>=k]
            pool=rate(fit)
            regional=[rate([x for x in fit if x['region']==r]) for r in range(3)]
            for label,h in [('all',hold),('last',[x for x in hold if x['region']==2])]:
                if h:
                    print(k,label,len(h),*[round(mean((pred(x)-(x['outcome']==13))**2 for x in h),5)
                         for pred in (lambda x:pool, lambda x:regional[x['region']])])
    print('G13 fraction rise after four, excess vs other64, pair and any')
    for a,b in [(1,2),*product([191,192],[199,200])]:
        def dif(label):
            r=[t['fraction'] for t in tables if t['dataset']=='reserve' and t['group'] in (a,b) and t['context']==label]
            return r[1]-r[0] if '' not in r else None
        change=dif('4')
        print(a,b,change,*[round(change-dif(label),4) if None not in [change,dif(label)] else 'NA'
                           for label in ('other64','pair','any')])
if __name__=='__main__': run()
