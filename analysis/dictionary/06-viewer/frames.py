"""Lossless browser views, limited to the released development frames."""
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from build import HERE, catalogue, rows
import hashlib

ORIENTATION = HERE.parent / "01-orientation"
ROOT = HERE.parents[2]


def digest(path):
    with path.open('rb') as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def frame(row):
    source = ROOT / row['file']
    if digest(source) != row['sha256']:
        raise ValueError(f"Original checksum mismatch {source}")
    png = HERE / 'frames' / (row['image_id'] + '.png')
    with Image.open(source) as src:
        if src.size != (int(row['width']), int(row['height'])) or src.mode != 'RGB':
            raise ValueError(f"Unexpected image {source}")
        if not png.exists():
            tmp = png.with_suffix('.partial.png')
            src.save(tmp, compress_level=1)
            tmp.replace(png)
        with Image.open(png) as copy:
            if copy.size != src.size or src.tobytes() != copy.tobytes():
                raise ValueError(f"Pixel mismatch {source}")
    return dict(scan=int(row['order']), image_id=row['image_id'], sha256=row['sha256'],
                preview=png.relative_to(HERE).as_posix(), preview_sha256=digest(png))


def prepare():
    if not (ORIENTATION / 'development-ready.md').is_file():
        raise ValueError('Development not released')
    expected = {(s['scan'],s['image_id']) for s in catalogue()['scans'] if s['split']=='development'}
    release = rows(ORIENTATION / 'development/scans.csv')
    if len(release)!=len(expected) or {(int(r['scan']),r['image_id']) for r in release} != expected:
        raise ValueError('Release does not match development')
    originals = [r for r in rows(ROOT / 'index.csv') if (int(r['order']),r['image_id']) in expected]
    (HERE / 'frames').mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        copies = list(pool.map(frame, originals))
    import json
    (HERE / 'frames.json').write_text(json.dumps(copies,indent=2)+'\n')
    print(f"{len(copies)} development PNGs checked against original TIFF hashes and decoded RGB pixels.")


if __name__ == '__main__':
    prepare()
