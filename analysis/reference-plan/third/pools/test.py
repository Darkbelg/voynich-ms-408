"""Cross-sheet agreement for pool labels, then compare their reuse in prose."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
import sys
D = Path(__file__).resolve().parent
T = D.parents[2] / 'translation'
sys.path.insert(0, str(T))
import corpus as c
def write(name,data):
    c.save(D / (name+'.tsv'),data)
def ids(a):
    return ' '.join(map(str,a))
S = range(135,155)
sheets = [(135+i,154-i,136+i,153-i) for i in range(0,10,2)]
which = {s:i+1 for i,ss in enumerate(sheets) for s in ss}
cp = {int(r['run']):r for r in c.rows(T / 'outlets/captions.tsv')}
book = c.pages()
text = {s:[] for s in S}
labels = {s:[] for s in S}
agreed = {'person','pipe','bath'}
def form(g,pool=False):
    return tuple('G3' if pool and m.base=='G3' else m.strict for m in g) if all(m.certain for m in g) else ()
def item(g):
    return dict(scan=g[0].scan,sheet=which.get(g[0].scan,''),row=g[0].line,ink=c.addr(g),box=c.boxes(g),
                words=ids(dict.fromkeys(m.word for m in g)),actual=ids(m.strict for m in g),
                tentative=ids(m.ink for m in g if not m.certain),
                aliases='|'.join(ids(m.aliases) for m in g))
inventory=[]
seen=set()
for s in S:
    for l in book[s]:
        if not l: continue
        caps=[g for g in c.units([l]) if g[0].word in cp or l[0].kind=='label']
        for g in caps:
            w=g[0].word
            row=cp[w]
            assert c.addr(g)==row['ink']
            seen.add(w)
            a,b=row['object1'],row['object2']
            use= a==b and a in agreed and len(form(g))>=3
            inventory.append(dict(class1=a,class2=b,use=int(use),**item(g)))
            if use: labels[s].append((a,g))
        if not caps and l[0].kind=='line':
            text[s].append(l)
assert seen==set(cp)
write('inventory',inventory)
incl=[(a,g) for s in S for a,g in labels[s]]
foc={g[0].word:form(g) for a,g in incl if g[0].word in (14510301,14510901)}
assert len(foc)==2
print(len(incl),Counter(a for a,g in incl),foc)
transfers=[]
for (a,g),(b,h) in combinations(incl,2):
    if which[g[0].scan]==which[h[0].scan] or form(g)!=form(h):continue
    print(a,b,c.addr(g),c.addr(h))
    transfers.append(dict(one=g[0].word,two=h[0].word,first=a,second=b,agrees=int(a==b),
                        sheet1=which[g[0].scan],sheet2=which[h[0].scan],ink1=c.addr(g),ink2=c.addr(h),
                        box1=c.boxes(g),box2=c.boxes(h)))
write('transfers',transfers)
trials=[];table=[];sites=[];pairtable=[];matrix=[]
for mode,pool,pf in product(('index','trial'),(False,True),(False,True)):
    pars=dict(mode=mode,pool_G3=int(pool),add_G1=int(pf))
    def key(g):
        return ('G1',)*pf + form(g,pool)
    byform={key(g) for _,g in incl}
    counts=defaultdict(Counter)
    lines=defaultdict(lambda:defaultdict(set))
    examples=defaultdict(lambda:defaultdict(list))
    for s in S:
        for l in text[s]:
            for g in c.units([l],mode):
                f=form(g,pool)
                if f in byform:
                    counts[s][f]+=1
                    lines[s][g[0].line].add(f)
                    examples[s][g[0].line].append(g)
                    sites.append(dict(**pars,labels=ids(h[0].word for a,h in incl if key(h)==f),**item(g)))
    A,B=[('G1',)*pf+f for f in foc.values()]
    for s in S:
        co=[r for r,z in lines[s].items() if {A,B}<=z]
        table.append(dict(**pars,scan=s,sheet=which[s],rows=len(text[s]),prose_runs=sum(1 for g in c.units(text[s],mode)),
                          first=counts[s][A],second=counts[s][B],rows_with_both=ids(co)))
    if mode=='index':
        print(pars,[(v['scan'],v['first'],v['second'],v['rows_with_both']) for v in table[-20:] if v['first'] or v['second']])
    lookup={}
    for s,t in product(S,S):
        forms={key(g) for _,g in labels[s]}
        single=sum(key(g) in counts[t] for a,g in labels[s])
        co=[r for r,z in lines[t].items() if len(forms&z)>=2]
        lookup[s,t]=(single,int(bool(co)))
        matrix.append(dict(**pars,from_scan=s,to_scan=t,captions=len(labels[s]),with_prose=single,rows_with_two=ids(co)))
        if s==t:
            for r in co:
                ex=[g for g in examples[t][r] if form(g,pool) in forms]
                matched={form(g,pool) for g in ex}
                pairtable.append(dict(**pars,scan=s,row=r,labels=ids(g[0].word for a,g in labels[s] if key(g) in matched),
                         classes=ids(a for a,g in labels[s] if key(g) in matched),prose=' | '.join(c.addr(g) for g in ex),
                         boxes=' | '.join(c.boxes(g) for g in ex)))
    for leave in (0,3):
        which_sheets=[ss for i,ss in enumerate(sheets,1) if i!=leave]
        scores=[]
        for dest in permutations(which_sheets):
            mapping=[(s,t) for a,b in zip(which_sheets,dest) for s,t in zip(a,b)]
            scores.append(tuple(sum(ms) for ms in zip(*(lookup[v] for v in mapping))))
        for j,test in enumerate(('caption_sites','pages_two')):
            raw=[z[j] for z in scores]
            trials.append(dict(**pars,omit_sheet=leave,test=test,captions=sum(len(labels[s]) for ss in which_sheets for s in ss),
                               observed=raw[0],mean=round(sum(raw)/len(raw),3),at_least=sum(n>=raw[0] for n in raw),allocations=len(raw),minimum=min(raw),maximum=max(raw)))
write('two_forms',table)
write('trials',trials)
write('sites',sites)
write('pairs',pairtable or [dict(result='no pair')])
write('matrix',matrix)
