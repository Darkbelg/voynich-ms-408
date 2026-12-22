"""Segment-local full and partial caption searches, keeping uncertain cases apart."""
from register import *
from itertools import groupby

def sequence(ws):return [l for w in ws for l in locs[w]]
def shape(l):return tuple(l[k] for k in ('code','variant','slants','return_variant','contact'))
def cuts(ls):return tuple(i for i in range(1,len(ls)) if ls[i]['word']!=ls[i-1]['word'])
def countkey(a):return sum(c!='?' for c in a)
def plain(ls):return tuple(l['code'] or '?' for l in ls)
def enabled(ls):
    return sum(bool(l['code']) for l in ls)>=2
def info_pos(ls):return dict(scan=ls[0]['scan'],folio=ls[0]['folio'],panels=ls[0]['panels'],segment=ls[0]['segment'],
    words=join(dict.fromkeys(l['word'] for l in ls)),ink=join(l['ink'] for l in ls),box=join(bounds(ls)),
    tentative=join(l['ink'] for l in ls if int(l['tentative'])),aliases='|'.join(l['aliases'] for l in ls) if any(l['aliases'] for l in ls) else '',
    parts=join(l['part'] or '-' for l in ls) if any(l['part'] for l in ls) else '')
def gaps(ls):return join(box(b['box'])[0]-box(a['box'])[2] for a,b in zip(ls,ls[1:]))
def contiguous(ls):
    return all(a['panels']==b['panels'] and
        max(x-r,l-u,y-s,t-v)<=150 for a,b in zip(ls,ls[1:]) for l,t,r,s in [box(a['box'])] for x,y,u,v in [box(b['box'])])

queries={}
positions={}
for a in [*allfig,*alternatives]:
    key=a['label_id']
    if not key or key in queries or a.get('role')=='excluded':continue
    ws=a['words'].split()
    q=sequence(ws)
    queries[key]=dict(label_id=key,role=a.get('status',a.get('role')),drawings=a.get('id',a.get('drawings')),**info_pos(q),
                      codes=join(plain(q)),divisions=join(cuts(q)),intervals=gaps(q))
    positions[key]=q
    if len(ws)>1:
        for i,w in enumerate(ws,1):
            k=f'{key}.{i}'
            p=locs[w]
            queries[k]=dict(label_id=k,role='component',drawings=queries[key]['drawings'],**info_pos(p),
                       codes=join(plain(p)),divisions='',intervals=gaps(p))
            positions[k]=p
queryIndex=defaultdict(lambda:defaultdict(list))
for k,q in positions.items():
    if enabled(q):
        mask=tuple(i for i,l in enumerate(q) if not l['code'])
        queryIndex[len(q),mask][plain(q)].append(k)
allmatches=[]; totals=defaultdict(Counter)
bounded=defaultdict(list)
headers={w['word']:w for w in rows(current/'words.tsv')}
# Current book rows are already ordered within a segment, aliases counted once, parts retained.
for _,group in groupby(rows(current/'locations.tsv'),key=lambda l:(l['scan'],l['segment'])):
    line=list(group)
    start={0}|set(cuts(line))
    end=set(cuts(line))|{len(line)}
    seq=plain(line)
    for i in start:
        j=min(n for n in end if n>i)
        if '?' not in seq[i:j] and contiguous(line[i:j]):bounded[seq[i:j]].append(line[i:j])
    for (n,mask),lookup in queryIndex.items():
        for i in range(len(seq)-n+1):
            j=i+n
            a=seq[i:j]
            if '?' in a:continue
            if mask:a=tuple('?' if z in mask else c for z,c in enumerate(a))
            if a not in lookup:continue
            ls=line[i:j]
            if not contiguous(ls):continue
            b='whole' if i in start and j in end else 'inside'
            for k in lookup[a]:
                q=positions[k]
                if any(l['ink']==q[0]['ink'] and l['scan']==q[0]['scan'] for l in ls):continue
                div=cuts(ls)
                exact=not mask and all(shape(x)==shape(y) for x,y in zip(q,ls))
                match='open source' if mask else 'same details' if exact else 'base only'
                allmatches.append(dict(label_id=k,match=match,boundary=b,**info_pos(ls),codes=join(seq[i:j]),
                    before=headers[ls[0]['word']]['before'] if i in start else 'internal',
                    after=headers[ls[-1]['word']]['after'] if j in end else 'internal',
                    divisions=join(div),same_divisions=int(cuts(q)==div),intervals=gaps(ls)))
                t=totals[k]
                t[b]+=1
                if exact:t['same_details']+=1
                if b=='whole' and exact and cuts(q)==div:t['strict']+=1
# One known insertion, deletion or substitution vs a complete indexed run (>=4 signs on both sides).
drop=defaultdict(set)
for a in bounded:
    if len(a)>=4:
        for i in range(len(a)):drop[a[:i]+a[i+1:]].add(a)
near=[]
for k,q in positions.items():
    a=plain(q)
    if '?' in a or len(a)<4:continue
    others=set(drop[a])
    for i in range(len(a)):
        d=a[:i]+a[i+1:]
        if len(d)>=4 and d in bounded:others.add(d)
        for c in drop[d]:
            if c[i]!=a[i] and c[:i]+c[i+1:]==d:others.add(c)
    for c in sorted(others):
        for ls in bounded[c]:
            if ls[0]['word'] in queries[k]['words'].split():continue
            m='longer' if len(c)>len(a) else 'shorter' if len(c)<len(a) else 'substitution'
            near.append(dict(label_id=k,change=m,scan=ls[0]['scan'],word=ls[0]['word'],ink=ls[0]['ink'],codes=join(c)))
            totals[k]['one_edit']+=1
for k,q in queries.items():
    q['search']='known' if '?' not in q['codes'] and enabled(positions[k]) else 'masked' if enabled(positions[k]) else 'insufficient'
    for field in ('whole','inside','same_details','strict','one_edit'):q[field]=totals[k][field] if field!='one_edit' or (len(positions[k])>=4 and q['search']=='known') else ''
save('queries.tsv',list(queries.values()))
save('matches.tsv',allmatches)
save('one-edit.tsv',near)
print('counts',len(allmatches),len(near))
pairs=[]
for i,x in enumerate(allfig):
    if not x['codes'] or x['open'] or len(x['codes'].split())<2:continue
    for y in allfig[i+1:]:
        if x['codes']==y['codes']:
            q=positions[x['label_id']];p=positions[y['label_id']]
            pairs.append(dict(first=x['id'],second=y['id'],first_class=x['part'],second_class=y['part'],
                both_clear=int(x['status']==y['status']=='clear'),same_scan=int(x['scan']==y['scan']),
                same_details=int(list(map(shape,q))==list(map(shape,p))),same_divisions=int(cuts(q)==cuts(p)),
                codes=x['codes'],other_windows=totals[x['label_id']]['whole']+totals[x['label_id']]['inside']-1))
save('repeats.tsv',pairs)
