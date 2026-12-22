"""Reverse the existing test without changing the historical glosses or plant candidates."""
import csv, hashlib, itertools, collections, functools
from pathlib import Path
HERE=Path(__file__).resolve().parent
PROJECT=HERE.parents[2]
EARLIER=HERE.parents[1]/'recipe-parallels'
TEST=EARLIER/'test'
fingerprints={}

def digest(p):
    sha=hashlib.sha256(p.read_bytes()).hexdigest()
    fingerprints[str(p.relative_to(PROJECT))]=sha
    return sha

def table(p):
    digest(p)
    with p.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')

def save(name,rows):
    with (HERE/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def join(items):
    return ' '.join(map(str,items))

def split(text):
    return text.split(' + ') if text else []

for r in table(TEST/'inputs.tsv'):
    assert digest(PROJECT/r['project_path'])==r['sha256'],r['project_path']
atlas=collections.defaultdict(list)
for i,r in enumerate(table(PROJECT/'Historical plant matches.csv'),2):
    if r['Section']=='Fragment':
        d=int(r['Position'][1:])
        assert int(r['Rank in historical reading'])==len(atlas[d])+1
        atlas[d].append((r['Taxon'],r['Plant'],i))
by_jar=collections.defaultdict(list)
where={}
parts={}
status={}
for r in table(EARLIER/'formulas'/'slots.tsv'):
    j=int(r['canister'])
    status[j]=r['status']
    slots=by_jar[j]
    if r['drawing']:
        d=int(r['drawing'])
        assert d not in where and [a[0] for a in atlas[d]]==[r['atlas'],r['alternative']]
        slots.append(d)
        where[d]=j
        parts[d]=set(r['recorded_parts'].split(','))
assert len(atlas)==238 and len(where)==227 and not by_jar[31]
assert len(by_jar)==45
multi=[j for j,D in by_jar.items() if len(D)>1]
single=[j for j,D in by_jar.items() if len(D)==1]
assert (len(multi),len(single))==(40,4)
gloss={r['term']:r for r in table(TEST/'terms.tsv')}
info={r['id']:r for r in table(TEST/'lists.tsv')}
recipes={}
for f in sorted(EARLIER.glob('*/recipes.tsv')):
    for line,r in enumerate(table(f),2):
        k=r['id']
        assert k not in recipes and f.parent.name==info[k]['source'] and line==int(info[k]['source_row'])
        assert int(r['n_all'])==len(split(r['english'])) and int(r['n_botanical'])==len(split(r['botanical']))
        recipes[k]=split(r['botanical'])
assert set(recipes)==set(info) and len(info)==392
assert set(gloss)==set(itertools.chain(*recipes.values()))
closed=[k for k in recipes if info[k]['complete']=='yes']
combis=[k for k in closed if len(recipes[k])>=2]
assert (len(closed),len(combis))==(387,287)
targeted={k for k in recipes if k.startswith('targeted-') or k=='german-26'}
pools={'multi':combis,'closed':closed,'all':list(recipes),
       'multi_less':[k for k in combis if k not in targeted],
       'closed_less':[k for k in closed if k not in targeted]}
for source in sorted({r['source'] for r in info.values()}):
    pools['without_'+source]=[k for k in combis if info[k]['source']!=source]
modes=('lead','both','loose')
def allowed(mode,t):
    return set(filter(None,gloss[t]['loose' if mode=='loose' else 'exact'].split('|')))

def matching(edges):
    """Return one maximum-cardinality assignment, keeping duplicate positions separate."""
    used={}
    def fit(i,seen):
        for j in edges[i]:
            if j in seen:continue
            seen.add(j)
            if j not in used or fit(used[j],seen):
                used[j]=i
                return True
        return False
    for i in sorted(range(len(edges)),key=lambda i:len(edges[i])):
        fit(i,set())
    return {i:j for j,i in used.items()}
assert len(matching([['a','b'],['a']]))==2 and len(matching([['a'],['a']]))==1

def names(mode,d):
    return [t for t,_,_ in atlas[d][:1 if mode=='lead' else 2]]

def distinct(pairs,key):
    return matching([list(dict.fromkeys(key(x) for x in hits)) for hits in pairs])

def fitparts(t,d):
    p=gloss[t]['organ']
    return p not in ('ROOT','LEAF') or not parts.get(d) or p in parts[d]

def origin(x):
    return f'{x[0]}@{x[1]}'

def readable(x):
    return f'{origin(x)} [{x[2]}]'

if __name__ == '__main__':
    fullpos=[]
    for k,terms in recipes.items():
        for position,t in enumerate(terms,1):
            row=dict(recipe=k,position=position,source=info[k]['source'],source_row=info[k]['source_row'],
                     closed=info[k]['complete'],multi=int(k in combis),targeted=int(k in targeted),**gloss[t])
            for mode in modes:
                elig=allowed(mode,t)
                D=[d for d in atlas if elig.intersection(names(mode,d))]
                row[mode+'_ids']=join(D)
                row[mode+'_n']=len(D)
            fullpos.append(row)
    save('vocabulary.tsv',fullpos)
    assert len(fullpos)==sum(int(x['n_botanical']) for x in info.values())
    count_rows=[]
    group_rows=[]
    drawing_rows=[]
    for pool,K in pools.items():
        for mode in modes:
            lookup=collections.defaultdict(list)
            for k in K:
                for i,t in enumerate(recipes[k],1):
                    for taxon in allowed(mode,t):
                        lookup[taxon].append((k,i,t,taxon))
            options={}
            for d in atlas:
                options[d]=[x for taxon in names(mode,d) for x in lookup[taxon]]
                if pool=='multi':
                    drawing_rows.append(dict(mode=mode,drawing=d,canister=where.get(d,''),atlas_line=atlas[d][0][2],
                        lead=atlas[d][0][1],alternative=atlas[d][1][1],
                        candidate_taxa=' | '.join(dict.fromkeys(x[3] for x in options[d])),
                        terms=' | '.join(dict.fromkeys(x[2] for x in options[d])),
                        instances=join(dict.fromkeys(origin(x) for x in options[d]))))
            count=dict(pool=pool,mode=mode,lists=len(K),terms=sum(len(recipes[k]) for k in K),
                       term_slots_represented=sum(bool(pos[mode+'_n']) and pos['recipe'] in K for pos in fullpos),
                       all238=sum(bool(v) for v in options.values()),
                       assigned227=sum(bool(options[d]) for d in where))
            masks=collections.defaultdict(list)
            for j,D in by_jar.items():
                items=[options[d] for d in D]
                byposition=distinct(items,origin)
                bytype=distinct(items,lambda x:x[3])
                byterm=distinct(items,lambda x:gloss[x[2]]['key'])
                part_ok=distinct([[x for x in options[d] if fitparts(x[2],d)] for d in D],origin)
                if len(part_ok)==len(byposition):byposition=part_ok
                misses=[d for d in D if not options[d]]
                proofs=[]
                for pos,d in enumerate(D):
                    if pos in byposition:
                        x=next(x for x in options[d] if origin(x)==byposition[pos])
                        proofs.append(f'{d} {x[3]} {readable(x)}')
                group_rows.append(dict(pool=pool,mode=mode,canister=j,status=status[j],slots=len(D),
                    drawings=join(D),covered=len(D)-len(misses),unsupported=join(misses),
                    position_count=len(byposition),distinct_taxon_count=len(bytype),
                    distinct_gloss_count=len(byterm),organ_compatible=len(part_ok),
                    position_witness=' | '.join(proofs)))
                if D and not misses:
                    if j in single:masks['singleton'].append(j)
                    else:
                        masks['pooled'].append(j)
                        for key,v in [('distinct_positions',byposition),('distinct_taxa',bytype),
                                      ('distinct_glosses',byterm),('organ_compatible',part_ok)]:
                            if len(v)==len(D):masks[key].append(j)
            for key in ['pooled','distinct_positions','distinct_taxa','distinct_glosses','organ_compatible','singleton']:
                count[key+'_n']=len(masks[key])
                count[key+'_jars']=join(masks[key])
            count_rows.append(count)
    save('pooled.tsv',count_rows)
    save('groups.tsv',group_rows)
    save('drawings.tsv',drawing_rows)

    # Re-read the earlier comparisons and verify the maximum match for every group,
    # including the 14 alternative layouts. Empty sides cannot give a containment.
    positions=collections.defaultdict(list)
    for r in table(EARLIER/'formulas'/'variants.tsv'):
        positions[int(r['canister']),r['variant']].append(int(r['drawing']))
    for j,items in by_jar.items():
        positions[j,'main']=items
    for row in table(EARLIER/'formulas'/'variants.tsv'):
        parts[int(row['drawing'])]=set(row['recorded_parts'].split(','))

    @functools.lru_cache(None)
    def eligible(mode,t):
        opt=allowed(mode,t)
        return {d:next(x for x in names(mode,d) if x in opt) for d in atlas if opt.intersection(names(mode,d))}

    matched_rows=[]
    comparisons=0
    for r in table(TEST/'comparisons.tsv'):
        j,v=int(r['canister']),r['variant']
        k,m=r['recipe'],r['mode']
        D=positions[j,v]
        F=recipes[k]
        assert len(D)==int(r['n_slots']) and len(F)==int(r['n_botanical'])
        assert info[k]['complete']==r['complete']
        edges=[[d for d in D if d in eligible(m,t)] for t in F]
        best=matching(edges)
        n=len(best)
        assert n==int(r['matched'])
        comparisons+=1
        if not n:continue
        q=matching([[d for d in E if fitparts(F[i],d)] for i,E in enumerate(edges)])
        assert len(q)==int(r['organ_compatible'])
        if len(q)==n:best=q
        seen={i:eligible(m,F[i])[d] for i,d in best.items()}
        J=int(n==len(D))
        R=int(n==len(F))
        matched_rows.append(dict(mode=m,canister=j,variant=v,recipe=k,drawings=len(D),botanical=len(F),
            total=int(r['n_all']),complete=r['complete'],targeted=int(k in targeted),
            matched=n,organ_compatible=len(q),jar_in_list=J,list_in_jar=R,
            assignment=' | '.join(f'{d} = {i+1} {F[i]} (rank {names(m,d).index(seen[i])+1})'
                                  for i,d in sorted(best.items(),key=lambda z:D.index(z[1]))),
            unused=join(d for d in D if d not in best.values()),extra_botanical=len(F)-n,
            other=int(r['n_all'])-len(F),absent_terms=' | '.join(t for i,t in enumerate(F) if i not in best)))
    assert comparisons==len(positions)*len(info)*len(modes)
    save('contains.tsv',[r for r in matched_rows if r['jar_in_list'] or r['list_in_jar']])

    stats=[]
    nearest=[]
    for pool,K in pools.items():
        if pool.startswith('without_'):continue
        allowed_ids=set(K)
        for mode in modes:
            subset=[r for r in matched_rows if r['mode']==mode and r['recipe'] in allowed_ids]
            for kind in ['groups','singletons','variants']:
                use=[r for r in subset if (r['variant']!='main')==(kind=='variants')
                     and (kind=='variants' or (r['drawings']>1)==(kind=='groups'))]
                for bounds in ['any','multi','up_to_15','up_to_10']:
                    def keep(n):
                        return {'any':n>=1,'multi':n>=2,'up_to_15':2<=n<=15,'up_to_10':2<=n<=10}[bounds]
                    entries=[r for r in use if keep(r['botanical'])]
                    for direction in ['jar_in_list','list_in_jar']:
                        m=[r for r in entries if r[direction]]
                        stats.append(dict(pool=pool,mode=mode,layout=kind,lists=bounds,direction=direction,
                            eligible_lists=sum(keep(len(recipes[k])) for k in K),pairs=len(m),
                            jars=join(sorted(set(r['canister'] for r in m))),recipes=join(sorted(set(r['recipe'] for r in m))),
                            surviving_organ_check=sum(r['organ_compatible']==r['matched'] for r in m)))
                if kind!='groups' or pool not in ('multi','multi_less'):continue
                for j in multi:
                    options=[r for r in use if r['canister']==j]
                    for rule in ['fewest_gaps','most_drawings','equal_count']:
                        def loss(r):
                            gap=r['drawings']+r['botanical']-2*r['matched']
                            if rule=='fewest_gaps':return gap,-r['matched'],-r['organ_compatible'],r['other']
                            return -r['matched'],gap,-r['organ_compatible'],r['other']
                        fits=[r for r in options if rule!='equal_count' or r['botanical']==r['drawings']]
                        if not fits:
                            best={field:'' for field in matched_rows[0]}
                            best.update(mode=mode,canister=j,variant='main',drawings=len(by_jar[j]),matched=0,
                                        unused=join(by_jar[j]))
                            tied=[]
                        else:
                            best=min(fits,key=lambda r:(loss(r),r['recipe']))
                            tied=[r['recipe'] for r in fits if loss(r)==loss(best)]
                        nearest.append(dict(pool=pool,criterion=rule,tied=join(tied),**best))
    save('one-list.tsv',stats)
    save('nearest.tsv',nearest)
    save('inputs.tsv',[dict(project_path=k,sha256=v) for k,v in sorted(fingerprints.items())])
