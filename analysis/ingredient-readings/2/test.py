"""D113. Pre-reveal stage. No output fields use any continuation or its length."""
from pathlib import Path
import sys, csv, re, hashlib, subprocess, json, collections, itertools
h=Path(__file__).resolve().parent
a=h.parents[1]
sys.path.insert(0,str(a/'translation'))
import corpus as c
def table(file,fields,rows):
    with (h/file).open('w') as f:
        t=csv.writer(f,delimiter='\t',lineterminator='\n')
        t.writerow(fields.split())
        t.writerows(rows)
def signature(g):
    return tuple(m.strict if m.base=='G13' else m.base for m in g)
def broad(x):
    return tuple(tuple(re.sub(r'^G(3|7|9)[abu]$',r'G\1',s) for s in g) for g in x)
def key(s):return tuple(tuple(u.split()) for u in s.split(' / '))
def desc(x):return ' / '.join(' '.join(t) for t in x)
def ids(x):return ' '.join(map(str,sorted(x)))
data=list(c.rows(a/'reference-plan/seventh/variant/whole.tsv'))
src=collections.defaultdict(set)
numbers=collections.defaultdict(set)
for n,r in enumerate(data,2):
    k=(key(r['a_short']),key(r['a_alternative']))
    assert k==(key(r['b_short']),key(r['b_alternative']))
    src[k].update(int(r[x+'_scan']) for x in ('a_s','a_l','b_s','b_l'))
    numbers[k].add(n)
rules=collections.defaultdict(set)
for x,y in itertools.product(src,repeat=2):
    if len(x[1])==2 and len(y[1])==2 and x[1][:1]==y[0]:
        rules[y[1],x[1][1:]].update((x,y))
primary=(key(data[46]['a_alternative']),key(data[63]['a_alternative'])[1:])
assert primary in rules
ordered=[primary]+sorted(set(rules)-{primary})
name={r:('D113' if not i else 'control'+str(i)) for i,r in enumerate(ordered)}
table('exchanges.tsv','short alternative rows source_scans applicable_as',(
    (desc(k[0]),desc(k[1]),ids(numbers[k]),ids(src[k]),' '.join(name[p] for p in ordered if k in rules[p]) or 'no two-stage fit') for k in sorted(src)))
sources={int(r['order']):r['yale_label'] for r in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
# Reproduce reference-plan/fourth/full/find.py lines 24-34, then extend through partners.
leaf={};prev=set(); fol={}
for s in range(3,207):
    names={int(i) for i in re.findall(r'(\d+)[rv]',sources[s])} if not 155<=s<=158 else {85,86}
    assert names
    fol[s]=names
    leaf[s]=leaf[s-1] if prev&names else s
    prev=names
quires=[(1,8),(9,16),(17,24),(25,32),(33,40),(41,48),(49,56),(57,66),(67,68),(69,70),(71,74),(75,84),(85,86),(87,90),(93,96),(99,102),(103,116)]
def partners(ns,wide=False):
    for i,j in quires:
        for n in ns.intersection(range(i,j+1)):
            yield from range(i,j+1) if wide else [i+j-n]
def expand(ss,wide=False):
    ss=set(ss)
    while True:
        blocks={leaf[s] for s in ss}
        ns=set(partners(set().union(*(fol[s] for s in ss)),wide))
        x={s for s in leaf if leaf[s] in blocks or ns&fol[s]}
        if x==ss:return x
        ss=x
worked={95,137,140,144,145,175,10}
exposed={195,147,138,152,66,164,176,180,196,204,172,125}
ex={}
out=[]
for k in ordered:
    ss=set().union(*(src[x] for x in rules[k]))
    base=ss|worked
    ex[k]=expand(base),expand(base,True),expand(base|exposed)
    out.append([name[k],desc(k[0]),desc(k[1]),ids(set().union(*(numbers[x] for x in rules[k]))),ids(ss),ids(worked-ss),ids(ex[k][0]-base),ids(ex[k][1]-ex[k][0]),ids(ex[k][2]-ex[k][0])])
table('exclusions.tsv','test visible prediction exchange_rows sources extra_examples added_faces_or_partners further_quire_sensitivity further_earlier_examples',out)
# Read the shared inventory directly, checking the line order export as we go.
held={int(r['ink']) for r in c.rows(c.VIS/'held.tsv')}
raw={}
with subprocess.Popen(['node',a/'parallel/inventory.cjs'],stdout=subprocess.PIPE) as p:
    for row in p.stdout:
        m=json.loads(row)
        raw[m['id'],m['part'] or 0]=m
    assert p.wait()==0
book=c.pages()
def clear(m):return m.certain and m.ink not in held and raw[m.ink,m.part or 0]['status']=='form'
def record(s,w):
    return [s,sources[s],w[0].line,c.addr(w),c.boxes(w),desc([c.seq(w)]),int(all(map(clear,w)))]
register=[]; rawhits=[]; N=0; positions=0
goal=sum(primary[0],())
for s,ls in book.items():
    if s not in leaf:continue
    for line in ls:
        if not line or line[0].kind!='line': continue
        N+=1
        for m in line:
            d=raw[m.ink,m.part or 0]
            assert d['scan']==s and (d['code'] or '?')==m.base and d['aliases']==m.aliases
            positions+=1
        for i in range(len(line)-len(goal)+1):
            w=line[i:i+len(goal)]
            if len({m.seg for m in w})>1:continue
            bits=signature(w)
            if goal==bits or (all(j==k or not clear(m) for j,k,m in zip(goal,bits,w)) and any(map(clear,w))):
                rawhits.append(record(s,w)+[sum(map(clear,w)),int(goal==bits),int(s in ex[primary][0])])
        for mode in ('index','trial'):
            groups=list(c.units([line],mode))
            for u,v in zip(groups,groups[1:]):
                w=u+v
                if len({m.seg for m in w})!=1:continue
                k=signature(u),signature(v)
                for test in ordered:
                    if k!=broad(test[0]):continue
                    register.append([name[test],mode,*record(s,w),int((c.seq(u),c.seq(v))==test[0]),int(s in ex[test][0]),int(s in ex[test][1]),int(s in ex[test][2])])
cols='scan folio row inks box recorded certain'
table('visible.tsv','test division '+cols+' same_tags excluded wide_excluded earlier_excluded',register)
table('undivided.tsv',cols+' clear_positions literal excluded',rawhits)
table('counts.tsv','test division found certain tags_kept outside outside_certain outside_wide outside_earlier',(
    [name[t],mode,len(v),sum(x[8] for x in v),sum(x[9] for x in v),sum(1-x[10] for x in v),sum(x[8] and not x[10] for x in v),sum(1-x[11] for x in v),sum(1-x[12] for x in v)]
    for t in ordered for mode in ('index','trial') for v in [[x for x in register if x[:2]==[name[t],mode]]]))
print(N,positions,'lines and positions')
