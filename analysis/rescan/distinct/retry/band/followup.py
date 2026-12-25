"""Exploration prompted by the primary ranking. Running this also reproduces check.py."""
from check import *
vdraw={r['vessel']:r['drawings'].split() for r in read(t/'vessels/vessels.tsv')}
local=defaultdict(lambda:defaultdict(set))
for v in V:
    for i in vdraw[v]:
        z=figs[i]
        if z['status']!='clear' or not z['words'] or not all(w in book and book[w]['status']=='comparable' for w in z['words'].split()):continue
        mm=words(z['words'])
        if len(mm)>=4:local[len(mm)][forms(mm)].add((v,i))
lose={rule:defaultdict(set) for rule in ['usual','own_whole','own_any']}
cutsites=[]
for n,idx in local.items():
    for v,q in windows(n):
        if v not in V:continue
        for u,i in sorted(idx.get(forms(q),[])):
            if u!=v:continue
            same=runs(q).split()
            whole=len(same)==1 and len(marks[same[0]])==n and len(figs[i]['words'].split())==1
            if whole:lose['own_whole'][v].update(same)
            lose['own_any'][v].update(same)
            cutsites.append([v,i,int(whole),runs(q),ink(q),box(q)])
save('subtractions','vessel caption whole removed_run ink box',cutsites)
Q=keys('whole')
df=Counter(k for f in H for k in Q[f])
def weight2(k):return math.log(130/(1+df[k]))**2
def cosine(left,right):
    both=math.fsum(weight2(k) for k in (left & right))
    denom=math.sqrt(math.fsum(weight2(k) for k in left)*math.fsum(weight2(k) for k in right))
    return both/denom if denom else 0
norms={f:set(Q[f]) for f in H}
total=[]
leaders=[]
for rule,exclude in lose.items():
    G={v:{forms(marks[w]) for w in W[v] if w not in exclude[v] and len(marks[w])>=4} for v in V}
    ranks={v:{f:cosine(G[v],norms[f]) for f in H} for v in V}
    for v in V:
        f=max(H,key=ranks[v].get)
        fr=rank(ranks[v],f,H)
        rev=rank({b:ranks[b][f] for b in V},v,V)
        leaders.append([rule,v,len(G[v]),f,round(ranks[v][f],8),*fr,*rev,int(fr==rev==[1,1]),j(sorted(exclude[v]))])
    for f in H:
        total.append([rule,f,len(G['V23'] & norms[f]),round(ranks['V23'][f],8),*rank(ranks['V23'],f,H),*rank({b:ranks[b][f] for b in V},'V23',V)])
save('leaders','rule band types leader cosine rank_first rank_last reverse_first reverse_last reciprocal removed',leaders)
save('adjusted','rule panel shared cosine rank_first rank_last reverse_first reverse_last',total)
for rule in lose:print(rule,'mutual',sum(r[-2] for r in leaders if r[0]==rule),[r for r in leaders if r[:2]==[rule,'V23']])
# Whether f39v appeared to have an exclusive variant chiefly through different metadata coverage.
m=marks['17601605']
x=words('17601601 17601602 17601603')[1:7]
assert one(x[0])=='176016002' and one(x[-1])=='176016007'
sitetypes=[]
seen=defaultdict(set)
for w,r in book.items():
    mm=marks[w]
    f=panels.get((r['scan'],mm[0][4]))
    if not f or forms(mm)!=forms(m):continue
    agree=full(mm)==full(m)
    tip=mm[2][9] or 'unspecified'
    seen[tip].add(f)
    sitetypes.append(['whole',f,runs(mm),ink(mm),box(mm),tip,int(agree),int(w in slots)])
print('whole broad',sum(len(v) for v in seen.values()),{k:len(v) for k,v in seen.items()})
stream=[]
last=None
for w,r in book.items():
    mm=marks[w]
    f=panels.get((r['scan'],mm[0][4]))
    if not f:continue
    for m in mm:
        here=(m[0],m[4],r['segment'])
        if last!=here or (stream and int(m[14])-int(stream[-1][16])>150):stream=[]
        last=here
        if not shape(m):
            stream=[]
            continue
        stream=(stream+[m])[-6:]
        if forms(stream)==forms(x):
            sitetypes.append(['six',f,runs(stream),ink(stream),box(stream),stream[0][9] or 'unspecified',int(full(stream)==full(x)),int(all(y[2] in slots for y in stream))])
save('rivals','mode panel runs ink box G3_tip details_agree retained',sitetypes)
print('six unmasked',[line for line in sitetypes if line[0]=='six'])
