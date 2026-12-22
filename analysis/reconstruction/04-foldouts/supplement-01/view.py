"""From the repository root run python3 analysis/reconstruction/04-foldouts/supplement-01/view.py 01 135 75r [x0 y0 x1 y1]."""
from pathlib import Path
import csv,sys
from PIL import Image
here=Path(__file__).resolve().parent
reader,scan,panel,*coords=sys.argv[1:]
dest=here/'readers'/reader
row=next(r for r in csv.DictReader(open(here/'sources/panels.csv')) if r['scan']==scan and r['panel']==panel)
bounds=tuple(int(row[k]) for k in ('left','top','right','bottom'))
with Image.open(here.parents[3]/row['file']) as im:
    box=tuple(map(int,coords)) if coords else bounds
    assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
    pic=im.crop(box).convert('RGB')
    if not coords: pic.thumbnail((880,1050))
    path=dest/(scan+'_'+panel+'_'+('_'.join(coords) or 'context')+'.png')
    pic.save(path)
    print(path,box,pic.size)
