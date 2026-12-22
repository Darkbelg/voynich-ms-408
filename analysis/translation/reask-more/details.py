"""Lossless regions for checking ordinary photographs. No change of scale."""
from check import D, rows, save, sources, ledger, hashlib
from PIL import Image
table=[]
for r in rows(D/'pairs.tsv'):
    if (r['mode'],r['tip'],r['adjacent'])!=('index','free','1') or r['delta']=='0':
        continue
    source=sources[int(r['scan'])]
    path=ledger.parent / source['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
    x,y,a,b=map(int,r['box'].split())
    box=(x-145,y-100,a+145,b+100)
    output=D/(r['middle'].split()[0]+'.png')
    with Image.open(path) as im:
        im.crop(box).save(output)
    table.append(dict(file=output.name,scan=r['scan'],box=' '.join(map(str,box)),
                      ink=r['ink'],sha256=hashlib.sha256(output.read_bytes()).hexdigest()))
path=ledger.parent / sources[125]['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==sources[125]['sha256']
box=(475,337,1590,718)
output=D/'125002003.png'
with Image.open(path) as im:
    im.crop(box).save(output)
table.append(dict(file=output.name,scan=125,box=' '.join(map(str,box)),
                  ink=' '.join(str(n) for n in range(125002003,125002018)),
                  sha256=hashlib.sha256(output.read_bytes()).hexdigest()))
save(D/'details.tsv',table)
