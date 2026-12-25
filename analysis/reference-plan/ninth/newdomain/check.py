"""One fixed intervention on existing ingredient caption placements."""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
import hashlib, sys
P=Path(__file__).resolve().parent
A=P.parents[2]
T=A/'translation'
J=A/'reference-plan'
sys.path.insert(0,str(T))
import corpus as c
def hashf(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert hashf(P/'plan.md')=='c860c5a7fa18b9705fc5e8ae51608f2b1e2e55e7d437e72b4d92aa79f776722d'
C=c.VIS
inputs={P/'plan.md',P/'check.py',T/'corpus.py',A/'reading-book/readings.js',C/'locations.tsv'}
def read(p):
    inputs.add(p)
    return c.rows(p)
def save(file,rows):
    c.save(P/(file+'.tsv'),rows)
def ids(x):return ' '.join(map(str,x))
def addr(g): return ids(str(m.ink)+(f'.{m.part}' if m.part else '')+('+'+'+'.join(map(str,m.aliases)) if m.aliases else '') for m in g)
B=sorted(r['vessel'] for r in read(J/'roster.tsv') if r['role'] not in {'no_block','check'})
blocks={int(w):r['vessel'] for r in read(T/'paired_labels/blocks.tsv') if r['vessel'] in B for w in r['words'].split()}
ban={int(w) for r in read(T/'labels/queries.tsv') for w in r['words'].split()}|{int(r['run']) for r in read(T/'vessels/inscriptions.tsv') if r['run']}
h={r['id']:int(r['scan']) for r in read(A/'herbal-index/voynich.tsv') if r['id'].startswith('H')}
L=sorted(n for n,v in Counter(h.values()).items() if v==1)
choices={r['id']:r for r in read(T/'labels/large.tsv')}
held={int(r['word']) for r in read(C/'held.tsv')}
word={int(r['word']):r for r in read(C/'words.tsv')}
key={r['code'] for r in read(C/'key.tsv')}
outside={int(r['ink']) for r in read(A/'parallel/outside.csv')}
slots={'F%03d'%int(r['drawing']):r for r in read(A/'recipe-parallels/formulas/slots.tsv') if r['drawing']}
regs={r['id']:r for r in read(J/'third/parts/labels.tsv') if r['shelf'] in B}
def ok(g):return all(m.certain and m.word not in held and m.base in key and m.ink not in outside and word[m.word]['status']=='comparable' for m in g)
def firm(g):return word[g[0].word]['before'] in ('clear','start') and word[g[-1].word]['after'] in ('clear','end')
def seq(g):return tuple(m.strict if mode!='base' or m.base=='G13' else m.base for m in g)
def expand(s,add):return s[:-1]+add+s[-1:]
def band(i):return slots[i]['band']
def block(i):return regs[i]['shelf']
def upper(i):return h.get(choices[i]['target']) if choices[i]['grade'] in ('strong','partial') else None
allgroups={};dest={};adj={}
for n,ll in c.pages().items():
    if n not in L and n not in {int(r['scan']) for r in regs.values()} and n not in {int(word[w]['scan']) for w in blocks}:continue
    for line in ll:
        prev=None
        for g in c.units([line]):
            w=g[0].word
            allgroups[w]=g
            t=None
            if line[0].kind=='line' and ok(g) and w not in ban:
                if n in L and g[0].seg<100 and word[w]['rotation']=='0' and word[w]['register']=='leaf':t=n
                elif w in blocks:t=blocks[w]
            if t:
                dest[w]=t
                if prev and dest[prev]==t and allgroups[prev][-1].seg==g[0].seg:adj[prev]=w
            prev=w if t else None
assert len(B)==33 and len(L)==119 and set(B)<=set(dest.values())
assert set(B+L)-set(dest.values())=={117}  # f65r has only label rows
cap={}
for i,r in regs.items():
    if r['complete']!='1' or not r['words']:continue
    g=[m for w in r['words'].split() for m in allgroups[int(w)]]
    if not ok(g):continue
    assert ids(m.ink for m in g)==r['ink'] or c.addr(g)==r['ink']
    if len(g)>=3 and g[-1].base=='G75':cap[i]=g
def eligible(group):
    return [i for i in sorted(cap) if (group=='wide' or regs[i]['status']=='clear') and (mode!='firm' or firm(cap[i]))]
def pairs(ids):
    return [(i,j) for i,j in combinations(ids,2) if block(i)==block(j) and band(i)==band(j) and seq(cap[i])!=seq(cap[j]) and not set(regs[i]['words'].split())&set(regs[j]['words'].split())]
add=('G296','G64')
def slot(i):return int(slots[i]['slot'])
def keyname(a):return 'fixed' if a==add else 'other' if a else 'literal'
def join(x):return ids(sorted(x))
def source(g):
    return dict(words=ids(dict.fromkeys(m.word for m in g)),scan=g[0].scan,folio=word[g[0].word]['folio'],line=g[0].line,
                ink=addr(g),box=c.boxes(g),firm=int(firm(g)),variants=ids(f'{m.ink}={m.strict}' for m in g if m.strict!=m.base))
def action(a):return dict(rule=keyname(a),insert=ids(a))
def locs(i,a):
    return {dest[w] for w in idx.get(expand(seq(cap[i]),a),())}
def window(i,j,a):
    t=expand(seq(cap[j]),a)
    return {dest[w] for w in idx.get(expand(seq(cap[i]),a),()) if w in adj and adj[w] in valid and seq(allgroups[adj[w]])==t}
def matrix(test,evidence,home,additions,scope):
    # Shift whole vessel destinations, or the pre-existing picture assignments among captions.
    m=len(home) if test=='plant' else len(B)
    for a in additions:
        ss=evidence[a]
        meta=dict(mode=mode,placement=study,test=test,**action(a))
        assert len(ss)==len(home)
        allhits=[[home[(pos+k)%m] if test=='plant' else B[(B.index(h0)+k)%m] for pos,h0 in enumerate(home)] for k in range(m)]
        tally=[sum(v in cites for cites,v in zip(ss,hh)) for hh in allhits]
        unique=[sum(cites=={v} for cites,v in zip(ss,hh)) for hh in allhits]
        gains=[sum(cites=={v} and v not in old for cites,v,old in zip(ss,hh,evidence[()])) for hh in allhits]
        summary.append(dict(**meta,count=len(home),forms_anywhere=sum(map(bool,ss)),destinations=sum(map(len,ss)),
                assigned=tally[0],sole=unique[0],new_sole=gains[0],mean_wrong=round(sum(tally[1:])/(m-1),4),
                as_many=sum(z>=tally[0] for z in tally),rotations=m,mean_sole_wrong=round(sum(unique[1:])/(m-1),4)))
        if a in ((),add):
            shifts.extend(dict(**meta,offset=k,assigned=tally[k],sole=unique[k],new_sole=gains[k]) for k in range(m))
            for n,(s,v) in enumerate(zip(ss,home)):
                cases.append(dict(**meta,ids=scope[n],home=v,locations=join(s),count=len(s),local=int(v in s),sole=int(s=={v})))
opportunities=[];pool=[];summary=[];cases=[];hits=[];shifts=[];coverage=[];candidate=[];pairdata=[]
for i,g in sorted(cap.items()):
    assert block(i)=='V%02d'%int(slots[i]['canister'])
    r=regs[i]
    candidate.append(dict(id=i,status=r['status'],vessel=block(i),band=band(i),slot=slot(i),**source(g),
                         grade=choices[i]['grade'],proposal=choices[i]['target'],plant_scan=h.get(choices[i]['target']),tested=int(upper(i) in L)))
save('captions',candidate)
review=[]
for i,n in [('F054',96),('F061',95),('F094',174),('F203',74),('F204',4),('F205',94),('F206',64),('F212',36)]:
    r=regs[i]
    review.append(dict(id=i,plant=n,status=r['status'],complete=r['complete'],ink=r['ink'],eligible=int(i in cap and r['status']=='clear'),wide=int(i in cap)))
save('reviewed',review)
for mode in ('base','tagged','firm'):
    idx=defaultdict(list)
    valid={w for w in dest if mode!='firm' or firm(allgroups[w])}
    for w in sorted(valid):idx[seq(allgroups[w])].append(w)
    for t in B+L:
        ws=[w for w in valid if dest[w]==t]
        fixed=[w for w in sorted(ws) if seq(allgroups[w])[-3:]==add+('G75',)]
        long=[w for w in fixed if len(allgroups[w])>=5]
        coverage.append(dict(mode=mode,target=t,runs=len(ws),curl=sum(allgroups[w][-1].base=='G75' for w in ws),
                           fixed_ending=len(fixed),eligible_length=len(long),adjacent=sum(adj.get(w) in long for w in long)))
        if mode=='base' and t in B:
            for w in fixed:
                pool.append(dict(target=t,length=len(allgroups[w]),**source(allgroups[w])))
    if mode=='base':
        # Retrospective coverage check without requiring the same beginning.
        for i,g in sorted(cap.items()):
            positions=[r for r in pool if r['target']==block(i) and r['length']>=5]
            length=len(g)+2
            same=[r for r in positions if r['length']==length]
            opportunities.append(dict(id=i,status=regs[i]['status'],home=block(i),source_length=len(g),
                expected_length=length,eligible_endings=len(positions),same_length=len(same),
                words=ids(r['words'] for r in positions),lengths=ids(r['length'] for r in positions)))
    for study in ('clear','wide'):
        ids0=eligible(study)
        if study=='clear' and mode=='base':assert len(ids0)==37
        for test in ('block','plant'):
            chosen=ids0 if test=='block' else [i for i in ids0 if upper(i) in L]
            scope=set(B if test=='block' else L)
            home=[block(i) if test=='block' else upper(i) for i in chosen]
            alternatives=sorted({s[-3:-1] for s,ws in idx.items() if len(s)>=5 and s[-1]=='G75' and any(dest[w] in scope for w in ws)}|{(),add})
            evidence={a:[locs(i,a)&scope for i in chosen] for a in alternatives}
            matrix(test,evidence,home,alternatives,chosen)
            if study=='wide':
                for i in chosen:
                    for a in alternatives:
                        for w in idx.get(expand(seq(cap[i]),a),()):
                            if dest[w] in scope:
                                hits.append(dict(mode=mode,test=test,id=i,**action(a),target=dest[w],
                                own=int(dest[w]==(block(i) if test=='block' else upper(i))),**source(allgroups[w])))
            if test=='plant':continue
            pp=pairs(ids0)
            assert all(slot(i)<slot(j) for i,j in pp)
            for pairtype,qq in [('adjacent',[(i,j) for i,j in pp if slot(i)+1==slot(j)]),('band',pp)]:
                home=[block(i) for i,j in qq]
                for measure in ('forward','reverse','both','separately'):
                    evidence={}
                    for a in alternatives:
                        z=[]
                        for i,j in qq:
                            if measure=='forward':u=window(i,j,a)
                            elif measure=='reverse':u=window(j,i,a)
                            elif measure=='both':u=locs(i,a)&locs(j,a)
                            else:u=scope if (locs(i,a)&scope and locs(j,a)&scope) else set()
                            z.append(scope&u)
                        evidence[a]=z
                        if measure=='separately':
                            pairdata.append(dict(mode=mode,placement=study,pairs=pairtype,**action(a),n=len(qq),both_available=sum(map(bool,z))))
                    if measure!='separately':
                        matrix(pairtype+'_'+measure,evidence,home,alternatives,[i+' '+j for i,j in qq])
for file,rows in [('opportunities',opportunities),('endings',pool),('coverage',coverage),('summary',summary),('pair_availability',pairdata),('cases',cases),('matches',hits),('rotations',shifts)]:save(file,rows)
photos=[]
for row in read(A/'dictionary/10-review/corpus/sources.csv'):
    if int(row['order']) in set(L)|{int(word[w]['scan']) for w in blocks}:
        if int(row['order']) in {92,162,175,176}:assert hashf(A.parent/row['file'])==row['sha256']
        photos.append(row)
save('photos',photos)
save('inputs',[dict(file=str(p.relative_to(A.parent)),sha256=hashf(p)) for p in sorted(inputs)])
for r in summary:
    if r['mode']=='base' and r['placement']=='clear' and r['rule']=='fixed':print(r)
