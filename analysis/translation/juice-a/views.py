"""Reproduce views from the three local Yale colour TIFF files."""
import csv
from pathlib import Path
from hashlib import sha256
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# Target, detail, wider context and integer display scale of target
SITES = {
    25: ((574,1060,900,1202),(420,1010,1180,1240),(100,605,1680,1580),5),
    106: ((1120,938,1550,1110),(946,900,1740,1170),(580,530,2140,1500),4),
    184: ((781,505,1078,650),(564,470,1314,720),(174,102,1710,1080),5),
}
records = []
with (ROOT/'index.csv').open() as f:
    for row in csv.DictReader(f):
        n = int(row['order'])
        if n not in SITES:
            continue
        target,detail,context,k = SITES[n]
        src = ROOT/row['file']
        assert sha256(src.read_bytes()).hexdigest()==row['sha256']
        with Image.open(src) as img:
            local = {25:(540,1010,920,1190),106:(1150,932,1530,1112),184:(645,477,1080,685)}[n]
            area = img.crop(local)
            area.resize((area.width*4,area.height*4),Image.Resampling.NEAREST).save(HERE/f'{n}-local.png')
            for name,box,size in [('context',context,1),('detail',detail,2),('target',target,k)]:
                window=img.crop(box)
                window.resize((window.width*size,window.height*size),Image.Resampling.NEAREST).save(HERE/f'{n}-{name}.png')
        records.append(dict(institution='Yale University Library',**row,first_retrieval='unknown, existing copy',
                            target=target,detail=detail,context=context,target_zoom=k))
with (HERE/'sources.tsv').open('w') as f:
    w=csv.DictWriter(f, fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(records)
