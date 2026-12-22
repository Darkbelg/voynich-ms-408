"""Cross-check archived visual readings and photograph locations. Python 3."""
import csv, gzip, json, os
from collections import Counter
from pathlib import Path
from itertools import combinations
os.chdir(Path(__file__).parent)
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,rows):
    with open(p,'w') as f:
        if rows:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def interval(s):
    if '-' not in s:return [int(s)]
    lo,hi=map(int,s.split('-'))
    return range(lo,hi+1)
def match(a,b):
    if len(a)!=len(b):return 'length'
    known=[(i,j) for i,j in zip(a,b) if '?' not in (i,j)]
    if any(i!=j for i,j in known):return 'different'
    if len(known)==len(a):return 'equal'
    if len(known)>=4:return 'check'
    return 'open'
def contains(a,b):
    return '?' not in a and any(b[i:i+len(a)]==a for i in range(len(b)-len(a)+1))
root=Path('../../visualize-roots')
atlas=json.loads((root/'atlas.js').read_text()[12:].strip(' ;\n'))
words,marks=json.loads(gzip.decompress((root/'across/originals/reading.json.gz').read_bytes()))
meta={int(r['word']):r for r in words}
book={};symbols={}
for n,k,m in marks:
    if k in (12606601,15705907):continue
    book[k]=tuple('?' if a[6]=='1' else a[3] for a in m)
    symbols[k]=''.join('?' if a[6]=='1' else a[5] for a in m)
def detail(k):
    a=meta[k]
    return dict(scan=a['scan'],run=k,groups=' '.join(book[k]),marks=symbols[k],status=a['status'],known=bool('?' not in book[k]),before=a['before'],after=a['after'],ink=a['ink'],box=a['box'])
known=[k for k,q in book.items() if '?' not in q and meta[k]['status']!='held run']
vessel={int(r['run']):int(r['canister']) for r in read('../inscriptions.tsv')}
for r in read('../inscriptions.tsv'):
    assert r['book_codes']==' '.join(book[int(r['run'])])
locs={int(r['canister']):r for r in read('rows.tsv')}
parts={i:n for n,r in locs.items() for i in interval(r['plants']) if i not in (217,228)}
assert len(parts)==78
labels={i:atlas['ink'][str(i)] for i in parts}
exterior={x['id']:i for i,z in labels.items() for x in z['runs']}
assert not set(exterior)&set(vessel)
prose={}
for n,r in locs.items():
    for k in book:
        if meta[k]['scan']==r['scan'] and int(meta[k]['segment']) in interval(r['prose']) and k not in exterior and k not in vessel:prose[k]=n
tt=[]
for i,n in parts.items():
    z=labels[i]
    for x in z['runs'] or [None]:
        d=detail(x['id']) if x else {k:'' for k in detail(17510101)}
        if x:assert tuple(('?' if b[3] else b[1]) for b in x['signs'])==book[x['id']]
        tt.append(dict(drawing=i,vessel=n,place=z['place'],note=z['note'],**d))
save('exterior.tsv',tt)
save('internal.tsv',[dict(vessel=n,**detail(k)) for k,n in vessel.items()])
save('nearby-text.tsv',[dict(vessel=n,**detail(k)) for k,n in prose.items()])
def trials(source,targets,kind):
    rows=[]
    for a,n in source.items():
        for b,v in targets.items():
            if kind=='interior' and (b<=a or n==v):continue
            ours=parts[v] if kind=='plant' else v
            if kind=='interior':where='same panel' if locs[n]['panel']==locs[ours]['panel'] else 'different panel'
            else:where='own' if n==ours else ('other row' if locs[n]['scan']==locs[ours]['scan'] else 'other scan')
            rows.append(dict(vessel=n,line=a,outline=symbols[a],where=where,other_vessel=ours,other_run=b,drawing=v if kind=='plant' else '',other_outline=symbols[b],comparison=match(book[a],book[b]),both_known='?' not in book[a]+book[b],complete_short_inside_long=len(book[b])>=3 and len(book[b])<len(book[a]) and contains(book[b],book[a]),complete_long_in_text=len(book[b])>len(book[a]) and contains(book[a],book[b])))
    return rows
for tt,kind in [(vessel,'interior'),(exterior,'plant'),(prose,'prose')]:
    rows=trials(vessel,tt,kind)
    if kind=='prose':rows=[r for r in rows if r['where']!='other scan']
    save(kind+'-pairs.tsv',rows)
    for where in sorted(set(r['where'] for r in rows)):
        a=[r for r in rows if r['where']==where]
        print(kind,where,len(a),'fully read',sum(r['both_known'] for r in a),Counter(r['comparison'] for r in a),'included',sum(r['complete_short_inside_long'] for r in a))
        if where=='own' or kind=='interior':
            for r in a:
                if r['comparison'] in ('equal','check') or r['complete_short_inside_long'] or r['complete_long_in_text']:print(list(r.values())[:10])
print('all',len(book),'known',len(known),'plant runs',len(exterior),'plant drawings',len(set(exterior.values())),'readable plants',sum(k in known for k in exterior),'interior known',sum(k in known for k in vessel))
hits=[]
for k,n in vessel.items():
    if '?' in book[k]:continue
    others=[b for b in known if k!=b and contains(book[k],book[b])]
    print('independent corpus',k,symbols[k],len(others),'whole',[b for b in others if book[k]==book[b]][:20])
    for b in others:hits.append(dict(vessel=n,line=k,extent='whole' if book[k]==book[b] else 'internal',**detail(b)))
save('elsewhere.tsv',hits)
comparisons=[(83,90),(73,211),(78,91),(88,98),(87,208),(97,108),(80,87),(95,103),(68,87),(69,88)]
out=[]
for x,y in comparisons:
    n,v=parts[x],parts[y]
    def lines(i):return ' / '.join(str(r['id'])+' '+symbols[r['id']] for r in labels[i]['runs']) or 'none'
    def ins(d):return ' / '.join(symbols[k] for k,i in vessel.items() if i==d)
    out.append(dict(first=x,second=y,first_caption=lines(x),second_caption=lines(y),placement_a=labels[x]['place'],placement_b=labels[y]['place'],first_vessel=n,second_vessel=v,first_inside=ins(n),second_inside=ins(v)))
save('picture-check.tsv',out)
for r in out:print(*r.values())
dup=[]
for x,y in combinations(exterior,2):
    if len(book[x])>=3 and book[x]==book[y] and '?' not in book[x]:
        dup.append(dict(first=exterior[x],second=exterior[y],a=x,b=y,outline=symbols[x],scans=len({meta[v]['scan'] for v in known if book[v]==book[x]}),frequency=sum(book[v]==book[x] for v in known)))
save('repeated-captions.tsv',dup)
print(dup)
for k in [17512701,17510801]:
    print('frequency',k,symbols[k],sum(book[v]==book[k] for v in known),len({meta[v]['scan'] for v in known if book[v]==book[k]}))

# These are follow-up probes. Prefixes stop at the first unreadable position.
def prefix(a,b):
    for j,(p,q) in enumerate(zip(book[a],book[b])):
        if p!=q or '?' in (p,q):return j
    return min(len(book[a]),len(book[b]))
prefixes=[]
for m,n in combinations(locs,2):
    iv=[(k,l) for k,i in vessel.items() for l,j in vessel.items() if i==m and j==n]
    ou=[(k,l) for k,i in exterior.items() for l,j in exterior.items() if parts[i]==m and parts[j]==n]
    def agree(a,need):
        return ' '.join(f'{k}/{l}({prefix(k,l)})' for k,l in a if prefix(k,l)>=need)
    def readable(a,need):
        return sum(all(len(book[v])>=need and '?' not in book[v][:need] for v in pair) for pair in a)
    prefixes.append(dict(vessel_a=m,vessel_b=n,inside_testable_4=readable(iv,4),inside_shared_3_or_more=agree(iv,3),outside_pairs=len(ou),outside_testable_4=readable(ou,4),outside_shared_4_or_more=agree(ou,4),whole_outside_3_or_more=' '.join(f'{k}/{l}' for k,l in ou if book[k]==book[l] and prefix(k,l)==len(book[k])>=3)))
save('row-comparison.tsv',prefixes)
print('readable interior pairs for four',sum(t['inside_testable_4'] for t in prefixes))
summ=[]
for section,coll in [('all',known),('interior',vessel),('exterior',exterior),('nearby',prose)]:
    for s in [17510801,17511401,17512701,17510301,'proposed_join']:
        q=book[s] if s!='proposed_join' else book[17600401]+book[17600501]
        hits=[k for k in coll if book[k][:len(q)]==q]
        summ.append(dict(section=section,source=s,pattern=' '.join(q),eligible=sum(len(book[k])>=len(q) and '?' not in book[k][:len(q)] for k in coll),start=len(hits),whole=sum(book[k]==q for k in hits),locations=' '.join(map(str,hits))))
save('openings.tsv',summ)
tail=[k for k in known if 183<=int(meta[k]['scan'])<=205]
controls=[]
for typ,coll in [('vessel',vessel),('drawing',exterior)]:
    for k,i in coll.items():
        if k not in known: continue
        q=book[k]
        other=[b for b in tail if contains(q,book[b])]
        controls.append(dict(source=typ,item=i,run=k,length=len(q),total_searched=len(tail),
            whole=' '.join(str(b) for b in other if book[b]==q),
            within_longer=' '.join(str(b) for b in other if book[b]!=q),
            added_G1=' '.join(str(b) for b in other if book[b]==('G1',)+q)))
save('last-pages.tsv',controls)
diagnostics=[]
for label,tab in [('interior',vessel),('plant',exterior),('prose',prose)]:
    a=[r for r in trials(vessel,tab,label) if label=='interior' or r['where']=='own']
    for group in ['all','decorated only','f99 only']:
        def eligible(n):
            return group=='all' or (group=='decorated only' and n<42) or n<27
        rs=[r for r in a if eligible(r['vessel']) and eligible(r['other_vessel'])]
        diagnostics.append(dict(target=label,scope=group,pairs=len(rs),both_classified=sum(r['both_known'] for r in rs),same_length=sum(r['comparison']!='length' for r in rs),both_classified_same_length=sum(r['both_known'] and r['comparison']!='length' for r in rs),same=sum(r['comparison']=='equal' for r in rs),open_same_length=sum(r['comparison'] in ('check','open') for r in rs)))
save('coverage.tsv',diagnostics)
import hashlib
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
originals=[]
for r in read('../../grounding/sources.tsv'):
    if int(r['order']) not in {149,175,176,179,180,181,187}:continue
    r['file']='../'+r['file']
    assert sha(r['file'])==r['sha256']
    r['checked']='2026-12-20'
    originals.append(r)
assert len(originals)==7
save('sources.tsv',originals)
save('inputs.tsv',[dict(file=p,sha256=sha(p)) for p in ['rows.tsv','../inscriptions.tsv','../../plant-label-index/fragment.csv','../../visualize-roots/atlas.js','../../visualize-roots/across/originals/reading.json.gz','../../visualize-roots/across/originals/reading-inputs.tsv','../../grounding/sources.tsv']])
# Would two whole exterior captions, in either order, fit an interior verbatim?
joined=[]
for a,n in vessel.items():
    local=[k for k,i in exterior.items() if parts[i]==n]
    for b in local:
        for c in local:
            if b==c or len(book[b])+len(book[c])!=len(book[a]):continue
            joined.append(dict(vessel=n,inside=a,outline=symbols[a],left_run=b,right_run=c,left_drawing=exterior[b],right_drawing=exterior[c],joined_outline=symbols[b]+' '+symbols[c],fully_classified='?' not in book[a]+book[b]+book[c],comparison=match(book[a],book[b]+book[c])))
save('two-captions.tsv',joined)
for limit in [42,44]:
    print('two captions, vessel below',limit,Counter((r['comparison'],r['fully_classified']) for r in joined if r['vessel']<limit))
for num in ['175','176']:
    print('unallocated',num,[(k,symbols[k],meta[k]['box']) for k in book if meta[k]['scan']==num and k not in vessel and k not in exterior and k not in prose][:12])
# Extra, unassigned locations in the five panels. No plant owner assumed.
orphans={17512201:20,17512601:21,17602501:25,17602502:25,18110401:42}
assert all(k not in exterior and k not in prose and k not in vessel for k in orphans)
save('unassigned.tsv',[dict(band=n,**detail(k)) for k,n in orphans.items()])
ext2={k:parts[i] for k,i in exterior.items()} | orphans
extra=[]
for a,n in vessel.items():
    local=[k for k,i in ext2.items() if i==n]
    for b in local:
        for c in [None]+local:
            if b==c or (b not in orphans and c not in orphans):continue
            add=book[b]+(book[c] if c else ())
            extra.append(dict(vessel=n,inside=a,one=b,two=c or '',inside_outline=symbols[a],outside_outline=symbols[b]+(' '+symbols[c] if c else ''),comparison=match(book[a],add)))
save('alternate.tsv',extra)
print('extra whole or double',Counter((bool(r['two']),r['comparison']) for r in extra))
