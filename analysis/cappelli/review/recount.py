# Independent recount of the README's position figures. Own parser; does not import project scripts.
import csv, collections, re, sys
VIS='./analysis/dictionary/10-review/visual/symbols'
NAME={'Group 1':'G1','Bare':'G2','Group 3':'G3','Group 4':'G4','Marked':'G5','Crossed return':'G6','Group 7':'G7',
 'Group 36005026':'G8','Group 30001014':'G9','Group 169008002':'G10','Group 13':'G13','Group 54':'G54',
 'Group 57':'G57','Group 63':'G63','Group 64':'G64','Group 75':'G75','Group 87':'G87','Group 296':'G296','Group 799':'G799'}
code={}
for r in csv.DictReader(open(VIS+'/key.tsv'),delimiter='\t'): code[r['ascii']]=NAME.get(r['group'],'oth:'+r['group'])
def parse(a):
    out=[]
    for t in a.split():
        m=re.fullmatch(r'\[(..)(\.*)\](~?)',t)
        if m: out.append(code[m.group(1)]); continue
        m=re.fullmatch(r'(..)(~?)',t)
        if m and m.group(1) in code: out.append(code[m.group(1)]); continue
        if t=='?': out.append('?'); continue
        raise SystemExit('unparsed '+t)
    return out
rows=list(csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t'))
comp=[r for r in rows if r['status']=='comparable']
R=[parse(r['ascii']) for r in comp]; n=len(R)
pc=lambda k,d: f'{k}/{d} = {100*k/d:.2f}%'
print('comparable runs',n)
op=sum(1 for t in R if len(t)>1 and t[0]=='G75'); al=sum(1 for t in R if t==['G75'])
cl=sum(1 for t in R if len(t)>1 and t[-1]=='G75'); both=sum(1 for t in R if len(t)>1 and t[0]=='G75' and t[-1]=='G75')
print('G75 opens longer',pc(op,n),'alone',pc(al,n),'closes longer',pc(cl,n),'closes incl alone',pc(cl+al,n),'opens incl alone',pc(op+al,n),'both',pc(both,n))
# both, incl. length>=2 only; expected under independence
print(' expected both under independence (open share x close share among len>1):', end=' ')
L2=[t for t in R if len(t)>1]; o2=sum(t[0]=='G75' for t in L2)/len(L2); c2=sum(t[-1]=='G75' for t in L2)/len(L2); print(f'{100*o2*c2:.2f}% of len>1 runs; observed {100*both/len(L2):.2f}%')
pre=collections.Counter(t[-2] for t in R if len(t)>1 and t[-1]=='G75'); tp=sum(pre.values())
print('before closing G75', [(k,f'{100*v/tp:.1f}') for k,v in pre.most_common(5)], 'top2', f'{100*sum(v for _,v in pre.most_common(2))/tp:.1f}')
# same concentration for other final signs
for g in ['G63','G54','G13','G799','G9','G87']:
    p=collections.Counter(t[-2] for t in R if len(t)>1 and t[-1]==g); s=sum(p.values())
    print(f'  before closing {g}: n={s} top2 {100*sum(v for _,v in p.most_common(2))/s:.1f}%', p.most_common(3))
# occurrences and positions
occ=collections.defaultdict(collections.Counter)
for t in R:
    for i,g in enumerate(t):
        occ[g]['alone' if len(t)==1 else 'first' if i==0 else 'last' if i==len(t)-1 else 'inside']+=1
def show(g):
    c=occ[g]; T=sum(c.values()); return T, c['last']+c['alone'], c['first']+c['alone'], dict(c)
for g in ['G1','G8','G9','G13','G63','G54','G799','G75']:
    T,closes,opens,d=show(g); print(g,'occ',T,'closes',pc(closes,T),'opens',pc(opens,T),d)
# neighbours
def before(g):
    c=collections.Counter()
    for t in R:
        for i,x in enumerate(t):
            if x==g: c[t[i-1] if i else '^']+=1
    return c
def after(g):
    c=collections.Counter()
    for t in R:
        for i,x in enumerate(t):
            if x==g: c[t[i+1] if i<len(t)-1 else '$']+=1
    return c
b9=before('G9'); print('G9 before', b9.most_common(4), pc(b9['G8'],sum(b9.values())))
for g in ['G63','G54','G799']:
    b=before(g); s=sum(b.values()); print(g,'preceded by G87+G57', pc(b['G87']+b['G57'],s))
a1=after('G1'); print('G1 followed by G87',pc(a1['G87'],sum(a1.values())),'runs opening G1',pc(sum(1 for t in R if t[0]=='G1'),n))
end=collections.Counter(t[-1] for t in R); print('runs ending G9 or G13', pc(end['G9']+end['G13'],n))
print('run endings top', [(k,f'{100*v/n:.1f}') for k,v in end.most_common(6)])
# share of signs
allc=collections.Counter(g for t in R for g in t); tot=sum(allc.values()); print('G75 share of all signs (comparable)',pc(allc['G75'],tot))
# line edges: README says 30.8% of line ends, 10.6% of all signs; recompute three ways
def lineends(sel, label):
    last=collections.Counter(); first=collections.Counter(); a=collections.Counter()
    for r in sel:
        t=parse(r["ascii"]); a.update(t)
        if not t: continue
        if r['after']=='end': last[t[-1]]+=1
        if r['before']=='start': first[t[0]]+=1
    nl=sum(last.values()); ta=sum(a.values())
    print(label,'line ends',nl,'G75',pc(last['G75'],nl),'| excl. unresolved-last',pc(last['G75'],nl-last['?']),'| G75 share of signs',pc(a['G75'],ta),'| G9 line ends',last['G9'],'G799',pc(last['G799'],nl))
lineends([r for r in rows if r['rotation']=='0'],'all statuses, upright:')
lineends(comp,'comparable, any rotation:')
lineends([r for r in comp if r['rotation']=='0'],'comparable, upright:')
