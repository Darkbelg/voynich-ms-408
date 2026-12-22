"""Locate indexed visual reviews and prior masked answers in edition 17 order."""
from pathlib import Path
import sys, re, hashlib, csv, itertools
from collections import Counter, defaultdict
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import book, rows, HERE, RESERVE, PARTS, table, write
from evidence.switch14.predict import leaf
ROOT=HERE.parents[2]
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def edition():
    if sha(HERE.parent/'readings.js')=='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121':return book()
    from evidence.carry.previous import pages
    return pages('edition17')
def ids(a):return ' '.join(map(str,a))
def box(a):return ids(f(x.box[j] for x in a) for j,f in enumerate((min,min,max,max)))
ps=edition()
rs=rows(ps)
lookup={(s,k):(r,i) for s,rr in rs.items() for r in rr for i,a in enumerate(r.sites) for k in {a.ink,*(v for m in a.ms if len(m)>6 for v in m[6])}}
def locate(s,i):
    r,j=lookup[int(s),int(i)]
    return r.sites[j]
def span(s,a,b):
    r,j=lookup[int(s),int(a)]
    q,k=lookup[int(s),int(b)]
    assert r is q and j<=k,(s,a,b)
    return r.sites[j:k+1]
old={int(t['first']):t for t in table(HERE/'unused16/rows.tsv')}
packet,notes,review=set(),set(),set()
manifest=list(table(HERE/'unused16/packets.tsv'))
for t in manifest:assert sha(t['path'])==t['sha256']
for s,rr in rs.items():
    for r in rr:
        t=old[r.sites[0].ink]
        assert int(t['row'])==r.n and int(t['scan'])==s and t['box']==box(r.sites)
        packet.update(locate(s,x) for x in t['packet_ids'].split())
assert len(packet)==10550
for name in ['slot16','carry17','carry17/tips']:
    per=defaultdict(set)
    scan_of={}
    for t in table(HERE/name/'observations.tsv'):
        s=t['scan']
        scan_of[t["area"]]=int(s)
        if name.endswith('tips'):
            # Include all the sites supplied to reviewers plus preceding in-group signs.
            per[t['area']].update(locate(s,k) for k in t['inks'].split())
        else:per[t['area']].add(locate(s,t['ink']))
    for f in sorted((HERE/name).glob('*/areas.tsv')):
        items=set()
        for u in table(f):
            for a in per.pop(u['area']):
                r,i=lookup[scan_of[u['area']],a.ink]
                assert str(ROOT/ps[r.s-1]['source'])==u['photo']
                items.add((r,a))
                packet.add(a)
        manifest.append(dict(path=f,sha256=sha(f),sites=len(items),rows=len({r for r,a in items}),scans=ids(sorted({r.s for r,a in items}))))
    assert not per
write(OUT/'packets.tsv',manifest)
assert len(manifest)==270
data=(HERE/'review.tsv').read_bytes().splitlines(keepends=True)[:525]
assert hashlib.sha256(b''.join(data)).hexdigest()=='9803551964731b6f8b659eed11a20c400dc33a365395b6c9e4821ff9ccd6e1f4'
review={locate(t['scan'],t['ink']) for t in itertools.islice(table(HERE/'review.tsv'),524)}
# Freeze the list on first execution to make exclusions stable when this report gets linked.
if not (OUT/'mentions.tsv').exists():
    ink={k[1]:r.sites[i] for k,(r,i) in lookup.items()}
    assert len(ink)==len(lookup)
    mentions=[]
    for f in sorted(HERE.rglob('*.md')):
        if '18' in f.relative_to(HERE).parts[0]:continue
        for line,value in enumerate(f.read_text(errors='replace').splitlines(),1):
            for match in re.finditer(r'(?<!\d)\d{7,9}(?!\d)',value):
                if int(match[0]) in ink:
                    mentions.append(dict(ink=ink[int(match[0])].ink,ref=str(f)+'#L'+str(line)))
    write(OUT/'mentions.tsv',mentions)
mentioned={int(t['ink']) for t in table(OUT/'mentions.tsv')}
for rr in rs.values():
    for r in rr:
        if int(old[r.sites[0].ink]['report_screen']) or any(a.ink in mentioned or a in review for a in r.sites):notes.add(r)
# Extract masks. Separate numerical controls that did not actually conceal a group.
spans=defaultdict(set)
by_site=defaultdict(set)
def add(s,a,b,tag):
    seq=span(s,a,b)
    key=(int(s),seq[0].ink,seq[-1].ink)
    spans[key].add(tag)
    for x in seq:by_site[x].add(tag)
for name in ('hidden/prediction','hidden/new-prediction','carry17/predictions','cloze/predictions'):
    for t in table(HERE/(name+'.tsv')):
        if t.get('task','whole')=='whole':add(t['scan'],t['first'],t['last'],name)
for t in table(HERE/'slot16/answers.tsv'):
    a,b=(t['first'],t['left']) if t['target']=='L' else (t['right'],t['last'])
    add(t['scan'],a,b,'slot16/answers')
for t in table(HERE/'blindrow/cases.tsv'):
    x=t['answer'].split()
    add(t['scan'],x[0],x[-1],'blindrow/cases')
for t in table(HERE/'blindend/sites.tsv'):
    a,b=t['target'].split()[0].split('-')
    add(t['scan'],a,b,'blindend/sites')
for t in table(HERE/'echo/examples.tsv'):
    groups=[u.split('-') for u in t['group_inks'].split()]
    a,b=groups[-1] if t['hidden']=='end' else (groups[1][0],groups[-2][1])
    add(t['scan'],a,b,'echo/examples')
for t in table(HERE/'prefix17/groups.tsv'):
    if int(t['head']):add(t['scan'],t['start'],t['end'],'prefix17/trials')
for name,col in [('cupend/mask','ink'),('cuprestore/masks','ink'),('cloze/restore','ink'),('blindlabel/contrasts','masked')]:
    for t in table(HERE/(name+'.tsv')):
        u=t['inks'].split() if t[col]=='whole' else [t[col]]
        add(t['scan'],u[0],u[-1],name)
for t in table(HERE/'label15/predictions.tsv'):
    ix=t['inks'].split()[-2]
    add(t['scan'],ix,ix,'label15/predictions')
pairs=set()
for t in table(HERE/'flanks/turn-sites.tsv'):
    l,r=t['first'].split(),t['second'].split()
    pairs.add((int(t['scan']),int(l[0]),int(l[-1]),int(r[0]),int(r[-1])))
write(OUT/'masks.tsv',[dict(scan=s,first=a,last=b,sources=ids(sorted(v))) for (s,a,b),v in sorted(spans.items())])
print(len(packet),len(mentioned),len(review),len(spans),len(by_site),len(pairs))
def overlaps(a,b):
    return a[0]<b[2] and a[1]<b[3] and a[2]>b[0] and a[3]>b[1]
def flags(seq):
    return dict(packet=sum(x in packet for x in seq),review=sum(x in review for x in seq),
        direct=sum(x.ink in mentioned for x in seq),mask=sum(x in by_site for x in seq),
        buffer=sum(x in buffered for x in seq))
buffered=set()
rowdata={}
sites=[]
scanlist=[]
sources={int(t['scan']):t for t in table(HERE/'unused16/scans.tsv')}
for s,rr in rs.items():
    pf=sources[s]
    assert Path(pf['local']).is_file()
    assert pf['yale']==ps[s-1]['yale']
    group=[a for r in rr for a in r.sites]
    windows=[(a.box[0]-340,a.box[1]-110,a.box[2]+340,a.box[3]+110) for a in group if a in packet]
    buffered.update(x for x in group if any(overlaps(x.box,b) for b in windows))
    touches=[any(a in packet for a in r.sites) for r in rr]
    for j,r in enumerate(rr):
        hits=flags(r.sites)
        info=dict(scan=s,row=r.n,kind=r.kind,first=r.sites[0].ink,last=r.sites[-1].ink,length=len(r.sites),
            narrative=int(r in notes),adjacent=int(any(touches[k] for k in (j-1,j+1) if 0<=k<len(rr))),
            crop=old[r.sites[0].ink]['crop'])
        assert not int(old[r.sites[0].ink]['buffer']) or hits['buffer']
        rowdata[r]=dict(info,**hits)
        for a in r.sites:
            sites.append(dict(scan=s,ink=a.ink,row=r.n,narrative=info['narrative'],**flags([a])))
    scanlist.append(dict(scan=s,folio=pf['folio'],leaf=leaf(s),rows=len(rr),sites=len(group),packet_rows=sum(touches),
        **flags(group),**{k:pf[k] for k in ('local','yale','institution','retrieved','sha256')}))
write(OUT/'sites.tsv',sites)
write(OUT/'rows.tsv',list(rowdata.values()))
write(OUT/'scans.tsv',scanlist)
print('zero packet',[(t['scan'],t['folio']) for t in scanlist if not t['packet']])
print('visual',sum(int(bool(t['packet'])) for t in rowdata.values()))
# Re-extract starts without relying on the parent tables.
def clean(r,p):return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
def candidates(mode):
    for s,rr in rs.items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        grade=lambda x: p['evidence'][x.idx][0]
        for j,r in enumerate(rr):
            if not clean(r,p):continue
            for i,a in enumerate(r.sites):
                if i:
                    left=r.sites[i-1]
                    if left.seg==a.seg:continue
                    role='join'
                elif r.n==1:role='page';left=None
                elif j and clean(rr[j-1],p) and rr[j-1].next is r:
                    left=rr[j-1].sites[-1]
                    role='stop' if grade(left)=='stop' else 'turn'
                else:continue
                if left and not left.codes:continue
                u=[a]
                ends=[]
                for b in r.sites[i+1:]:
                    if b.seg!=a.seg:break
                    g=b.box[0]-u[-1].box[2]
                    if not -25<=g<=150:break
                    if grade(u[-1])=='space' if mode=='book' else g>=15:
                        if len(u)-(ends or [0])[-1]>7:break
                        ends.append(len(u))
                        if len(ends)==2:break
                    u.append(b)
                if len(ends)!=2 or not b.codes or not all(z.codes for z in u):continue
                k=ends[0]
                x,y,v,w=(u[n].ink for n in (0,k-1,k,-1))
                rd=rowdata[r]
                exact1=int((s,x,y) in spans)
                exact2=int((s,v,w) in spans)
                exactboth=int((s,x,w) in spans)
                earlier=int((s,x,y,v,w) in pairs)
                seen=flags(u)
                rowclear=int(not any(int(rd[l]) for l in ['buffer','packet','adjacent','crop','narrative']))
                localclear=int(not (seen['buffer'] or seen['review'] or seen['direct'] or seen['packet']))
                extent=flags(([left] if left else [])+u+[b])
                stricter=min(k,len(u)-k)>=2
                level=(0 if rowclear and not seen['mask'] and not earlier else
                       1 if localclear and not seen['mask'] and not earlier else
                       2 if rowclear and not (exactboth or earlier or exact1 or exact2) else
                       3 if localclear and not (exactboth or earlier or exact1 or exact2) else
                       4 if rowclear else 5 if localclear else 6)
                yield dict(mode=mode,scan=s,folio=p['label'],row=r.n,seg=a.seg,role=role,before=grade(left) if left else '',
                    prev=left.ink if left else '',first=x,cut=y,second=v,last=w,after=b.ink,n=k,m=len(u)-k,
                    strict=int(stricter),box=box(u),**seen,flanks=extent['buffer']-seen['buffer'],
                    **{'row_'+name:rd[name] for name in ['packet','review','narrative','buffer','adjacent','mask','crop']},
                    exact1=exact1,exact2=exact2,exactboth=exactboth,compared=earlier,rowclear=rowclear,localclear=localclear,
                    level=level,leaf=leaf(s),scan_packet=sum(bool(rowdata[t]['packet']) for t in rr),
                    inks=ids(a.ink for a in u),local=ROOT/p['source'],yale=p['yale'])
cases=[]
for mode in ('book','px'):
    z=list(candidates(mode))
    q=[(t['scan'],t['first'],t['cut'],t['last'],t['role']) for t in z if t['role']!='page']
    fn=HERE/('restart18/'+mode+'.tsv')
    if fn.exists():
        ref=[(int(t['scan']),int(t['first']),int(t['cut']),int(t['last']),t['role']) for t in table(fn) if t['role']!='other' and t['left']]
        assert q==ref
    for role in ['stop','turn','join','page']:
        lst=[t for t in z if t['role']==role]
        print(mode,role,len(lst),Counter(t['level'] for t in lst))
    cases.extend(z)
def ordering(t):
    return (t['mode'],t['role'],1-t['strict'],t['level'],t['flanks'],t['mask']/(t['m']+t['n']),
        t['row_mask'],t['scan_packet'],t['scan'],t['row'],t['first'])
cases.sort(key=ordering)
write(OUT/'pairs.tsv',cases)
summary=[]
for (mode,role,strict),g in itertools.groupby(cases,lambda t:(t['mode'],t['role'],t['strict'])):
    z=list(g)
    summary.append(dict(mode=mode,role=role,strict=strict,n=len(z),
        **{l:sum(bool(t[l]) for t in z) for l in ['packet','buffer','mask','exact1','exact2','exactboth','compared','rowclear','localclear']},
        no_exact=sum(not any(t[l] for l in ('exact1','exact2','exactboth','compared')) for t in z),
        **{'level'+str(k):sum(t['level']==k for t in z) for k in range(7)}))
write(OUT/'summary.tsv',summary)
# Additional known encounters, separate from explicit answer ranges.
focus=[t for t in cases if t['level'] in {0,1,2,3}]
target={i for t in focus for i in map(int,t['inks'].split())}
earlier=defaultdict(set)
for f in [*(ROOT/'analysis/parallel/review').rglob('locations.tsv'),ROOT/'analysis/parallel/review/decisions.tsv',
        *(ROOT/f'analysis/dictionary/10-review/visual/{k}/catalogue.tsv' for k in ('g3','g7'))]:
    for j,t in enumerate(table(f),2):
        if 'ink' in t and t['ink'].isdigit() and int(t['ink']) in target:
            earlier[int(t['ink'])].add(str(f)+'#L'+str(j))
for folder,name,col in [('succession','raw','ink'),('progression','candidates','ink'),('close14','sixes','target'),('cupnumber','predictions','first')]:
    f=HERE/f'{folder}/{name}.tsv'
    for j,t in enumerate(table(f),2):
        if int(t[col]) in target:earlier[int(t[col])].add(str(f)+'#L'+str(j))
for f in (ROOT/'analysis').rglob('*.md'):
    if set(f.parts)&{'reading-book','archive','sources','originals'}:continue
    for j,line in enumerate(f.read_text(errors='replace').splitlines(),1):
        for m in re.finditer(r'(?<!\d)\d{7,9}(?!\d)',line):
            i=int(m[0])
            if i in target:earlier[i].add(str(f)+'#L'+str(j))
write(OUT/'other.tsv',[dict(ink=i,ref=ref) for i in sorted(earlier) for ref in sorted(earlier[i])])
subset=[]
for t in focus:
    cur={int(i) for i in t['inks'].split()}
    subset.append(dict(mode=t['mode'],scan=t['scan'],row=t['row'],first=t['first'],last=t['last'],role=t['role'],
        level=t['level'],strict=t['strict'],matching_other_rule=int(any(j['mode']!=t['mode'] and all(j[k]==t[k] for k in ('first','cut','last')) for j in focus)),
        other_locations=ids(sorted(cur&earlier.keys())),g13=ids(sorted(i for i in cur if locate(t['scan'],i).codes[:1]==(57,) and len(locate(t['scan'],i).codes)>=3))))
write(OUT/'selected.tsv',subset)
for s in {t['scan'] for t in subset}:
    src=sources[s]
    with Path(src['local']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==src['sha256']
