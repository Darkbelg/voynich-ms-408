"""One drawing per ingredient. No changes to the earlier plant catalogue."""
import csv, re, json, hashlib, unicodedata, collections
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
base = here.parent
atlas_file = base.parents[1] / 'Historical plant matches.csv'
inputs = {}
def rows(fp):
    inputs[str(fp.relative_to(base.parents[1]))] = hashlib.sha256(fp.read_bytes()).hexdigest()
    with fp.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=',' if fp.suffix == '.csv' else '\t'))
def save(filename, data, columns=None):
    if not columns: columns = list(data[0])
    with (here/filename).open('w', encoding='utf-8', newline='') as out:
        wr = csv.DictWriter(out, fieldnames=columns, delimiter='\t', lineterminator='\n')
        wr.writeheader()
        wr.writerows(data)
def compact(x):
    return json.dumps(x, ensure_ascii=False, separators=(',',':'))
def split(x):
    return [t.strip() for t in x.split(' + ')] if x.strip() else []
def clean(x):
    return ' '.join(unicodedata.normalize('NFKC',x).lower().replace('’',"'").replace('-',' ').split())
def tax_set(x):
    return set(filter(None,x.split('|')))

atlas = collections.defaultdict(dict)
names = collections.defaultdict(set)
taxa = set()
for row in rows(atlas_file):
    if row['Section']!='Fragment':continue
    drawing = int(row['Position'][1:])
    taxon = row['Taxon']
    atlas[drawing][int(row['Rank in historical reading'])] = taxon
    names[clean(row['Plant'])].add(taxon)
    taxa.add(taxon)
assert len(atlas)==238 and all(len(r)==2 for r in atlas.values())

for row in rows(here/'aliases.tsv'):
    assert tax_set(row['exact']) | tax_set(row['loose_extra']) <= taxa, row
aliases = {clean(r['term']): r for r in rows(here/'aliases.tsv')}
organs = {'root':'ROOT','roots':'ROOT','leaf':'LEAF','leaves':'LEAF','fronds':'LEAF',
          'flowers':'HEAD','flower':'HEAD','berries':'HEAD','berry':'HEAD','fruit':'HEAD',
          'seed':'SEED','seeds':'SEED','bark':'BARK','tips':'TIP','buds':'BUD','bulb':'BULB','peel':'PEEL','cones':'HEAD'}
@lru_cache(None)
def lookup(term):
    t = clean(term)
    t = t.replace('(root?)','root?').replace('root bark','root').replace('bulb segments','bulb')
    doubtful = '?' in t
    t = t.replace('(?)','').replace('?','').strip()
    organ = next((organs[w] for w in t.split() if w in organs),'')
    t = re.sub(r'^(?:inner part of |fresh |dried |husked |cleaned |peeled )','', t)
    t = re.sub(r' (?:juice|oil|water|gum|powder|flour|latex)$','', t)
    if t.split() and t.split()[-1] in organs:
        t = t.rsplit(' ',1)[0]
    if t=='linseed' or t=='flaxseed':organ='SEED'
    extra = aliases.get(t,{})
    exact = names.get(t,set()) | tax_set(extra.get('exact',''))
    loose = exact | tax_set(extra.get('loose_extra',''))
    if doubtful: exact=set()
    return t, organ, exact, loose, doubtful

def completeness(r):
    if r['id'] in {'trotula-01','trotula-09'}: return 'no'
    if r['id']=='trotula-02':return 'check'
    note = r['notes'].lower()
    if re.search(r'open.ended|no exact total|incomplete|list is open|list continues|fragmentary|in part only|truncated|unknown number|not exhaustive', note):return 'no'
    if re.search(r'exclude from|uncertain bound|unclear bound|boundaries unclear|uncertain total|unclear number|omitted ingredient|unclassified',note): return 'check'
    return 'yes'

groups = collections.defaultdict(list)
status = {}
for path in ('slots.tsv','variants.tsv'):
    for r in rows(base/'formulas'/path):
        k = (int(r['canister']), r.get('variant','main'))
        status[k] = r['status']
        slots = groups[k]
        if r['drawing']:
            n = int(r['drawing'])
            assert atlas[n]=={1:r['atlas'],2:r['alternative']},(k,n,r)
            assert all(i!=n for i,p in slots)
            slots.append((n,r['recorded_parts']))
assert {n for n,v in groups if v=='main'}==set(range(1,46))

recipes = {}
issues = []
for fp in sorted(base.glob('*/recipes.tsv')):
    for line,r in enumerate(rows(fp),2):
        try:
            assert r['id'] and not None in r and r['id'] not in recipes
            assert len(split(r['english']))==int(r['n_all'])
            assert len(split(r['botanical']))==int(r['n_botanical'])<=int(r['n_all'])
            assert all(split(r['botanical']))
        except (ValueError,TypeError,KeyError,AttributeError,AssertionError):
            issues.append((str(fp), line,r.get('id')))
            continue
        r.update(source=fp.parent.name,row=line,complete=completeness(r))
        recipes[r['id']]=r

all_terms = sorted(set(t for r in recipes.values() for t in split(r['botanical'])))
term_rows = []
for t in all_terms:
    word,organ,exact,loose,doubt = lookup(t)
    term_rows.append(dict(term=t, key=word, organ=organ, exact='|'.join(sorted(exact)),
                          loose='|'.join(sorted(loose)), tentative=int(doubt)))
save('terms.tsv',term_rows)
print('read',len(recipes),'lists;',len(groups),'layouts. Issues',issues[:15])

def organ_status(organ, recorded):
    if not organ:return 'unspecified'
    if not recorded or organ not in {'LEAF','ROOT'}:return 'unknown'
    return 'seen' if organ in recorded.split(',') else 'absent'

@lru_cache(None)
def eligible(mode,term):
    word,organ,exact,loose,doubt=lookup(term)
    taxa_options=loose if mode=='loose' else exact
    results={}
    for n,ranks in atlas.items():
        for rank,taxon in ranks.items():
            if rank==2 and mode=='lead':continue
            if taxon in taxa_options:
                results[n]=rank
                break
    return results

def maximum(edges):
    # Bipartite augmenting paths. Duplicate ingredients retain separate indices.
    owner = {}
    def go(i, tried):
        for j in edges[i]:
            if j in tried: continue
            tried.add(j)
            if j not in owner or go(owner[j],tried):
                owner[j] = i
                return True
        return False
    for i in sorted(range(len(edges)),key=lambda i:len(edges[i])):
        go(i,set())
    return {i:j for j,i in owner.items()}
assert maximum([[1,2],[1]])=={0:2,1:1}
assert len(maximum([[5],[5]]))==1

def comparisons():
    for ident,r in recipes.items():
        terms=split(r['botanical'])
        nb=len(terms)
        na=int(r['n_all'])
        for mode in ('lead','both','loose'):
            options=[eligible(mode,t) for t in terms]
            coverage=sum(bool(op) for op in options)
            pool=len(maximum(options))
            for k,slots in groups.items():
                n,var=k
                organs=dict(slots)
                edges=[[j for j,p in slots if j in opts] for opts in options]
                def seen(i,j):
                    return organ_status(lookup(terms[i])[1],organs[j])
                filtered=[[j for j in js if seen(i,j)!='absent'] for i,js in enumerate(edges)]
                best=maximum(edges)
                compatible=maximum(filtered)
                if len(compatible)==len(best):best=compatible
                matched=len(best)
                assigned=[dict(drawing=best[i],term=terms[i],rank=options[i][best[i]],
                            organ=seen(i,best[i])) for i in sorted(best)]
                missing=[t for i,t in enumerate(terms) if i not in best]
                unused=[j for j,p in slots if j not in best.values()]
                equal = matched==nb==len(slots) and nb>0
                yield dict(canister=n,variant=var,status=status[k],recipe=ident,mode=mode,
                    n_slots=len(slots),n_all=na,n_botanical=nb,matched=matched,
                    assigned=compact(assigned),missing=compact(missing),unused=compact(unused),
                    coverage=coverage,complete=r['complete'],botanical_match=int(equal),
                    full_match=int(equal and nb==na),source=r['source'],source_row=r['row'],
                    distinct_drawings_possible=pool,organ_compatible=len(compatible),
                    extras=na-nb)
records=list(comparisons())
save('comparisons.tsv',records)
print('coincidences',[(x['canister'],x['recipe'],x['matched'],x['mode'],x['variant']) for x in records if x['botanical_match']][:25])
save('inputs.tsv',[dict(project_path=k,sha256=v) for k,v in inputs.items()])
if issues:
    raise ValueError(issues)
def shortfall(r):
    return r['n_botanical']+r['n_slots']-2*r['matched']
def score(r):
    return (-r['matched'],shortfall(r),r['extras'],r['recipe'])
summaries=[]
closest=[]
for mode in ('lead','both','loose'):
    for layouts in ('main','variants'):
        relevant=[x for x in records if x['mode']==mode and (x['variant']=='main')==(layouts=='main') and x['n_slots']>0]
        for cls in ('all','combinations','single','open'):
            a=[x for x in relevant if (
                cls=='open' and x['complete']!='yes' or
                x['complete']=='yes' and (cls=='all' or cls=='combinations' and x['n_botanical']>=2 or cls=='single' and x['n_botanical']==1))]
            if not a:continue
            entries={x['recipe']:x for x in a}
            linked=[x for x in a if x['n_botanical']==x['n_slots']]
            same_all=[x for x in a if x['n_all']==x['n_slots']]
            summaries.append(dict(mode=mode,layouts=layouts,subset=cls,lists=len(entries),
                plants=sum(r['n_botanical'] for r in entries.values()),covered=sum(r['coverage'] for r in entries.values()),
                all_covered=sum(r['distinct_drawings_possible']==r['n_botanical']>0 for r in entries.values()),
                compares=len(a),same_botanical=len(linked),same_all=len(same_all),
                equal_count_two_terms=sum(x['matched']>=2 for x in linked),
                top_same_count=max((x['matched'] for x in linked),default=0),
                botanical_hits=sum(x['botanical_match'] for x in linked),full_hits=sum(x['full_match'] for x in linked)))
            if cls=='combinations':
                for crit,cases in [('equal plant count',linked),('equal total count',same_all),('any count',a)]:
                    bygroup=collections.defaultdict(list)
                    for x in cases:bygroup[x['canister'],x['variant']].append(x)
                    for k,options in sorted(bygroup.items()):
                        winner=min(options,key=score)
                        ties=sum(score(x)[:-1]==score(winner)[:-1] for x in options)
                        closest.append(dict(comparison=crit,opportunities=len(options),ties=ties,**winner))
save('summary.tsv',summaries)
save('nearest.tsv',closest)
save('agreements.tsv',[x for x in records if x['botanical_match']], list(records[0]))
opportunities=[]
for mode in ('lead','both','loose'):
    for ident,r in recipes.items():
        terms=split(r['botanical'])
        options=[eligible(mode,t) for t in terms]
        if len(terms)<2 or len(maximum(options))!=len(terms):continue
        for i,t in enumerate(terms):
            for j,rank in options[i].items():
                found=False
                for (n,v),items in groups.items():
                    if v!='main' or j not in dict(items): continue
                    state=organ_status(lookup(t)[1],dict(items)[j])
                    opportunities.append(dict(mode=mode,recipe=ident,complete=r['complete'],number=i+1,
                                term=t,drawing=j,rank=rank,canister=n,organ=state))
                    found=True
                if not found:opportunities.append(dict(mode=mode,recipe=ident,complete=r['complete'],
                           number=i+1,term=t,drawing=j,rank=rank,canister='unassigned',organ='unknown'))
save('opportunities.tsv',opportunities)
save('lists.tsv',[dict(id=k,source=r['source'],source_row=r['row'],complete=r['complete'],n_all=r['n_all'],
                       n_botanical=r['n_botanical'],ingredients=r['english'],
                       **{mode:len(maximum([eligible(mode,t) for t in split(r['botanical'])]))
                          for mode in ('lead','both','loose')})
                  for k,r in recipes.items()])
