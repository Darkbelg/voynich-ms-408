"""Recount progression controls from edition 13 without test, echo or rotate."""
import sys
from pathlib import Path
from collections import defaultdict, Counter
from itertools import product
from fractions import Fraction
from statistics import mean
D = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D.parents[1]))
from evidence.progression.prepare import edition
from evidence.model import rows, table, PARTS, RESERVE

def read(f):
    return list(table(D / (f+'.tsv')))

def entries(pages):
    for scan,rr in rows(pages).items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:
            continue
        p=pages[scan-1]
        bounds=[i for i,r in enumerate(rr) if p['evidence'][r.sites[-1].idx][0]=='stop']
        for left,right in zip(bounds,bounds[1:]):
            block=rr[left:right+1]
            if len(block)<3 or block[-1].n-block[0].n!=right-left:
                continue
            if any(r.kind!='line' or r.unsure or r.bad or r.n in p.get('detachedRows',[]) for r in block):
                continue
            yield (scan,block[1].n), (block[0].sites[-1].reason,block[1:])

def form(a):
    return '+'.join(m[2] or m[1] for m in a.ms)

def triples(blocks,width):
    cases={}
    for (s,start),(left,rr) in blocks.items():
        for r in rr:
            u=r.sites
            gaps=[999 if a.seg!=b.seg else b.box[0]-a.box[2] for a,b in zip(u,u[1:])]
            def cue(i):
                if i<0 or i+3>len(u) or any(t.seg!=u[k].seg or not t.codes for t in u[i:i+3]):
                    return None
                return sum((t.codes==(64,))-(t.codes==(296,)) for t in u[i:i+3])
            for i in range(2,len(u)-2):
                if u[i].codes not in [(64,),(296,)] or u[i-1].codes!=(296,) or u[i+1].codes!=(75,):
                    continue
                if max(gaps[i-1:i+1])>=width or not width<=gaps[i+1]<=150:
                    continue
                if not u[i+2].codes or not u[i-2].codes:
                    continue
                k=1+max((h for h in range(i-1) if gaps[h]>=width),default=-1)
                if k==0 or gaps[k-1]>150 or not all(a.codes for a in u[k:i]):
                    continue
                z=dict(scan=s,start=start,row=r.n,loop=int(u[i].codes==(64,)),opening=int(r.n==start),
                       stem=' '.join(map(form,u[k:i])),previous=' '.join(map(form,u[i-2:i])),
                       following=form(u[i+2]),trim=min(i,len(u)-2-i),
                       location='first' if r.n==start else 'last' if r==rr[-1] else 'middle')
                if k>=4 and max(gaps[k-4:k])<=150 and all(a.codes for a in u[k-4:k]):
                    z.update(prior=form(u[k-1]),cue=cue(k-4),far=cue(k-7),forward=cue(i+3),
                             third=3*(k+i+1)//(2*len(u)),
                             copy=int(u[k-3].codes==(296,) and u[k-2].codes in [(296,),(64,)] and u[k-1].codes==(75,)))
                cases[u[i].ink]=z
    return cases

def sign(x):
    return int(x>0)-int(x<0)

def contrasts(cases):
    for mode,key in [('same','stem'),('local','previous')]:
        buckets=defaultdict(lambda:[[],[]])
        for ink,t in cases.items():
            buckets[t['scan'],t[key]][t['loop']].append(ink)
        for cups,loops in buckets.values():
            for a,b in product(loops,cups):
                l,c=cases[a],cases[b]
                if l['row']==c['row']:
                    continue
                z=dict(sameentry=l['start']==c['start'],adjacent=(l['prior'],l['following'])==(c['prior'],c['following']),
                       position=l['location']==c['location'],third=l['third']==c['third'],samecue=l['cue']==c['cue'],
                       copy=l['copy'] or c['copy'])
                rec={k:int(v) for k,v in z.items()}
                for k in ('cue','opening','far','forward'):
                    rec[k]=None if None in (l[k],c[k]) else sign(l[k]-c[k])
                yield (mode,a,b),rec

def ranks(cases,mode):
    keys=dict(local=['previous'],flanks=['stem','following','prior'],echo=['stem','cue'],position=['stem','third'])
    b=defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    for t in cases.values():
        if mode=='centre' and t['trim']<7:
            continue
        if mode not in ('full','centre') and 'cue' not in t:
            continue
        k=tuple(t[a] for a in keys.get(mode,['stem']))
        b[t['scan'],t['start']][k][t['row']].append(t['loop'])
    for (s,start),groups in b.items():
        votes=defaultdict(list)
        for g in groups.values():
            if len(g)<2:continue
            rates={k:Fraction(sum(a),len(a)) for k,a in g.items()}
            for n,x in rates.items():
                votes[n].append((len(g)*x-sum(rates.values()))/(len(g)-1))
        if start not in votes:continue
        v={k:mean(a) for k,a in votes.items()}
        best=max(v.values())
        score=mean(Fraction(sign(v[start]-x)) for k,x in v.items() if k!=start)
        yield (s,start),dict(n=len(v),first=v[start],score=score,hit=Fraction(int(v[start]==best),list(v.values()).count(best)),
                             chance=Fraction(1,len(v)),variable=int(any(any(a) for a in votes.values())))

def verify(expected,records):
    assert set(expected)==set(records),len(expected.keys() ^ records.keys())
    for i,rec in expected.items():
        for k,v in rec.items():
            val=records[i][k]
            assert (abs(float(val)-float(v))<1e-10 if isinstance(v,Fraction) else val==('' if v is None else str(v))), (i,k,v,val)

def main():
    blocks=dict(entries(edition()))
    print('Bounded multi-line entries',len(blocks))
    allr={}
    for w in (15,10,20):
        cases=triples(blocks,w)
        modes=['full','centre']
        if w==15:
            main=cases
            modes+=['same','local','flanks','echo','position']
        for mode in modes:
            for (s,n),rec in ranks(cases,mode):
                allr[w,mode,s,n]=rec
    primary={i:z for i,z in main.items() if 'cue' in z}
    print('full, controls',len(main),len(primary))
    verify(primary,{int(t['ink']):t for t in read('neighbours')})
    pairs=dict(contrasts(primary))
    verify(pairs,{(t['match'],int(t['loop']),int(t['cup'])):t for t in read('contrasts')})
    verify(allr,{(int(t['width']),t['test'],int(t['scan']),int(t['start'])):t for t in read('choices')})
    print('reproduced pairs and entry scores',len(pairs),len(allr))
    for mode in ('same','local'):
        for rule in ('all','sameentry','samecue','adjacent','third','no149','reserve','entrycue','entryflanks','entrythird','entry149excluded'):
            ps=[(l,c,t['opening']) for (kind,l,c),t in pairs.items()
                if kind==mode and t['opening'] and dict(t,all=True,no149=primary[l]['scan']!=149,
                  reserve=primary[l]['scan'] in RESERVE,entrycue=t['sameentry'] and t['samecue'],
                  entryflanks=t['sameentry'] and t['adjacent'],entrythird=t['sameentry'] and t['third'],
                  entry149excluded=t['sameentry'] and primary[l]['scan']!=149)[rule]]
            uses=Counter(i for l,c,x in ps for i in (l,c))
            print(mode,rule,'loop first / later',sum(x>0 for l,c,x in ps),sum(x<0 for l,c,x in ps),
                  'sites, max reuse, scans, entries',len(uses),max(uses.values()),len({primary[i]['scan'] for i in uses}),
                  len({(primary[i]['scan'],primary[i]['start']) for i in uses}))
    by_entry=defaultdict(Counter)
    for (kind,l,c),z in pairs.items():
        if kind=='same' and z['opening'] and z['sameentry']:
            t=primary[l]
            by_entry[t['scan'],t['start']][z['opening']]+=1
            if z['adjacent'] or z['opening']<0:
                print('matched flanks or contrary',l,c,'same cue',z['samecue'])
    print('entry margins',Counter(sign(v[1]-v[-1]) for v in by_entry.values()),'scan 149 entry 19',by_entry[149,19])
    shared=defaultdict(set)
    for t in main.values():
        shared[t['scan'],t['start'],t['stem']].add(t['row'])
    eligible=defaultdict(set)
    for (s,n,stem),lines in shared.items():
        if len(lines)>1:
            eligible[s,n].update(lines)
    print('entries with repeats on any lines',len(eligible))
    length_credit=Counter()
    for (s,n),lines in eligible.items():
        if n not in lines:continue
        sizes={r.n:len(r.sites) for r in blocks[s,n][1] if r.n in lines}
        assert len(sizes)==allr[15,'full',s,n]['n']
        best=max(sizes.values())
        credit=Fraction(int(sizes[n]==best),list(sizes.values()).count(best))
        length_credit['all']+=credit
        if allr[15,'full',s,n]['variable']:
            length_credit['varied']+=credit
    print('longest by site count',length_credit)
    for z in read('rotation'):
        w,m,a=int(z['width']),z['kind'],z['sample']
        scores=[v for (i,k,s,n),v in allr.items() if i==w and k==m and
                {'all':True,'reserve':s in RESERVE,'dev':s not in RESERVE,'not149':s!=149,'star':blocks[s,n][0]=='star'}[a]]
        for k,x in [('n',len(scores)),('varied',sum(t['variable'] for t in scores)),('up',sum(t['score']>0 for t in scores)),
                    ('down',sum(t['score']<0 for t in scores)),('hits',sum(t['hit'] for t in scores)),('expected',sum(t['chance'] for t in scores))]:
            assert abs(float(z[k])-float(x))<=.0050001,(w,m,a,k,x,z[k])
        if m=='full' and w==15:
            v=[t for t in scores if t['variable']]
            print(a,'varied',len(v),'hits, baseline',float(sum(t['hit'] for t in v)),float(sum(t['chance'] for t in v)),
                  'wins',sum(t['hit']==1 for t in v),'shared',sum(0<t['hit']<1 for t in v))
    for region in read('repeat'):
        for i in map(int,region['inks'].split()):
            if i in main:
                t=main[i]
                print(region['area'],i,t['start'],t['row'],t['location'],t['loop'],t['stem'],t['following'],'controlled',i in primary)

if __name__=='__main__':
    main()
