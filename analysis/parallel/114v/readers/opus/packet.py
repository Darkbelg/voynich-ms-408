"""Reproduce the two sets of inputs locally. No client invocation or network access."""
import csv
import json
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VIEW = HERE.parents[2]
GUIDE = VIEW.parent / 'dictionary/10-review/visual/reader-guide'
sys.path.insert(0, str(GUIDE))
from plates import ROOT, sheet, sources, vips

boxes = {str(r[0]):r[5:9] for r in json.loads((VIEW/'data/202.js').read_text().split(',',1)[1][:-3])}
base = Path(tempfile.mkdtemp(prefix='f114v-'))
print(base)
for i,(y,b) in enumerate([(100,765),(415,1220),(900,1860),(1520,2400),(2110,3210)],1):
    p = base/f'band{i}'
    p.mkdir()
    with (HERE.parent/f'raw{i}.tsv').open() as f:
        ids = [r['ink'] for r in csv.DictReader(f, delimiter='\t')]
    with (p/'locations.tsv').open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['ink','left','top','right','bottom'])
        writer.writerows([ink, *boxes[ink]] for ink in ids)
    with (p/'locations.tsv').open() as f:
        details = [dict(code='',scan=202,**r) for r in csv.DictReader(f,delimiter='\t')]
    sheet(details,str(p/'details.jpg')+'[Q=95]',5,204,165,2)
    for label,x in [('left',0),('right',1221)]:
        vips('crop',ROOT/sources[202]['file'],p/f'{label}.png',x,y,1450,b-y)
    (p/'TASK.md').write_text((HERE/'task.txt').read_text().replace('{y}',str(y)))
    if '--comparison' in sys.argv:
        (p/'COMPARE.md').write_text((HERE/'compare.txt').read_text().replace('{y}',str(y)))
        shutil.copyfile(HERE/f'raw{i}.txt',p/'first.tsv')
        for file in ('definitions.tsv','key.png','variants.png'):
            shutil.copyfile(GUIDE/file,p/file)
