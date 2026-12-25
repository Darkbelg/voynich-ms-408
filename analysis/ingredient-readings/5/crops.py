from pathlib import Path
import csv, subprocess
h=Path(__file__).resolve().parent
with (h/'sites.tsv').open() as f:
    for s in csv.DictReader(f,delimiter='\t'):
        p,=(h.parents[2]/'images').glob(s['scan']+'_*.tif')
        x,y,X,Y=map(int,s['box'].split())
        subprocess.run(['vips','crop',p,h/(s['disputed']+'.png'),str(x-110),str(y-100),str(X-x+230),str(Y-y+190)],check=True)
