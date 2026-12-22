"""Reproduce the views from existing ordinary Yale scans, without book data."""
import csv
from pathlib import Path
from hashlib import sha256
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# Target, detail, wider context, integer display scale
SITES = {
    10: ((2160,595,2420,708),(1980,550,2540,750),(1300,160,2768,1180),3),
    89: ((1710,570,1950,688),(1530,515,2120,740),(1100,150,2600,1150),3),
    179: ((1255,758,1420,855),(1090,710,1590,915),(570,300,2110,1320),3),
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
            for name,box,size in [('context',context,1),('detail',detail,k),('target',target,6)]:
                window=img.crop(box)
                window.resize((window.width*size,window.height*size),Image.Resampling.NEAREST).save(HERE/f'{n}-{name}.png')
        if n==179:
            with Image.open(src) as img:
                img.crop((1640,690,1890,842)).resize((1250,760),Image.Resampling.NEAREST).save(HERE/'179-east.png')
        if n==10:
            with Image.open(src) as img:
                img.crop((2160,534,2420,822)).resize((1300,1440),Image.Resampling.NEAREST).save(HERE/'10-local.png')
        records.append(dict(institution='Yale University Library',**row,first_retrieval='unknown, existing copy',
                            target=target,detail=detail,context=context))
with (HERE/'sources.tsv').open('w') as f:
    w=csv.DictWriter(f, fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(records)
