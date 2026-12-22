"""Lossless reference details for the six reader packets."""
import csv, subprocess, hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
sources={int(r['scan']):r for r in csv.DictReader(open(here/'../../sources.tsv'),delimiter='\t')}
check=set()
for r in csv.DictReader(open(here/'sample.tsv'),delimiter='\t'):
    n=int(r['scan'])
    src=here/'../../'/sources[n]['local']
    if n not in check:
        assert hashlib.sha256(src.read_bytes()).hexdigest()==sources[n]['sha256']
        check.add(n)
    x,y,u,v=map(int,r['coordinates'].split())
    f=(here/'details')/(r['first']+'.png')
    f.parent.mkdir(exist_ok=True)
    angle=int(r['rotation'])%360
    temp=f.with_suffix('.v') if angle else f
    subprocess.run(['vips','crop',str(src),str(temp),str(x-80),str(y-62),str(u-x+160),str(v-y+124)],check=True)
    if angle:
        subprocess.run(['vips','rot',str(temp),str(f),'d'+str(360-angle)],check=True)
