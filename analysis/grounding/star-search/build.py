"""Publish the offline comparison and derived tables. No book annotations are changed."""
from corpus import *
from search import build_groups,basecode,oldread,openink,consider
from itertools import product
D=build_groups()
q={r['site']:r for r in read('sources.tsv')}
assert D.keys()==q.keys() and all(q[t]['signs']==sig(ws) for t,ws in D.items())
P={int(r['run']):r for r in read('places.tsv')}
modes=['exact','same divisions','source joined','one gap','source gap','possible space','clear space','inside','lookalike','wider gap','two gaps']
peers={}
for batch in 'abcd':
    def review(i):return {r['ink']:r for r in read(f'ink-{batch}/{i}-read.tsv')}
    a,b=review(1),review(2)
    raw=list(read(f'ink-{batch}/private.tsv'))
    assert set(a)==set(b)=={r['ink'] for r in raw}
    for r in raw:
        i=r['ink']; w=int(r['run'])
        assert i in ink(w).split() and i not in peers
        old=oldread.get(i,{})
        peers[i]=dict(batch=batch,role=r['role'],ink=i,run=w,panel=index[w]['p'],current=r['prior'],earlier1=old.get('reader1',''),earlier2=old.get('reader2',''),new1=a[i]['reading'],new2=b[i]['reading'],condition=openink.get(i,{}).get('condition',''),notes1=a[i]['note'],notes2=b[i]['note'])
save('readings.tsv',list(peers.values()))
print('controls',Counter(sum(basecode(r['new'+str(j)])==r['current'] for j in (1,2)) for r in peers.values() if r['role']=='control'))
hits=defaultdict(list)
for z in read('matches.tsv'):hits[z['site']].append(z)
def support(z):
    if not z['gap_ink']:return ''
    vals=[]
    for i,c in zip(z['gap_ink'].split(),z['detail'].split('+'),strict=True):
        if i not in peers:return ''
        vals.append(sum(basecode(peers[i]['new'+str(j)])==codes(c).replace(' ','+') for j in (1,2)))
    return min(vals)
total=[]
counts=defaultdict(Counter)
S=[t for t in sites if t.startswith('S') and q[t]['status']=='single']
print('single labels',len(S),len({sig(D[t]) for t in S}))
lead=[];out={};searchsites=defaultdict(list)
for t,ws in D.items():
    relevant=[z for z in hits[t] if z['different_scan']=='1']
    strict=[z for z in relevant if z['mode'] in modes[:2]]
    whole=[z for z in relevant if z['mode'] in modes[:3]]
    panels_here={z['panel'] for z in whole}
    total.append(dict(**q[t],**{m.replace(' ','_'):len({z['runs'] for z in relevant if z['mode']==m}) for m in modes},
        whole_panels=' '.join(sorted(panels_here)),firm_whole=sum(int(z['firm']) for z in whole),**{s:len({z['runs'] for z in whole if z['section']==s}) for s in sections}))
    if t in sites:
        if q[t]['status'] in ['single','divided']:
            for key,condition in [('any',True),('strict',strict),('whole',whole),('firm',any(int(z['firm']) for z in whole)),('gap',any(z['mode']=='one gap' for z in relevant)),('gap_only',not whole and any(z['mode']=='one gap' for z in relevant))]:
                if condition:counts[q[t]['kind']][key]+=1
        for z in relevant:
            if z['mode'] not in ['one gap','source gap'] or len(z['detail'])!=1:continue
            lead.append(dict(site=t,existing_elsewhere=int(bool(whole)),new_panel=int(z['panel'] not in panels_here),ink=z['gap_ink'],panel=z['panel'],mode=z['mode'],required=codes(z['detail']),old=z['prior_votes'],fresh=support(z),runs=z['runs'],source=z['source'],target=z['target']))
    out[t]=[q[t]['kind'],q[t]['subject'],ws,[[modes.index(z['mode']),z['runs'],z['detail'],z['prior_votes'],z['gap_ink'],support(z)] for z in hits[t]]]
    for w in ws:searchsites[w].append(t)
save('summary.tsv',total);save('shortlist.tsv',lead)
print('totals',dict(counts))
for key in ('exact','plant','final'):
    labels=[z['signs'] for z in total if z['site'] in S and z[key]]
    print(key,len(labels),len(set(labels)))
pri=[z for z in lead if z['site'].startswith('S') and z['mode']=='one gap']
print('single gap',len(pri),len({z['ink'] for z in pri}),len({(z['source'],z['ink']) for z in pri}))
for z in lead:
    if z['fresh']!='' and (z['old']=='2' or z['existing_elsewhere']==0 and z['mode']=='one gap'):
        print(*(z[k] for k in ('site','ink','panel','required','old','fresh','new_panel')))
print(Counter((z['old'],z['fresh'],z['new_panel']) for z in pri))
print('zodiac',Counter(q[t]['status'] for t in sites if t.startswith('Z')))
print('single gap all',len(lead),len({z['ink'] for z in lead}))
# Frequencies of individual components in eligible runs. A visible neighbour of ? counts.
starws={w for ws in sites.values() for w in ws}
starchars=Counter(c for w in starws for c in index[w]['k'] if c!='?')
allchars=defaultdict(Counter); refs=defaultdict(dict)
for r in words:
    if r['skip']:continue
    for m in marks[r['w']]:
        c=m[5]
        if m[6]=='1' or c not in starchars:continue
        k=(r['n'],r['p'],r['sec']);allchars[c][k]+=1
        refs[c].setdefault(k,(r['w'],m[2]))
signrows=[];details=[];signinfo={}
for c,n in starchars.most_common():
    freq=allchars[c]
    signrows.append(dict(sign=c,group=symbols[c],at_sites=n,sites=sum(c in sig(ws) for ws in sites.values()),total=sum(freq.values()),scans=len({k[0] for k in freq}),panels=len(freq),**{s:sum(v for k,v in freq.items() if k[2]==s) for s in sections}))
    signinfo[c]=[]
    for k,j in sorted(freq.items()):
        w,i=refs[c][k]
        details.append(dict(sign=c,group=symbols[c],scan=k[0],panel=k[1],section=k[2],count=j,example_ink=i,run=w,box=index[w]['box']))
        signinfo[c].append([k[0],k[1],k[2],j,i])
save('signs.tsv',signrows);save('sign-pages.tsv',details)
print('signs',len(signrows),min(z['panels'] for z in signrows),len(details))
# Keep a register of every excluded location. Look for an otherwise missed complete repeat.
aside=[]
for w,ms in marks.items():
    if w in index and not index[w]['skip']:continue
    k=sequence(ms)
    matches=[t for t,ws in sites.items() if ws and '?' not in sig(ws) and (k==sig(ws).replace(' ','') or ('?' in k and (1,) in consider(k,sig(ws).replace(' ',''))))]
    aside.append(dict(scan=ms[0][0],run=w,ink=ink(w),signs=k,reason=index[w]['reason'] if w in index else 'no run in words.tsv',possible=' '.join(matches)))
save('aside.tsv',aside)
print('aside',len(aside),sum('?' in z['signs'] for z in aside),sum(bool(z['possible']) for z in aside))
# Check all four inner and outer runs in both orders, then search within each other segment.
pairs=defaultdict(list)
for (n,s),ws in segments.items():
    if n==124:continue
    for a,b in zip(ws,ws[1:]):
        if index[a]['use'] and index[b]['use'] and index[a]['p']==index[b]['p']:pairs[sig([a,b])].append(str(a)+' '+str(b))
test=[]
for t,u,rev in product([t for t in sites if t.startswith('V')],[t for t in sites if t.startswith('V')],[False,True]):
    v=[sites[t][0],sites[u][1]]
    if rev:v.reverse()
    rs=pairs[sig(v)]
    test.append(dict(inner=t,outer=u,direction='inward' if rev else 'outward',signs=sig(v),count=len(rs),runs=' | '.join(rs)))
save('pairs.tsv',test);print('pair hits',[z for z in test if z['count']])
imgs={int(r['order']):[r['file'],r['yale_original_url']] for r in read('../sources.tsv')}
pack={w:[r['panel'],int(r['scan']),r['section'],r['signs'],r['ink'],r['box'],int(r['ccw']),r['before'],r['after']] for w,r in P.items()}
with (root/'data.js').open('w') as f:
    for key,value in dict(catalog=out,places=pack,modes=modes,originals=imgs,legend=symbols,components=signinfo,readings={i:[r['new1'],r['new2'],r['condition']] for i,r in peers.items()}).items():
        f.write('const '+key+'='+json.dumps(value,separators=(',',':'),ensure_ascii=False)+'\n')
# Count missing material per panel so a zero for one sign can be interpreted.
panellist={}
for r in words:
    if r['skip']:continue
    a=panellist.setdefault(r['p'],[r['n'],0,0,''])
    assert a[0]==r['n']
    a[1]+=1;a[2]+=r['k'].count('?')
    if '?' in r['k'] and not a[3]:a[3]=next(m[2] for m in marks[r['w']] if m[6]=='1' or m[5]=='?')
save('coverage.tsv',[dict(panel=p,scan=a[0],runs=a[1],gaps=a[2],first_gap=a[3]) for p,a in panellist.items()])
from history import sequence_file,find
oldfile=root/'../frequency/projection.tmp'
edits=defaultdict(list)
if oldfile.exists():
    a,x=find(sequence_file(oldfile));b,y=find(sequence_file(root/'book.tsv.tmp'))
    for t in x:
        for w in sorted(x[t]^y[t]):
            category='added' if w in y[t] else 'removed'
            edits[t].append([category,index[w]['p'],w,index[w]['n'],marks[w][0][2]])
with (root/'data.js').open('a') as f:
    for key,value in dict(coverage=panellist,edits=edits).items():
        f.write('const '+key+'='+json.dumps(value,separators=(',',':'),ensure_ascii=False)+'\n')
if (root/'absences.tsv').exists():
    clues={z['group']+' '+z['panel']:z['earlier_agreement'] for z in read('absences.tsv') if z['earlier_agreement']}
    with (root/'data.js').open('a') as f:f.write('const clues='+json.dumps(clues)+'\n')
