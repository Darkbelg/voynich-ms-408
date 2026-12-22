"""Read-only recount using the edition file. No dependency on test.py or model rows."""
import csv, json, sys
from pathlib import Path
from collections import Counter, defaultdict, namedtuple
from itertools import groupby
from fractions import Fraction
from statistics import mean
from hashlib import sha256

P = Path(__file__).resolve().parents[1]
B = P.parents[1]
EXCLUDE = {128,129,130,132,156,164,165,171,179,181}
RESERVE = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,145,146,147,148,167,168,175,176,191,192,199,200}
SHA = '55fb913b489712e6956bf0d9dd111ae6d41eb34f20a102d0d8e730153b3658dd'
def pages():
    raw=(B/'readings.js').read_bytes()
    if sha256(raw).hexdigest()==SHA:
        return json.loads(raw.split(b'=',1)[1].rstrip(b';\n'))['pages']
    sys.path.insert(0,str(B))
    from evidence.carry.previous import pages as previous
    return previous('edition13')  # digest checked on restoration

def read(name):
    with (P/(name+'.tsv')).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

Site = namedtuple('Site','ink segment form box tagged')
def lines():
    for p in pages():
        s=p['scan']
        if s in EXCLUDE or not 3<=s<=206: continue
        div,ev=iter(p['divisions']),iter(p['evidence'])
        rows={}
        stops={}
        for n,k,runs in p['lines']:
            r=[]
            reasons=[]
            for _,seg,_,_,_,marks in runs:
                reasons.append(next(div))
                for ink,members in groupby(marks,lambda m:m[0]):
                    ms=list(members)
                    for m in ms: trial=next(ev)
                    form='+'.join(m[2] or m[1] for m in ms) if all(m[1]!='?' and not m[4] for m in ms) else ''
                    box=[fn(col) for fn,col in zip([min,min,max,max],zip(*(m[5] for m in ms)))]
                    r.append(Site(ink,seg,form,box,'+'.join(m[2] or m[1] for m in ms)))
            if k!='line' or n in p.get('detachedRows',[]) or n in p.get('layout',{}).get('open',[]) or 'inside' in reasons: continue
            assert n not in rows
            rows[n]=r
            if trial[0]=='stop': stops[n]=reasons[-1]
        assert not list(div) and not list(ev)
        for a,b in zip(stops,list(stops)[1:]):
            if any(i not in rows for i in range(a,b+1)): continue
            for i in range(a+1,b+1):
                r=rows[i]
                where='single' if b==a+1 else 'first' if i==a+1 else 'last' if i==b else 'middle'
                width=max(m.box[2] for m in r)-min(m.box[0] for m in r)
                yield dict(scan=s,folio=p['label'],row=i,start=a+1,end=b,location=where,left=stops[a],
                           right=stops[b],sites=len(r),width=width,sample='reserve' if s in RESERVE else 'dev'),r

def select(meta,r,w):
    gaps=[None]+[y.box[0]-x.box[2] if y.segment==x.segment else None for x,y in zip(r,r[1:])]
    for i in range(1,len(r)-2):
        a,b,c,d=r[i-1:i+3]
        if not (a.form and b.form in {'G64','G296'} and c.form=='G75' and d.form): continue
        if None in gaps[i:i+3] or gaps[i+1]>=w or not w<=gaps[i+2]<=150: continue
        j=max(x for x in range(i+1) if gaps[x] is None or gaps[x]>=w)
        prefix=[x.form for x in r[j:i]]
        stem=' '.join(prefix) if gaps[j] is not None and gaps[j]<=150 and all(prefix) else None
        prev=' '.join([r[i-2].form,a.form]) if i>=2 and gaps[i-1]!=None and r[i-2].form else ''
        triple=bool(prev and a.form=='G296' and gaps[i]<w)
        raw=' '.join(x.tagged for x in r[j:i]) if gaps[j] is not None and gaps[j]<=150 else ''
        six=bool(stem) and triple and meta['scan'] not in {147,148,153,154} and raw in ('G1 G87 G3 G296','G87 G54 G3 G296')
        box=' '.join(str(f(x,y)) for f,x,y in zip([min,min,max,max],b.box,c.box))
        yield dict(**meta,ink=b.ink,pocket=c.ink,loop=int(b.form=='G64'),box=box,after=gaps[i+2],before=gaps[i],
                   inside=gaps[i+1],trim=min(i,len(r)-i-2),triple=int(triple),six=int(six),stem=stem,
                   previous=prev,following=d.form,first=r[j].ink), i,j

def verify_table(name,records):
    expected=list(read(name))
    def key(r): return tuple(str(r[k]) if r[k]!=None else '' for k in expected[0])
    diff=Counter(map(key,expected))
    diff.subtract(map(key,records))
    bad=[(k,v) for k,v in diff.items() if v]
    assert not bad,(name,len(bad),bad[:2])
    print(name,len(expected),'verified')

def aggregate(items):
    by=defaultdict(list)
    for scan,v in items: by[scan].append(v)
    vals=[v for s,v in items]
    return (len(vals),sum(v>0 for v in vals),sum(v<0 for v in vals),
            round(float(mean(vals)),5) if vals else '',len(by),round(float(mean(map(mean,by.values()))),5) if vals else '')

def recount(keep,kind,trim,w,control=''):
    by=defaultdict(list)
    for t,i,j in keep:
        if kind!='pair' and not t[kind]: continue
        if trim and (t['trim']<trim or (control=='whole' and (j if kind=='six' else i-1)<trim)): continue
        if t['location']!='single': by[t['scan'],t['row']].append(t)
    keys=defaultdict(list)
    matches=[]
    turns=[]
    ranks=[]
    pairs={}
    for (s,n),xs in by.items():
        t=xs[0]
        if t['location']=='first':
            for unit in ('entry','page'):
                for tier in ('previous','stem'):
                    for x in xs:
                        if x[tier] is None or (tier=='previous' and not x[tier]): continue
                        for (ss,m),ys in by.items():
                            if ss!=s or ys[0]['location']!='last' or (unit=='entry' and m!=x['end']): continue
                            for y in ys:
                                if (x[tier],x['following'])!=(y[tier],y['following']): continue
                                v=y['loop']-x['loop']
                                keys[unit+'_'+tier].append((s,v))
                                matches.append(dict(scan=s,score=v,first=x['ink'],last=y['ink'],tier=tier,unit=unit,kind=kind))
        for m in sorted(set([n+1]+([t['end']] if t['location']=='first' else []))):
            if (s,m) not in by:continue
            ys=by[s,m]
            u=ys[0]
            val=Fraction(sum(y['loop'] for y in ys),len(ys))-Fraction(sum(x['loop'] for x in xs),len(xs))
            name={'first':'early','last':'restart','middle':'late' if u['location']=='last' else 'middle'}[t['location']]
            if m==n+1:
                pairs[s,n]=(name,val,len(xs),len(ys),t,u,mean(y['loop'] for y in ys)-mean(x['loop'] for x in xs))
            if t['location']=='first' and m==t['end']: name='entry'
            keys[name].append((s,val))
            turns.append((s,n,m,kind,name,val))
    for (s,n),(name,v,l,h,t,u,f) in pairs.items():
        if name!='restart':continue
        for m in range(n-12,n+13):
            if abs(m-n)<2 or (s,m) not in pairs: continue
            tag,q,a,b,x,y,g=pairs[s,m]
            if tag=='restart' or (tag!='middle' and control=='middle') or (a,b)!=(l,h):continue
            diff=int(v>q)-int(v<q)
            if diff==0 and f!=g and not control:
                print('float tie',w,kind,trim,s,n,m,t['right'],v,f,g)
            for lim in (0,1):
                if lim and any(abs(r[k]-z[k])>cap for r,z in [(t,x),(u,y)] for k,cap in [('width',150),('sites',5)]): continue
                for star in range(1+int(t['right']=='star')):
                    keys[('star' if star else 'all')+('_length' if lim else '_count')].append((s,diff))
                    ranks.append(dict(scan=s,restart=n,wrap=m,kind=kind,mark=t['right'],stars=star,limit=lim,score=diff))
    if kind=='triple' and w==15:
        print('triple',trim,control or 'reported',len(by),'lines')
        for name in ('entry','middle','restart','all_count','star_count','star_length'):
            print(name,aggregate(keys[name]))
        for star in (0,1):
            subset=[t for t in ranks if t['stars']==star and not t['limit']]
            edges=[{(t['scan'],t[k]+j) for k in ('restart','wrap') for j in (0,1)} for t in subset]
            print('stars',star,'comparisons',len(subset),'distinct stops, wraps, lines',
                  *(len({(t['scan'],t[k]) for t in subset}) for k in ('restart','wrap')),len(set().union(*edges)))
        for tier in ('previous','stem'):
            for unit in ('entry','page'):
                sub=[t for t in matches if t['tier']==tier and t['unit']==unit]
                print(tier,unit,len(sub),'distinct first/last',*(len({t[k] for t in sub}) for k in ['first','last']))
    return keys,matches,turns,ranks

def main():
    dataset=list(lines())
    verify_table('lines',[m for m,r in dataset])
    summaries=list(read('summary'))
    matches,turns,ranks=[],[],[]
    errors=[]
    count=0
    for w in (15,10,20):
        keep=[x for m,r in dataset for x in select(m,r,w)]
        if w==15:
            verify_table('candidates',[t for t,i,j in keep])
            assert len(keep)==len({t['ink'] for t,i,j in keep})
            print('pair,triple,six',len(keep),sum(t['triple'] for t,i,j in keep),sum(t['six'] for t,i,j in keep))
        for kind in ('pair','triple','six'):
            for trim in (0,6):
                keys,a,b,c=recount(keep,kind,trim,w)
                if w==15 and not trim:
                    matches+=a
                    turns+=b
                    ranks+=c
                if kind=='triple' and w==15:
                    recount(keep,kind,trim,w,'middle')
                    if trim:recount(keep,kind,trim,w,'whole')
                for t in summaries:
                    if (int(t['width']),t['kind'],int(t['trim']))!=(w,kind,trim): continue
                    count+=1
                    agg=aggregate([(s,v) for s,v in keys[t['test']] if t['sample']=='all' or (s in RESERVE)==(t['sample']=='reserve')])
                    for k,v in zip(('n','up','down','difference','scans','equal_scan'),agg):
                        if t[k]=='' and v=='':continue
                        if float(t[k])!=v:errors.append((w,kind,trim,t['sample'],t['test'],k,t[k],v))
    print('summary',count,'differences vs exact fractions',len(errors),errors[:20])
    verify_table('matches',matches)
    vals={(int(t['scan']),int(t['row']),int(t['next']),t['kind'],t['test']):float(t['score']) for t in read('turns')}
    assert len(vals)==len(turns) and all(abs(vals[tuple(t[:-1])]-float(t[-1]))<1e-12 for t in turns)
    print('turns',len(vals),'verified')
    verify_table('ranking',ranks)
    assert count==702 and not errors

if __name__=='__main__':main()
