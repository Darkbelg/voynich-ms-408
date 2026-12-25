"""Verify the ordinary Yale photographs and make unmarked details and page previews."""
from pathlib import Path
import csv, hashlib, subprocess, tempfile
folder = Path(__file__).resolve().parent
root = folder.parents[2]
ledger = root/'analysis/dictionary/10-review/corpus/sources.csv'
pages = {74, 114, 115, *range(121,136), 158, 162, 183}
views = {74, 115, 123, 130, 134, 135, 158, 162, 183}
restored = {114,115,*range(121,127),158}
def vips(*args):
    subprocess.run(['vips', *map(str,args)], check=True)
with ledger.open() as inp, (folder/'sources.tsv').open('w',newline='') as out:
    table = csv.DictReader(inp)
    w = csv.DictWriter(out, list(table.fieldnames)+['restored','verified'],delimiter='\t',lineterminator='\n')
    w.writeheader()
    for r in table:
        n = int(r['order'])
        if n not in pages:
            continue
        pages.remove(n)
        src = root/r['file']
        with src.open('rb') as image:
            assert hashlib.file_digest(image,'sha256').hexdigest() == r['sha256']
        w.writerow(dict(r,file='../../../'+r['file'],restored='2026-12-23' if n in restored else '', verified='2026-12-23'))
        if n in views:
            vips('thumbnail',src,folder/f'page{n}.jpg',1100,'--height',740)
        if n == 115:
            vips('crop', src, folder/'text.png',1181,866,331,118)
            vips('crop', src, folder/'context58.png',850,725,1020,390)
        if n == 130:
            for name,x,y,a in [('bull',3830,1840,236),('gemini',4621,906,48)]:
                with tempfile.TemporaryDirectory() as tmp:
                    raw,up = Path(tmp)/'raw.v',Path(tmp)/'up.v'
                    vips('crop',src,raw,x-480,y-480,960,960)
                    vips('rotate',raw,up,a)
                    vips('smartcrop', up, folder/(name+'.png'),700,485,'--interesting','centre')
assert not pages
