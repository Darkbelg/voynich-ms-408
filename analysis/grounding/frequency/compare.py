"""Recompute the complete comparison with python3 compare.py --refresh."""
from inventory import *
import json, math,hashlib
S=sections[:2];P=['plant'];O=sections[3:]
use=[r for r in words if r['use']]
signcode={m[5]:m[3] for ms in marks.values() for m in ms if m[6]=='0'}
def codes(k):return ' '.join(signcode[c] for c in k)
def lists(r):
    return [r['n'],r['p'],r['s'],r['w'],int(marks[r['w']][0][2]),r['box'],int(r['rotation']),r['before'],r['after'],r['site'],sections.index(r['sec'])]
def sections_count(rr):return {s:sum(r['sec']==s for r in rr) for s in sections}
def count(rr,ss):return sum(r['sec'] in ss for r in rr)
def subset(k,ss):return [r for r in by.get(k,[]) if r['sec'] in ss]
def keys(ss):return {r['signs'] for r in use if r['sec'] in ss}
q=keys(S);p=keys(P);o=keys(O)
maxlen=max(map(len,q))
print('whole',len(use),'plant',len(p),'elsewhere',sum(r['sec'] in O for r in use),'all',len(q),'shared',len(q&p),'only',len(q&p-o))
# Allow a possible boundary to vanish, without removing any clear boundary.
connected=defaultdict(list);embedded=defaultdict(list)
for i,r in enumerate(words):
    if not r['use']:continue
    k=r['signs']
    for n in range(1,len(k)):
        for j in range(len(k)-n+1):
            t=k[j:j+n]
            if t in q:embedded[t].append((r,j))
    a=[r]
    for j in range(i+1,min(i+maxlen,len(words))):
        b=words[j]
        if not b['use'] or (r['n'],r['s'],r['p'])!=(b['n'],b['s'],b['p']) or not (a[-1]['after'].startswith('possible') and b['before'].startswith('possible')): break
        a.append(b)
        k+=b['signs']
        if len(k)>maxlen:break
        if k in q:connected[k].append(a.copy())
ordered=sorted(q,key=lambda k:(k not in p,k in o,-count(by[k],S),-count(by[k],P),k))
summary=[];pos=[];alt=[];data=[]
for i,k in enumerate(ordered,1):
    rr=by[k];a=subset(k,S);b=subset(k,P);c=subset(k,O)
    j=connected[k];e=embedded[k]
    row=dict(id=i,signs=k,codes=codes(k),**sections_count(rr),sky_and_zodiac=len(a),elsewhere=len(c),
        sky_panels=len({r['p'] for r in a}),plant_panels=len({r['p'] for r in b}),other_panels=len({r['p'] for r in c}),
        sky_firm=sum(r['firm'] for r in a),plant_firm=sum(r['firm'] for r in b),elsewhere_firm=sum(r['firm'] for r in c),
        f68r_star_runs=sum(r['site']=='star' for r in a),figure_runs=sum(r['site']=='figure' for r in a),
        band_runs=sum(r['site'].startswith('band') for r in a),
        plant_joined_extra=count([v[0] for v in j],P),elsewhere_joined_extra=count([v[0] for v in j],O),
        plant_embedded_extra=count([v for v,u in e],P),elsewhere_embedded_extra=count([v for v,u in e],O))
    summary.append(row)
    data.append([k,codes(k),[lists(r) for r in a+b+c],row['elsewhere_joined_extra'],row['elsewhere_embedded_extra']])
    for r in rr:pos.append((i,r))
    if b and not c:
        for v in j:
            alt.append(dict(id=i,signs=k,mode='joined',section=v[0]['sec'],panel=v[0]['p'],runs=' '.join(str(r['w']) for r in v),context=' '.join(r['signs'] for r in v),offset=0))
        for v,u in e:
            alt.append(dict(id=i,signs=k,mode='embedded',section=v['sec'],panel=v['p'],runs=v['w'],context=v['signs'],offset=u))
def loc(r):
    ms=marks[r['w']]
    return dict(section=r['sec'],scan=r['n'],panel=r['p'],segment=r['s'],site=r['site'],run=r['w'],signs=r['signs'],codes=codes(r['signs']),before=r['before'],after=r['after'],box=r['box'],ccw=r['rotation'],ink=' '.join(dict.fromkeys(m[2] for m in ms)),variants=' '.join(m[4] or '-' for m in ms),projected=''.join(m[5] for m in ms),reason=r['reason'])
save('groups.tsv',summary)
save('locations.tsv',[dict(id=i,**loc(r)) for i,r in pos])
save('sky-register.tsv',[loc(r) for r in words if r['sec'] in S])
save('other-divisions.tsv',alt)
(root/'data.js').write_text('const forms='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')
print('possible extras',len([z for z in summary if z['plant'] and not z['elsewhere'] and z['elsewhere_joined_extra']]),'embedded',len([z for z in summary if z['plant'] and not z['elsewhere'] and z['elsewhere_embedded_extra']]))
print('all sites',len(pos))
# Count contiguous windows within runs, with a second pass including known pieces of partial readings.
def windows(rr,n):
    out=defaultdict(Counter)
    for r in rr:
        k=r['signs']
        for j in range(len(k)-n+1):
            t=k[j:j+n]
            if '?' not in t:out[t][r['sec']]+=1
    return out
unflagged=[r for r in words if r['reason'] in ('','unresolved or tentative')]
parts=[]
for n in range(1,maxlen+1):
    good=windows(use,n);more=windows(unflagged,n)
    for k in sorted(more,key=lambda k:(-sum(more[k][s] for s in S),k)):
        if not sum(more[k][s] for s in S):continue
        parts.append(dict(length=n,signs=k,codes=codes(k),**{s:good[k][s] for s in sections},**{'incl_partial_'+s:more[k][s] for s in sections}))
save('sequences.tsv',parts)
print('individuals',[(z['codes'],z['plant'],z['incl_partial_plant']) for z in parts if z['length']==1])
pages=[]
for n,panelname in sorted(set((r['n'],r['p']) for r in words if r['sec'] in S+P)):
    rr=[r for r in words if r['n']==n and r['p']==panelname]
    a=[r['signs'] for r in rr if r['use']]
    y=set(a)&(q if rr[0]['sec']=='plant' else p)
    pages.append(dict(section=rr[0]['sec'],scan=n,panel=panelname,indexed=len(rr),complete=len(a),distinct=len(set(a)),shared=len(y),shared_absent_elsewhere=len(y-o),matched_runs=sum(t in y for t in a),matches=' '.join(map(str,sorted(ordered.index(k)+1 for k in y)))))
save('pages.tsv',pages)
sites=[]
for kind,tag,rr in candidates():
    match=len(rr)==1 and rr[0]['use']
    t=' '.join(r['signs'] for r in rr)
    sites.append(dict(kind=kind,tag=tag,panel=rr[0]['p'] if rr else 'f72r2',runs=' '.join(str(r['w']) for r in rr),signs=t,
        status='missing' if not rr else 'unresolved' if not all(r['use'] for r in rr) else 'single' if match else 'divided',
        plant=len(subset(t,P)) if match else '',elsewhere=len(subset(t,O)) if match else '',
        plant_joining_site=len(subset(t.replace(' ',''),P)) if len(rr)>1 and all(r['use'] for r in rr) else ''))
save('captions.tsv',sites)
for kind in ['star','figure']:
    z=[r for r in sites if r['kind']==kind]
    a=[r for r in z if r['status']=='single']
    print(kind,Counter(r['status'] for r in z),len(set(r['signs'] for r in a)),sum(bool(r['plant']) for r in a),sum(bool(r['plant']) and not r['elsewhere'] for r in a),sum(bool(r['plant_joining_site']) for r in z))
# Expected distinct matches when each comparison section supplies the same number
# of runs in every length bin, sampling without replacement from that section.
lens={sec:Counter(len(r['signs']) for r in use if r['sec']==sec) for sec in sections}
def expected(s,t,forms):
    value=0
    for k in sorted(forms):
        n=lens[s][len(k)];m=min(n,lens[t][len(k)])
        c=len(subset(k,[s]))
        if m and c:
            value+=1-(0 if n-c<m else math.prod((n-m-i)/(n-i) for i in range(c)))
    return round(value,2)
tests=[]
for source,forms in [('both',q),('sky',keys(['sky'])),('zodiac',keys(['zodiac'])),('star',{r['signs'] for r in sites if r['kind']=='star' and r['status']=='single'}),('figure',{r['signs'] for r in sites if r['kind']=='figure' and r['status']=='single'}),('band',{r['signs'] for r in use if r['site'].startswith('band')})]:
    for s in O:
        n=sum((lens[s]&lens['plant']).values())
        tests.append(dict(source=source,distinct=len(forms),comparison=s,all_plant=len(forms&p),all_comparison=len(forms&keys([s])),matched_draw_per_side=n,plant_expected=expected('plant',s,forms),comparison_expected=expected(s,'plant',forms)))
save('controls.tsv',tests)
for z in tests:
    if z['source']=='both' or z['comparison']=='final':print(z)
print('repeated on firm sides',[(z['id'],z['signs']) for z in summary if z['sky_firm']>=2 and z['plant_firm']>=2 and not z['elsewhere']])
print('firm across other filters',sum(bool(z['sky_firm']*z['plant_firm']) and not z['elsewhere'] and not z['elsewhere_joined_extra'] and not z['elsewhere_embedded_extra'] for z in summary))
print('projection sha256',hashlib.sha256((root/'projection.tmp').read_bytes()).hexdigest())
# Keep the more permissive locations for the 83 candidates accessible in the viewer.
extra=defaultdict(list)
for z in alt:
    rows=[index[int(n)] for n in str(z['runs']).split()]
    loc0=lists(rows[0])
    boxes=[list(map(int,r['box'].split())) for r in rows]
    loc0[5]=' '.join(str(f(b)) for f,b in zip([min,min,max,max],zip(*boxes)))
    loc0[8]=rows[-1]['after']
    extra[z['id']].append([loc0,z['mode'],z['context']])
sources={r['order']:[r['file'],r['yale_original_url']] for r in read('../sources.tsv')}
with open(root/'data.js','a') as f:
    for name,obj in [('alternatives',extra),('sources',sources)]:
        f.write('const '+name+'='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n')
# Keep the old marginal records that the visual book separates, without
# silently folding them into the main writing or mixing symbol systems.
aside=[]
for r in read('../../dictionary/10-review/visual/symbols/words.tsv'):
    if 121<=int(r['scan'])<=134 and int(r['word']) not in marks:
        assert int(r['segment'])>=900
        aside.append(r)
save('edge-register.tsv',aside)
save('annotations.tsv',[r for r in read('../../parallel/review/scope/locations.tsv') if 121<=int(r['scan'])<=134])
save('book-counts.tsv',[dict(rank=i,signs=k,codes=codes(k),total=len(by[k]),scans=len({r['n'] for r in by[k]}),
    firm=sum(r['firm'] for r in by[k]),clear=sum(r['before']==r['after']=='clear' for r in by[k]),**sections_count(by[k]))
    for i,k in enumerate(sorted(by,key=lambda k:(-len(by[k]),k)),1)])
# Give even partial runs a lookup for each uninterrupted known stretch.
lookup={r['signs']:r for r in parts}
pieces=[]
for r in words:
    if r['sec'] not in S:continue
    for part in filter(None,r['signs'].split('?')):
        z=lookup.get(part)
        v=dict(run=r['w'],panel=r['p'],signs=r['signs'],portion=part,reason=r['reason'])
        if not z:
            rr=windows(use,len(part))[part]
            z={s:rr[s] for s in sections}
        pieces.append(dict(**v,**{s:z[s] for s in sections}))
save('known-stretches.tsv',pieces)
