"""One offline check of linked evidence, image coordinates and preserved files."""
from pathlib import Path
import re, csv, hashlib
from PIL import Image
here=Path(__file__).resolve().parent
def read(name):
    with (here/name).open() as f:
        return list(csv.DictReader(f))

links=set()
for doc in list(here.glob('*.md'))+[here/'chart.html']:
    for path in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"',doc.read_text()):
        p=''.join(path)
        if p.startswith('https://'): continue
        dest=(here/p).resolve()
        assert dest.is_file() and dest.stat().st_size, (doc,p)
        links.add(dest)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
locs=read('locations.csv')
assert len(locs)==25
for loc in locs:
    for mode in ('wide','detail'):
        name=here/mode/(loc['id']+'.png')
        assert name in links and digest(name)==loc[mode+'_sha256']
        assert all(int(loc[mode+'_'+a])+int(loc[mode+'_'+b])==2*int(loc[c]) for a,b,c in [('left','right','x'),('top','bottom','y')])
fields={r['panel']:r for r in read('sources.csv')}
extras=read('extra-views.csv')
for code,rec in fields.items():
    assert (here/rec['file']).resolve() in links and (here/rec['panel_file']).resolve() in links
    with Image.open(here/rec['file']) as image:
        for r in extras:
            if r['panel']!=code:continue
            crop=image.crop(tuple(int(r[c]) for c in ('left','top','right','bottom')))
            k=int(r['nearest_neighbour_scale'])
            if k!=1:crop=crop.resize((k*crop.width,k*crop.height),Image.Resampling.NEAREST)
            with Image.open(here/r['file']) as saved:
                assert saved.size==crop.size and saved.tobytes()==crop.tobytes(),r['file']
print(f'{len(links)} distinct local links resolve. All 50 reader images match the location key. {len(extras)} additional views match TIFF crops.')
with (here/'checksums.sha256').open('w') as f:
    files=[p for p in here.rglob('*') if p.is_file() and p.name not in ('checksums.sha256','.DS_Store')]
    files.extend(here/p for p in ('../cards.csv','../../../index.csv','../../../manifest.json','../../../multispectral/README.md','../readings/one.md','../readings/two.md','../readings/three.md'))
    for p in sorted(files):
        print(digest(p),' '+str(p.relative_to(here)),file=f)
print(f'Recorded {len(files)} SHA-256 values. TIFFs and supplied fields listed separately in sources.csv.')
