"""Numerical audit of indexed G63 plus a one- or two-slant return. No book changes."""
from pathlib import Path
import sys
from itertools import combinations,product
from collections import Counter,defaultdict
from math import comb,prod
from hashlib import sha256
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as c
def put(name,t):c.save(D/(name+'.tsv'),t)
def read(name):return list(c.rows(D/name))
P=[dict(r,**{k:int(r[k]) for k in ('scan','prior','row','initial','final','position','count')}) for r in read('../tally/positions.tsv') if r['zone']=='stars']
def group(v,fn):
    d=defaultdict(list)
    for x in v:d[fn(x)].append(x)
    return d
known={int(r['scan']) for r in read('../outlets/returns.tsv')}
assert all(r['prior']==(r['scan'] in known) for r in P)
star={};more={};raw={};alt={};uncertain=set()
for r in read('../formulas/stars.tsv'):
    if (r['rule'],r['pooled'])!=('group','0'):continue
    for i in range(int(r['start']),int(r['end'])+1):
        star[int(r['scan']),i]=r['scan']+'-'+r['start']
for r in read('../../sentences/intervals.tsv'):
    if r['rule']!='excess':continue
    for i in range(int(r['start']),int(r['end'])+1):
        more[int(r['scan']),i]=r['scan']+'-'+r['start']
for s,v in group(read('../../blocks/tests/stars.tsv'),lambda r:int(r['scan'])).items():
    for a,b in zip(v,v[1:]):
        lo,hi=int(a['row']),int(b['row'])
        change=lambda r:int(r['alternate']) if float(r['extra_distance'])<=15 else int(r['row'])
        if lo<=0 or hi<=lo:continue
        name=f'{s}-{lo}'
        for i in range(lo,hi):raw[s,i]=name
        if change(a)!=lo or change(b)!=hi:uncertain.add(name)
        for i in range(change(a),change(b)):alt[s,i]=name
for k,name in more.items():
    if k[0] in [202,203]:raw[k]=alt[k]=name
for r in P:
    assert r['entry']==star.get((r['scan'],r['row']),'')
def data(mode,prior=False,covered=False):
    return [r for r in P if r['mode']==mode and (prior or not r['prior']) and (r['entry'] or not covered)]
def target(mode,**kw):
    return group([r for r in data(mode,**kw) if r['base']=='G63'],lambda r:r['scan'])
def assigned(r,key='selected',offset=0):
    return {'selected':star,'complete':more,'raw':raw,'alt':alt}[key].get((r['scan'],r['row']-offset),'')
def select(a,b,key='selected',offset=0):
    u,v=[assigned(r,key,offset) for r in (a,b)]
    return u and u==v
def permutations(v,block):
    obs=tuple(r['count'] for r in v)
    if block=='rotate':
        for i in range(len(v)):yield obs[i:]+obs[:i]
        return
    if block=='runs':
        n=sum(a!=b for a,b in zip(obs,obs[1:]))
        for w in permutations(v,'page'):
            if sum(a!=b for a,b in zip(w,w[1:]))==n:yield w
        return
    def cell(i):
        x=v[i]
        if block=='page':return 1
        if block=='edge':return x['initial'],x['final']
        if block=='initial':return x['initial']
        if block=='half':return x['row']<=25
        if isinstance(block,int):return (x['row']-1)//block
        return block(x)
    groups=group(range(len(v)),cell)
    pieces=[combinations(ix,sum(obs[i]==1 for i in ix)) for ix in groups.values()]
    for pick in product(*pieces):
        selected={i for sub in pick for i in sub}
        yield tuple(1 if i in selected else 2 for i in range(len(v)))
def phi(v,pred):
    return [(i,j) for i,j in combinations(range(len(v)),2) if pred(v[i],v[j])]
def exact(db,pred=select,block='page',metric='pairs',**meta):
    total=Counter({0:1});n_sites=n_edges=obs=moving=active=0
    for s,v in db.items():
        edges=phi(v,pred)
        if not edges:continue
        n_sites+=len({k for p in edges for k in p});n_edges+=len(edges)
        def val(w):
            p=[(i,j) for i,j in edges if w[i]!=w[j]]
            return len(p) if metric=='pairs' else len({v[i]['entry'] for i,j in p})
        obs+=val([r['count'] for r in v])
        pm=Counter(val(w) for w in permutations(v,block))
        moving+=len(pm)>1
        active+=1
        updated=Counter()
        for x,m in total.items():
            for y,n in pm.items():updated[x+y]+=m*n
        total=updated
    E=sum(x*m for x,m in total.items())/total.total()
    le=sum(m for x,m in total.items() if x<=obs)
    return dict(**meta,metric=metric,condition=str(block) if not callable(block) else 'other slants',scans=active,
                variable_scans=moving,sites=n_sites,pairs=n_edges,observed=obs,expected=round(E,5),
                le=le,outcomes=total.total(),p=round(le/total.total(),7))
def main():
    report=[];omit=[];details=[];tags=[]
    for mode in ('index','trial'):
        db=target(mode)
        def add(kind,db=db,pred=select,block='page',metric='pairs'):
            report.append(exact(db,pred,block,metric,mode=mode,comparison=kind))
        add('selected')
        add('mixed entries',metric='entries')
        add('selected donors',target(mode,covered=True))
        add('include prior',target(mode,prior=True))
        for key in ('complete','raw','alt'):
            add(key,pred=lambda a,b:select(a,b,key))
        add('both boundaries clear',pred=lambda a,b:select(a,b) and a['entry'] not in uncertain and a['scan'] not in [202,203])
        for offset in (-3,-2,-1,1,2,3):
            add('shift '+str(offset),pred=lambda a,b:select(a,b,offset=offset))
        for block in ['initial','edge','half',12,8,4,'rotate','runs']:
            add('selected',block=block)
        add('different line',pred=lambda a,b:select(a,b) and a['row']!=b['row'])
        add('same line',pred=lambda a,b:select(a,b) and a['row']==b['row'])
        for distance in (1,2,3,4,8):
            near=lambda a,b:b['row']-a['row']<=distance
            add(f'within {distance} rows',pred=near)
            add(f'crossing within {distance}',pred=lambda a,b:near(a,b) and a['entry'] and b['entry'] and not select(a,b))
        add('within 37 positions',pred=lambda a,b:b['position']-a['position']<=37)
        add('next G63',pred=lambda a,b:not any(a['position']<x['position']<b['position'] for x in db[a['scan']]))
        add('one pair per entry',pred=lambda a,b:select(a,b) and [a,b]==[r for r in db[a['scan']] if r['entry']==a['entry']][:2])
        points=group([r for v in db.values() for r in v if r['entry']],lambda r:r['entry'])
        for entry,v in points.items():
            if len(v)<2:continue
            s=v[0]['scan']
            details.append(dict(mode=mode,entry=entry,scan=s,both_clear=int(entry not in uncertain and s not in (202,203)),
                                rows=' '.join(str(x['row']) for x in v),counts=''.join(str(x['count']) for x in v),
                                scan_counts=''.join(str(x['count']) for x in db[s]),sites=len(v),pairs=comb(len(v),2),
                                changed=sum(a['count']!=b['count'] for a,b in combinations(v,2)),
                                ink=' / '.join(r['ink'] for r in v),boxes=' / '.join(r['box'] for r in v)))
            for remove in ('entry','scan'):
                reduced={k:[x for x in w if x['entry']!=entry] for k,w in db.items() if remove!='scan' or k!=s}
                omit.append(exact(reduced,mode=mode,omit=remove,where=entry))
        for s,v in db.items():
            for a,b in combinations(v,2):
                if b['row']-a['row']>6:continue
                tags.append(dict(mode=mode,scan=s,row_a=a['row'],row_b=b['row'],entry_a=a['entry'],entry_b=b['entry'],
                                   diff=b['row']-a['row'],positions=b['position']-a['position'],same=int(bool(select(a,b))),
                                   counts=str(a['count'])+str(b['count']),a=a['ink'],b=b['ink'],box_a=a['box'],box_b=b['box']))
    put('exact',report);put('omissions',omit);put('entries',details);put('nearby',tags)
    assert sum(r['pairs'] for r in details if r['mode']=='index')==18
    sources=[dict(r,file='../'+r['file']) for r in read('../../grounding/sources.tsv') if 183<=int(r['order'])<=205]
    assert all((D/r['file']).stat().st_size==int(r['bytes']) for r in sources)
    put('sources',sources)
if __name__=='__main__':main()
