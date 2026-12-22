"""From this directory run python3 rings.py. Only the ten listed training loci."""
from pathlib import Path
import csv, re, itertools as it
from collections import Counter
with open('../05-strategies/rings.csv') as f:
    fit = [r for r in csv.DictReader(f) if r['role']=='fit']
assert len(fit)==10 and all(r['scan'] in '127 128 129 130 131 132'.split() for r in fit)
names=[r['locus'] for r in fit]
def load(edition):
    records={}
    with open('../../../handoff/sources/'+edition+'-n.txt') as f:
        for i,line in enumerate(f,1):
            if line.startswith('<f72v1.2,'): break
            if line.split(',',1)[0][1:] not in names or not line.startswith('<'): continue
            locus=line[1:line.index(',')]
            raw=line.split('>',1)[1].strip()
            body=re.sub('^<![^>]*>','',raw)
            cleaned=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|[^a-z.,]','#',body).replace(',','.')
            records[locus]=(i,cleaned)
    return [records[k] for k in names]
def whole(s,k):
    parts=s.split('.')
    return {'.'.join(parts[p:p+k]) for p in range(len(parts)+1-k) if all(t.isalpha() for t in parts[p:p+k])}
def windows(s,k):
    t=s.replace('.','')
    return {u for i in range(len(t)) if (u:=(t+t)[i:i+k]).isalpha()}
def longest(words):
    return ' '.join(sorted(w for w in words if len(w)==max(map(len,words))))
def signature(seq):
    return [seq.index(c) for c in seq]
def spell(sets,subject):
    i,j=[i for i,r in enumerate(fit) if r['word']==subject]
    common={s for s in sets[i]&sets[j] if len(s)==len(subject)}
    return sorted(common), sorted(s for s in common if signature(s)==signature(subject))
def check(strings,method):
    answers=[]
    for subject in ['aries','taurus']:
        candidates=[whole(s,1) if method=='cuts' else windows(s,len(subject)) for s in strings]
        shared,ok=spell(candidates,subject)
        print(subject,method,len(shared),shared,'fits',len(ok),ok)
        answers.append(ok)
    joint=[(a,b) for a,b in it.product(*answers) if signature(a+b)==signature('ariestaurus')]
    print('joint',joint)
    return joint
with open('ring-pairs.csv','w') as f:
    out=csv.writer(f)
    out.writerow('edition left right lines same_scan adjacent same_leaf longest_group longest_doublet n8_joined max_joined longest_joined'.split())
    for edition in ('ZL3b','IT2a'):
        lines,strings=zip(*load(edition))
        print(edition)
        for method in ('cuts','joined'):
            check(strings,method)
            # Add the same compatible encoding of each name to BOTH copies.
            key=dict(zip('ariestu','kwjlhbn'))
            spike=['.'.join([s,''.join(key[c] for c in r['word'])]) if r['word'] in ('aries','taurus') else s for s,r in zip(strings,fit)]
            print('spiked')
            ok=check(spike,method)
            assert ('kwjlh','bknwnh') in ok
        counts=Counter()
        for i,j in it.combinations(range(10),2):
            x,y=strings[i],strings[j]
            a,b=names[i],names[j]
            group=longest(whole(x,1)&whole(y,1))
            doublet=longest(whole(x,2)&whole(y,2))
            n8=len(windows(x,8)&windows(y,8))
            k=1
            while windows(x,k)&windows(y,k): k+=1
            runs=longest(windows(x,k-1)&windows(y,k-1))
            same=fit[i]['scan']==fit[j]['scan']
            out.writerow([edition,a,b,f'{lines[i]}/{lines[j]}',int(same),int(j==i+1),int(a[:3]==b[:3]),group,doublet,n8,k-1,runs])
            counts['pairs with joined 8']+=bool(n8)
            counts['pairs with joined >8']+=k>9
            counts['pairs sharing consecutive groups totalling >=8']+=len(doublet.split(' ')[0])>=9
            counts['pairs sharing single >=8']+=len(group.split(' ')[0])>=8
        print(counts)
        for name,s in zip(names,strings):
            for m in re.finditer(r'[a-z]*okeodal[a-z]*',s.replace('.','')):
                print('7-place core',name,m.group())
w='okeodaly'
cuts=[]
for b in it.combinations(range(1,8),5):
    units=[w[i:j] for i,j in zip((0,)+b,b+(8,))]
    if units[2]==units[4]: cuts.append(units)
print('coalescences with 3=5',cuts)
