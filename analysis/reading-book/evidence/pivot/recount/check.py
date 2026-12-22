"""Recompute pivot tables directly from readings.js. Run as a standalone script."""
from bisect import bisect_left
from collections import Counter, defaultdict
from csv import DictReader
from itertools import product
from math import log2
from pathlib import Path
from statistics import mean
import json

root = Path(__file__).resolve().parents[1]
hold = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,145,146,147,148,
        167,168,175,176,191,192,199,200}
drop = {128,129,130,132,156,164,165,171,179,181}
fields = ['left','right','joint','pool_left','pool_right','pool_joint']

def read(name):
    with (root/name).open() as f:
        return list(DictReader(f, delimiter='\t'))

def collect():
    pages = json.loads((root.parents[1]/'readings.js').read_text().removeprefix('const manuscript=').rstrip(';\n'))['pages']
    for p in pages:
        s = p['scan']
        if s in drop:
            continue
        band = 0 if s in hold else 1 + bisect_left([42,82,120,158,182,206],s)
        pos = 0
        prior = None
        for n,kind,runs in p['lines']:
            div = p['divisions'][pos:pos+len(runs)]
            pos += len(runs)
            if kind != 'line' or 'inside' in div:
                prior = None
                continue
            marks = {}
            for _,seg,_,_,_,parts in runs:
                for ink,g,_,_,tent,box,*_ in parts:
                    a = marks.setdefault(ink,[seg,[],box.copy()])
                    assert a[0]==seg
                    a[1].append(0 if tent or g=='?' else int(g[1:]))
                    a[2] = [fn(x,y) for fn,x,y in zip((min,min,max,max),a[2],box)]
            ids = list(marks)
            codes = {i:tuple(c) if all(c) else () for i,(_,c,_) in marks.items()}
            if prior and prior[0]+1==n:
                _,label,prev,old,oldcodes = prior
                for j in [0,*range(3,len(ids)-5)]:
                    a = ids[j]
                    if j and codes[a] not in {(7,),(3,)}:
                        continue
                    left = ids[max(0,j-5):j] if j else prev[-5:]
                    right = ids[j:j+6]
                    if len(right)<6 or (not j and len(left)<5):
                        continue
                    src = marks if j else old
                    if j and len({marks[i][0] for i in left[-3:]+right})!=1:
                        continue
                    continuous = len({src[i][0] for i in left})==len({marks[i][0] for i in right})==1
                    if not continuous and not j:
                        continue
                    window = [(codes if j else oldcodes)[i] for i in left]+[codes[i] for i in right]
                    gap = marks[a][2][0]-src[left[-1]][2][2] if j else None
                    width = ('edge' if gap is None else 'close' if -25<=gap<=6 else 'mid' if 7<=gap<=19
                             else 'wide' if 20<=gap<=150 else 'other')
                    yield dict(scan=s,folio=p['label'],row=n,condition=label,offset=j,initial=(codes[a] or [0])[0],
                               ink=a,previous=left[-1],prev=(window[len(left)-1] or [0])[-1],gap='' if gap is None else gap,
                               width=width,box=' '.join(map(str,marks[a][2])),start=left[0],end=right[-1],
                               band=band,length=len(prev),extent=old[prev[-1]][2][2],
                               context=window[:5]+window[6:] if continuous and len(window)==11 and all(window) else [])
            assert div[-1] in {'','layout','star','reviewed','upper','lower'}
            prior = None if n in p.get('layout',{}).get('open',[]) else (
                n,'opening' if div[-1] else 'ordinary',ids,marks,codes)
        assert pos==len(p['divisions'])

def score(ts):
    for pooled in [False,True]:
        collapse = {(7,):(3,), (6,):(4,), (5,):(2,)} if pooled else {}
        for f in range(7):
            counts = [[Counter() for _ in range(10)] for _ in range(2)]
            for t in ts:
                if not t['offset'] and t['band'] and t['band']!=f:
                    for col,c in zip(counts[t['condition']=='opening'], t['context']):
                        col[collapse.get(c,c)] += 1
            base = (sum(counts[0][0].values())+40)/(sum(counts[1][0].values())+40)
            for t in ts:
                if t['band']!=f:
                    continue
                v = []
                for i,c in enumerate(t['context']):
                    key = collapse.get(c,c)
                    v.append(log2(base*(counts[1][i][key]+2)/(counts[0][i][key]+2)))
                l,r = round(sum(v[:5]),7),round(sum(v[5:]),7)
                for k,x in zip(fields[3*pooled:], [l,r,round(l+r,7)]):
                    t[k] = x if v else ''

def pairings(ts,name,match):
    groups = defaultdict(lambda: [[],[]])
    for t in ts:
        if not t['context']:
            continue
        if t['offset']:
            if name not in {t['condition']+'_all',t['condition']+'_'+t['width']}:
                continue
            positive = t['initial']==7
        else:
            if name not in ('edge','either','shafts','return'):
                continue
            if name!='edge' and t['initial'] not in {'either':{3,7},'return':{7},'shafts':{3}}[name]:
                continue
            positive = t['condition']=='opening'
        groups[tuple(t[k] for k in match.split('+'))][positive].append(t)
    for pos,neg in groups.values():
        yield from product(neg,pos)

def votes(pairs,k):
    byscan = defaultdict(list)
    for a,b in pairs:
        byscan[a['scan']].append((a[k]>b[k])+.5*(a[k]==b[k]))
    v = sum(byscan.values(),[])
    return [len(byscan),len(v),v.count(1),v.count(.5),v.count(0),
            round(100*mean(v),2) if v else '',round(100*mean(map(mean,byscan.values())),2) if v else '']

def verify(ts,name):
    actual = {(t['scan'],t['ink']):t for t in ts}
    rows = read(name+'-sites.tsv')
    assert len(ts)==len(actual)==len(rows)
    for r in rows:
        t = actual.pop((int(r['scan']),int(r['ink'])))
        for k,x in r.items():
            assert str(t[k])==x or (k in fields and abs(t[k]-float(x))<1e-7), (r,k,t[k])
    gaps = read(name+'-gaps.tsv')
    for r in gaps:
        c = Counter(t['width'] for t in ts if t['offset'] and t['condition']==r['condition']
                    and t['initial']==int(r['code']) and (r['firm']=='0' or t['context']))
        assert sum(c.values())==int(r['total'])
        assert all(c[k]==int(r[k]) for k in ('wide','close','mid','other'))
    scores = read(name+'-pairs.tsv')
    for r in scores:
        vals = votes(pairings(ts,r['test'],r['match']),r['score'])
        assert vals==[float(v) if v else '' for v in list(r.values())[3:]], (r,vals)
    print(name,len(rows),'sites,',len(gaps),'gap rows,',len(scores),'score rows reproduced')

if __name__=='__main__':
    data = list(collect())
    score(data)
    for label,holdout in [('dev',False),('reserve',True)]:
        sample = [t for t in data if (t['band']==0)==holdout]
        verify(sample,label)
        # Secondary checks. Match right edge and row length as in the earlier closing test.
        pairs = list(pairings(sample,'edge','scan'))
        close = [(a,b) for a,b in pairs if abs(a['length']-b['length'])<=5 and abs(a['extent']-b['extent'])<=100]
        print('Matched extent, scans / pairs / wins / ties / losses / pair % / scan %')
        for k in fields[:3]:
            print(k,*votes(close,k))
        for test,subset in [('edge',pairs),('extent',close),('either',list(pairings(sample,'either','scan+initial')))]:
            x,y = min(subset,key=lambda p:p[0]['left']-p[1]['left'])
            print(test,'largest left reversal, proposed end then wrap',
                  [(t['previous'],t['left'],t['right']) for t in (x,y)])
        for test,match in product(('ordinary_wide','opening_wide'),('scan','scan+prev','scan+row')):
            comp = list(pairings(sample,test,match))
            print(test,match,len({a['ink'] for a,b in comp}),'distinct returns in',len(comp),'pairs,',
                  sum(a['left']>b['left'] and a['right']>b['right'] for a,b in comp),'win on both sides')
            for a,b in comp:
                print(a['ink'],b['ink'],*(round(a[k]-b[k],7) for k in fields[:3]))
