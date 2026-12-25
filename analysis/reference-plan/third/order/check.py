"""Exploratory audit after noticing an adjacent pair on scan 181."""
from orders import *
from collections import Counter
from math import prod
from fractions import Fraction
Q=queries['curl3']
candidates=[]
for a,b in combinations(sorted(Q),2):
    if int(own[b][1:])!=int(own[a][1:])+1:continue
    if blocks[own[a]]['panel']!=blocks[own[b]]['panel'] or Q[a]==Q[b]:continue
    candidates.append((a,b))
all_adj=defaultdict(list)
records=[];tested=[]
for scan,ll in pp.items():
    for line in ll:
        if line[0].kind!='line':continue
        for i in range(len(line)-7):
            mm=line[i:i+8]
            if not all(m.certain for m in mm):continue
            for order,ks in [('forward',('F222','F231')),('back',('F231','F222'))]:
                if book.seq(mm,False)==Q[ks[0]]+Q[ks[1]]:
                    records.append(dict(scan=scan,line=mm[0].line,ink=book.addr(mm),box=book.boxes(mm),direction=order,exact_runs=int(all(m.after==(j in (3,7)) and m.before==(j in (0,4)) for j,m in enumerate(mm))),gaps=join(y.box[0]-x.box[2] for x,y in zip(mm,mm[1:]))))
out('eight',records)
# Count complete, unbroken indexed run occurrences, one per eligible four-position reminder.
recognised=defaultdict(list)
for k,q in Q.items():
    for h in hits[q]:
        if not h['wrap'] and h['outer'] and not h['run_edges']:
            recognised[k].append(h)
for a,b in candidates:
    row=dict(a=a,b=b,prior=own[a],next=own[b],panel=blocks[own[a]]['panel'])
    for order,first,last in [('forward',a,b),('back',b,a)]:
        wins=Counter()
        for x,y in product(recognised[first],recognised[last]):
            v=x['target']
            if v!=y['target'] or x['end']>=y['start']:continue
            same=x['lines']==y['lines']
            where='prior' if v==own[a] else 'next' if v==own[b] else 'other'
            adj=same and x['end']+1==y['start']
            if adj:wins[where]+=1
            if where!='other' or adj:
                all_adj[order,where,adj].append(dict(a=a,b=b,order=order,location=where,block=v,lines=x['lines']+' '+y['lines'],first=x['ink'],last=y['ink'],adj=int(adj)))
        for w in ('prior','next','other'):row[order+'_'+w]=wins[w]
    tested.append(row)
out('cross',tested)
out('cross_hits',[r for key in all_adj for r in all_adj[key]])
print(len(candidates),'cross vessel pairs', Counter({key:len(rows) for key,rows in all_adj.items()}))
# Exact chance of an adjacent pair, holding fixed the two hits on each line and shuffling indexed run positions.
# Only works for one of each on a single line.
alllines=[]
for line in pp[181]:
    if line[0].kind!='line' or not 1<=line[0].line<=17:continue
    runs=list(book.units([line]))
    f=[book.seq(mm,False) if all(m.certain and m.word not in ban for m in mm) else () for mm in runs]
    indices=[[j for j,q in enumerate(f,1) if q==Q[k]] for k in ('F222','F231')]
    if not any(indices):continue
    alllines.append(dict(line=line[0].line,runs=len(f),first=join(indices[0]),second=join(indices[1])))
    assert max(map(len,indices))<=1
    if all(indices): print('line',line[0].line,indices,len(f))
out('f102v2',alllines)
print('at least once under reordering',1-prod([Fraction(t['runs']-1,t['runs']) for t in alllines if t['first'] and t['second']]))
# Check the alternative that the curl supplies the last two positions of the first label.
replacement=[]
for k,f in full.items():
    if len(f)<4 or f[-2:]!=('G87','G63') or labels[k]['status']!='clear':continue
    short=f[:-2]+('G75',)
    targets=[];locs=[]
    for v,b in blocks.items():
        for line in pp[int(b['scan'])]:
            if line[0].kind!='line' or not int(b['first'])<=line[0].line<=int(b['last']): continue
            for i in range(len(line)-len(short)+1):
                mm=line[i:i+len(short)]
                if not all(m.certain and m.word not in ban for m in mm):continue
                if book.seq(mm,False)!=short:continue
                if len({m.seg for m in mm})>1:continue
                if any(max(m.box[0]-r.box[2],r.box[0]-m.box[2],r.box[1]-m.box[3],m.box[1]-r.box[3])>150 for m,r in zip(mm,mm[1:])):continue
                targets.append(v)
                if v==own[k]: locs.append(book.addr(mm))
    replacement.append(dict(id=k,home=own[k],length=len(f),targets=join(targets),same=len(locs),local=' | '.join(locs)))
out('replacement',replacement)
# Same two reminder sequences anywhere within one row using exact runs only.
joint=[]; counts=Counter()
for scan,ll in pp.items():
    for line in ll:
        if line[0].kind!='line':continue
        runs=list(book.units([line]))
        f=[book.seq(mm,False) if all(m.certain for m in mm) else () for mm in runs]
        indices=[[j for j,q in enumerate(f,1) if q==Q[k]] for k in ('F222','F231')]
        for k,r in zip(('F222','F231'),indices): counts[k]+=len(r)
        if all(indices):
            joint.append(dict(scan=scan,line=line[0].line,runs=len(f),first=join(indices[0]),second=join(indices[1]),first_ink=' | '.join(book.addr(runs[j-1]) for j in indices[0]),second_ink=' | '.join(book.addr(runs[j-1]) for j in indices[1])))
out('joint',joint)
print(counts,len(joint))
