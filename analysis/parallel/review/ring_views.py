"""Check the nine packets against the viewer and make optional upright inspection sheets.

The angles here come from the old visual index. Use these sheets for the
coordinator's second look only. Fresh readers choose orientation from the scan.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from math import cos, radians, sin
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from make_queue import BOOK, HERE, edition, page_rows, read, ring_number, sample_page


def verify():
    book = edition()
    page = book['pages'][157]
    original = BOOK.parents[1] / page['source']
    with original.open('rb') as f:
        digest = file_digest(f, 'sha256').hexdigest()
    regions = list(read(BOOK / 'rings/regions.tsv'))
    assert len(regions) == 9
    rows = page_rows(158)
    angles = {row[0]: row[4] for row in rows}
    initial = {i for i, _, g, token, *_ in rows if g != 'Group 13' and token == '?'}
    seen = set()
    packets = {}
    for i, region in enumerate(regions, 1):
        assert region['source'] == page['source'] and region['original_sha256'] == digest
        assert int(region['ring']) == i
        assert [int(region[k]) for k in ('left','top','right','bottom')] == page['rings'][i-1]
        folder = HERE / f'ring-{i}'
        targets = list(read(folder / 'selection.tsv'))
        mixed = list(read(folder / 'locations.tsv'))
        key = list(read(folder / 'private.tsv'))
        count = sum(r['role'] == 'control' for r in key)
        packet, answer, _ = sample_page(book, [
            dict(scan=158, ink=int(r['ink']), run=int(r['run'])) for r in targets], 158, count)
        for actual, expected in [(mixed, packet), (key, answer)]:
            assert actual == [{k:str(v) for k,v in row.items()} for row in expected]
        for r in targets:
            assert int(r['rotation']) == angles[int(r['ink'])]
        for row in mixed:
            assert ring_number(page, row) == i
            assert row['ink'] not in seen
            seen.add(row['ink'])
        packets[i] = [dict(r, angle=angles[int(r['ink'])]) for r in mixed]
        print('Ring', i, '·', len(targets), 'targets and', count, 'controls')
    assert len(initial) == 365 and initial <= set(map(int, seen)) and len(seen) == 438
    return original, packets


def vips(*args):
    run(['vips', *map(str, args)], check=True)


def sheet(source, records, output, zoom=2.3):
    width, height, across = 402, 212, 3
    with TemporaryDirectory() as work:
        def detail(pair):
            i, row = pair
            p = Path(work) / str(i)
            p.mkdir()
            left, top, right, bottom = [int(row[k]) for k in ('left','top','right','bottom')]
            cx, cy = (left+right)/2, (top+bottom)/2
            x, y = int(cx)-160, int(cy)-160
            photo = row['source'] if source is None else source
            vips('crop', photo, p/'raw.v', x, y, 320, 320)
            a = radians(row['angle'])
            c, s = zoom*cos(a), zoom*sin(a)
            matrix = f'{c} {s} {-s} {c}'
            vips('affine', p/'raw.v', p/'crop.v', '--oarea', f'0 0 {width} {height}',
                 f'--idx={x-cx}', f'--idy={y-cy}', f'--odx={width/2}', f'--ody={height/2}',
                 '--interpolate', 'bicubic', '--', matrix)
            (p/'text.svg').write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="31">
<rect width="100%" height="100%" fill="#f8f6f0"/>
<g font-family="DejaVu Sans" fill="#203f36" font-size="16">
<text x="8" y="21">{row['angle']}°</text>
<text x="{width-8}" y="21" text-anchor="end">{row['ink']}</text>
<path d="M {width/2-5} 21 h 10 l -5 9 Z" fill="#aa4410"/></g></svg>""")
            vips('flatten', p/'text.svg', p/'label.v')
            vips('join', p/'label.v', p/'crop.v', p/'panel.v', 'vertical')
            return p/'panel.v'
        with ThreadPoolExecutor(4) as pool:
            panels = list(pool.map(detail, enumerate(records)))
        vips('arrayjoin',' '.join(map(str, panels)),str(output)+'[Q=97]','--across',across,
             '--shim',5,'--background','231 229 221')


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--sheets', type=Path, help='Directory for temporary inspection sheets')
    args.add_argument('--rings', type=int, nargs='+', choices=range(1,10))
    opt = args.parse_args()
    src, packets = verify()
    if opt.sheets:
        opt.sheets.mkdir(parents=True, exist_ok=True)
        for i in opt.rings or packets:
            rows = packets[i]
            for j in range(0, len(rows), 15):
                sheet(src, rows[j:j+15], opt.sheets/f'ring-{i}-{j//15}.jpg')

