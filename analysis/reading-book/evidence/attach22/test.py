"""Predict short starts from the outside of alternating frames, ignoring all gaps."""
from collections import Counter, defaultdict
from itertools import groupby
from statistics import mean
from math import log2
import hashlib, json
from ..model import HERE, rows, write, PARTS, fold
from ..carry.previous import pages
OUT=HERE/'attach22'
DIGEST='0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84'
def edition():
    raw=(HERE.parent/'readings.js').read_bytes()
    if hashlib.sha256(raw).hexdigest()==DIGEST:
        return json.loads(raw.split(b'=',1)[1].rstrip(b';\n'))['pages']
    return pages('edition21')

def segments(ps):
    for scan,rr in rows(ps).items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:continue
        for r in rr:
            if r.bad or r.kind!='line' or r.n in ps[scan-1].get('detachedRows',[]):continue
            for _,g in groupby(r.sites,key=lambda a:a.seg):
                yield r,list(g)

def find(v):
    for i,a in enumerate(v):
        if a.codes!=(3,):continue
        j=i+1
        while j<len(v) and v[j].codes and set(v[j].codes)=={296}:j+=1
        start=i
        if start and v[start-1].codes==(87,):start-=1
        if start and v[start-1].codes==(1,):start-=1
        if j==len(v) or v[j].codes not in [(64,),(75,)]: continue
        if v[j].codes==(64,) and (j+1==len(v) or v[j+1].codes!=(75,)):continue
        n=sum(len(x.codes) for x in v[i+1:j])
        k=j+1+(v[j].codes==(64,))
        yield start,i,j,k,n


def seq(v):
    return ' '.join('+'.join(f'G{n}' for n in x.codes) or '?' for x in v) or 'empty'

def collect(ps):
    spans, rings, windows = [], [], []
    for r,v in segments(ps):
        h=dict(scan=r.s,folio=ps[r.s-1]['label'],row=r.n,fold=fold(r.s))
        for i,x in enumerate(v[:-1]):
            if x.codes!=(87,) or not v[i+1].codes:continue
            a=i-int(i>0 and v[i-1].codes==(1,))
            if not a or not v[a-1].codes:continue
            rings.append(dict(**h,ring=x.ink,triangle=i-a,left=v[a-1].last,host=v[i+1].first))
        for a,i,j,k,n in find(v):
            frame=dict(**h,shaft=v[i].ink,tip=v[i].ms[0][2],cups=n,end=v[j].first,last=v[k-1].ink)
            L=v[a-1].last if a else None
            R=v[k].first if k<len(v) else None
            spans.append(dict(**frame,start=v[a].ink,prefix=seq(v[a:i]),left=L,right=R,
                       inks=' '.join(str(x.ink) for x in v[a:k])))
            for m in range(4):
                if i<=m:break
                anchor=v[i-m-1]
                if anchor.last not in (9,75):continue
                gap=v[i-m:i]
                windows.append(dict(**frame,anchor=anchor.ink,left=anchor.last,count=m,
                         slots=' '.join(str(x.ink) for x in gap),boxes=' / '.join(' '.join(map(str,x.box)) for x in gap),
                         pattern=seq(gap)))
    return spans,rings,windows

def valid(t):
    return t['left'] and t['right'] and t['left'] not in (1,87) and t['prefix']!='G1' and t['cups']<=2

def predict(spans,cross):
    # Train only on the opposite ending in other development bands.
    for contrast,alt in [('triangle','G87'),('both','empty')]:
        for end in (64,75):
            for f in range(7):
                group=[t for t in spans if valid(t) and t['prefix'] in ('G1 G87',alt)]
                counts=defaultdict(Counter)
                for t in group:
                    if t['fold'] in (0,f) or (t['end']==end)==cross:continue
                    y=int(t['prefix']=='G1 G87')
                    for key in ['base','left','right']:
                        counts[key,t.get(key)][y]+=1
                for t in group:
                    if t['fold']!=f or t['end']!=end:continue
                    probs={}
                    for key in ['base','left','right']:
                        c=counts[key,t.get(key)]
                        probs['p_'+key]=round((c[1]+10*probs.get('p_base',.5))/(c.total()+10),7)
                    yield dict(**t,contrast=contrast,y=int(t['prefix']=='G1 G87'),**probs)

def metrics(results):
    for contrast in ('triangle','both'):
        for end in (64,75):
            for sample in ['development','reserve']:
                group=[t for t in results if t['contrast']==contrast and t['end']==end and bool(t['fold'])==(sample=='development')]
                for cup in ['all',0,1,2]:
                    g=[t for t in group if cup=='all' or t['cups']==cup]
                    if not g:continue
                    for feature in ['base','left','right']:
                        def prob(t,key):
                            p=t['p_'+key]
                            return p if t['y'] else 1-p
                        gain=mean(log2(prob(t,feature)/prob(t,'base')) for t in g)
                        stats={}
                        for extra in [False,True]:
                            matched=defaultdict(list)
                            for t in g:
                                control=t['left' if feature=='right' else 'right'] if extra else None
                                matched[t['scan'],t['cups'],t['tip'],control].append(t)
                            diffs=[a['p_'+feature]-b['p_'+feature] for pool in matched.values() for a in pool if a['y']
                                  for b in pool if not b['y'] and a['row']!=b['row']]
                            suffix='_fixed' if extra else ''
                            for name,val in [('pairs',len(diffs)),('wins',sum(x>0 for x in diffs)),('ties',diffs.count(0))]:
                                stats[name+suffix]=val
                        yield dict(contrast=contrast,end=end,sample=sample,cups=cup,n=len(g),with_both=sum(t['y'] for t in g),
                              feature=feature,correct=sum((t['p_'+feature]>.5)==t['y'] for t in g),gain_bits=round(gain,5),**stats)

def hosts(rings):
    # Within each scan compare G3 to other continuations after the same left sign.
    for sample in ['development','reserve']:
        for left in [75,9,63,54]:
            pool=[t for t in rings if t['left']==left and bool(t['fold'])==(sample=='development')]
            for host in [54,63,7,64,296]:
                cells=defaultdict(Counter)
                for t in pool:
                    if t['host'] in [3,host]:cells[t['scan']][t['host'],t['triangle']]+=1
                x=[(s,c[3,1]/(c[3,0]+c[3,1]),c[host,1]/(c[host,0]+c[host,1]))
                   for s,c in cells.items() if c[3,0]+c[3,1] and c[host,0]+c[host,1]]
                if not x:continue
                yield dict(sample=sample,left=left,host=host,scans=len(x),g3_higher=sum(a>b for s,a,b in x),
                      ties=sum(a==b for s,a,b in x),mean_g3=round(mean(a for s,a,b in x),4),
                      mean_host=round(mean(b for s,a,b in x),4))

def masks(windows):
    for t in windows:
        if '?' not in t['pattern'] or t['cups']>2:continue
        for fixed in [1,0]:
            group=[q for q in windows if q['fold'] not in (0,t['fold']) and q['left']==t['left'] and q['cups']==t['cups']
                    and q['end']==t['end'] and '?' not in q['pattern'] and (not fixed or q['count']==t['count'])]
            c=Counter(q['pattern'] for q in group)
            yield dict(**t,fixed=fixed,n=c.total(),scans=len(set(q['scan'] for q in group)),pair=c['G1 G87'],
                      ring=c['G87'],other_pair=c['G87 G54'],barred=c['G5'],modes=' / '.join(f'{a} ({b})' for a,b in c.most_common(5)))

if __name__=='__main__':
    ps=edition()
    spans,rings,windows=collect(ps)
    tests=list(predict(spans,True))
    for label,records in [('spans',spans),('tests',tests),('scores',metrics(tests)),('same',metrics(list(predict(spans,False)))),('hosts',hosts(rings)),('open',masks(windows))]:
        write(OUT/(label+'.tsv'),list(records))
    import csv
    with (HERE.parents[1]/'dictionary/10-review/corpus/sources.csv').open() as fh:
        sources={int(row[0]):row for row in list(csv.reader(fh))[1:]}
    paths=[dict(scan=p['scan'],folio=p['label'],local=str(HERE.parents[2]/p['source']),yale=p['yale'],institution=sources[p['scan']][9],sha256=sources[p['scan']][7],archive=sources[p['scan']][10],retrieved=sources[p['scan']][11])
           for p in ps if p['scan'] in {144,146,194,201}]
    write(OUT/'sources.tsv',paths)
