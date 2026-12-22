"""Report every planned test. Run study.py first to verify the nominations."""
from study import *
from fractions import Fraction
from itertools import groupby
import re
for name in ['initial','lock']:
    subprocess.run(['sha256sum','-c','--quiet',str(DES/(name+'.sha256'))],cwd=ROOT,check=True)
choices=json.loads((DES/'choices.json').read_text())
ps=pages(DEV+TEST)
dots=stars(DEV+TEST)
assigned={n:align(pg,dots[n]) for n,pg in ps.items()}
def leaf(n):
    return int(re.search('[0-9]+',FACES[n]['yale_label'])[0])
def subset(ns,labels=assigned):
    return rows({n:ps[n] for n in ns},labels)
def margin(r):
    return (r.x,r.y,r.right)
def tall(r):
    return r.height is not None and r.height>=1.6
def short(r):return r.prev.space>=.15
def seq(r,key,form='parts'):
    return tuple(choices[form][key]) in candidates(r,key,form=='forms')
def g(r):
    return seq(r,'first')
def ratio(h,n):return round(h/n,5) if n else ''
def counts(data):
    h=sum(y and hit for r,y,hit in data)
    p=sum(y for r,y,hit in data)
    f=sum(hit and not y for r,y,hit in data)
    return h,p,f,len(data)-p
def summarise(data,key,func):
    scored=[(r,y,bool(func(r))) for r,y in data]
    h,p,f,q=counts(scored)
    byleaf=defaultdict(list)
    for r,y,hit in scored:byleaf[leaf(r.n)].append((r,y,hit))
    seen=sum(any(y and hit for r,y,hit in sub) for sub in byleaf.values())
    positive=sum(a*d>c*b for a,b,c,d in map(counts,byleaf.values()))
    return dict(test=key,hits=h,starts=p,false_hits=f,others=q,recall=ratio(h,p),precision=ratio(h,h+f),
        other_rate=ratio(f,q),leaves_hit=seen,leaves_favour=positive,leaves=len(byleaf))

def tests(data,form='parts'):
    results=[]
    for k,fn in [('short',short),('short10',lambda r:r.prev.space>=.10),('short25',lambda r:r.prev.space>=.25),
                 ('tall',tall),('both',lambda r:tall(r) and short(r)),('either',lambda r:tall(r) or short(r))]:
        results.append(summarise(data,k,fn))
    for k in choices[form]:
        if k!='distinct':results.append(summarise(data,k,lambda r:seq(r,k,form)))
    results.append(summarise([(r,y) for r,y in data if tall(r)],'first_if_tall',g))
    results.append(summarise([(r,y) for r,y in data if g(r)],'following_pair_if_first',lambda r:seq(r,'opening',form)))
    results.append(summarise(data,'following_pair',lambda r:code(r.m,form=='forms')[1:3]==tuple(choices[form]['opening'][1:])))
    return results

def keyloc(pg,dot):
    distances=sorted((abs(r.y-dot.y),r.i) for r in pg.values() if r.reg and r.x>=dot.x-50)
    return distances[:2]
def bands():
    for n,points in dots.items():
        for j,(dot,i) in enumerate(zip(points,assigned[n]),1):
            (dist,first),(dist2,second)=keyloc(ps[n],dot)
            yield dict(scan=n,order=j,x=dot.x,y=dot.y,fill=dot.c,x_a=dot.a.x,y_a=dot.a.y,fill_a=dot.a.c,
                x_b=dot.b.x,y_b=dot.b.y,fill_b=dot.b.c,disagreement_px=dot.d,row=i,distance=dist,alternate=second,
                extra_distance=dist2-dist)
def inventory():
    for n,pg in ps.items():
        for i,r in pg.items():
            yield dict(scan=n,folio=FACES[n]['yale_label'],row=i,star=int(i in assigned[n]),eligible=int(r.ok),
                x=r.x,y=r.y,right=r.right,unused=round(r.space,4),first_height_ratio=round(r.height,3) if r.height else '',
                after_short=int(short(r)) if r.ok else '',tall=int(tall(r)),first_ink=r.m[0].id,
                last_ink=r.m[-1].id,signs=''.join('?' if m.code=='?' else m.sign for m in r.m),
                groups=' '.join(code(r.m)),ink=' '.join(str(m.id) for m in r.m),
                variants=' '.join(m.variant or '-' for m in r.m))
def wrap_control(scans,form):
    needle=tuple(choices[form]['transition'])
    for n in scans:
        for i,row in ps[n].items():
            s=code(row.m,form=='forms')
            for j in range(len(s)-3):
                if s[j:j+4]==needle:yield dict(mode=form,scan=n,row=i,position=j+1)

def colours(scans):
    # Distribution over all count-preserving shuffles with uncertain cores fixed.
    total=Counter({0:1})
    bypage=[]; lengths=defaultdict(list)
    for n in scans:
        colours=[d.c if d.c in ('red','pale') else '-' for d in dots[n]]
        switches=0; pairs=0
        for j,(a,b) in enumerate(zip(colours,colours[1:])):
            if '-' not in (a,b):
                switches+=int(a!=b)
                pairs+=1
            r,t=assigned[n][j:j+2]
            if 0<r<t and a!='-':lengths[a].append(t-r)
        @lru_cache(None)
        def perm(i,reds,prev):
            if i==len(colours):return Counter({0:1}) if reds==0 else Counter()
            c=Counter()
            for colour in (['-'] if colours[i]=='-' else ['red','pale']):
                if colour=='red' and not reds:continue
                for k,v in perm(i+1,reds-int(colour=='red'),colour).items():
                    c[k+int('-' not in (colour,prev) and colour!=prev)]+=v
            return c
        d=perm(0,colours.count('red'),'-')
        assert sum(d.values())==math.comb(len(colours)-colours.count('-'),colours.count('red'))
        new=Counter()
        for u,v in total.items():
            for i,j in d.items():new[u+i]+=v*j
        total=new
        bypage.append(dict(scan=n,order=''.join(c[0] for c in colours),switches=switches,pairs=pairs,
           expected=round(sum(k*v for k,v in d.items())/sum(d.values()),4)))
    hits=sum(p['switches'] for p in bypage)
    return bypage,dict(switches=hits,pairs=sum(p['pairs'] for p in bypage),
        expected=round(sum(k*v for k,v in total.items())/sum(total.values()),3),
        upper_tail=sum(v for k,v in total.items() if k>=hits)/sum(total.values()),
        red_n=len(lengths['red']),red_median=median(lengths['red']),pale_n=len(lengths['pale']),pale_median=median(lengths['pale']))

def offsets(scans):
    # Index i is the predicted start. Equal window at i-2, i-1, i, i+1.
    for delta in [-2,-1,0,1]:
        data=[(r,r.i+delta in assigned[r.n]) for r,_ in subset(scans)
              if 2<r.i<=len(ps[r.n])-2 and all(ps[r.n][r.i+j].reg for j in [-2,-1,0,1])]
        yield summarise(data,'offset'+str(delta),short)

def contexts():
    hand=defaultdict(set)
    rows=[]
    for f in sorted(ROOT.glob('readers/context-*.tsv')):
        for d in read(f):
            n=int(d['scan']);i=int(d['row'])
            if not i:continue
            if d['sure']=='yes':hand[n].add(i)
            rows.append(dict(scan=n,context_row=i,y=d['y'],sure=d['sure'],star=int(i in assigned[n]),note=d['note']))
    if hand:
        save(OUT/'context.tsv',rows)
        a=subset(sorted(hand),hand)
        print('context',sorted(hand),summarise(a,'agreement',lambda r:r.i in assigned[r.n]))
        yield 'whole_page',a
        yield 'same_six_auto',subset(sorted(hand))
if __name__=='__main__':
    save(OUT/'stars.tsv',bands())
    save(OUT/'lines.tsv',inventory())
    table=[];perpage=[];shifts=[];switches=[];colour_table=[]
    for name,scans in [('fit',DEV),('held',TEST),('six',TEST[:6])]:
        cases=subset(scans)
        for form in ('parts','forms'):
            table.extend(dict(sample=name,mode=form,**rec) for rec in tests(cases,form))
        for n in scans:
            perpage.extend(dict(sample=name,scan=n,**rec) for rec in tests(subset([n])))
        shifts.extend(dict(sample=name,**rec) for rec in offsets(scans))
        cols,summary=colours(scans)
        switches.append(dict(sample=name,**summary))
        if name!='six':colour_table.extend(cols)
    save(OUT/'results.tsv',table)
    save(OUT/'pages.tsv',perpage)
    save(OUT/'offsets.tsv',shifts)
    save(OUT/'colours.tsv',colour_table)
    save(OUT/'switches.tsv',switches)
    save(OUT/'internal.tsv',[r for mode in choices for r in wrap_control(TEST,mode)])
    checks=[]
    for who,shift in [('a',0),('b',0),('mean',-15),('mean',15)]:
        alt={n:align(ps[n],dots[n],who,shift) for n in TEST}
        checks.extend(dict(method=who+str(shift),**rec) for rec in tests(subset(TEST,alt)))
    amb={(b['scan'],i) for b in bands() if b['extra_distance']<15 for i in [b['row'],b['alternate']]}
    checks.extend(dict(method='clear',**rec) for rec in tests([(r,y) for r,y in subset(TEST) if (r.n,r.i) not in amb]))
    for name,cases in contexts():
        checks.extend(dict(method=name,**rec) for rec in tests(cases))
    save(OUT/'sensitivity.tsv',checks)
