"""Reconcile initial positions against the book in whole and expanded modes."""
from pathlib import Path
import csv, hashlib, json, subprocess
here=Path(__file__).resolve().parent
root=here.parents[2]
current=root/'analysis/dictionary/10-review/visual/symbols/current'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter=',' if path.suffix=='.csv' else '\t')


def save(name,rows):
    with (here/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


for line in (here/'first.sha256').read_text().splitlines():
    value,name=line.split()
    assert digest(here/name)==value
photos=[s for s in read(root/'analysis/dictionary/10-review/corpus/sources.csv') if s['order'] in ('191','192')]
index={s['order']:s for s in read(root/'index.csv')}
windows={'191':(1240,2000,970,400),'192':(745,1880,1010,400)}
for s in photos:
    assert all(s[k]==v for k,v in index[s['order']].items())
    s['file']='../../../'+s['file']
    assert digest(here/s['file'])==s['sha256']
    box=list(map(str,windows[s['order']]))
    s['crop']=s['order']+'.png'
    s['left_top_width_height']=' '.join(box)
    subprocess.run(['vips','crop',s['file'],s['crop'],*box],cwd=here,check=True)
    s['crop_sha256']=digest(here/s['crop'])
assert len(photos)==2
save('sources.tsv',photos)
ids=set(range(191034027,191034041))|set(range(192032009,192032027))
locations={int(r['ink']):r for r in read(current/'locations.tsv') if int(r['ink']) in ids}
assert set(locations)==ids
assert not any(int(r['ink']) in ids for r in read(current/'held.tsv'))
keys={r['code']:r for r in read(current/'key.tsv')}
run_ids={v['word'] for v in locations.values()}
runs={r['word']:r for r in read(current/'words.tsv') if r['word'] in run_ids}
first=list(read(here/'first.tsv'))


def positions(mode):
    raw=subprocess.check_output(['node','analysis/parallel/inventory.cjs','--mode',mode,'191','192'],cwd=root,text=True)
    return [m for m in map(json.loads,raw.splitlines()) if m['id'] in ids]


whole,parts=positions('forms'),positions('parts')
assert len(whole)==32 and len(parts)==44 and len(first)==43
for m in whole:
    row=locations[m['id']]
    assert row['code']==m['code'] and row['word']==str(m['word'])
    assert m['id'] in map(int,runs[row['word']]['ink'].split())
records=[]
# A1's low pocket and leg were provisionally read as one, with a split explicitly reserved.
for m,line in zip(parts,[2,3,3,*range(4,len(first)+2)],strict=True):
    i=m['id']
    s=first[line-2]
    r=locations[i]
    run=runs[r['word']]
    assert m['code'] in keys
    if i not in (191034028,191034029):
        assert s['choice'].rstrip('ab')==m['code']
        if m['variant']:
            assert m['variant']==s['choice']
    records.append(dict(scan=m['scan'],folio=r['folio'],cluster=s['cluster'],first_line=line,
                        first_choice=s['choice'],ink=i,part=m['part'],book_whole=r['code'],book_part=m['code'],
                        variant=m['variant'],slants=r['slants'],return_variant=r['return_variant'],contact=r['contact'],
                        status=r['status'],aliases=r['aliases'],tentative=r['tentative'],whole_box=r['box'],
                        expanded_box=' '.join(map(str,m['box'])),run=m['word'],break_after_run=run['after'],
                        note=r['note'],link=f"../../reading-book/index.html#{m['scan']}/{i}/0"))
assert len(runs)==8
save('mapping.tsv',records)
print(len(records),'expanded positions,',len(whole),'whole locations,',len(runs),'runs verified.')
