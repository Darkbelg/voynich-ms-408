"""Use current visual book in physical reading rows, retaining G13 as one position."""
import csv, sys, itertools as it, hashlib
from collections import Counter,defaultdict
from pathlib import Path
from math import comb
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from corpus import pages,plants,herbal,seq,addr,boxes,ROOT,rows,VIS,units
for tag in ('design','extension'):
    assert hashlib.sha256((here/(tag+'.md')).read_bytes()).hexdigest()==(here/(tag+'.sha256')).read_text().split()[0]
def save(filename,table):
    with (here/(filename+'.tsv')).open('w',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=table[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(table)
def codes(u):return seq(u,False)
def show(items):return ' '.join(map(str,items))
def valid(u,include=False):
    return bool(u) and all(m.base!='?' and (include or not m.tentative) for m in u)
def contains(u,q):
    return any(u[i:i+len(q)]==q for i in range(len(u)-len(q)+1))
p=pages()
d=plants()
h=herbal(p,d)
images={int(r['order']):r for r in rows(ROOT/'index.csv')}
# The same physical text field may cover two H numbers.
shared=defaultdict(list)
herbs=defaultdict(set)
for k,ll in h.items():
    field=tuple((m.scan,m.ink,m.part) for l in ll for m in l)
    assert field
    shared[field].append(k)
    for l in ll:
        for m in l: herbs[m.word].add(k)
panels={'/'.join(keys): h[keys[0]] for keys in shared.values()}
keys={k:g for g in panels for k in g.split('/')}
tc={'cold':{1,3,7,8,23,25,30,45,48},'hot':{2,4,11,12,16,21,36,41,44,46,47,49,50,52}}
classes={tag:{i:{g for g in panels if '/' not in g and d[g].get('plant')==i}
               for i in members} for tag,members in tc.items()}
labels={r['id']:r for r in rows(here.parent/'labels/register.tsv') if r['status']=='clear' and r['codes'] and not r['open']}
label_word={int(w):k for k,r in labels.items() for w in r['words'].split()}
print('Physical panels',len(panels),'Clear labels',len(labels))
lines=[l for ll in p.values() for l in ll if l]
whole={u[0].word:u for u in units(lines) if u}
assert len(whole)==sum(1 for u in units(lines) if u)
# Preserve original details for each inspected location.
index={r['word']:r for r in rows(VIS/'words.tsv')}
metadata={(int(r['ink']),int(r['part'] or 0)):r for r in rows(VIS/'locations.tsv') if r['scan'] in ('31','50','123','160','162','199','202')}
targets={16230501:'F036',16204206:'same-panel',16204207:'echo',12302601:'star',19903405:'late-a',20202302:'late-b',20202906:'late-c',16000701:'daisy-a',16000702:'daisy-b',16011002:'yarrow',16000104:'parallel+2',16000602:'parallel-1',16010802:'parallel-3',3100102:'hemp',5000106:'plantain',20202903:'late-c-3'}
targetkeys={'F036','same-panel','star','late-a','late-b','late-c'}
def where(u):
    m=u[0]
    scan=m.scan
    im=images[scan]
    hint='f89r2' if scan==162 and u[0].box[0]>5320 else im['yale_label']
    return dict(scan=scan,folio=hint,kind=m.kind,line=m.line,segment=show(dict.fromkeys(x.seg for x in u)),
                words=show(dict.fromkeys(x.word for x in u)),ink=addr(u),box=boxes(u),
                base=show(codes(u)),variants=show(seq(u)),
                tentative=show(m.ink for m in u if m.tentative),aliases=' '.join(str(m.aliases) for m in u if m.aliases),
                intervals=show(b.box[0]-a.box[2] for a,b in zip(u,u[1:])),
                herbal=show(sorted(herbs.get(m.word,()))),clear_caption=label_word.get(m.word,''),
                local=im['file'],yale=im['yale_original_url'])
trace=[]
for word,tag in targets.items():
    u=whole[word]
    for m in u:
        loc=metadata[m.ink,m.part]
        assert m.base==loc['code']
        trace.append(dict(target=tag,**loc,before=index[str(word)]['before'],after=index[str(word)]['after'],
                          local=images[m.scan]['file'],yale=images[m.scan]['yale_original_url']))
save('ink',trace)
q=codes(whole[16230501])
core=q[1:-1]
assert q==codes(whole[16204206]) and core==codes(whole[16204207])[1:-1]
assert q==tuple(labels['F036']['codes'].split())
frags={'six':q,'first5':q[:5],'last5':q[-5:],'middle4':core}
# Record all four windows in physical rows including tentative leads.
windows=[]
for l in lines:
    c=codes(l)
    for tag,a in frags.items():
        n=len(a)
        for i in range(len(l)-n+1):
            if c[i:i+n]!=a:continue
            u=l[i:i+n]
            inside=u[0].word==u[-1].word
            windows.append(dict(query=tag,unit='whole' if inside and u[0].before and u[-1].after else 'within' if inside else 'cross',
                                **where(u)))
save('windows',windows)
assert set(int(t['ink'].split()[0]) for t in windows if t['query']=='six')=={162305001,162042023,123026001,199034022,202023007,202029026}
# Index whole-run neighbours, also showing the three late runs and the star separately.
context=[]
lookups={}
pos={}
for l in lines:
    groups=list(units([l]))
    for j,u in enumerate(groups):
        k=targets.get(u[0].word,'')
        if k not in targetkeys:continue
        pos[k]=j
        for offset in range(-3,4):
            if not (0<=j+offset<len(groups)):continue
            v=groups[j+offset]
            use=offset!=0 and len(v)>=4 and valid(v) and not contains(codes(v),core)
            name=f'{k}.{offset:+}'
            context.append(dict(origin=k,offset=offset,eligible=int(use),**where(v)))
            if use:lookups[name]=codes(v)
save('contexts',context)
sets={k:set() for k in lookups}
neighbour_hits=[]
for g,ll in panels.items():
    for u in units(ll):
        if not valid(u):continue
        c=codes(u)
        for key,a in lookups.items():
            if c==a:
                sets[key].add(g)
                neighbour_hits.append(dict(query=key,**where(u)))
save('neighbour_hits',neighbour_hits)
def fish(a,b,c,d):
    den=comb(a+b+c+d,a+b)
    counts=[comb(a+c,k)*comb(b+d,a+b-k) for k in range(min(a+c,a+b)+1) if 0<=a+b-k<=b+d]
    obs=comb(a+c,a)*comb(b+d,b)
    return sum(k for k in counts if k<=obs)/den
def screen(tag,rule,a,match):
    assert match<=panels.keys()
    hits=lambda k: keys[k] in match
    sorrel=hits('H024') and (hits('H094') or hits('H119')) and not (hits('H113') or hits('H103') or hits('H083'))
    birthwort=hits('H113') and hits('H103') and not (hits('H024') or hits('H094') or hits('H119') or hits('H083'))
    def rare(test):
        others=set(panels)-{keys[i] for i in test}
        return len(match&others)<=.05*len(others)
    groups={tag:[i for i,gg in sorted(mapping.items()) if gg&match] for tag,mapping in classes.items()}
    numerators={a:len(b) for a,b in groups.items()}
    totals={a:sum(bool(g) for g in b.values()) for a,b in classes.items()}
    c,t=numerators['cold'],numerators['hot']
    return dict(query=tag,rule=rule,codes=show(a),count=len(match),total=len(panels),
                **{k:int(hits(k)) for k in ('H024','H094','H119','H113','H103','H083')},
                sorrel_test=int(sorrel and rare(('H024','H094','H119'))),
                birthwort_test=int(birthwort and rare(('H113','H103'))),
                cold=show(groups['cold']),cold_n=totals['cold'],hot=show(groups['hot']),hot_n=totals['hot'],
                fisher_two_sided=f"{fish(c,totals['cold']-c,t,totals['hot']-t):.6g}",panels=show(sorted(match)))
result=[]
for tag,a in frags.items():
    for cross in (False,True):
        match={keys[k] for r in windows if r['query']==tag and not r['tentative'] and (cross or r['unit']!='cross') for k in r['herbal'].split()}
        result.append(screen(tag,'row' if cross else 'one run',a,match))
for name,match in sets.items():
    result.append(screen(name,'whole neighbour',lookups[name],match))
save('transfer',result)
save('panels',[dict(panel=g,plant=show(d[k].get('plant','?') for k in g.split('/')),scan=ll[0][0].scan,
                    shared=int('/' in g),runs=len(list(units(ll))),size=sum(map(len,ll)),
                    temperature=show(tag for tag,mapping in classes.items() for sets in mapping.values() if g in sets),
                    local=images[ll[0][0].scan]['file'],yale=images[ll[0][0].scan]['yale_original_url']) for g,ll in panels.items()])
echo=[]
counts=Counter()
six=Counter()
for l in lines:
    us=list(units([l]))
    for u in us:
        if len(u)==6 and valid(u):six[codes(u)]+=1
    for u,v in zip(us,us[1:]):
        if not (len(u)==len(v)==6 and valid(u+v)):continue
        counts['pairs']+=1
        division=index[str(u[0].word)]['after']
        counts[division]+=1
        a,b=codes(u),codes(v)
        if a[1:-1]!=b[1:-1]:continue
        counts['same-middle']+=1
        both=(a[0]!=b[0] and a[-1]!=b[-1])
        counts['changed-both']+=int(both)
        echo.append(dict(both_ends_change=int(both),division=division,box_dx=min(m.box[0] for m in v)-max(m.box[2] for m in u),**where(u+v)))
save('adjacent',echo)
save('opportunities',[dict(division=k,total=counts[k],middle=sum(r['division']==k for r in echo),
                        both=sum(r['both_ends_change'] for r in echo if r['division']==k))
                     for k in sorted(set(counts)-{'pairs','same-middle','changed-both'})])
print('Adjacent',counts, '6-types',len(six),'tokens',sum(six.values()))
cohorts={'all six':list(six.elements()),'clear six':[tuple(r['codes'].split()) for r in labels.values() if len(r['codes'].split())==6],
         'diagram six':[codes(u) for u in whole.values() if u[0].kind=='label' and 123<=u[0].scan<=134 and valid(u) and len(u)==6]}
cohortout=[]
for k,ss in cohorts.items():
    mm=[a for a in ss if a[1:-1]==core]
    cohortout.append(dict(test=k,total=len(ss),full=ss.count(q),middle_four=len(mm),different_ends=len(set(mm)),end_pairs=show(f'{x[0]}/{x[-1]}' for x in sorted(set(mm)))))
save('six',cohortout)
# Exploratory. Select exposure types without reference to late sample frequency.
prefix=[]
bytype=[]
for include in (False,True):
    early=[u for u in whole.values() if u[0].scan<183 and valid(u,include) and len(u)==6]
    late=[u for u in whole.values() if 183<=u[0].scan<=206 and valid(u,include) and len(u) in (6,7)]
    suffix=defaultdict(Counter)
    for u in late:
        c=codes(u)
        suffix[c[-6:]][c[0] if len(c)==7 else 'bare']+=1
    others={codes(u) for u in early if codes(u)[0]=='G87'}-{q}
    for group,ss in [('target',{q}),('clear6',set(cohorts['clear six'])-{q}),('G87',others),('G87 G7',{a for a in others if a[1]=='G7'}),
                     ('other clear G87',{a for a in cohorts['clear six'] if a[0]=='G87'}-{q})]:
        n=Counter()
        for a in sorted(ss):
            c=suffix.get(a,Counter())
            extra=sum(c.values())-c['bare']
            n['any']+=int(bool(c))
            n['anyG1']+=int(c['G1']>0)
            n['bare']+=c['bare']
            n['G1']+=c['G1']
            n['other']+=extra-c['G1']
            n['twice']+=int(c['G1']>=2)
            n['thrice']+=int(c['G1']>=3)
            if group in ('clear6','target','G87 G7'):
                bytype.append(dict(tentative_allowed=int(include),group=group,base=show(a),bare=c['bare'],G1=c['G1'],other=extra-c['G1']))
        prefix.append(dict(tentative_allowed=int(include),group=group,types=len(ss),**n))
save('prefix',prefix)
save('bytype',bytype)
print('Late prefix',prefix[:5])
# Exploratory f87v question. Do any *nearby* forms parallel the source?
names=[name for name in sets if name.startswith('same-panel.') and sets[name]]
assert len(names)==3 and all(len(lookups[name])==4 and lookups[name][0]=='G5' for name in names)
pool=[codes(u) for u in units(p[162]) if len(u)==4 and valid(u) and u[0].base=='G5' and u[0].kind=='line']
def ntriples(items):
    a=Counter(items)
    return sum(a[i]*a[j]*a[k] for i,j,k in it.combinations(a,3))
da=[];sensitivity=[]
for g,ll in panels.items():
    allcodes={codes(u) for u in units(ll) if valid(u)}
    sample=[c for c in pool if c in allcodes]
    hits=[name for name in names if g in sets[name]]
    sensitivity.append(dict(panel=g,match=len(hits),names=show(hits),eligible=show(pool.count(lookups[name]) for name in names),
                            pool=len(pool),represented=len(sample),distinct_triples=ntriples(pool),matching_triples=ntriples(sample)))
    if g!='H119/H120': continue
    for j,u in enumerate(units(ll),start=1):
        for name in names:
            if valid(u) and codes(u)==lookups[name]:da.append(dict(query=name,position=j,**where(u)))
        if u[0].word in (16000701,16000702,16011002):da.append(dict(query=targets[u[0].word],position=j,**where(u)))
print('All hits',[(r['panel'],r['pool'],r['represented'],r['matching_triples'],r['distinct_triples']) for r in sensitivity if r['match']==3])
print('Neighbours',[(r['query'],r['position'],r['box']) for r in da])
save('daisy',da)
save('daisy_controls',sensitivity)
# Exploratory. Show all evidence tables with matching property tags, even when no panel is available.
act={'bind bowels':'check bowel','diarrhoea':'check bowel',"check women's flow":'check menstrual','stop menstruation':'check menstrual','stop uterine flow':'check menstrual',"stop women's flux":'check menstrual','excessive menstruation':'check menstrual','bring on menstruation':'promote menstrual','expel afterbirth':'expel afterbirth'}
props=defaultdict(set)
just=defaultdict(list)
for i in range(1,5):
    for line,r in enumerate(rows(here.parent/f'history{i}/evidence.tsv'),start=2):
        tags={act[t] for t in r['properties'].split('|') if t in act}
        if not tags: continue
        n=int(r['plant'])
        props[n].update(tags)
        just[n].append(f'../history{i}/evidence.tsv#L{line}')
actout=[]
for n,tags in sorted(props.items()):
    gg={g for g in panels if '/' not in g and d[g].get('plant')==n}
    actout.append(dict(plant=n,actions=' | '.join(sorted(tags)),panels=show(sorted(gg)),sources=show(just[n]),
                   **{r['query']:show(sorted(gg&set(r['panels'].split()))) for r in result if r['rule']=='row' or r['query'].startswith('same-panel.')}))
save('uses',actout)
# Test the whole adjacent echo and record all the middle-four shapes with immediate edges.
forms=[]
for l in lines:
    for i in range(1,len(l)-4):
        u=l[i-1:i+5]
        if codes(u)[1:-1]!=core:continue
        forms.append(dict(near_echo=int(codes(u)==codes(whole[16204207])),
                strict_echo=int(seq(u)==seq(whole[16204207])),edge=show(j for j,m in enumerate(u,1) if m.after),**where(u)))
save('forms',forms)
# Late context near identical scaffolding. Compare previous G75 final and next three-position run.
post=[]
for l in lines:
    us=list(units([l]))
    if not 183<=l[0].scan<=206:continue
    for j,u in enumerate(us):
        if len(u)!=7 or codes(u)[:3]!=('G1','G87','G7') or not valid(u,True):continue
        prev=us[j-1] if j else []
        nex=us[j+1] if j+1<len(us) else []
        post.append(dict(target=int(codes(u)[1:]==q),before=show(codes(prev)),after=show(codes(nex)),
                         end75=int(prev[-1].base=='G75') if valid(prev) else '',
                         short=int(len(nex)==3) if valid(nex) else '', **where(u)))
save('late_frames',post)
for k in (0,1):
    for key in ('end75','short'):
        a=[r[key] for r in post if r['target']==k and r[key]!='']
        print('Late frame',k,key,sum(a),len(a))
assert not any(r['sorrel_test'] or r['birthwort_test'] for r in result)
assert [r['panel'] for r in sensitivity if r['match']==3]==['H119/H120']
assert {r['scan'] for r in forms if r['near_echo']}=={160,162}
assert all((ROOT/r['local']).is_file() for r in windows)
