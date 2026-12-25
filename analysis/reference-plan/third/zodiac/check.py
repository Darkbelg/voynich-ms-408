"""Look for paired positions on consecutive lines, after a known f58r lead."""
from pathlib import Path
import csv,sys
from collections import defaultdict, Counter
from itertools import combinations
HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
sys.path.insert(0,str(A/'handmer'))
from book import collect,table
def save(path,header,rows):
    with (HERE/path).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

words,runs,segments=collect()
def seq(ms):
    return tuple(m['code'] for m in ms)
def fine(ms):
    return tuple((m['code'],m['variant'],m['slants'],m.get('returnVariant')) for m in ms)
def info(ms):
    a=ms[0]
    x,y,r,b=zip(*(m['box'] for m in ms))
    return [a['scan'],words[a['word']]['folio'],a['line'],a['id'],ms[-1]['id'],
      f'{min(x)} {min(y)} {max(r)} {max(b)}',' '.join(str(m['id'])+('/'+str(m['part']) if m['part'] else '') for m in ms),
      ' '.join((m['variant'] or '-')+('('+str(m['slants'])+','+str(m.get('returnVariant') or '-')+')' if m['code']=='G13' else '') for m in ms)]
fields='scan folio row first last box locations variants'
layout={'70v2':[('outer',19),('inner',10)],'70v1':[('inner',5),('outer',10)],'71r':[('inner',5),('outer',10)],
 '71v':[('inner',5),('outer',10)],'72r1':[('inner',5),('outer',10)],'72r2':[('inner',9),('middle',16),('top',5)],
 '72r3':[('inner',7),('middle',11),('outer',12)],'72v3':[('outer',19),('inner',12)],'72v2':[('outer',18),('inner',12)],
 '72v1':[('inner',10),('outer',20)],'73r':[('top',4),('inner',10),('middle',16)],'73v':[('top',4),('inner',10),('middle',16)]}
positions={w:iter((name,k+1) for name,num in ls for k in range(num)) for w,ls in layout.items()}
rings=defaultdict(list)
types=defaultdict(list)
labels=[]
samples={}
for r in table(A/'grounding/lunar-actions/label_test.tsv'):
    if r['kind']!='figure':continue
    w=r['wheel']
    ring,pos=next(positions[w])
    name=f'{w}-{ring}-{pos}'
    ids=list(map(int,r['runs'].split()))
    ms=[m for v in ids for m in runs.get(v,[])]
    ok=bool(ids) and all(v in runs for v in ids)
    t=seq(ms) if ok else ()
    if ok:
        types[t].append(name)
        samples[name]=ms
    rings[w,ring].append((name,t))
    labels.append([name,r['runs'],int(ok),len(t) if ok else '']+(info(ms) if ok else ['']*8))
assert all(next(it,None)==None for it in positions.values())
save('labels.tsv','position runs complete length '+fields,labels)
twins=[t for t,ns in types.items() if any(n.startswith('72r1-') for n in ns) and any(n.startswith('72r2-') for n in ns)]
print('Twins',[(len(t),types[t]) for t in twins])
print('Types',len(types),sum(map(len,types.values())))
suffix=defaultdict(set)
for t in types:suffix[t[0]].add(len(t))
hits=defaultdict(list)
linecount=set()
for (scan,s),allms in segments.items():
    if not (4<=scan<=178 and not 127<=scan<=134):continue
    for i,a in enumerate(allms):
        if a['line']==None or a['word'] not in runs: continue
        linecount.add((scan,a['line']))
        for n in sorted(suffix[a['code']]):
            ms=allms[i:i+n]
            if len(ms)!=n or any(m['word'] not in runs or m['line']!=a['line'] for m in ms):continue
            t=seq(ms)
            if t not in types:continue
            left='internal' if i>0 and allms[i-1]['word']==a['word'] else words[a['word']]['before']
            right='internal' if i+n<len(allms) and allms[i+n]['word']==ms[-1]['word'] else words[ms[-1]['word']]['after']
            gaps=' '.join(str(j+1)+'/'+words[y['word']]['before'] for j,(x,y) in enumerate(zip(ms,ms[1:])) if x['word']!=y['word'])
            details=[name for name in types[t] if fine(ms)==fine(samples[name])]
            hits[t].append([left,right,gaps,' '.join(details),*info(ms)])
print('lines',len(linecount))
head='positions before after divisions detailed_match '+fields
save('matches.tsv',head,[[' '.join(types[t]),*hit] for t in types for hit in hits[t]])
save('shared.tsv',head,[[' '.join(types[t]),*hit] for t in twins for hit in hits[t]])
for t in twins: print(types[t],len(hits[t]),[m[7] for m in hits[t]])
def pairs(ts):
    for (a,x),(b,y) in combinations(ts,2):
        if x and y and x!=y and len(x)>=5 and len(y)>=5:
            yield a,x,b,y
def neigh(w,r,a,b):
    return tspos[b]==tspos[a]+1 or (tspos[a]==0 and tspos[b]==len(rings[w,r])-1 and r!='top')
tspos={n:k for ls in rings.values() for k,(n,t) in enumerate(ls)}
comparisons=[]
for (w,r),ts in rings.items():
    for a,x,b,y in pairs(ts):
        adj=neigh(w,r,a,b)
        if adj and tspos[b]!=tspos[a]+1:
            a,x,b,y=b,y,a,x
        comparisons.append((a,x,b,y,adj))
result=[]
examples=[]
for kind in ['any','bounded','detailed','bounded_detailed']:
    def take(name,x):
        return [v for v in hits[x] if ('bounded' not in kind or 'internal' not in v[:2]) and ('detailed' not in kind or name in v[3].split())]
    stats=Counter()
    for a,x,b,y,adj in comparisons:
        left=take(a,x)
        right=take(b,y)
        usable=bool(left and right)
        success=0
        for p in left:
            for q in right:
                if p[4]!=q[4] or abs(p[6]-q[6])>1:continue
                if set(p[10].split()) & set(q[10].split()):continue
                success+=1
                direct=(p[6],p[7])<(q[6],q[7])
                examples.append([kind,a,b,int(adj),len(left),len(right),int(direct),p[5],p[6],q[6],p[7],q[7],p[0],p[1],q[0],q[1]])
        stats[adj,0]+=1
        stats[adj,1]+=usable
        stats[adj,2]+=bool(success)
        stats[adj,3]+=success
    for adj in [True,False]:result.append([kind,int(adj),*[stats[adj,j] for j in range(4)]])
save('close.tsv','test first second adjacent hits_first hits_second same_order folio row_first row_second start_first start_second before_first after_first before_second after_second',examples)
print(result)
# Follow-ups motivated by the pale bull example. No untouched evaluation implied.
assert (samples['71v-inner-1'][0]['id'],samples['71v-inner-2'][0]['id'])==(130027001,130028001)
first,second,third=[samples['71v-inner-'+str(i)] for i in [1,2,3]]
assert fine(first[:4])==fine(second[:4])
fifth=segments[171,'5']
assert fine(fifth[12:16])==fine(third[:4]) and fine(fifth[16:19])!=fine(third[4:])
assert fine(segments[171,'3'][10:14])==fine(third[:4])
assert fine(samples['70v1-inner-2'])==fine(second)
save('bull.tsv','source '+fields,[[name,*info(ms)] for name,ms in [
    ('bull_1',first),('row_3',segments[171,'3'][27:34]),('bull_2',second),
    ('row_4',segments[171,'4'][29:34]),('possible_extension',segments[171,'4'][34:35]),
    ('ram_2',samples['70v1-inner-2']),('bull_3',third),('row_5',fifth[12:19]),
    ('same_start_earlier',segments[171,'3'][10:14])]])
strict=[e for e in examples if e[0]=='bounded_detailed']
assert min((e[4]*e[5],e[10],e[11]) for e in strict)==(3,171003028,171004030)

for restrict in ['firm','no_internal_gap','firm_and_no_internal_gap']:
    ct=Counter()
    for a,x,b,y,adj in comparisons:
        def restricted(n,t):
            return [h for h in hits[t] if n in h[3].split() and 'internal' not in h[:2]
                    and ('firm' not in restrict or not any(g.startswith('possible') for g in h[:2]))
                    and ('no_internal_gap' not in restrict or not h[2])]
        u,v=restricted(a,x),restricted(b,y)
        n=sum(p[4]==q[4] and abs(p[6]-q[6])<=1 and not (set(p[10].split()) & set(q[10].split())) for p in u for q in v)
        ct[adj,0]+=1
        ct[adj,1]+=bool(u and v)
        ct[adj,2]+=bool(n)
        ct[adj,3]+=n
    for adj in [True,False]:result.append([restrict,int(adj),*[ct[adj,j] for j in range(4)]])
save('opportunity.tsv','test adjacent pairs both_elsewhere both_close passages',result)
# All bounded runs with the four-position beginning of BOTH candidates.
pfx=seq(first[:4])
prefix=[]
byrow=defaultdict(list)
for (scan,s),allms in segments.items():
    if not (4<=scan<=178 and not 127<=scan<=134):continue
    for i,a in enumerate(allms):
        if a['line']==None or a['word'] not in runs: continue
        if i and allms[i-1]['word']==a['word']:continue
        ms=allms[i:i+4]
        if seq(ms)!=pfx or any(m['word'] not in runs for m in ms):continue
        detailed=int(fine(ms)==fine(first[:4]))
        rest=allms[i+4:]
        tail=len(rest)
        prefix.append([detailed,tail,words[a['word']]['before'],*info(ms)])
        byrow[scan,a['line']].append((a['id'],tail,detailed))
save('prefix.tsv','detailed remaining_in_segment before '+fields,prefix)
linked=[]
for (scan,row),occurrences in byrow.items():
    for a,n,u in occurrences:
        for b,m,v in byrow.get((scan,row+1),[]):
            linked.append([scan,row,a,b,n,m,u*v])
save('prefixes-linked.tsv','scan row first second tail_first tail_second detailed',linked)
print('prefix',len(prefix),sum(r[0] for r in prefix),'linked',len(linked),sum(r[-1] for r in linked),'ends',[r for r in linked if r[4]<=3 and r[5]<=3])
print(result[-6:])
