"""Larger context for uncertain bases, extremities and overlaps."""
from pathlib import Path
import subprocess as sp,csv,sys
here=Path(__file__).parent.resolve()
F={r['id']:r for r in csv.DictReader(open(here/'boxes.tsv'),delimiter='\t')}
S={r['order']:r for r in csv.DictReader(open(here/'source.tsv'),delimiter='\t')}
for k in sys.argv[1:]:
    f=F[f'F{k}']; s=S[f['scan']]
    x,y,r,u=map(int,f['box'].split())
    x=max(0,x-75); r=min(int(s['width']),r+75)
    u=min(int(s['height']),u+160)
    y=max(0,y-45)
    sp.run(['vips','crop',str(here/s['file']),str(here/f'F{k}.jpg')+'[Q=96]',str(x),str(y),str(r-x),str(u-y)],check=True)
