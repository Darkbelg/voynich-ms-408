"""Secondary checks. Run offline from any directory with Python 3."""
import csv, hashlib, re
from collections import defaultdict, Counter
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
source_files = []
def read(path):
    path = Path(path)
    source_files.append(path)
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def save(name, rows):
    with open(name+'.tsv','w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def join(names):
    return ' + '.join(names)
def clean(name):
    return ' '.join(name.lower().replace('’',"'").replace('-', ' ').split())
def plant(name):
    name=clean(name).replace('(root?)','').replace('(?)','').replace('?','').strip()
    name=re.sub(r'\b(roots?|peel|seeds?|leaves|leaf|bark|juice|latex|flowers?|fruit|berries|oil|herb|wood|syrup)\b',' ',name)
    return ' '.join(re.sub(r'^\s*of\s+|\s+of\s*$','',name).split())

def root(name):
    return 'unspecified' not in name and '(root?)' not in name and bool(re.search(r'\broots?\b',clean(name)))

# Keep qualifications in the exact test. Record plausible unqualified-to-specific
# comparisons explicitly. These are only an upper bound on label coverage.
wider = {
    'squill':{'sea squill'},
    'bryony':{'white bryony'},
    'celandine':{'greater celandine','lesser celandine'},
    'asparagus':{'garden asparagus'},
    'iris':{'bearded iris','yellow flag iris'},
    'rhubarb':{'garden rhubarb'},
    'cypress':{'common cypress'},
    'nettle':{'stinging nettle'},
    'chicory':{'common chicory'},
    'sorrel':{"sheep's sorrel"},
    'violet':{'sweet violet'},
    'betony':{'wood betony'},
    'plantain':{'broadleaf plantain','ribwort plantain'},
    'water lily':{'white water lily'},
    'saxifrage':{'meadow saxifrage'},
    'licorice':{'liquorice'},
    'marsh mallow':{'marshmallow'}
}
def assign(items,slots,mode):
    """Maximum cardinality on a bipartite graph. Preserve repetitions."""
    owners={}
    def accept(x,s):
        names=[clean(s['atlas_name'])]
        if mode!='leading': names.append(clean(s['alternative_name']))
        return (x in names or (mode=='wider' and any(n in wider.get(x,()) for n in names)))
    def attach(i,seen):
        for j,s in enumerate(slots):
            if j in seen or not accept(items[i],s):continue
            seen.add(j)
            if j not in owners or attach(owners[j],seen):
                owners[j]=i
                return True
        return False
    for i in range(len(items)): attach(i,set())
    return owners

groups=defaultdict(list)
for filename in ('slots','variants'):
    for row in read('../formulas/'+filename+'.tsv'):
        g=groups[(int(row['canister']),row.get('variant','default'))]
        if row['drawing']:g.append(row)
assert {c for c,v in groups if v=='default'}==set(range(1,46))
selected=[]
tested_rows=0
for f in sorted(Path('..').glob('*/recipes.tsv')):
    for r in read(f):
        tested_rows+=1
        names=r['botanical'].split(' + ') if r['botanical'] else []
        assert len(names)==int(r['n_botanical']),r['id']
        roots=[n for n in names if root(n)]
        # Only radicum acori explicitly states the part in this witness.
        if r['id']=='targeted-01' and r['names'].split(' + ')[0]=='secacul':
            roots=[n for n in roots if not n.startswith('secacul')]
        if len(roots)<2:continue
        all_names=[plant(x) for x in names]
        assert all(all_names),r['id']
        unique=list(dict.fromkeys(all_names))
        duplicates=[x for x,c in Counter(all_names).items() if c>1]
        selected.append(dict(id=r['id'],all_entries=r['n_all'],botanical=r['n_botanical'],
                            n_roots=len(roots),roots=join(roots),
                            n_distinct=len(unique),distinct=join(unique),repeated=join(duplicates),
                            source=str(f),location=r['location'],url=r['url'],local=str(f.parent/r['local'])))
save('selected',selected)
print('Selected',len(selected),'formulas.')
comp=[]
totals=[]
for (jar,layout),slots in groups.items():
    if not slots:
        totals.append(dict(canister=jar,layout=layout,panel='',status='unassigned',all_drawings='',any_root='',clear_root='',root_drawings='',clear_drawings=''))
        continue
    roots=[s for s in slots if 'ROOT' in s['recorded_parts'].split(',')]
    clear=[s for s in roots if s['part_confidence']=='clear']
    totals.append(dict(canister=jar,layout=layout,panel=slots[0]['panel'],status=slots[0]['status'],
                       all_drawings=len(slots),any_root=len(roots),clear_root=len(clear),
                       root_drawings=join(s['drawing'] for s in roots),
                       clear_drawings=join(s['drawing'] for s in clear)))
    for r in selected:
        names=[plant(n) for n in r['roots'].split(' + ')]
        distinct=r['distinct'].split(' + ')
        for model,chosen,items in (
            ('clear',clear,names),('inclusive',roots,names),('all_clear',slots if len(clear)==len(slots) else [],names),
            ('no_part_filter',slots,names),('distinct',slots,distinct)):
            if len(chosen)!=len(items):continue
            counts={}
            for mode in ('leading','either','wider'):
                assignment=assign(items,chosen,mode)
                counts[mode]=len(assignment)
            matches=join(f"{items[i]} #{chosen[j]['drawing']}" for j,i in assignment.items())
            missing=join(name for n,name in enumerate(items) if n not in assignment.values())
            comp.append(dict(id=r['id'],canister=jar,layout=layout,panel=slots[0]['panel'],status=slots[0]['status'],
                             model=model,n=len(items),**counts,hits_wider=matches,missing_wider=missing))
save('comparisons',comp)
save('groups',totals)
pools = [slots for (_,layout),slots in groups.items() if layout=='default']
pool = [s for slots in pools for s in slots]
coverage = []
feasible=[]
for r in selected:
    items=[plant(n) for n in r['roots'].split(' + ')]
    feasible.append(dict(id=r['id'],roots=len(items),anywhere_exact=len(assign(items,pool,'either')),
                         anywhere_wider=len(assign(items,pool,'wider')),
                         clear_anywhere_wider=len(assign(items,[s for s in pool if 'ROOT' in s['recorded_parts'].split(',') and s['part_confidence']=='clear'],'wider')),
                         max_in_one_group_ignoring_size=max(len(assign(items,group,'wider')) for group in pools)))
    for name in items:
        exact=[s['drawing'] for s in pool if assign([name],[s],'either')]
        wider_hits=[s['drawing'] for s in pool if assign([name],[s],'wider')]
        clear_hits=[s['drawing'] for s in pool if s['part_confidence']=='clear' and 'ROOT' in s['recorded_parts'].split(',') and assign([name],[s],'wider')]
        coverage.append(dict(id=r['id'],root=name,exact_any_part=join(exact),wider_any_part=join(wider_hits),wider_clear_roots=join(clear_hits)))
save('coverage',coverage)
# Separate alternatives to the unspecific German gloss. No pooling of species.
cel_checks=[]
for label in ('greater celandine','lesser celandine'):
    by_group=[]
    for group in pools:
        def named(item,s):
            return item in [clean(s['atlas_name']),clean(s['alternative_name'])]
        cel=[s['drawing'] for s in group if named(label,s)]
        lily=[s['drawing'] for s in group if named('lily',s)]
        if cel or lily:
            by_group.append(dict(celandine=label,canister=group[0]['canister'],cel_drawings=join(cel),lily_drawings=join(lily),
                                 possible_pair=int(any(c!=l for c in cel for l in lily))))
    cel_checks.extend(by_group)
save('celandine',cel_checks)
save('availability',feasible)
summary=[]
for layout in ['default','variants']:
    for model in ('clear','inclusive','all_clear','no_part_filter','distinct'):
        rows=[r for r in comp if r['model']==model and (r['layout']=='default')==(layout=='default')]
        summary.append(dict(layout=layout,model=model,eligible_pairs=len(rows),
                            leading_hit=sum(r['leading']>0 for r in rows),either_hit=sum(r['either']>0 for r in rows),
                            wider_hit=sum(r['wider']>0 for r in rows),max_covered=max([0]+[r['wider'] for r in rows]),
                            complete=sum(r['wider']==r['n'] for r in rows)))
save('summary',summary)
print(tested_rows,'recipe rows,',len(pool),'assigned drawings.')
for row in selected: assert Path(row['local'].split('#')[0]).is_file(),row['local']
save('sources',[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in source_files])

# Reuse original archival metadata for every selected historical list and the
# Yale plates cited in the notes. Preserve the separate input-file hashes above.
evidence=defaultdict(set)
for record in selected:
    evidence[Path(record['source']).parent].add(Path(record['local'].split('#')[0]))
evidence[Path('../targeted')].add(Path('../targeted/originals/luminare-maius.pdf'))
evidence[Path('../formulas')].update([Path('../../../images/'+f) for f in ('161_88r_1037112.tif','163_89v_part_1006234.tif')])
archives={}
for directory,paths in evidence.items():
    records=read(directory/'sources.tsv')
    for path in sorted(paths):
        file=path.name
        def get(r,*keys):
            return next((r[k] for k in keys if k in r),'')
        entry=next(r for r in records if Path(get(r,'path','local_path','local_file')).name==file)
        check=hashlib.sha256(path.read_bytes()).hexdigest()
        assert check==entry['sha256']
        archives[path]=dict(local_file=str(path),url=get(entry,'original_url','url'),
                            author=get(entry,'author_institution','author_or_institution','creator','author'),
                            retrieved=get(entry,'retrieved','retrieved_utc'),version=get(entry,'version','version_or_location','version_or_id','version_id'),
                            sha256=check)
save('archives',list(archives.values()))
