"""Evaluate the frozen four-position prediction on two independent readings."""
from corpus import *
from math import comb
d=plants()
duplicates={'H051':'H050','H079':'H078','H083':'H082','H087':'H086','H120':'H119'}
for x,k in duplicates.items(): assert d[x]['scan']==d[k]['scan']
sets=defaultdict(set)
held={'H034','H076','H090'}
for r in rows(HERE/'followup.tsv'):
    k=r['context']
    if not k.startswith('H') or k in held:continue
    if r['target']=='F133' and r['strict']=='1' and int(r['indexed']):sets['with oval'].add(k)
    if r['target']=='short':
        if r['strict']=='1' and int(r['row']):sets['anywhere'].add(k)
        if r['strict']=='0' and int(r['indexed']):sets['other arms'].add(k)
def tail(n,a,b,k):
    return sum(comb(a,i)*comb(n-a,b-i) for i in range(k,min(a,b)+1))/comb(n,b)
assert list(map(len,(sets['with oval'],sets['anywhere'],sets['other arms'])))==[4,12,3]
evidence=[]
compare=[]
for reader in ('flowers','petals'):
    byk={r['id']:r for r in rows(HERE/reader/'colours.tsv')}
    assert len(byk)==134
    for colour in ('blue','red'):
        vals=defaultdict(set)
        for k,r in byk.items():
            value=r[colour].lower().strip()
            assert value in ('yes','no','unclear'),r
            vals[duplicates.get(k,k)].add(value)
        for k,raw in sorted(vals.items()):
            val=min(raw,key=['yes','unclear','no'].index)
            evidence.append(dict(reader=reader,property=colour,id=k,colour=val,discovery=int(k in held),
                    scopes=' / '.join(s for s in sets if k in sets[s])))
        yes={k for k in vals if 'yes' in vals[k]}
        for scope,s in sets.items():
            others=vals.keys()-held-s
            p=tail(len(others)+len(s),len(yes-held),len(s),len(yes&s))
            compare.append(dict(reader=reader,colour=colour,scope=scope,discovery=len(yes&held),
                hits=len(yes&s),n=len(s),control_yes=len(yes&others),controls=len(others),
                confirmed=' '.join(sorted(yes&s)),other=' '.join(sorted(s-yes)),p=p,adjusted=min(1.,p*12)))
save('colour-tests.tsv',compare)
save('colour-pages.tsv',evidence)
