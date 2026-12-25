"""Count the parts of the ram, bull and f44v passages independently of each other."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, subprocess, io, hashlib

H=Path(__file__).resolve().parent
A=H.parents[2]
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
caps={r['id']:r['words'].split() for r in figs if r['status']=='clear' and r['words'] and all(w in book for w in r['words'].split())}
assert len(caps)==101 and sum(len(q)==1 for q in caps.values())==87
five={'F058','F069','F081','F101','F224'}
assert all(len(caps[x])==1 for x in five)
# Keep all intervening runs, including held ones, to forbid jumping them.
segments_by_word={r['word']:r['segment'] for r in read(D/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900}
allruns=list(segments_by_word)
assert len(panels)==129
from functools import lru_cache
@lru_cache(maxsize=None)
def k(w):return key(mks[w])
labels=defaultdict(list)
for i,ww in caps.items():
    if len(ww)==1:labels[k(ww[0])].append(i)
parts={'ram':k('12902801'),'bull':k('13002901'),'ramEnd':k('12902802'),'bullEnd':k('13002902'),'before081':k('8800704'),'F081':k('8800705')}
for tag,i in [('ram','F177'),('bull','F073')]:
    assert i in labels[parts[tag]]
    parts[tag+'Plus']=(('G1',''),)+parts[tag]
assert parts['ram']==k('10901304')==k('10900606')
assert parts['bull']==k('10901305') and parts['bullEnd']==k('10901306') and parts['ramEnd']==k('10900607')
hits=defaultdict(list)
pairs=[]
def panel(w):
    m=mks[w][0]
    return panels.get((m[0],m[4]),'')
def seg(w):
    m=mks[w][0]
    return m[0],m[4],book[w]['segment']
for i,w in enumerate(allruns):
    if w not in book:continue
    hits[k(w)].append(w)
    if i==0:continue
    p=allruns[i-1]
    if p not in book or seg(p)!=seg(w):continue
    gap=int(mks[w][0][14])-int(mks[p][-1][16])
    if gap<=150:pairs.append((p,w,gap))
def identifying(a,b):
    mm=flatten([a,b])
    return [book[a]['folio'],*seg(a),panel(a),a,b,ink(mm),box(mm),aliases([a,b]),book[a]['after'],int(firm(a) and firm(b))]
def name(seq):
    return j([tag for tag,z in parts.items() if z==seq]+labels[seq]) or '-'
single=[]
for tag,z in parts.items():
    ww=hits[z]
    hs=set(panel(w) for w in ww if panel(w))
    single.append([tag,len(ww),len(hs),j(sorted(hs)),j(ww)])
save('component','part runs plants plant_list words',single)
distribution=[]
for tag,z in parts.items():
    for face,n in sorted(Counter(panel(w) for w in hits[z] if panel(w)).items()):
        distribution.append([tag,face,n,j(w for w in hits[z] if panel(w)==face)])
save('frequency','part panel count words',distribution)
known={'12902801','10900606','13901106','14604207','13002901','10901305','8800704'}
tab=[]; out=[]; exchanges=[]
for a,b,g in pairs:
    x,y=k(a),k(b)
    if x in parts.values() or y in parts.values():
        out.append([name(x),name(y),*identifying(a,b),g,int(a in known)])
save('contexts','left right folio scan panel segment plant left_word right_word ink box aliases boundary both_firm xgap discovery',out)
for lead in ['ram','ramPlus','bull','bullPlus','before081']:
    for end in ['ramEnd','bullEnd','bull','F081']:
        for mask in (False,True):
            rows=[(a,b) for a,b,g in pairs if not mask or a not in known]
            first=parts[lead];last=parts[end]
            bef=Counter(k(a) for a,b in rows if k(b)==last)
            aft=Counter(k(b) for a,b in rows if k(a)==first)
            ok=[a for a,b in rows if k(a)==first and k(b)==last]
            tab.append([lead,end,int(mask),len(rows),sum(aft.values()),len(aft),sum(bef.values()),len(bef),len(ok),len(set(panel(a) for a in ok if panel(a))),j(ok)])
save('combinations','start ending omit_discovery eligible left_with_next following_types right_with_prev preceding_types together plants starts',tab)
for tag in ['ramEnd','bullEnd','bull','F081']:
    for a,b,g in pairs:
        if k(b)!=parts[tag]:continue
        for plus in [0,1]:
            if plus and k(a)[:1]!=(('G1',''),):continue
            for i in labels.get(k(a)[plus:],()):
                exchanges.append([tag,i,plus,int(i in five),*identifying(a,b),g])
save('adjacent','ending caption triangle stipulated folio scan panel segment plant left_word right_word ink box aliases boundary both_firm xgap',exchanges)
gaps=[]
for r in read(H/'poppy/sites.tsv'):
    if r['query']!='before' or r['state']!='match':continue
    g=list(map(int,r['gaps'].split()))
    ww=r['runs'].split()
    links={m[1]:w for w in ww for m in mks[w]}
    cuts=[str(i) for i,(l,h) in enumerate(zip(r['ink'].split(),r['ink'].split()[1:]),1) if links[l]!=links[h]]
    gaps.append([r['folio'],r['scan'],r['ink'],r['box'],r['gaps'],j(cuts),int(g[3]>max(g[:3]+g[4:])),int(k(ww[0])==parts['before081']),int(k(ww[-1])==parts['F081'])])
save('division','folio scan ink box gaps cuts fourth_largest whole_first_four whole_F081',gaps)
assert len(gaps)==17
for n in [1,2]:
    packet=read(H/'review/packet.tsv')
    raw=read(H/f'review/{n}-raw.tsv')
    dec=read(H/f'review/{n}-read.tsv')
    assert all([r['ink'] for r in packet]==[r['ink'] for r in rr] for rr in [raw,dec])
wanted={r['ink'] for r in packet}
ll={z['ink']:z for z in read(D/'locations.tsv') if z['ink'] in wanted}
for z in packet:
    assert z['box']==ll[z['ink']]['box'] and z['scan']==ll[z['ink']]['scan']
save('review/compare','ink box book status reader_A reader_B',[[i,ll[i]['box'],ll[i]['code'],ll[i]['status'],a['reading'],b['reading']] for a,b in zip(read(H/'review/1-read.tsv'),dec) for i in [a['ink']]])

# Compare two adjacent runs, without joining two segments for a match.
from itertools import combinations
def rectangle(p):return list(map(int,box(flatten(p)).split()))
by=defaultdict(list)
for a,b,g in pairs:
    if panel(a) and len(k(a)+k(b))>=7:by[panel(a),k(a),k(b)].append((a,b))
checks=[]; focus=[]
for mode in ['4+3','seven','longer_or_equal','six','five']:
    select={q:ww for q,ww in by.items() if mode=='longer_or_equal' or mode=='seven' and len(q[1]+q[2])==7 or mode=='4+3' and [len(z) for z in q[1:]]==[4,3]}
    if mode in ['six','five']:
        select=defaultdict(list)
        for a,b,g in pairs:
            if panel(a) and len(k(a)+k(b))==dict(six=6,five=5)[mode]:select[panel(a),k(a),k(b)].append((a,b))
    distinct=multi=separate=0
    close=[];loose=[]
    for (f,l,r),spans in select.items():
        for p,q in combinations(spans,2):
            multi+=1
            if seg(p[0])==seg(q[0]):continue
            distinct+=1
            x,y,X,Y=rectangle(p);u,v,U,V=rectangle(q)
            if min(X,U)>max(u,x):continue
            separate+=1
            d=abs(y+Y-v-V)/2
            h=min(Y-y,V-v)
            if d<=h:
                loose.append(f)
                if d<=h/2:close.append(f)
                focus.append([mode,f,len(l),len(r),j(p),j(q),ink(flatten(p)),ink(flatten(q)),j(rectangle(p)),j(rectangle(q)),d,h,int(d<=h/2),int(details(flatten(p))==details(flatten(q))),int(all(firm(a) for a in p+q))])
    checks.append([mode,len(set(f for f,x,y in select)),sum(map(len,select.values())),multi,distinct,separate,len(loose),len(close),j(sorted(set(close)))])
save('height','rule panels spans repeat_pairs diff_segments disjoint_x same_height within_half_height close_panels',checks)
save('aligned','rule panel first_length second_length words1 words2 ink1 ink2 box1 box2 offset height half_or_less same_details firm',focus)

# Allow all internal divisions and same-segment repetitions.
rows=[]; nearby=[]; mixed=[]
for length in range(6,13):
    anycut=defaultdict(list)
    buf=[]; prev=None
    for w in allruns:
        for m in mks[w]:
            page=panels.get((m[0],m[4]))
            sid=(m[0],m[4],segments_by_word[w])
            if sid!=prev or (buf and int(m[14])-int(buf[-1][16])>150):
                buf=[]
            prev=sid
            if not page or m[6]!='form' or m[12]!='0' or m[13]=='?':
                buf=[];continue
            buf=(buf+[m])[-length:]
            if len(buf)<length:continue
            pattern=key(buf)
            anycut[page,pattern].append((sid[-1],buf))
            if pattern==parts['bull']+parts['ramEnd']:
                mixed.append([page,sid[-1],ink(buf),box(buf),j(dict.fromkeys(t[2] for t in buf))])
    multi=dx=0; loose=[]; close=[]
    for (f,l),spans in anycut.items():
        for ((sa,p),(sb,q)) in combinations(spans,2):
            multi+=1
            x,y,X,Y=map(int,box(p).split());u,v,U,V=map(int,box(q).split())
            if min(X,U)>max(u,x):continue
            dx+=1
            d=abs(y+Y-v-V)/2;h=min(Y-y,V-v)
            if d<=h:
                loose.append(f)
                if d<=h/2:close.append(f)
                nearby.append([length,f,sa,sb,ink(p),ink(q),box(p),box(q),d,h,int(d<=h/2),int(details(p)==details(q))])
    rows.append([length,sum(map(len,anycut.values())),multi,dx,len(loose),len(close),j(sorted(set(close)))])
save('uncut','length windows repeat_pairs disjoint_x full_height half_height close_panels',rows)
save('uncut-sites','length panel seg1 seg2 ink1 ink2 box1 box2 offset height half_or_less same_details',nearby)
save('mixed','panel segment ink box runs',mixed)

bands={r['vessel']:r['drawings'].split() for r in read(L.parent/'vessels/vessels.tsv')}
ranked={r['drawing']:r['anchor_run'] for r in read(H.parent/'trace/captions.tsv') if r['anchor_run']}
assert set(ranked)==five
idx={w:i for i,w in enumerate(allruns)}
segments=defaultdict(list)
for w in allruns:
    if mks[w]:segments[(mks[w][0][0],mks[w][0][4],segments_by_word[w])].append(w)
candidates=[];controls=[];both=[]
bandfor={i:next(b for b,dd in bands.items() if i in dd) for i in five}
for i,w in ranked.items():
    line=segments[seg(w)]
    assert k(w)==k(caps[i][0])
    for original in sorted(five):
        b=bandfor[original]; roster=bands[b]; num=same=0
        for t in line:
            if t not in book or t==w:continue
            for other in labels[k(t)]:
                if other not in roster or other in five:continue
                gap=idx[t]-idx[w]; delta=roster.index(other)-roster.index(original)
                num+=1;same+=int(delta==gap)
                candidates.append([i,w,panel(w),b,original,other,t,ink(mks[t]),box(mks[t]),delta,gap,int(delta==gap)])
        controls.append([i,b,original,int(i==original),num,same])
    for s in hits[k(w)]:
        for t in segments[seg(s)]:
            if t!=s and t in book:
                for other in labels[k(t)]:
                    if other in bands[bandfor[i]] and other not in five:
                        both.append([i,other,book[s]['folio'],s,t,idx[t]-idx[s],ink(mks[s]),ink(mks[t]),box(mks[s]),box(mks[t])])
save('offsets','anchor word plant band origin caption companion_word companion_ink companion_box drawing_offset run_offset same',candidates)
save('band-counts','anchor band origin actual matches equal_offset',controls)
save('companions','anchor caption folio anchor_run other_run offset anchor_ink other_ink anchor_box other_box',both)
save('inputs','path sha256',[[p.relative_to(A.parent),hashlib.sha256(p.read_bytes()).hexdigest()] for p in sorted(inputs)])
