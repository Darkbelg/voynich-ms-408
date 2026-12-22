"""Reproduce the two ordinary-colour comparison plates with the vips CLI."""
import csv
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
with (ROOT / 'index.csv').open() as f:
    scans = {int(r['order']): r for r in csv.DictReader(f)}

# Scan, enclosing ink number, left and top of the original 172 by 104 window.
pairs = [
    (203, 203011047, 1856, 869), (203, 203036005, 213, 2413),
    (185, 185030018, 994, 2103), (185, 185030054, 2243, 2114),
    (192, 192021025, 1659, 1363), (192, 192043042, 1971, 2802),
]
extra = [
    (192, 192005033, 1659, 334), (192, 192021002, 521, 1285),
    (192, 192038043, 2238, 2488), (190, 190008010, 863, 673),
    (200, 200016025, 1301, 1012), (186, 186034023, 1314, 2284),
]


def vips(*args):
    run(['vips', *map(str, args)], check=True)


def plate(windows, filename, headers):
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        width, height = 172, 104
        scale = 3
        w, h = width*scale, height*scale
        panels = []
        for i, (scan, ink, x, y) in enumerate(windows):
            row = scans[scan]
            original = ROOT / row['file']
            assert sha256(original.read_bytes()).hexdigest() == row['sha256']
            vips('crop', original, base/'crop.v', x, y, width, height)
            vips('resize', base/'crop.v', base/'zoom.v', scale)
            folio = row['yale_label'].strip('[]')
            label = f'f{folio}   ·   {headers[i%2]}' if headers else f'f{folio}'
            caption = base/'caption.svg'
            caption.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="50">
<rect width="100%" height="100%" fill="#f7f5ef"/>
<g font-family="DejaVu Sans" fill="#203f36" font-size="21">
<text x="10" y="33" font-weight="bold">{label}</text>
<text x="{w-12}" y="33" text-anchor="end" font-size="18">Ink {ink}</text></g></svg>''')
            vips('flatten', caption, base/'label.v')
            dst = base/f'panel{i}.v'
            vips('join', base/'label.v', base/'zoom.v', dst, 'vertical')
            panels.append(dst)
        vips('arrayjoin', ' '.join(map(str, panels)), HERE/filename, '--across', 2,
             '--shim', 12, '--background', '247 245 239')


if __name__ == '__main__':
    plate(pairs, 'return-pairs.png', ['Open', 'Apparently closed'])
    plate(extra, 'return-checks.png', None)
