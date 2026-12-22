"""Exploratory count of how many unrelated sign assignments admit the same arithmetic."""
from calendar_sets import *
tests={'Pisces':('28','Virgo'),'Aries':('19','Libra'),'Taurus':('3','Scorpio'),'Libra':('21','Aries')}
fixed={'Pisces','Virgo','Cancer'}
halves=['Aries','Taurus']
rest=[s for s in order if s not in fixed and s not in halves]
data=read(HERE/'degrees.tsv')
identity={s:s for s in order}
answers=[];stats=[]
for mode in ('book','trial'):
    for constraint in ['ordinary','clear_separator','also_unit_on_opposite','only_two_signs']:
        by_sign=defaultdict(set)
        all_signs={}
        for d in data:
            t=d['preceding']
            if d['mode']!=mode or not t or t=='G63 G57 G63':continue
            if constraint=='clear_separator' and d['before']!='clear':continue
            by_sign[d['sign']].add(t)
            all_signs[t]=d['preceding_signs'].split()
        def valid(sub):
            byrole=[]
            for s,(_,opposite) in tests.items():
                current=sub[s]; opp=sub[opposite]
                ts=sorted(t for t in by_sign[current] if opp in all_signs[t] and
                    (constraint!='also_unit_on_opposite' or t in by_sign[opp]) and
                    (constraint!='only_two_signs' or len(all_signs[t])==2))
                byrole.append(ts)
            return [x for x in product(*byrole) if len(set(x))==4]
        sols=valid(identity)
        for sol in sols:
            for (s,(v,opp)),code in zip(tests.items(),sol):
                answers.append(dict(mode=mode,constraint=constraint,sign=s,value=v,opposite=opp,code=code,all_signs=' '.join(all_signs[code])))
        counts=Counter()
        for h,r in product(permutations(halves),permutations(rest)):
            sub={**identity,**dict(zip(halves,h)),**dict(zip(rest,r))}
            counts[len(valid(sub))]+=1
        stats.append(dict(mode=mode,constraint=constraint,assignments=len(sols),perms=counts.total(),
                          at_least_one=counts.total()-counts[0],max_assignments=max(counts)))
table(HERE/'assignments.tsv',answers)
table(HERE/'assignment-null.tsv',stats)
# Exploratory. Which matching planet fragments are even on the same ring?
planet={'Pisces':'Venus','Taurus':'Moon','Aries':'Sun','Libra':'Saturn','Cancer':'Jupiter','Virgo':'Mercury'}
frags=defaultdict(set)
for d in read(HERE/'candidates.tsv'):
    if d['correct']=='1' and d['mode']=='window':frags[d['reading']].add(d['codes'])
locs=read(HERE/'locations.tsv')
dist=[]
for d in data:
    if d['mode']!='book' or not d['value']:continue
    if d['value']=='15':
        if d['preceding']!='G63 G57 G63':continue
    elif not any(v['mode']=='book' and v['sign']==d['sign'] and d['preceding']==v['code'] for v in answers):continue
    p=planet[d['sign']]
    for x in frags[p] or ['']:
        dest=[m for m in locs if m['codes']==x and m['sign']==d['sign']]
        dist.append(dict(sign=d['sign'],planet=p,fragment=x,unit_row=d['row'],value=d['value'],unit_offset=d['offset'],
                        fragment_rows=' '.join(m['row'] for m in dest),fragment_offsets=' '.join(m['offset'] for m in dest)))
table(HERE/'proximity.tsv',sorted(dist,key=lambda d:(d['sign'],d['fragment'])))
