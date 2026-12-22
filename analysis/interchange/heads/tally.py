"""Join independent ratings only after all panels have been returned."""
from build import read,save,defaultdict
from collections import Counter
def pos(d):return int(d['panel']),int(d['tile'])
def line(d):return int(d['scan']),int(d['row'])
sites=read('key.tsv')
def votes(files):
    records=[d for f in files for d in read(f+'.tsv')]
    assert len(records)==len(sites)
    table={pos(d):d for d in records}
    assert sorted(table)==sorted(map(pos,sites))
    return table
A,B=votes('ac'),votes('bd')
for d in sites:
    for side in ['left','right']:
        a,b=[r[pos(d)][side] for r in (A,B)]
        assert {a,b}<=set('RNP?')
        d[side+'_1'],d[side+'_2']=a,b
        d[side]=a if a==b else '-'
sites.sort(key=lambda d:(*line(d),int(d['box'].split()[0])))
save('scored.tsv',sites)
orig={line(d) for d in sites if d['original']}
print('old passage',[(d['ink'],d['left_1']+d['left_2'],d['right_1']+d['right_2']) for d in sites if d['original'] or d['cups']=='3'])
sets=[s for s in sites if s['cups']!='3']
print(Counter((s['left_1'],s['left_2']) for s in sets))
def compare(field,scope,extra=False):
    data=sets
    if scope=='other rows':data=[s for s in data if line(s) not in orig]
    if scope=='other leaves':
        leaves={int(d['scan']):d['component'] for d in read('../../cup-audit/design/folds.tsv')}
        data=[s for s in data if leaves[int(s['scan'])] not in {leaves[n] for n,r in orig}]
    if scope=='f77r':data=[s for s in data if s['scan']=='139']
    groups=defaultdict(Counter)
    for d in data:
        groups[line(d)][d['cups'],d[field]]+=1
    counts=Counter()
    def val(c,n):
        return c[n,'R']+(c[n,'P'] if extra else 0),c[n,'N']
    for k,c in groups.items():
        a,b=val(c,'1');e,f=val(c,'2')
        if not (a+b and e+f):counts['unknown']+=1
        elif a*f>e*b:counts['higher1']+=1
        elif a*f<e*b:counts['higher2']+=1
        else:counts['equal']+=1
    total=sum(groups.values(),Counter())
    a,b=val(total,'1');e,f=val(total,'2')
    return dict(field=field,scope=scope,positive='R+P' if extra else 'R',n=len(data),rows=len(groups),
              positive1=a,bare1=b,positive2=e,bare2=f,other=len(data)-a-b-e-f,
              **{name:counts[name] for name in ('higher1','higher2','equal','unknown')})
summary=[compare(f,scope,p) for f in ('left','left_1','left_2','right') for p in (False,True) for scope in ('all','other rows','other leaves','f77r')]
save('counts.tsv',summary)
# Recover neighbouring pairs in the nine previously selected strips, never rating one from the other.
repeat=[]
for a in read('../long-sites.tsv'):
    ds=[s for s in sites if int(a['start'])<=int(s['ink'])<=int(a['stop'])]
    assert len(ds)==2
    assert a['order']==''.join('X' if d['cups']=='2' else 'Z' for d in ds)
    m={d['cups']:d for d in ds}
    key1=m['1']['left']+m['2']['left']
    key2=key1+m['1']['right']+m['2']['right']
    repeat.append(dict(folio=ds[0]['folio'],row=a['row'],start=a['start'],order=a['order'],whole=a['same_edges'],
        one=m['1']['ink'],two=m['2']['ink'],lefts=key1,rights=key2[2:]))
for r in repeat:
    for label,fields in [('left_only',('lefts',)),('both_ends',('lefts','rights'))]:
        r[label]=''
        if r['whole']=='1' and set(r['lefts'])<=set('NR') and (label=='left_only' or set(r['rights'])<=set('RP')):
            r[label]=' '.join(t['start'] for t in repeat if t['order']!=r['order'] and t['whole']=='1' and all(t[k]==r[k] for k in fields))
save('recheck.tsv',repeat)
# Compact display labels preserve the original votes, right end and uncertain cases.
labels={'N':'■₁','R':'■₂'}
save('labels.tsv',[dict(folio=d['folio'],row=d['row'],ink=d['ink'],family='■',display=labels.get(d['left'],'■?'),
    left=d['left'],right=d['right'],panel=d['panel'],tile=d['tile'],box=d['box']) for d in sites])
