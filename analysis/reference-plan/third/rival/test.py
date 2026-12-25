"""Explore an additional source after noticing a second caption on 181. Current book, G13 whole."""
import csv, sys, itertools
from collections import defaultdict, Counter
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parents[2]
T=A/'translation'
sys.path.insert(0,str(T))
import corpus as c
def table(path,rows):
    data=list(rows)
    with (D/(path+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f, fieldnames=list(data[0]), delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(data)
def join(s): return ' '.join(map(str,s))
book=c.pages()
words={int(x['word']):x for x in c.rows(c.VIS/'words.tsv')}
where={w[0].word:w for ll in book.values() for w in c.units(ll)}
labels={}
for r in c.rows(T/'labels/queries.tsv'):
    mm=sum([where[int(j)] for j in r['words'].split()],[])
    assert c.addr(mm)==r['ink']
    if all(m.certain for m in mm): labels[r['label_id']]=mm
heads={k:c.seq(where[n],False)[:3] for k,n in [('F222',18111001),('X19',18110401)]}
heads['F231long']=c.seq(where[18111901],False)[:4]
C=('G75',)
H=('G87','G63')
def valid(mm):
    return all(m.certain for m in mm)
def strict(mm):
    r=words[mm[0].word]
    return r['before']!='possible' and r['after']!='possible'
def site(mm):
    return dict(scan=mm[0].scan,line=mm[0].line,ink=c.addr(mm),box=c.boxes(mm),tip=join(m.strict for m in mm if m.strict!=m.base),word=mm[0].word)
runs=defaultdict(list)
for s,ll in book.items():
    for line in ll:
        if line[0].kind!='line':continue
        for mm in c.units([line]):
            if valid(mm): runs[s].append(mm)
lab={k:c.seq(mm,False) for k,mm in labels.items()}
def ap(q,head):
    return len(q)>len(head) and q[:len(head)]==head and q[len(head)]!='G75'
table('readback',(dict(head=k,label=j,more=len(q)-len(h),shared=int(q==h+H),**site(labels[j])) for k,h in heads.items() for j,q in lab.items() if ap(q,h)))
def shapes(qs):
    return {q[:-1] for q in qs if len(q)>=4 and q[-1:]==C and q[:-1]+H in qs}
def suffixes(qs,head):
    return {q[len(head):] for q in qs if ap(q,head)}
inv=defaultdict(list)
for s,rr in runs.items():
    for mm in rr:
        inv[c.seq(mm,False)].append(mm)
p=Counter(c.seq(mm,False) for mm in runs[181])
for title,qs in [('labels',lab.values()),('local',p),('whole',inv)]:
    suff=[suffixes(qs,h) for h in heads.values()]
    print(title,[len(v) for v in suff],len(suff[0]&suff[1]),suff[0]&suff[1])
    print('with 2nd cup',suff[0]&suff[1]&suff[2])
    if title=='local':print('alternation',len(shapes(qs)),shapes(qs))
def kind(q):
    if q[-1:]==C:return 'curl'
    if q[-2:]==H:return 'hook'
    return 'other'
def matches():
    for k,h in heads.items():
        for q,rr in inv.items():
            if q[:len(h)]!=h or len(q)<=len(h):continue
            if len(q)>len(h)+2:continue
            for mm in rr:
                if mm[0].scan!=181:continue
                yield dict(head=k,ending=kind(q),size=len(q)-len(h),firm=int(strict(mm)),**site(mm))
table('local',matches())
def found():
    for j,q in lab.items():
        if len(q)<4 or q[-2:]!=H or q[-3]=='G75':continue
        s=labels[j][0].scan
        r=q[:-2]+C
        local=lambda kk: [mm for mm in inv[kk] if mm[0].scan==s]
        yield dict(label=j,**site(labels[j]),n=len(q),full=join(mm[0].ink for mm in local(q)),short=join(mm[0].ink for mm in local(r)),firm=join(mm[0].ink for mm in local(r) if strict(mm)),other_short=len(inv[r])-len(local(r)))
table('captions',found())
def pairs():
    for s,rr in runs.items():
        for req in (False,True):
            b=defaultdict(set)
            for mm in rr:
                if req and not strict(mm):continue
                q=c.seq(mm,False)
                if len(q)>=4:b[q].add(mm[0].line)
            alt=shapes(b)
            for k,h in heads.items():
                yield dict(scan=s,firm=int(req),heads_both=len(alt),head=k,hook=join(sorted(b[h+H])),curl=join(sorted(b[h+C])),both=join(sorted(b[h+C]&b[h+H])))
table('prose',pairs())
for req in (False,True):
    stats=Counter()
    for s,rr in runs.items():
        qs={c.seq(mm,False) for mm in rr if not req or strict(mm)}
        stats[s]=len(shapes(qs))
    print('firm',req,stats.most_common(10),stats[181])
for j,q in lab.items():
    if len(q)>=4 and q[-2:]==H:print(j,q)
# Deduplicate alternative labels with the same ink. Check fixed two-position expansions of every candidate on all ingredient scans.
seqs={c.addr(mm):j for j,mm in reversed(list(labels.items()))}
scans=sorted({mm[0].scan for mm in labels.values()})
by=defaultdict(set)
ban={int(w) for r in c.rows(T/'labels/queries.tsv') for w in r['words'].split()}
for s in scans:
    for mm in runs[s]:
        if mm[0].word in ban:continue
        by[s].add(c.seq(mm,False))
def evaluate():
    for k in seqs.values():
        q=lab[k]
        if len(q)<5 or 'G75' in q[-3:-1]:continue
        s=labels[k][0].scan
        pre=q[:-2]
        short=pre+C
        same=[j for j in seqs.values() if j!=k and lab[j][:-2]!=pre and lab[j][-2:]==q[-2:] and len(lab[j])>=5 and 'G75' not in lab[j][-3:-1] and labels[j][0].scan==s]
        yield dict(label=k,scan=s,suffix=join(q[-2:]),firm_edges_only=int(any(strict(w) and w[0].scan==s for w in inv[short])),home=int(short in by[s]),destinations=join(t for t in scans if short in by[t]),partner=join(same),paired=join(j for j in same if short in by[s] and lab[j][:-2]+C in by[s]))
table('fixed',evaluate())
for f in [True,False]:
    data=[d for d in evaluate() if (d['suffix']==join(H))==f]
    print('hook',f,len(data),sum(d['home'] for d in data),sum(bool(d['paired']) for d in data),sum(bool(d['destinations']) for d in data))
    for d in data:
        if d['home']: print(d)
def compare():
    for source,qs in [('captions',lab.values()),('line',[q for q,w in inv.items() if w]),('181 line',p)]:
        suff=[suffixes(qs,h) for h in heads.values()]
        yield dict(source=source,F222=len(suff[0]),X19=len(suff[1]),F231long=len(suff[2]),both=len(suff[0]&suff[1]),all_three=len(suff[0]&suff[1]&suff[2]),both_two=sum(len(x)==2 for x in suff[0]&suff[1]),same_ring_hook=int(H in suff[0]&suff[1]&suff[2]))
table('intersection',compare())
# All possible paired sources of one two-position omission, deduplicating only exactly identical ink.
def options():
    data=list(evaluate())
    for r,t in itertools.combinations(data,2):
        if r['scan']!=t['scan'] or r['suffix']!=t['suffix'] or lab[r['label']]==lab[t['label']]:continue
        if {m.ink for m in labels[r['label']]} & {m.ink for m in labels[t['label']]}:continue
        yield dict(a=r['label'],b=t['label'],scan=r['scan'],ending=r['suffix'],both=int(r['home'] and t['home']),elsewhere=join(sorted(set(r['destinations'].split()) & set(t['destinations'].split()) - {str(r['scan'])})))
table('options',options())
