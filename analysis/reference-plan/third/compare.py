"""Exploratory comparison. Use the book's whole G13, aliases counted once. No line wraps."""
from pathlib import Path
import sys,csv,itertools
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'translation'))
import corpus as c
def table(file,fields,rows):
    with (d/file).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
captions={int(w['run']) for w in c.rows(a/'translation/outlets/captions.tsv')}
captions.update(int(z) for w in c.rows(a/'translation/labels/queries.tsv') for z in w['words'].split())
pools=range(135,155)
ingred=(161,162,163,164,*range(175,183))
def group(s):
    if s in pools: return 'pool'
    if s in ingred: return 'ingredient'
    if 183<=s<=205:return 'star'
    return 'elsewhere'
def text(line):
    if line[0].kind!='line' or any(m.word in captions for m in line):return False
    if line[0].scan==164 and any(m.box[0]>=2990 for m in line):return False
    return True
def firm(mm):
    return int(all('possible' not in (words[m.word]['before'],words[m.word]['after']) for m in mm))
def put(s):
    return ' '.join(map(str,s))
def evidence(m):return (m[0].ink,m[-1].ink,c.boxes(m),firm(m))
def inventory(details,mode):
    pairs=defaultdict(list)
    for scan,ll in book.items():
        for l in ll:
            if not text(l):continue
            u=list(c.units([l],mode))
            for x,y in zip(u,u[1:]):
                if not all(m.certain for m in x+y):continue
                q=c.seq(x,details);r=c.seq(y,details)
                if q==r:continue
                pairs[q,r].append((group(scan),scan,*evidence(x+y)))
    return pairs
def examine():
    long=('G87','G3','G296','G296','G87','G63')
    other=('G2','G296','G296','G75')
    out=[];exact=[]
    for details in (0,1):
        for mode,cut in [('index',0),('index',1),('trial',0)]:
            if not cut: pairs=inventory(details,mode)
            for minimum,total in [(1,2),(4,10),(4,11),(4,9)]:
                common=rare=rev=revAny=both=one=0
                for (q,r),rows in pairs.items():
                    if min(len(q),len(r))<minimum or len(q)+len(r)<total:continue
                    ok=[row for row in rows if row[-1]>=cut]
                    if set(z[0] for z in ok)>={'pool','ingredient'}:
                        common+=1
                        if len(ok)==2:rare+=1
                        flip=[z for z in pairs.get((r,q),[]) if z[-1]>=cut]
                        if flip:revAny+=1
                        if any(z[0]=='star' for z in flip):rev+=1
                        if {149,181}<={z[1] for z in ok}:both+=1
                        if (q,r)==(long,other):one+=1
                        if minimum==4 and total==10:
                            exact.append((details,mode,cut,len(q),len(r),len(ok),len(flip),int((q,r)==(long,other)),put(z[2] for z in ok),put(z[2] for z in flip)))
                out.append((details,mode,cut,minimum,total,common,rare,revAny,rev,both,one))
    table('compare.tsv','variants mode firm min_each min_total shared_pairs only_two reversed_any reversed_late shared149_181 target',out)
    table('overlaps.tsv','variants mode firm first_size second_size forward reverse target forward_starts reverse_starts',exact)
examine()
def outlets():
    for scan,ll in book.items():
        for line in ll:
            for i,m in enumerate(line):
                mm=line[i:i+7]
                def visit(window,which):
                    return (which,scan,window[0].kind,window[0].line,c.addr(window),c.boxes(window),put(c.seq(window)),int(window[0].before and window[-1].after),put(j+1 for j,t in enumerate(window) if t.after),int(all(t.certain for t in window)))
                if len(mm)<3 or c.seq(mm[:2],False)!=('G87','G3'):continue
                if mm[2].base=='G13' and mm[2].strict.startswith('G13.2'):
                    yield visit(mm[:3],'composite')
                if len(mm)<6:continue
                def end(z):return z.base in ('G9','G63')
                if c.seq(mm[2:5],False)==('G57','G8','G8') and end(mm[5]):yield visit(mm[:6],'linked')
                if len(mm)==7 and c.seq(mm[2:6],False)==('G296','G8','G8','G8') and end(mm[6]):yield visit(mm,'open')
table('outlets.tsv','form scan kind row ink box details outside cuts certain',outlets())
# Count the conjunction in either slot without a size threshold on either member of a pair.
def with_caption():
    info={int(r['words']):r for r in c.rows(d/'pools/inventory.tsv') if r['use']=='1'}
    records=[];scores=[]
    for details in (0,1):
        poollabels=defaultdict(list)
        for s in pools:
            for mm in c.units(book[s]):
                if mm[0].word in info:
                    assert c.addr(mm)==info[mm[0].word]['ink']
                    poollabels[c.seq(mm,details)].append((s,mm[0].ink))
        for mode,cut in [('index',0),('index',1),('trial',0)]:
            if not cut: pairs=inventory(details,mode)
            common=home=0
            for (q,r),rows in pairs.items():
                ps=[z for z in rows if z[0]=='pool' and z[-1]>=cut]
                ii=[z for z in rows if z[0]=='ingredient' and z[-1]>=cut]
                if not ps or not ii: continue
                common+=1;match=False
                for pos,pattern in enumerate([q,r],1):
                    for s,i in poollabels.get(pattern,[]):
                        same=[z for z in ps if z[1]==s]
                        if same:
                            records.append((details,mode,cut,len(q),len(r),pos,i,put(z[2] for z in same),put(z[2] for z in ii)))
                            match=True
                home+=int(match)
            scores.append((details,mode,cut,len(info),common,home))
    table('local-pairs.tsv','variants mode firm size_first size_second caption_slot caption_ink pool_prose_ink ingredient_prose_ink',records)
    table('local-summary.tsv','variants mode firm captions shared_pairs including_local_caption',scores)
with_caption()
# Keep the entire search over pairs fixed. Move the sets of inscriptions by folded sheets.
def swap():
    sheets=[(135+i,154-i,136+i,153-i) for i in range(0,10,2)]
    info={int(r['words']):r for r in c.rows(d/'pools/inventory.tsv') if r['use']=='1'}
    records=[]
    for details in (0,1):
        poollabels=defaultdict(set)
        for s in pools:
            for mm in c.units(book[s]):
                if mm[0].word in info:poollabels[s].add(c.seq(mm,details))
        for mode,cut in [('index',0),('index',1),('trial',0)]:
            if not cut: pairs=inventory(details,mode)
            joint={}
            for (q,r),rows in pairs.items():
                ps={z[1] for z in rows if z[0]=='pool' and z[-1]>=cut}
                if ps and any(z[0]=='ingredient' and z[-1]>=cut for z in rows):joint[q,r]=ps
            for perm in itertools.permutations(range(5)):
                source={s:t for i,j in enumerate(perm) for s,t in zip(sheets[i],sheets[j])}
                yes=[(q,r) for (q,r),pp in joint.items() if any(q in poollabels[source[s]] or r in poollabels[source[s]] for s in pp)]
                records.append((details,mode,cut,put(perm),len(yes),max([len(q)+len(r) for q,r in yes],default=0)))
    table('sheets.tsv','variants mode firm placement matches longest',records)
swap()
