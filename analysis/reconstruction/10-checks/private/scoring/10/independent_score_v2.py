"""Role 10 scoring. Run without arguments for synthetic checks. Vote access only after release."""
import csv, hashlib, sys, json
from pathlib import Path
from collections import Counter

here=Path(__file__).resolve().parent
shape=here.parent/'shape'
assert __debug__

def records(name, fields, separator=','):
    with (shape/name).open(newline='') as stream:
        r=csv.DictReader(stream,delimiter=separator)
        assert r.fieldnames==fields.split(),name
        result=list(r)
    for n,row in enumerate(result,2):
        assert None not in row and all(item and item.strip() for item in row.values()), (name,n)
    return result

def signed_rule(totals):
    pos=sum(v>0 for v in totals)
    neg=sum(v<0 for v in totals)
    outcome=('insufficient' if pos+neg<4 else 'supports' if pos>neg else
             'contradicts' if neg>pos else 'tie')
    return dict(positive=pos,negative=neg,zero=len(totals)-pos-neg,outcome=outcome)

sign={'NY':1,'YN':-1,'YY':0,'NN':0,'Y':1,'N':-1,'U':0}

def resolve(contrast, ordered, addr, rims, second, leaves):
    # Input order is the original scan/card order. Adjacency is undirected.
    vote={}
    for i in ordered:
        r=rims[i]
        if r['eligible']=='N' or (contrast=='T' and r['right']!='Y'):
            continue
        if contrast=='R':
            vote[i]='U' if 'U' in (r['left'],r['right'],r['eligible']) else r['left']+r['right']
        else:
            vote[i]='U' if r['eligible']=='U' else second[i]['call']
    edges={i:set() for i in vote}
    uncertain=set()
    links=[]
    ledger=rims if contrast=='R' else second
    for i,row in ledger.items():
        field=row['links']
        if field=='-':
            continue
        for link in field.split(','):
            link=link.strip()
            j=link[1:] if link.startswith('?') else link
            assert j in rims and j!=i, ('unknown context ID or self-link',contrast,i,j)
            assert addr[j]['group']==addr[i]['group'],('cross-leaf link',i,j)
            excluded=[k for k in (i,j) if k not in vote]
            links.append(dict(source=i,target=j,uncertain=link.startswith('?'),excluded=excluded))
            if excluded:
                continue
            if link.startswith('?'):
                uncertain.add(i)
            edges[i].add(j)
            edges[j].add(i)
    counts={leaf:Counter() for leaf in leaves}
    done=set()
    unions=[]
    for i in vote:
        if i in done:
            continue
        ids=set()
        todo=[i]
        while todo:
            current=todo.pop()
            if current not in ids:
                ids.add(current)
                todo.extend(edges[current]-ids)
        done.update(ids)
        calls={j:vote[j] for j in vote if j in ids}
        conflicting=len(set(calls.values()))!=1
        doubtful=bool(ids & uncertain)
        status='U' if conflicting or doubtful else calls[i]
        leaf=addr[i]['group']
        counts[leaf][status]+=1
        unions.append(dict(key=i,group=leaf,members=calls,conflict=conflicting,
                           uncertain_link=doubtful,status=status))
    assert done==set(vote)
    summaries={}
    for leaf,c in counts.items():
        total=sum(sign[k]*n for k,n in c.items())
        summaries[leaf]=dict(counts=dict(c),primary=total,adverse=total-c['U'])
    result={k:signed_rule([s[k] for s in summaries.values()]) for k in ('primary','adverse')}
    reversal={s['outcome'] for s in result.values()}=={'supports','contradicts'}
    return dict(links=links,unions=unions,leaves=summaries,result=result,reversal=reversal)

def real():
    scans=records('scans.csv','sheet scan group folio file_from_root url institution local_date image_id sha256 x0 y0 x1 y1 count sheet_sha256')
    noms=records('nominations.csv','id scan group card x y')
    sheet={r['scan']:r['sheet'] for r in scans}
    assert len(sheet)==len(scans)==28
    leaves=list(dict.fromkeys(r['group'] for r in scans))
    assert len(leaves)==14
    keyed={(sheet[r['scan']],int(r['card'])):r['id'] for r in noms}
    addr={r['id']:r for r in noms}
    assert len(keyed)==len(noms)==len(addr)
    assert noms==sorted(noms,key=lambda r:(int(r['scan']),int(r['card'])))
    selected=records('selector/calls.csv','sheet card call reason')
    decisions={keyed[r['sheet'],int(r['card'])]:r['call'] for r in selected}
    assert len(selected)==len(decisions) and decisions.keys()==addr.keys()
    assert set(decisions.values())<={'Y','N','U'}
    ordered=[i for i in addr if decisions[i]!='N']
    first=records('judge/rims.tsv','id eligible left right tail landmarks links','\t')
    assert [r['id'] for r in first]==ordered
    for r in first:
        assert r['eligible'] in ('Y','U','N') and r['tail'] in ('L','R','B','-','?')
        allowed={'X','Y','U','N'} if r['eligible']=='N' else {'Y','U','N'}
        assert {r['left'],r['right']}<=allowed
    rims={r['id']:r for r in first}
    second=records('judge/uprights.tsv','id call landmarks links','\t')
    expected=[i for i in ordered if rims[i]['eligible']!='N' and rims[i]['right']=='Y']
    assert [r['id'] for r in second]==expected
    assert all(r['call'] in ('Y','N','U') for r in second)
    upright={r['id']:r for r in second}
    results={k:resolve(k,ordered,addr,rims,upright,leaves) for k in ('R','T')}
    with (here/'independent-score.json').open('x') as out:
        json.dump(results,out,indent=2)
    print('Independent vote scoring completed. Results retained privately.')

def synthetic():
    assert signed_rule([1,1,1,0])['outcome']=='insufficient'
    assert signed_rule([1,1,-1,-1])['outcome']=='tie'
    assert signed_rule([1,1,1,-1])['outcome']=='supports'
    assert signed_rule([-1,-1,-1,1])['outcome']=='contradicts'
    ids=list('abcdefghijk')
    addr={i:dict(group='a') for i in ids}
    rims={i:dict(left='N',right='Y',eligible='Y',links='-') for i in ids}
    for i,j in [('a','b'),('c','b'),('d','?e'),('f','g')]:
        rims[i]['links']=j
    rims['g']['left']='Y'
    rims['h']['eligible']='U'
    rims['i']['eligible']='N'
    rims['j'].update(left='Y',right='N')
    rims['k']['left']='U'
    upright={i:dict(call='Y',links='-') for i in 'abcdefghk'}
    upright['a']['links']='b'
    upright['g']['call']='N'
    r,t=[resolve(k,ids,addr,rims,upright,['a','blank']) for k in ('R','T')]
    assert r['leaves']['a']==dict(counts={'NY':1,'U':4,'YN':1},primary=0,adverse=-4)
    assert list(r['unions'][0]['members'])==list('abc')
    assert r['leaves']['blank']['primary']==0
    assert t['leaves']['a']==dict(counts={'Y':6,'N':1,'U':1},primary=5,adverse=4)
    # Known exclusions do not merge two otherwise distinct participants.
    ids=list('abcd')
    rims={i:dict(left='N',right='Y',eligible='N' if i in 'cd' else 'Y',links='-') for i in ids}
    rims['a']['links']='?c'
    rims['c']['links']='b,d'
    upright={i:dict(call='Y',links='-') for i in 'ab'}
    r,t=[resolve(k,ids,addr,rims,upright,['a']) for k in ('R','T')]
    assert r['leaves']['a']['adverse']==2
    assert [entry['excluded'] for entry in r['links']]==[['c'],['c'],['c','d']]
    assert r['links'][0]['uncertain']
    assert not t['links'] and t['leaves']['a']['primary']==2
    print('Exclusion links retained in both directions and between excluded IDs. No union via excluded IDs or inherited T link.')
    print('Synthetic contrasts, blank leaves, minimum and majority, transitive and uncertain links, disagreement and adverse totals passed.')

if __name__=='__main__':
    if len(sys.argv)==1:
        synthetic()
    elif sys.argv[1:]==['released']:
        real()
    else:
        raise ValueError('expected no argument or released')
