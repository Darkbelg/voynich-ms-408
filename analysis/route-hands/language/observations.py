"""Descriptive summaries of existing counts and transcription-guided gap checks."""
from pathlib import Path
from PIL import Image
from itertools import groupby
import csv
root = Path(__file__).resolve().parent
def read(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f))

# Every clear column in a thin horizontal band is shown, without treating it as a word gap.
# Coordinates in original pixels. Middle rows of the local run, avoiding adjacent rows.
bands = [('103r-4',506,395,1120,416),('103r-4',1120,400,1355,424),
         ('104v-4',1120,375,1540,400),('105r-26',545,2260,925,2294),
         ('106v-45',1315,3138,1730,3172)]
paths={r['view']:r for r in read('details.csv')}
with (root/'gaps.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['view','left','top','right','bottom','luma_below','from','to_exclusive','width'])
    for name,l,t,r,b in bands:
        row=paths[name]
        dx,dy=int(row['x0']),int(row['y0'])
        with Image.open(root/f'windows/{name}.png') as im:
            lum=im.crop((l-dx,t-dy,r-dx,b-dy)).convert('L')
            vals=list(lum.getdata())
        for cutoff in (120,140,160):
            ink=[min(vals[i::r-l])<cutoff for i in range(r-l)]
            for dark,run in groupby(range(r-l),key=ink.__getitem__):
                cols=list(run)
                if dark or cols[0]==0 or cols[-1]==r-l-1:
                    continue
                w.writerow([name,l,t,r,b,cutoff,l+cols[0],l+cols[-1]+1,len(cols)])

# Maxima are descriptive, selected retrospectively. Scan every unit with at least 20 instances.
pos=read('positions.csv')+read('genre-positions.csv')
with (root/'extremes.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=pos[0])
    w.writeheader()
    for test in dict.fromkeys(r['test'] for r in pos):
        for source in dict.fromkeys(r['source'] for r in pos if r['test']==test):
            for edge in ('first','last'):
                keep=[r for r in pos if r['block']=='held' and r['test']==test and r['source']==source
                      and r['edge']==edge and int(r['total'])>=20]
                if keep:
                    w.writerow(max(keep,key=lambda r:int(r['at_edge'])/int(r['total'])))
