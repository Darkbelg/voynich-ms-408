"""Exploratory follow-up, after seeing F177 in the comparison set."""
from check import *
def first(commonA,commonB):
    for i,(l,r) in enumerate(zip(commonA,commonB)):
        if l!=r:return i
    return min(len(commonA),len(commonB))
figs={label:combine(ws) for label,ws in labels.items()}
pairs2=[]
for l,r in [('70v1','71r'),('71v','72r1')]:
    for ring,n in [('inner',5),('outer',10)]:
        for i in range(1,n+1):
            for m in range(1,n+1):
                u,v=f'{l}-{ring}-{i}',f'{r}-{ring}-{m}'
                q,t=figs[u],figs[v]
                if not q or not t:continue
                k=first(q,t)
                pairs2.append((u,v,int(i==m),k,j(patterns.get(q[:k],[])),j(labels[u]),j(labels[v]),j(ink(w) for w in labels[u]),j(ink(w) for w in labels[v])))
save('ram-bull','position_1 position_2 aligned prefix_length matching_captions runs_1 runs_2 ink_1 ink_2',pairs2)
for b in (1,0):
    print(b,len([r for r in pairs2 if r[2]==b]),[(r[0],r[1],r[3],r[4]) for r in pairs2 if r[2]==b and r[3]>=4])
# Count whole 7+ position inscriptions on same or adjacent rows as P7.
queries=defaultdict(list)
for label,f in figs.items():
    if len(f)>=7:queries[f].append(label)
print('inscriptions',sum(map(len,queries.values())),len(queries))
checkrows=[]
for k,w,p,e,det,role in hits:
    if p in pools and not e and set(patterns[k])&p7:checkrows.append((p,int(marks[w][0][3]),w))
places=[]
for p in pools:
    for rowid,ws in rows[p]['rows'].items():
        byseg=defaultdict(list)
        for w in map(str,ws):
            if w in wd: byseg[wd[w]['segment']].extend(marks[w])
        for seg,mm in byseg.items():
            idx=[tuple(m[7:12]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else ('?',) for m in mm]
            for ln in sorted(set(map(len,queries))):
                for i in range(len(idx)-ln+1):
                    f=tuple(idx[i:i+ln])
                    ns=queries.get(base(f),[])
                    if not ns:continue
                    span=mm[i:i+ln]
                    if any(int(b[14])-int(a[16])>150 for a,b in zip(span,span[1:])):continue
                    for n in ns:
                        det=int(tuple(m for w in labels[n] for m in fine[w])==f)
                        w1,w2=span[0][2],span[-1][2]
                        starts=int(span[0] is marks[w1][0])
                        ends=int(span[-1] is marks[w2][-1])
                        nearby=[w for s,r,w in checkrows if s==p and abs(int(rowid)-r)<=1]
                        places.append((n,p,rowid,ln,det,starts,ends,w1,w2,j(m[1] for m in span),j(nearby)))
save('long-figures','label scan row length details starts_run ends_run first_run last_run ink near_P7',places)
print('hits',len(places),'distinct rows',len(set((r[1],r[2]) for r in places)))
print('near P7',[r for r in places if r[-1]])
print('ram',[r for r in places if r[0]=='71r-inner-1'])
# Count the extension over the whole book. Stop at boundaries or a large gap.
k7=figs['71r-inner-1']
k8=(('G1',''),)+k7
k11=(('G296',''),('G64',''),('G75',''))+k8
targets={7:k7,8:k8,11:k11}
sequences=defaultdict(list)
for w in wd:
    sequences[(wd[w]['scan'],wd[w]['segment'])].extend(marks[w])
extend=[]
for (s,g),mm in sequences.items():
    idx=[tuple(m[7:12]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else ('?',) for m in mm]
    for i in range(len(idx)-6):
        if base(idx[i:i+7])!=k7:continue
        for n,k in targets.items():
            first_i=i+7-n
            if first_i<0 or base(idx[first_i:i+7])!=k:continue
            span=mm[first_i:i+7]
            if any(int(b[14])-int(a[16])>150 for a,b in zip(span,span[1:])):continue
            if len(set((m[3],m[4]) for m in span))>1:continue
            w1,w2=span[0][2],span[-1][2]
            starts=int(span[0] is marks[w1][0])
            ends=int(span[-1] is marks[w2][-1])
            gap=int(span[-3][14])-int(span[-4][16])
            detail=int(all(not any(m[9:12]) for m in span))
            box=j(fn(int(m[q]) for m in span) for q,fn in enumerate((min,min,max,max),14))
            extend.append((s,wd[w1]['folio'],span[0][3],n,detail,starts,ends,w1,w2,j(m[1] for m in span),box,gap if span[0][3] else ''))
save('extension','scan folio row n same_empty_details starts_run ends_run first_run last_run ink box last_cut_x',extend)
for n in targets:
    ex=[v for v in extend if v[3]==n]
    print(n,len(ex),[v[0] for v in ex])
# Nearby changes on matched pages, cyclic shifts with no row wrap when scoring.
from math import prod
from collections import Counter
sim=[]
for p in sorted(set(s for s,r,w in checkrows)):
    nums=sorted(int(v) for v in rows[p]['rows'])
    at=[nums.index(r) for s,r,w in checkrows if s==p]
    ok=[int(r[2]) for r in places if r[1]==p]
    def count(shift):
        return sum(any(abs(nums[(idx+shift)%len(nums)]-r)<=1 for r in ok) for idx in at)
    counter=Counter(count(i) for i in range(len(nums)))
    sim.append((p,len(nums),count(0),j(nums[x] for x in at),j(sorted(set(ok))),counter[0],counter[1],counter[2]))
save('shifts','scan rows observed target_rows rows_with_long_match shifts_0 shifts_1 shifts_2',sim)
print(sim)
print('at least one',prod(r[1] for r in sim)-prod(r[5] for r in sim),'of',prod(r[1] for r in sim))
# Post hoc comparison across all 60 distinct complete figure texts of length 7 or more.
herb={(r['scan'],r['panel']):r['folio'] for r in read(a/'rescan/shared/panels.tsv') if r['section']=='H'}
assert len(herb)==129
cont=defaultdict(list)
shortcuts=defaultdict(list)
for k in queries:shortcuts[k[:7]].append(k)
for (s,g),mm in sequences.items():
    if s not in pools and not any(v[0]==s for v in herb):continue
    idx=[tuple(m[7:12]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else ('?',) for m in mm]
    for i in range(len(idx)-6):
        for k in shortcuts.get(base(idx[i:i+7]),[]):
            if base(idx[i:i+len(k)])!=k:continue
            span=mm[i:i+len(k)]
            if any(int(b[14])-int(a[16])>150 for a,b in zip(span,span[1:])):continue
            if len(set((m[3],m[4]) for m in span))>1:continue
            w1,w2=span[0][2],span[-1][2]
            site=herb.get((s,span[0][4]))
            if not site and s not in pools:continue
            tag=site or s
            whole=span[0] is marks[w1][0] and span[-1] is marks[w2][-1]
            over=(i>0 and mm[i-1] is marks[w1][0] and span[-1] is marks[w2][-1] and idx[i-1][:2]==('G1',''))
            cont[k].append((tag,whole,over,span[0][1]))
table=[]
for k,ns in queries.items():
    vals=cont[k]
    us=sorted(set(tag for tag,b,e,m in vals if tag not in pools and b))
    vs=sorted(set(tag for tag,b,e,m in vals if tag in pools))
    ys=sorted(set(tag for tag,b,e,m in vals if tag in pools and e))
    table.append((j(ns),len(k),len(us),len(vs),len(ys),j(us),j(vs),j(ys),j(m for tag,b,e,m in vals)))
save('controls','positions length whole_herb pool_any pool_G1 herb_pages pool_pages pool_G1_pages start_ink',table)
print('at least 1 herb',sum(r[2]>0 for r in table),'and 2 pools',sum(r[2]>0 and r[3]>=2 for r in table),'and G1 prefix',sum(r[2]>0 and r[4]>=2 for r in table))
print('exactly 1 herb + at least 2 pools',[(r[0],r[3:5]) for r in table if r[2]==1 and r[3]>=2])
save('inputs','path sha256',[(p.relative_to(a.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
# Check the f55r concentration for other cutoffs, divisions and treatments of spacing.
shorter=defaultdict(list)
for label,f in figs.items():
    if len(f)>=5:shorter[f[:5]].append(label)
def division(mm):
    return [i for i in range(1,len(mm)) if mm[i][2]!=mm[i-1][2]]
herbhits=[]
for (s,g),mm in sequences.items():
    if s not in {v[0] for v in herb}:continue
    idx=[tuple(m[7:12]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else ('?',) for m in mm]
    for i in range(len(idx)-4):
        for label in shorter.get(base(idx[i:i+5]),[]):
            k=figs[label]
            if base(idx[i:i+len(k)])!=k:continue
            span=mm[i:i+len(k)]
            if any(int(b[14])-int(a[16])>150 for a,b in zip(span,span[1:])):continue
            if len(set((m[3],m[4]) for m in span))>1:continue
            panel=herb.get((s,span[0][4]))
            if not panel:continue
            w1,w2=span[0][2],span[-1][2]
            whole=span[0] is marks[w1][0] and span[-1] is marks[w2][-1]
            detail=tuple(idx[i:i+len(k)])==tuple(m for w in labels[label] for m in fine[w])
            div=division(span)==division([m for w in labels[label] for m in marks[w]])
            outside=wd[w1]['before'] in ('clear','start') and wd[w2]['after'] in ('clear','end')
            herbhits.append((panel,label,len(k),int(whole),int(detail),int(div),int(outside and whole),w1,w2,j(m[1] for m in span)))
save('panel-sites','panel position n whole details same_cuts firm first_run last_run ink',herbhits)
bycut=[]
for n in (7,6,5):
    for mode in ('any','whole','details','cuts','firm'):
        covered=defaultdict(set)
        for panel,label,size,whole,detail,div,edge,*rest in herbhits:
            if size<n or (mode!='any' and not whole):continue
            if mode in ('details','cuts','firm') and not detail:continue
            if mode in ('cuts','firm') and not div:continue
            if mode=='firm' and not edge:continue
            covered[panel].add(figs[label])
        bycut.append((n,mode,len(set().union(*covered.values())),len(covered),len(covered.get('f55r',set())),max(map(len,covered.values()),default=0),j(sorted(p for p,vs in covered.items() if len(vs)>=2))))
save('panel-counts','minimum mode matching_types panels f55r maximum two_or_more',bycut)
print(bycut[:5])
