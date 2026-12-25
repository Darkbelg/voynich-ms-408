"""Append or remove one final form, with all earlier positions and divisions fixed."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, subprocess, io, hashlib

H=Path(__file__).resolve().parent
A=H.parents[3]
D=A/'dictionary/10-review/visual/symbols/current'
S=A/'rescan/shared'
L=A/'translation/labels'
inputs={S/'inventory.cjs',A/'parallel/inventory.cjs',A/'parallel/viewer.js'}
def read(p):
    inputs.add(p)
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(file,header,rows):
    with (H/(file+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
def j(q):return ' '.join(map(str,q))
def box(mm):return j(f(int(m[c]) for m in mm) for c,f in enumerate((min,min,max,max),14))
def ink(mm):return j(m[1]+('.'+m[5] if m[5] else '') for m in mm)
def key(mm):return tuple((m[7],m[8]) for m in mm)
def details(mm):return [tuple(m[7:12]) for m in mm]
def firm(w):return book[w]['before'] in ('clear','start') and book[w]['after'] in ('clear','end')
def flatten(ws):return [v for w in ws for v in mks[w]]
def token(k):return k[0]+('.'+k[1] if k[1] else '')
mks=defaultdict(list)
raw=subprocess.check_output(['node',S/'inventory.cjs'],text=True)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
    mks[m[2]].append(m)
panels={(r['scan'],r['panel']):r['folio'] for r in read(S/'panels.tsv') if r['section']=='H'}
assert len(panels)==129
book={r['word']:r for r in read(D/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900 and r['status']=='comparable' and mks[r['word']]}
codes={r['code'] for r in read(D/'key.tsv')}
held={r['word'] for r in read(D/'held.tsv')}
loc=defaultdict(list)
for z in read(D/'locations.tsv'):
    if z['word'] in book:loc[z['word']].append(z)
for w,r in book.items():
    mm=mks[w]
    assert w not in held and len(mm)==len(loc[w]) and [m[1] for m in mm]==r['ink'].split()
    for m,z in zip(mm,loc[w]):
        assert m[6]=='form' and m[12]=='0' and m[7] in codes
        assert [m[1],m[4],m[5],*m[7:12]]==[z[k] for k in ('ink','panels','part','code','slants','variant','return_variant','contact')]
def aliases(ws):
    return j(z['aliases'].replace(' ','+') or '-' for w in ws for z in loc[w])
figs=read(L/'register.tsv')
pics={r['id']:r for r in read(L/'large.tsv')}
caps={r['id']:r['words'].split() for r in figs if r['status']=='clear' and r['words'] and all(w in book for w in r['words'].split())}
assert len(caps)==101 and sum(len(q)==1 for q in caps.values())==87
five={'F058','F069','F081','F101','F224'}
assert five=={r['drawing'] for r in read(H/'../../trace/captions.tsv') if r['anchor_run']}
top=defaultdict(dict)
for r in read(A/'visualize-roots/top-five.tsv'):
    if r['role']=='main':top['F%03d'%int(r['small'])][int(r['rank'])]=r['plant']
def sortedtop(i):return [top[i][k] for k in sorted(top[i])]
dest={i:pics[i]['folio'] for i in caps}
sample=[i for i in caps if i not in five and len(caps[i])==1]
multi=[i for i in caps if i not in five and len(caps[i])>1]
assert len(sample)==82 and len(multi)==14
page={}
bykey=defaultdict(list)
history=[]
for r in read(D/'words.tsv'):
    w=r['word']
    if w not in book:
        history=[]
        continue
    mk=mks[w][0]
    panel=panels.get((mk[0],mk[4]))
    if not panel:
        history=[]
        continue
    page[w]=panel
    if history:
        prev=history[-1]
        if (page[prev]!=panel or book[prev]['segment']!=r['segment'] or int(mk[14])-int(mks[prev][-1][16])>150):
            history=[]
    history=(history+[w])[-3:]
    for n in range(1,len(history)+1):
        ws=history[-n:]
        bykey[tuple(key(mks[v]) for v in ws)].append(ws)
all_ends=sorted({key(mks[w])[-1] for w in page}|{key(mks[ws[-1]])[-1] for ws in caps.values()})
curl=('G75','')
def make(i,e):
    before=tuple(key(mks[w]) for w in caps[i])
    n=sum(map(len,before))
    if n>=2:
        yield 'add',before[:-1]+(before[-1]+(e,),)
    if n>=3 and len(before[-1])>=2 and before[-1][-1]==e:
        yield 'drop',before[:-1]+(before[-1][:-1],)
def flags(i,ws):
    source=flatten(caps[i]);target=flatten(ws)
    n=min(len(source),len(target))
    return int(details(source[:n])==details(target[:n])),int(all(firm(w) for w in caps[i]+ws))
def same(i):
    return sorted({page[q[0]] for q in bykey.get(tuple(key(mks[w]) for w in caps[i]),[])})
controls=[]
hits=[]
pred=[]
for e in [curl]+[k for k in all_ends if k!=curl]:
    for i,words in caps.items():
        category='held_five' if i in five else 'one' if i in sample else 'multi'
        found=[]
        for change,k in make(i,e):
            for ws in bykey.get(k,[]):
                p=page[ws[0]]
                detail,gap=flags(i,ws)
                found.append((change,p,detail,gap))
                if e==curl:
                    hits.append((category,i,change,j(words),ink(flatten(words)),box(flatten(words)),aliases(words),p,j(ws),ink(flatten(ws)),box(flatten(ws)),aliases(ws),detail,gap,dest[i],pics[i]['grade'],j(sortedtop(i))))
        common=same(i)
        for rule in ('pooled','detail','firm','both'):
            f=[(c,p) for c,p,d,g in found if (d or rule not in ('detail','both')) and (g or rule not in ('firm','both'))]
            ps=sorted(set(p for c,p in f))
            solo=ps[0] if len(ps)==1 else ''
            row=[token(e),category,i,rule,len(set(p for c,p in f if c=='add')),len(set(p for c,p in f if c=='drop')),len(ps),j(ps),solo,j(common),int(bool(solo) and set(common)<={solo}),int(bool(solo) and solo==dest[i]),int(bool(solo) and solo in sortedtop(i)),pics[i]['grade'],dest[i],j(sortedtop(i))]
            controls.append(row)
            if e==curl:pred.append(row)
save('sites','set caption action label_runs label_ink label_box label_aliases panel plant_runs plant_ink plant_box plant_aliases same_detail firm first_choice grade main_top_five',hits)
header='last set caption rule add_panels drop_panels union_panels panels sole unchanged also_sole first_hit five_hit grade first_choice main_top_five'
save('predictions',header,pred)
save('other-hits',header,[r for r in controls if r[8] and r[3]=='pooled' and r[0]!='G75'])
for r in pred:
    if r[8] and r[3]=='pooled':print(r)
# Earlier lists are held fixed and shifted only on their own scorable subset.
evidence=defaultdict(dict)
for row in controls:
    e,cat,i,rule,added,dropped,n,ps,sole,unchanged,stable,*_=row
    evidence[e,cat,rule][i]=row
endings=Counter(key(mks[w])[-1] for w in page if len(mks[w])>=2)
scored=[]
shifts=[]
def check(e,cat,rule,items,label):
    subset=evidence[e,cat,rule]
    choose=[i for i in items if (pics[i]['grade'] in ('strong','partial') if label=='first' else bool(top[i]))]
    targets=[{dest[i]} if label=='first' else set(sortedtop(i)) for i in choose]
    a=[subset[i] for i in choose]
    def score(step):return sum(r[8] in targets[(j+step)%len(a)] for j,r in enumerate(a))
    observed=score(0)
    null=[score(step) for step in range(1,len(a))]
    if e=='G75':
        shifts.extend((cat,rule,label,step,n) for step,n in enumerate([observed]+null))
    scored.append([e,cat,rule,label,endings[next(k for k in all_ends if token(k)==e)],len(a),sum(bool(r[6]) for r in a),sum(bool(r[8]) for r in a),
                   sum(r[10] for r in a),observed,len(null),round(sum(null)/max(1,len(null)),5),sum(n==0 for n in null),sum(n>=observed for n in null)])
for e in [curl]+[k for k in all_ends if k!=curl]:
    for cat,items in [('one',sample),('multi',multi)]:
        for rule in ('pooled','detail','firm','both'):
            for label in ('first','main_five'):
                check(token(e),cat,rule,items,label)
save('scores','last set rule comparison frequency_plant_end captions any_panel unique unique_including_unchanged observed shifts average_shuffled zero_shuffled at_least',scored)
save('shifts','set rule comparison offset hits',shifts)
save('totals','last set rule captions any_panel only_add only_drop unique add_unique drop_unique unique_also_with_unchanged',(
    [e,cat,rule,len(q),sum(bool(r[6]) for r in q.values()),
      sum(r[4]>0 and not r[5] for r in q.values()),sum(r[5]>0 and not r[4] for r in q.values()),
      sum(bool(r[8]) for r in q.values()),sum(bool(r[8] and r[4]) for r in q.values()),sum(bool(r[8] and r[5]) for r in q.values()),
      sum(r[10] for r in q.values())] for (e,cat,rule),q in evidence.items()))
# Post hoc comparison of two captions from the same vessel band after we saw f27v.
bands=defaultdict(set)
for q in read(A/'translation/vessels/vessels.tsv'):
    for i in q['drawings'].split():bands[i].add(q['vessel'])
from itertools import combinations
pairings=[]
for (e,cat,rule),q in evidence.items():
    if cat!='one' or rule!='pooled':continue
    for i,k in combinations([i for i,r in q.items() if r[8]],2):
        pairings.append((e,i,k,q[i][8],q[k][8],int(bool(q[i][4])!=bool(q[k][4])),j(sorted(bands[i]&bands[k])),int(q[i][8]==q[k][8])))
save('pairs','last first second panel_A panel_B opposite common_vessel same_target',pairings)
save('inputs','path sha256',[(p.relative_to(A.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
