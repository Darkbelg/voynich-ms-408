"""Test whether text tied to three projected-foot columns is distinctive."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, sys, itertools, hashlib
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
A=range(19,23);B=range(23,27);C=range(39,42)
groups=(*A,*B,*range(36,42))
target=(21,24,40)
other=set(A)|set(B)|set(C)
excluded={int(i) for x in c.rows(a/'translation/labels/queries.tsv') for i in x['words'].split()}
excluded.update(int(x['run']) for x in c.rows(a/'translation/vessels/inscriptions.tsv') if x['run'])
lines=defaultdict(list)
allowed={int(i):int(x['vessel'][1:]) for x in c.rows(a/'translation/paired_labels/blocks.tsv') if int(x['vessel'][1:]) in groups for i in x['words'].split() if int(i) not in excluded}
words={int(x['word']):x for x in c.rows(c.VIS/'words.tsv') if int(x['word']) in allowed}
assert set(words)==set(allowed)
for s in (175,176,180):
    for line in book[s]:
        if not line or line[0].kind!='line':continue
        vs={allowed[m.word] for m in line if m.word in allowed}
        assert len(vs)<=1,vs
        for v in vs:lines[v].append(line)
def save(name,vals,fields):
    with (d/name).open('w',newline='') as f:
        o=csv.writer(f,delimiter='\t',lineterminator='\n');o.writerow(fields.split());o.writerows(vals)
def run(mode,strict):
    long=defaultdict(lambda:defaultdict(list)); short=defaultdict(lambda:defaultdict(list))
    for v in groups:
        for line in lines[v]:
            rr=list(c.units([line],mode))
            for j in range(len(rr)):
                for n in (1,2):
                    if j+n>len(rr):continue
                    span=rr[j:j+n]
                    ms=sum(span,[])
                    if not all(q.certain and q.word in allowed for q in ms):continue
                    seq=tuple(c.seq(g,strict) for g in span)
                    if len(ms)<4:continue
                    long[seq][v].append(ms)
                    if n==1 and seq[0][-1]=='G75':short[seq[0][:-1]][v].append(ms)
    examples=[]
    for phrase,arms in long.items():
        n=len(phrase)
        examples.append(('exact'+str(n),phrase,None,arms,{}))
        for k in range(3,sum(map(len,phrase))-1):
            if k>len(phrase[0]):break
            key=phrase[0][:k]
            if key not in short:continue
            examples.append(('curl'+str(n),phrase,key,arms,short[key]))
    for v in groups:
        rows=[(shape,m) for shape,x in long.items() if len(shape)==1 for m in x.get(v,[])]
        openings=[m for shape,m in rows if shape[0][:3]==('G5','G296','G296')]
        for ms in openings: stems.append([mode,int(strict),v,c.addr(ms),c.boxes(ms),' '.join(c.seq(ms,strict))])
    hits=Counter()
    for test,phrase,key,arms,sides in examples:
        allv=set(arms)|set(sides)
        if not allv.intersection(A) or not allv.intersection(B):continue
        def usable(t):
            return all(v in allv for v in t) and (not key or any(p in arms and q in sides and p!=q for p,q in itertools.permutations(t,2)))
        def form(seq):return ' / '.join(' '.join(t) for t in seq)
        if usable((21,24)) or usable(target):
            for side,dct in [('long',arms),('short',sides)]:
                for v in sorted(dct):
                    for ms in dct[v]:
                        sites.append([mode, int(strict),test,form(phrase),' '.join(key or []),int(usable((21,24))),int(usable(target)),side,v,c.addr(ms),c.boxes(ms),ms[0].line,words[ms[0].word]['before'],words[ms[-1].word]['after']])
        for t in itertools.product(A,B,C):
            if not usable(t):continue
            hits[t,test,'all']+=1
            if (other & allv)==set(t):hits[t,test,'specific']+=1
            if usable(t[:2]):hits[t,test,'prior']+=1
            if key and phrase[0]==key+('G75',):continue
            hits[t,test,'different']+=1
            if usable(t[:2]):hits[t,test,'different_prior']+=1
    for t in itertools.product(A,B,C):
        for test in ('exact1','exact2','curl1','curl2'):
            totals.append([mode,int(strict),*t,test,*[hits[t,test,j] for j in ('all','specific','prior','different','different_prior')]])
totals=[];sites=[];stems=[]
for mode,st in [('index',True),('index',False),('trial',True)]:run(mode,st)
save('sites.tsv',sites,'division strict test full retained shared_by_first_two all_three side vessel ink box row before after')
save('scores.tsv',totals,'division strict first second third test all specific prior changed_first_run changed_prior')
save('openings.tsv',stems,'division strict vessel ink box sequence')
basis=[]
for mode,st in [('index',1),('index',0),('trial',1)]:
    for test in ('exact1','exact2','curl1','curl2'):
        rr=[r for r in totals if r[0]==mode and r[1]==st and r[5]==test]
        assert len(rr)==48
        main=next(r for r in rr if tuple(r[2:5])==target)
        prior=len(set((r[3],r[4]) for r in sites if r[:3]==[mode,st,test] and r[5] and r[8] in (21,24)))
        basis.append([mode,st,test,prior,*main[6:],*[sum(r[i]>0 for r in rr) for i in [6,7,8,9,10]]])
save('summary.tsv',basis,'division strict test source_agreements hits exclusive learnable different different_prior triples_with_hit with_exclusive with_prior with_different with_different_prior')
for row in c.rows(a/'reference-plan/sources.tsv'):
    if row['version_or_image_id'] in {'1006246','1006247','1006251'}:
        p=(a/'reference-plan'/row['path']).resolve()
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==row['sha256']
print('Passed all photograph checks')
print('Known shared on f99',len(sites))
