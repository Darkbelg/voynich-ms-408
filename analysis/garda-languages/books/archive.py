"""Archive the image bodies at the size specified by the BL IIIF manifests."""
import csv, hashlib, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image

os.chdir(Path(__file__).parent)
base = Path('originals')
books = {'belluno': ('Add MS 41623', '032-002085314', '100165149757'),
         'carrara': ('Egerton MS 2020', '032-001982947', '100165162636')}

def inventory():
    for book, (ms, cat, ark) in books.items():
        yield ms, 'catalogue', base/f'{book}.html', 'https://searcharchives.bl.uk/catalog/' + cat, None
        p = base/f'{book}.json'
        yield ms, 'manifest', p, f'https://bl.digirati.io/iiif/ark:/81055/vdc_{ark}.0x000001', None
        for i, c in enumerate(json.loads(p.read_bytes())['items'], 1):
            body = c['items'][0]['items'][0]['body']
            yield ms, c['label']['en'][0], base/f'{book}-{i:03}.jpg', body['id'], (body['width'], body['height'])

def check(p, dims):
    if dims:
        with Image.open(p) as im:
            if im.format != 'JPEG' or im.size != dims:
                raise ValueError(f'expected {dims}, got {im.size} {im.format}')
            im.load()

def get(row):
    ms, label, p, url, dims = row
    temp = p.with_suffix('.partial')
    err = ''
    for i in range(3 if '--fetch' in sys.argv else 1):
        try:
            if not p.exists() and '--fetch' in sys.argv:
                time.sleep(0.13 + i * 1.5)
                subprocess.run(['curl','--fail','--silent','--show-error','--location',
                                '--max-time','35','-o',str(temp),url], check=True, capture_output=True)
                check(temp, dims)
                temp.replace(p)
            check(p, dims)
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            date = datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).date()
            return (str(p),url,'British Library',str(date),ms,label,digest,'')
        except Exception as exc:
            err = exc.stderr.decode().strip() if isinstance(exc,subprocess.CalledProcessError) else str(exc)
    return (str(p),url,'British Library',str(datetime.now(timezone.utc).date()),ms,label,'',err)

if __name__ == '__main__':
    rows = list(inventory())
    assert len(rows) == 935
    with ThreadPoolExecutor(max_workers=4) as pool:
        result = list(pool.map(get, rows))
    out = Path('sources.csv')
    if '--fetch' in sys.argv:
        with out.open('w') as f:
            writer = csv.writer(f)
            writer.writerow(('file','original','provider','retrieved_or_attempted_utc','shelfmark','location','sha256','failure'))
            writer.writerows(result)
    else:
        old = list(csv.DictReader(out.open()))
        assert [x[:3]+x[4:7] for x in result] == [tuple(v[k] for k in ('file','original','provider','shelfmark','location','sha256')) for v in old]
    for ms, _, _ in books.values():
        matches = [r for r in result if r[4] == ms]
        print(ms, sum(bool(r[6]) for r in matches), 'of', len(matches), 'files verified')
    errors = [r for r in result if not r[6]]
    if errors:
        print(len(errors), 'missing, first error',errors[0])
