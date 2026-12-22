"""Generate full-size copies from the separately released 05 scan ledger."""
from concurrent.futures import ThreadPoolExecutor
import json
from frames import HERE, ROOT, catalogue, frame, rows

RELEASE = HERE.parent / '05-validation'


def prepare():
    if not (RELEASE / 'scored.md').is_file():
        raise ValueError('Scoring is not closed')
    expected = {(s['scan'],s['image_id']) for s in catalogue()['scans'] if s['split']=='reserve'}
    ledger = rows(RELEASE / 'private/scans.csv')
    if len(ledger)!=len(expected) or {(int(r['scan']),r['image_id']) for r in ledger} != expected:
        raise ValueError('Scans do not match released reserve')
    originals = [r for r in rows(ROOT / 'index.csv') if (int(r['order']),r['image_id']) in expected]
    (HERE / 'frames').mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        copies = list(pool.map(frame,originals))
    (HERE / 'reserve-frames.json').write_text(json.dumps(copies,indent=2)+'\n')
    print(f"{len(copies)} released reserve PNGs checked against original TIFF hashes and decoded RGB pixels.")


if __name__ == '__main__':
    prepare()
