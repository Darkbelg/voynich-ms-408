"""Reproduce the fixed five-drawing packet with local Yale TIFFs and libvips."""
import collections, csv, hashlib, random, subprocess, tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
pack = here/'blind'
(pack/'context').mkdir(parents=True, exist_ok=True)
# Half-open photo rectangles and x positions under the five bodies, in source pixels.
windows = {
    1: ((630,129,2390,922), [807,1088,1324,1603,1958]),
    14: ((584,138,3942,1368), [965,1540,2284,2720,3350]),
    25: ((720,1514,2690,2310), [920,1164,1636,2051,2445]),
    28: ((497,1306,2550,2418), [598,1033,1350,1670,2040]),
    40: ((5467,1076,8108,1930), [5830,6420,6760,7200,7590]),
    43: ((495,1422,2798,2430), [686,884,1440,2130,2530]),
    44: ((549,83,2705,1374), [749,1030,1370,1880,2350])
}

def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

def vips(*args):
    subprocess.run(['vips', *map(str,args)], check=True)

def records(file, delimiter):
    with file.open() as f:
        yield from csv.DictReader(f, delimiter=delimiter)

source = here/'../../recipe-parallels/formulas/slots.tsv'
groups = collections.defaultdict(list)
for row in records(source, '\t'):
    groups[int(row['canister'])].append(row)
index = {int(r['order']): r for r in records(here/'../../../index.csv', ',')}
assert sorted(k for k,g in groups.items() if len(g)==5) == list(windows)
codes = random.Random(40820261220).sample(range(100,999),42)
fields = 'canister panel slot drawing status band scan left top right bottom local_file yale'.split()
out = []
for i,(k,((x,y,r,b),anchors)) in enumerate(windows.items()):
    group = groups[k]
    assert [int(f['slot']) for f in group] == [1,2,3,4,5]
    photo = index[int(group[0]['scan'])]
    original = here/'../../..'/photo['file']
    assert digest(original) == photo['sha256']
    label = f'P{codes[i]}'
    w,h = r-x,b-y
    print(label,flush=True)
    with tempfile.TemporaryDirectory(dir=here) as t:
        temp = Path(t)
        vips('crop',original,temp/'row.v',x,y,w,h)
        vips('embed',temp/'row.v',temp/'0.v',0,0,w,h+96,'--extend=white')
        for j,(f,center) in enumerate(zip(group,anchors)):
            assert f['yale']==photo['yale_original_url'] and (here/f['local_file']).samefile(original)
            d = f'D{codes[7+5*i+j]}'
            vips('text',temp/'mask.v',d,'--font=DejaVu Sans Bold 46')
            vips('invert',temp/'mask.v',temp/'ink.v')
            vips('gravity',temp/'ink.v',temp/'tag.v','centre',160,84,'--extend=white')
            vips('insert',temp/f'{j}.v',temp/'tag.v',temp/f'{j+1}.v',center-x-80,h+6)
            out.append([label,d,*[f[a] for a in fields],x,y,r,b,center,photo['sha256']])
        vips('copy',temp/'5.v',str(pack/f'{label}.png')+'[strip]')
        cx=max(0,x-670)
        cy=max(0,y-520)
        cw=min(int(photo['width']),r+450)-cx
        ch=min(int(photo['height']),b+570)-cy
        vips('crop',original,temp/'wide.v',cx,cy,cw,ch)
        vips('resize',temp/'wide.v',str(pack/'context'/f'{label}.png')+'[strip]',0.5)
        for rec in out[-5:]:
            rec.extend((cx,cy,cx+cw,cy+ch))
with (here/'crosswalk.tsv').open('w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(['sheet','code',*fields,'sheet_x0','sheet_y0','sheet_x1','sheet_y1','tag_center_x','yale_sha256','context_x0','context_y0','context_x1','context_y1'])
    writer.writerows(out)
with (here/'freeze.sha256').open('w') as f:
    for p in (source,here/'build.py',here/'crosswalk.tsv', *sorted(pack.rglob('*.png'))):
        print(digest(p),p.relative_to(here),sep='  ',file=f)
