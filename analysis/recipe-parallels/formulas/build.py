"""Rebuild the provisional jar associations entirely offline."""
from pathlib import Path
import csv, os, hashlib
from collections import defaultdict, Counter
os.chdir(Path(__file__).resolve().parent)
def read(fn):
    with open(fn,newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f,delimiter=',' if fn.endswith('.csv') else '\t'))
def write(fn, rows):
    with open(fn,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f, fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def indexed(fn, key='id'):
    return {int(row[key]):row for row in read(fn)}
base='../../vessel-comparison/'
cluster=base+'clusters/'
vessels=indexed(base+'canisters.tsv','canister')
bands=indexed('../../reproductive-tests/05-recipes/rows.csv','drawing')
prior=indexed(base+'identification/rows.tsv','canister')
a=indexed(cluster+'parts-a.tsv')
b=indexed(cluster+'parts-b.tsv')
later=indexed(cluster+'plant-check.tsv')
raw=defaultdict(list)
historical=defaultdict(list)
for path,dest,field in [('Plant matches.csv',raw,'Position or fragment'),('Historical plant matches.csv',historical,'Position')]:
    for row in read('../../../'+path):
        if row[field].startswith('#'):
            dest[int(row[field][1:])].append(row)
assert set(bands)==set(range(1,242))-{39,217,228}
assert set(bands)|{217}==set(raw)==set(historical)
assert set(bands)==set(a)|set(later)==set(b)|set(later)
parts={}
for n in bands:
    if n in a:
        def seen(p):
            return {p[n]['main'],p[n]['extra']}-{'-'}
        recorded=seen(a)&seen(b)
        quality='clear' if a[n]['confidence']==b[n]['confidence']=='clear' and seen(a)==seen(b) else 'uncertain'
    else:
        recorded=set(later[n]['recorded_parts'].split(','))
        quality=later[n]['confidence']
    parts[n]=(','.join(sorted(recorded)).upper() or 'unknown',quality)
def ids(x,y):
    return [n for n in range(x,y+1) if n in bands]
def by_band(*nums):
    return [n for r in nums for n,d in bands.items() if int(d['row'])==r]
defaults={i:by_band(i+(i>3)) for i in range(1,19)}
for i,row in prior.items():
    nums=list(map(int,row['plants'].split('-')))
    defaults[i]=ids(nums[0],nums[-1])
defaults.update({27:by_band(29,30),28:by_band(31),29:by_band(32,33,34),
                 30:by_band(35,38),31:[],32:by_band(37,40),
                 33:by_band(41,44),34:by_band(42,45),35:by_band(43,46),
                 44:by_band(57),45:by_band(58)})
uncertain={3,6,9,11,14,18,21,27,29,30,31,32,33,34,35,38,39,41,42,44}
# These are local alternatives. Replacing a jar's default is not adding to it.
alternatives={
    'below-text':{3:ids(10,12)},
    'first-tier':{19:by_band(20),27:by_band(29),29:by_band(32),42:by_band(53,54)},
    'two-tiers':{29:by_band(32,33)},
    'above-text':{30:by_band(35,38,36,39)},
    'middle-tier':{31:by_band(36,39)},
    'split-bottom':{31:ids(154,155),32:ids(156,157)+ids(168,172)},
    'near-panel':{33:by_band(41),34:by_band(42),35:by_band(43)},
    'clear-bases':{35:ids(181,184)+ids(196,200)},
}
assert set(defaults)==set(range(1,46))
used=sum(defaults.values(),[])
assert len(used)==len(set(used)) and set(bands)-set(used)=={12,*by_band(36,39)}
def slot(c,j,n,variant=''):
    p=vessels[c]
    row=dict(canister=c,panel=p['panel'],slot=j or '',drawing=n or '',
             status='uncertain' if variant or c in uncertain else 'working')
    if not n: row['status']='unassigned'
    if n:
        x=bands[n]
        h,k=historical[n]
        u,v=raw[n]
        assert [h['Rank in historical reading'],k['Rank in historical reading'],u['Rank'],v['Rank']]==['1','2','1','2']
        assert [h[z] for z in ('Crop left','Top','Right','Bottom')]==[x[z] for z in ('x0','y0','x1','y1')]
        assert x['scan']==h['Source TIFF']==u['Original TIFF']
        row.update(atlas=h['Taxon'],alternative=k['Taxon'],atlas_name=h['Plant'],alternative_name=k['Plant'],
                   recorded_parts=parts[n][0],left=x['x0'],top=x['y0'],right=x['x1'],bottom=x['y1'],
                   local_file='../../../'+x['scan'],yale=h['Yale scan'],band=x['row'],
                   drawing_panel=('f101v1' if n>=186 else 'f101v2') if x['folio']=='f101v' else x['folio'],
                   scan=int(Path(x['scan']).name[:3]),part_confidence=parts[n][1],
                   original=u['Scientific name'],original_alternative=v['Scientific name'],
                   original_name=u['Common name'],original_alternative_name=v['Common name'])
    if variant: row['variant']=variant
    return row
def expand(groups,variant=''):
    return [slot(c,j,n,variant) for c in sorted(groups) for j,n in (enumerate(groups[c],1) if groups[c] else [(0,0)])]
slots=expand(defaults)
variants=[s for key,d in alternatives.items() for s in expand(d,key)]
write('slots.tsv',slots)
write('variants.tsv',variants)
print(len(used),'drawings in default,',len(variants),'slots among alternatives')
notes = """The green blades at right share one crown.
The last leafy arch joins the spotted body.
#12 lies below the paragraph. Including it gives 3.
Two red roots at right have separate necks.
The pale cut tubes share a base.
Three below writing, near the foot of the vessel.
The trailing right form has one stalk.
The long U at right is a single connected form.
Below the text. Small faces have no separate plant bases.
#36 descends into later rows. Count it once at the top.
The dark knot in #37 might be separate, giving 3. No #39 in the atlas.
#45 descends toward the next tier.
The two faint middle plants might join, giving 3.
Three red bulbs in #52 count as one cluster. Splitting gives 7.
A pale middle stalk sits between the darker forms.
A possibly detached tuft at right would give 5.
Stop at the gutter before the full-page plants.
The lower plants continue well below the foot after writing.
Two tiers of 9 and 3. Upper tier alone gives 9.
One bent shaft supports the long fan.
#89 and #90 have separate stalks. Joining them gives 6.
One continuous stem links the branching parts.
Separate small red and brown forms below the blade.
Both halves of the right swelling share a neck.
Crossing strands beneath a shared bar count once.
The shoot runs around the writing to the roots below.
Two tiers of 5 and 6. The second might be independent.
The tallest right stem rises beside earlier text.
Three tiers of 4, 5 and 4. A single tier gives 4.
First tier across the fold. Adding the second gives 20.
Alongside prose. Both readers tentatively suggest the 10 above. Two below left are another possibility.
Two to the left, seven to the right. Right side alone gives 7.
4 plus 5 across the fold. Count the repeated tuft once in #186.
4 plus 5 across the fold. The star cluster ends on the left.
5 plus 5 across the fold. Count the partial fan #185 once. Excluding it gives 9.
Several shoots share a broad cut surface.
The tubular forms meet centrally.
Two forms below the writing. One base meets a fold.
Two centres under crossing lines might be joined, giving 1.
The fourth crown meets a stroke from above but has its own base.
Two forms below the writing, away from the vessel rim.
Two tiers of 6 and 7. Exclude #217. Joining the left tuft and leaves may reduce the count.
Overlapping foliage above separate bases at left.
Stain at left. Splitting the linked pair in #236 gives 6.
Three crowns. A fringed blade between the last two belongs to the middle system.""".splitlines()
assert len(notes)==45
def equation(c,nums):
    return f'V{c} ?= '+(' + '.join(f'#{n}' for n in nums) if nums else 'unassigned')
register=[]
for c,v in vessels.items():
    nums=defaults[c]
    row=dict(canister=c,panel=v['panel'],count=len(nums) if nums else '',
             status=slot(c,0,nums[0] if nums else None)['status'],formula=equation(c,nums),note=notes[c-1])
    row.update({key:v[key] for key in ('left','top','right','bottom')})
    row.update(local_file='../'+v['local_file'],yale=v['yale'])
    register.append(row)
write('formulas.tsv',register)
write('alternatives.tsv',[dict(canister=c,variant=k,count=len(nums),formula=equation(c,nums))
                          for k,d in alternatives.items() for c,nums in d.items()])
reader_a=indexed('../reader-a/counts.tsv','canister')
reader_b=defaultdict(list)
for r in read('../reader-b/tiers.tsv'):
    reader_b[int(r['vessel'])].append(r)
concordance=[]
for c in sorted(defaults):
    d=defaults[c] if c!=31 else alternatives['middle-tier'][31]
    aa=reader_a[c]['anchors_xy'].replace('/',' ').split()
    bb=[s for r in reader_b[c] if r['tier']!='below' for s in r['anchors_x_y'].split()]
    assert len(aa)==len(bb)==len(d)==int(reader_a[c]['drawings']),c
    if c==3:
        d=d+[12]
        aa.append('')
        bb.append(reader_b[3][-1]['anchors_x_y'])
    for n,aa_xy,bb_xy in zip(d,aa,bb):
        x=bands[n]
        def inside(s):
            if not s:return ''
            a,b=map(int,s.split(','))
            return int(x['x0'])<=a<=int(x['x1']) and int(x['y0'])<=b<=int(x['y1'])
        concordance.append(dict(drawing=n,canister=c,assignment='default' if n in used else 'alternate',
                                a_xy=aa_xy,a_inside=inside(aa_xy),b_xy=bb_xy,b_inside=inside(bb_xy),
                                scan=x['scan'],box=','.join(x[k] for k in ('x0','y0','x1','y1'))))
assert len(concordance)==len(bands) and {r['drawing'] for r in concordance}==set(bands)
write('alignment.tsv',concordance)
assert all(x['a_inside']!=False and x['b_inside'] for x in concordance)
assert {s['drawing'] for s in slots+variants if s['drawing']}==set(bands)
assert len([c for c,d in defaults.items() if len(d)>len({historical[n][0]['Plant'] for n in d})])==15
assert sum(historical[n][0]['Taxon']!=raw[n][0]['Scientific name'] for n in bands)==39
print('Repeated leading taxa', sum(len(d)>len({historical[n][0]['Taxon'] for n in d}) for d in defaults.values()))
def source(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
files=[]
for rec in read(base+'sources.csv'):
    f='../'+rec['file']
    if f in {s['local_file'] for s in register}:
        assert source(f)==rec['sha256']
        files.append(dict(local_file=f,url=rec['url'],author=rec['author'],retrieved=rec['retrieved'],
                          version=rec['version'],sha256=rec['sha256']))
assert len(files)==12
for s in slots+variants+register:
    if s.get('status')=='unassigned' and 'formula' not in s: continue
    assert (s['local_file'],s['yale']) in {(r['local_file'],r['url']) for r in files}
for f in ['../../../Plant matches.csv','../../../Historical plant matches.csv',base+'canisters.tsv',
          '../../reproductive-tests/05-recipes/rows.csv',base+'identification/rows.tsv',
          cluster+'parts-a.tsv',cluster+'parts-b.tsv',cluster+'plant-check.tsv',
          '../reader-a/counts.tsv','../reader-b/tiers.tsv',base+'sources.csv']:
    files.append(dict(local_file=f,url='',author='MS 408 project',retrieved='2026-12-20',
                      version='Local input, inspection date',sha256=source(f)))
write('sources.tsv',files)
lines=['# All 45 provisional picture groups','',
       'Each numbered position is a drawing. A plus joins neighbouring drawings. The two names per drawing are competing atlas suggestions in historical ranking order. Neither identification is secure. Repeated names are retained. The formulas test a grouping hypothesis and supply no directions for use.','',
       '[Methods and ambiguities](README.md) · [Scientific names, original rankings and drawing rectangles](slots.tsv) · [Alternative groups](variants.tsv)','']
for row in register:
    c=row['canister']
    count=row['count']
    qty=f'{count} drawing'+('s' if count!=1 else '') if count else 'unassigned'
    loc=', '.join(row[f] for f in ('left','top','right','bottom'))
    lines += [f"## V{c} · {row['panel']} · {qty}",'',f"**{row['formula']}**",'',row['note'],'',
              f"[Local scan]({row['local_file']}) · [Yale]({row['yale']}) · Vessel box {loc}",'']
    if 33<=c<=35:
        p=vessels[36]
        lines += [f"[Continuation](../{p['local_file']}) · [Yale]({p['yale']})",'']
    d=defaults[c].copy()
    for key,alt in alternatives.items():
        if c in alt:
            lines += [f"- {key} · {equation(c,alt[c])}"]
            d.extend(n for n in alt[c] if n not in d)
    lines += ['','| Drawing | First suggestion | Second suggestion |','|---|---|---|']
    for n in d:
        h,k=historical[n]
        extra=' (alternative only)' if n not in defaults[c] else ''
        lines += [f"| #{n}{extra} | {h['Plant']} | {k['Plant']} |"]
    lines += ['']
Path('names.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
