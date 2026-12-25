"""Withhold all known name positions before comparing the remaining writing."""
from pathlib import Path
import math,csv,io,hashlib,subprocess
from collections import Counter,defaultdict
from itertools import product

p=Path(__file__).resolve().parent
a=p.parents[3]
s=a/'rescan/shared'
t=a/'translation'
d=a/'dictionary/10-review/visual/symbols/current'
inputs={s/'inventory.cjs',a/'parallel/inventory.cjs',a/'parallel/viewer.js'}
def read(path):
    inputs.add(path)
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(file,keys,rows):
    with (p/(file+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)
def j(xs):return ' '.join(map(str,xs))
def one(m):return m[1]+('.'+m[5] if m[5] else '')
def ink(mm):return j(one(m) for m in mm)
def box(mm):return j(op(int(m[i]) for m in mm) for i,op in enumerate((min,min,max,max),14))
def shape(m):return (m[7],m[8]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else None
def forms(mm):return tuple(shape(m) for m in mm)
def full(mm):return tuple(tuple(m[7:12]) for m in mm)
def runs(mm):return j(dict.fromkeys(m[2] for m in mm))
def words(ws):return [m for w in ws.split() for m in marks[w]]
def bounds(mm):
    i,b=mm[0],mm[-1]
    l=book[i[2]]['before'] if i==marks[i[2]][0] else 'inside'
    r=book[b[2]]['after'] if b==marks[b[2]][-1] else 'inside'
    return l,r
def firm(mm):
    l,r=bounds(mm)
    return int(l in ('start','clear') and r in ('end','clear'))
def cuts(mm):return [c[2]!=e[2] for c,e in zip(mm,mm[1:])]

raw=subprocess.check_output(['node',s/'inventory.cjs'],text=True)
marks=defaultdict(list)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE): marks[m[2]].append(m)
panels={(r['scan'],r['panel']):r['folio'] for r in read(s/'panels.tsv') if r['section']=='H'}
book={r['word']:r for r in read(d/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900 and marks[r['word']]}
codes={r['code'] for r in read(d/'key.tsv')}
held={r['word'] for r in read(d/'held.tsv')}
loc=defaultdict(list)
for z in read(d/'locations.tsv'):
    if z['word'] in book:loc[z['word']].append(z)
for w,r in book.items():
    mm=marks[w]
    assert len(mm)==len(loc[w])
    assert [m[1] for m in mm]==r['ink'].split() or 'set aside' in r['status']
    if r['status']=='comparable':
        assert w not in held and all(forms(mm)) and all(m[7] in codes for m in mm)
    for m,z in zip(mm,loc[w]):
        assert [m[1],m[4],m[5]]==[z['ink'],z['panels'],z['part']]
        if shape(m):assert m[7:12]==[z[k] for k in ['code','slants','variant','return_variant','contact']]
figs={r['id']:r for r in read(t/'labels/register.tsv')}
known={r['drawing'] for r in read(p/'../../trace/captions.tsv') if r['anchor_run']}
assert known=={'F058','F069','F081','F101','F224'}
remove={forms(words(figs[i]['words'])):i for i in sorted(known|{'F098'})}
assert remove[forms(marks['17610101'][:6])]=='F058'
mask=defaultdict(set)
stream=[]
last=None
for w,r in book.items():
    for m in marks[w]:
        here=(m[0],m[4],r['segment'])
        if last!=here or (stream and int(m[14])-int(stream[-1][16])>150):stream=[]
        last=here
        if not shape(m):
            stream=[]
            continue
        stream=(stream+[m])[-6:]
        for k in range(4,len(stream)+1):
            q=stream[-k:]
            i=remove.get(forms(q))
            if i:
                for v in q:mask[v[2]].add(i)
for i in known|{'F098'}:
    for w in figs[i]['words'].split():mask[w].add(i)
for z in read(p/'../../names/windows.tsv'):
    assert all(z['name'] in mask[w] for w in z['runs'].split())
assert {'7800210','7800211','7801001','7801002','7801003','7801204','17610101','17600801','17600401','17600501'}<=set(mask)
roster={r['vessel']:r for r in read(a/'reference-plan/roster.tsv') if r['role'] not in ('no_block','check')}
prose={w:r['vessel'] for r in read(t/'paired_labels/blocks.tsv') if r['vessel'] in roster for w in r['words'].split()}
captions={w for r in read(t/'labels/queries.tsv') for w in r['words'].split()}
vessels={r['run'] for r in read(t/'vessels/inscriptions.tsv') if r['run']}
H=list(panels.values())
V=list(roster)
assert len(H)==129 and len(V)==33
pages=H+V
W={f:[] for f in pages}
freq={f:Counter() for f in pages}
slots={}
lost=[]
for w,r in book.items():
    mm=marks[w]
    f=panels.get((r['scan'],mm[0][4])) or prose.get(w)
    if not f:continue
    cause=j(sorted(mask.get(w,[]))) or ('caption_or_vessel' if w in captions|vessels else '' if r['status']=='comparable' else r['status'])
    if cause:
        lost.append([f,w,ink(mm),box(mm),cause])
        continue
    W[f].append(w)
    slots[w]=f
    freq[f].update(forms(mm))
save('excluded','page run ink box reason',lost)
def windows(n):
    stream=[]
    last=None
    for w,r in book.items():
        f=slots.get(w)
        if not f:
            stream=[]
            continue
        for m in marks[w]:
            now=(f,m[0],m[4],r['segment'])
            if last!=now or (stream and int(m[14])-int(stream[-1][16])>150): stream=[]
            last=now
            stream=(stream+[m])[-n:]
            if len(stream)==n:yield f,stream

target='f39v'
def distance(f):
    b,c=freq[target],freq[f]
    n,m=sum(b.values()),sum(c.values())
    if not m:return math.inf
    return abs(math.log(n/m))+.5*sum(abs(b[k]/n-c[k]/m) for k in b.keys()|c.keys())
near=sorted([f for f in H if f!=target],key=distance)[:20]
save('pages','page retained_runs retained_positions distance_to_f39v matched',([f,len(W[f]),sum(freq[f].values()),round(distance(f),6),int(f in near)] for f in pages))
def rank(scores,u,keys):
    greater=sum(scores[k]>scores[u]+1e-10 for k in keys)
    equal=sum(abs(scores[k]-scores[u])<=1e-10 for k in keys)
    return [greater+1,greater+equal]
def aliases(mm):
    return j(z['aliases'].replace(' ','+') or '-' for m in mm for z in loc[m[2]] if z['ink']==m[1] and z['part']==m[5])
def pairrows(source,dest,qs,ds):
    for q,r in product(qs,ds):
        yield [source,dest,runs(q),ink(q),box(q),aliases(q),*bounds(q),runs(r),ink(r),box(r),aliases(r),*bounds(r),int(full(q)==full(r)),int(firm(q) and firm(r))]
def keys(mode):
    ans={f:defaultdict(list) for f in pages}
    if mode=='six':
        for f,q in windows(6): ans[f][forms(q)].append(q)
    else:
        for f in pages:
            for w in W[f]:
                q=marks[w]
                if len(q)<4 or (mode=='firm' and not firm(q)): continue
                ans[f][full(q) if mode=='details' else forms(q)].append(q)
    return ans
table=[]
allsc=[]
matched=[]
pair_fields='source panel source_runs source_ink source_box source_aliases source_before source_after panel_runs panel_ink panel_box panel_aliases panel_before panel_after same_details firm_bounds'
for mode in ['whole','details','firm','six']:
    Q=keys(mode)
    df=Counter(k for f in H for k in Q[f])
    def weight(k):return math.log(130/(1+df[k]))**2
    norm={f:math.sqrt(math.fsum(weight(k) for k in Q[f])) for f in pages}
    sco={}
    for v in V:
        sco[v]={}
        for f in H:
            overlap=Q[v].keys() & Q[f].keys()
            score=math.fsum(weight(k) for k in overlap)/(norm[v]*norm[f]) if norm[v]*norm[f] else 0
            sco[v][f]=score
            if v=='V23':
                for k in sorted(overlap):
                    for row in pairrows(v,f,Q[v][k],Q[f][k]):matched.append([mode,df[k],*row])
    for v in V:
        for f in H:
            allsc.append([mode,v,f,len(Q[v]),len(Q[f]),len(Q[v].keys()&Q[f].keys()),round(sco[v][f],8),*rank(sco[v],f,H)])
    rev={v:sco[v][target] for v in V}
    face=[v for v in V if roster[v]['scan']=='176']
    row=sco['V23']
    leader=max(H,key=row.get)
    table.append([mode,len(Q['V23']),len(Q[target]),len(Q['V23'].keys() & Q[target].keys()),round(row[target],8),*rank(row,target,H),*rank(row,target,[target]+near),*rank(rev,'V23',V),*rank(rev,'V23',face),leader,round(row[leader],8)])
save('scores','mode band panel query_types panel_types shared cosine rank_first rank_last',allsc)
save('summary','mode query_types target_types shared cosine rank_first rank_last near_first near_last reverse_first reverse_last face_first face_last leader lead_cosine',table)
save('matches','mode plant_panels '+pair_fields,matched)

draw=next(r for r in read(t/'vessels/vessels.tsv') if r['vessel']=='V23')['drawings'].split()
eligible={i:words(figs[i]['words']) for i in draw if figs[i]['status']=='clear' and
          all(w in book and w not in mask and book[w]['status']=='comparable' for w in figs[i]['words'].split())}
caption_hits=[]
ct=[]
for i,q in eligible.items():
    exact,relax=set(),set()
    for f,r in windows(len(q)):
        if f not in H or forms(q)!=forms(r):continue
        same=cuts(q)==cuts(r) and 'inside' not in bounds(r)
        if same:exact.add(f)
        relax.add(f)
        caption_hits.append([int(same),*next(pairrows(i,f,[q],[r]))])
    ct.append([i,ink(q),box(q),len(exact),len(relax),int(target in exact),int(target in relax),j(sorted(exact)),j(sorted(relax))])
save('captions','caption source_ink source_box same_divisions any_divisions same_f39v any_f39v exact_panels any_panels',ct)
save('caption_hits','same_divisions '+pair_fields,caption_hits)
save('inputs','path sha256',[(f.resolve().relative_to(a.parent),hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(inputs)])
print('Table',table,'captions',ct)
