"""Find distinct whole adjacent pairs shared between circular text bands and other panels."""
from pairs import *
import random
from itertools import chain
other=defaultdict(list);zodiac=[]
for w,v in pairs:
    if w in inband:zodiac.append((w,v))
    elif index[w]['sec']!='zodiac':
        other[index[w]['k'],index[v]['k']].append((w,v))
def compare():
    for w,v in zodiac:
        a,b=index[w]['k'],index[v]['k']
        for k,l in [(a,b),(b,a)] if a!=b else [(a,b)]:
            for i,j in other.get((k,l),[]):
                yield dict(wheel=index[w]['p'],band=inband[w][1],source=str(w)+' '+str(v),signs=sig([w,v]),length=len(a+b),other=index[i]['p'],other_section=index[i]['sec'],match=str(i)+' '+str(j),order='same' if a==k else 'swapped',identity=' '.join(sorted([a,b])),firm_middle=int('possible' not in index[w]['after']+index[v]['before']+index[i]['after']+index[j]['before']),firm_all=int(all(strong(s)for s in (i,j,w,v))),source_ink=ink(w)+' '+ink(v),other_ink=ink(i)+' '+ink(j),source_boxes=index[w]['box']+' | '+index[v]['box'],other_boxes=index[i]['box']+' | '+index[j]['box'])
links=list(compare());save('return/before-links.tsv' if before else 'return/ring-links.tsv',links)
eligible_panels={index[i]['p'] for vs in other.values() for i,j in vs}
print('panels',len(eligible_panels),'wheels',len(set(index[w]['p']for w,v in zodiac)),'zodiac pairs',len(zodiac),'other pairs',sum(map(len,other.values())))
def stats():
    for l in [8,9,10,11,12]:
        for rule,use in [('all',lambda z:True),('same order',lambda z:z['order']=='same'),('firm middle',lambda z:z['firm_middle']),('all edges firm',lambda z:z['firm_all'])]:
            overlap=defaultdict(set)
            for z in links:
                if z['length']>=l and use(z):
                    overlap[z['wheel'],z['other']].add(z['identity'])
            n=max(map(len,overlap.values()),default=0)
            winners=' | '.join(p+' '+q for (p,q),s in overlap.items() if len(s)==n)
            yield dict(minimum=l,rule=rule,one_or_more=len(overlap),two_or_more=sum(len(x)>=2 for x in overlap.values()),three_or_more=sum(len(x)>=3 for x in overlap.values()),highest=n,leaders=winners,taurus_112=len(overlap['f72r1','f112r']))
s=list(stats());save('return/before-ranks.tsv' if before else 'return/ranks.tsv',s)
for r in s:print(*list(r.values())[:6],r['leaders'][:80],r['taurus_112'])
print('focused',[(z['source'],z['match'],z['order'],z['signs'])for z in links if z['wheel']=='f72r1' and z['other']=='f112r'])
