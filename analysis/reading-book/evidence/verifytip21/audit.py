"""Recompute the preregistered left-tip comparison from individual observations."""
import csv
from collections import defaultdict, Counter
from pathlib import Path
from statistics import median
from itertools import product

OUT=Path(__file__).resolve().parent
DATA=OUT.parent/'turn21'
def read(p):
    with p.open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(filename, rows):
    with (OUT/filename).open('w') as f:
        w=csv.DictWriter(f, fieldnames=rows[0], delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def labels(t):
    return [t[f'reading{i}'].strip('[]') for i in '12']
def low(t):
    return median(int(t[f'px{i}']) for i in '12') if all(t[f'px{i}'].isdigit() for i in '12') else None
def gap(l,r):
    return int(r['box'].split()[0])-int(l['box'].split()[2])
def both(t):
    return t['use1']==t['use2']=='1'
def agree(t):
    a,b=labels(t)
    return bool(a and a==b)
def exact(t):
    return labels(t)==[t['book']]*2

def raw_check(area, rows):
    """Keep every observation between the matched start and right-hand site."""
    outputs=[]
    for k in '12':
        path=DATA/area.rstrip('0123456789')/(k+'.tsv')
        raw=[t for t in read(path) if t['area']==area]
        def locate(row):
            ii=[i for i,t in enumerate(raw) if all(t[f]==row[f+k] for f in ('x','reading','gap','px'))]
            assert len(ii)==1,(area,row['ink'],ii)
            return ii[0]
        i,j=locate(rows[1]),locate(rows[6])
        assert locate(rows[2])==i+1
        if both(rows[5]):
            assert locate(rows[5])==j-1
        outputs.append([t['reading'].strip('[]') for t in raw[i:j]])
    return outputs

def cases():
    grouped=defaultdict(list)
    for t in read(DATA/'observations.tsv'):
        grouped[t['area']].append(t)
    assert len(grouped)==107
    pool={r['start']:r for r in read(DATA.parent/'echo21/middle.tsv') if not r['sameLeft']==r['sameRight']=='1'}
    records=[]
    for area,rows in grouped.items():
        if rows[0]['ink'] not in pool or len(rows)<7 or rows[6]['ink']!=pool[rows[0]['ink']]['end'] or rows[6]['book'] not in ('G2','G87'):continue
        l,start,tip,mid,slant,end,r=rows[:7]
        assert [x['book'] for x in rows[1:6]]==['G87','G3','G57','G8','G63']
        assert gap(end,r)==int(pool[l['ink']]['after'])
        which=labels(tip)[0] if agree(tip) else '?'
        aligned=bool(both(end) and low(end) is not None and which in ('G3a','G3b'))
        observed=raw_check(area,rows)
        if aligned:
            assert (observed[0]==observed[1])==all(map(agree,(start,mid,slant,end)))
        records.append(dict(area=area,scan=l['scan'],left=l['book'],right=r['book'],tip=tip['ink'],after=end['ink'],
                            which=which,low=low(end),box=gap(end,r),clear=int(end['gap1']==end['gap2']=='clear'),
                            before=low(l) if both(l) else None,beforeBox=gap(l,start),aligned=int(aligned),readerConsensus=int(all(map(agree,(start,mid,slant,end)))),
                            sameMiddle=int(all(map(exact,(start,mid,slant,end)))),sameRight=int(exact(r)),
                            contiguous=int(all(map(both,(start,tip,mid,slant,end)))),
                            firm=int(all(tip['reading'+k]==which for k in '12')),
                            rawCountA=len(observed[0]),rawCountB=len(observed[1])))
    assert len(records)==len({t['tip'] for t in records})==51
    old={x['ink'] for x in read(DATA.parent/'fresh18'/'sites.tsv') if '1' in [x[k] for k in ('direct','packet','review')]}
    for sub in ('restart18','doublerow18','link19','link20'):
        for area in read(DATA.parent/sub/'areas.tsv'):
            old.update(area['inks'].split())
    mainareas=set(grouped)-{r['area'] for r in records}
    repeat={t['ink'] for area in mainareas for t in grouped[area]}
    for r in records:
        inks={t['ink'] for t in grouped[r['area']][1:7]}
        r['earlier']=int(bool(inks & old))
        r['repeat']=int(bool(inks & repeat))
        r['verified']=int(all(r[k] for k in ('sameMiddle','sameRight','contiguous')))
    return records

def compare(rows,right,selection,metric):
    rows=[r for r in rows if r[metric] is not None]
    d=dict(right=right,selection=selection,metric=metric)
    for t in 'ab':
        v=[x for x in rows if x['which']=='G3'+t]
        d[t]=len(v)
        d[t+'Median']=median(x[metric] for x in v) if v else ''
        d[t+'Clear']=sum(x['clear'] for x in v)
    comb=[(b,a) for b,a in product(rows,rows) if b['which']=='G3b' and a['which']=='G3a']
    for prefix,z in [('all',comb),('within',[(b,a) for b,a in comb if a['scan']==b['scan']])]:
        wins=sum(b[metric]>a[metric] for b,a in z)
        ties=sum(b[metric]==a[metric] for b,a in z)
        d[prefix+'N']=len(z)
        d[prefix+'Wins']=wins
        d[prefix+'Ties']=ties
        d[prefix+'Fraction']=(wins+ties/2)/len(z) if z else ''
        d[prefix+'Scans']=' '.join(sorted({x['scan'] for pair in z for x in pair},key=int))
    return d

def results(rows):
    for right in ('G87','G2'):
        q=[x for x in rows if x['right']==right and x['aligned']]
        for name,f in [
                ('all',lambda x:1),('G1',lambda x:x['left']=='G1'),
                ('firm',lambda x:x['firm']),('verified',lambda x:x['verified']),
                ('first',lambda x:not (x['earlier'] or x['repeat'])),
                ('readerConsensus',lambda x:x['readerConsensus']),
                ('sameMiddle',lambda x:x['sameMiddle']),
                ('sameMiddleRight',lambda x:x['sameMiddle'] and x['sameRight']),
                ('contiguousConsensus',lambda x:x['contiguous'] and x['readerConsensus'] and x['sameRight'])]:
            for metric in ('low','box','before','beforeBox','clear'):
                yield compare([x for x in q if f(x)],right,name,metric)

def crosscheck(rows,scores):
    reference={r['area']:r for r in read(DATA/'tips.tsv')}
    for r in rows:
        t=reference[r['area']]
        for col in ('scan','tip','after','left','right','which','box','clear','beforeBox','verified','earlier','repeat','low','before','aligned'):
            x=t['qualified' if col=='aligned' else col]
            assert (x==str(r[col]) or (x=='' and r[col] is None)), (r['area'],col,x,r[col])
    ref=read(DATA/'tip-scores.tsv')
    mapping=dict(free='a',loop='b',freeMedian='aMedian',loopMedian='bMedian',pairs='allN',wider='allFraction',within='withinN',withinWider='withinFraction',freeClear='aClear',loopClear='bClear')
    idx={(r['right'],r['selection'],r['metric']):r for r in scores}
    assert len(ref)==len(set((r['right'],r['method'],r['metric']) for r in ref))==50
    for r in ref:
        k=r['right'],r['method'],r['metric']
        for c1,c2 in mapping.items():
            a,b=r[c1],idx[k][c2]
            assert a==str(b) or float(a)==b,(k,c1,a,b)
    print('All 51 cases and 50 summary rows matched.')

if __name__=='__main__':
    rows=cases()
    save('cases.tsv',rows)
    scores=list(results(rows))
    save('recomputed.tsv',scores)
    crosscheck(rows,scores)
    print(Counter((r['right'],r['aligned'],r['which']) for r in rows))
