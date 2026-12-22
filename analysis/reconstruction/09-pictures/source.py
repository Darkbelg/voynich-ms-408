import csv,hashlib,random,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
def rows(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t' if str(p).endswith('.tsv') else ','))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha('../coordination/development-v1.sha256')=='226794b902cd8ea03370f24aa2d45ea15ead70fec81f6eb904f0ac0b3ccfedd0'
for l in open('../coordination/development-v1.sha256'):
    h,p=l.strip().split('  ')
    assert sha('../'+p)==h
dev={int(r['scan']):r['group'] for r in rows('../10-checks/split.csv') if r['split']=='development'}
nav=rows('../coordination/development-navigation.csv')
assert {int(r['scan']) for r in nav}==set(dev)
sample=[135,136,159,160,161,162,175,176,177,178,183]
assert set(sample)<=set(dev)
idx={int(r['order']):r for r in rows('../../../index.csv') if int(r['order']) in sample}
def path(n):return '../../../'+idx[n]['file']
def source(n):
    assert n in dev and sha(path(n))==idx[n]['sha256']
    return Image.open(path(n))
if __name__=='__main__':
    with open('sources.md','w') as f:
        print('# Offline source register · 2026-12-17\n\nYale University Library, Beinecke MS 408. Original TIFFs already local. Acquisition date unknown unless recorded in linked inventory. Date above is the date of local verification. Version identified by image ID and SHA-256. [Index](../../../index.csv) and [released development geometry](../coordination/development-navigation.csv).\n',file=f)
        for n,r in idx.items():
            im=source(n)
            print(f"- {n} · {dev[n]} · {', '.join(a['panel'] for a in nav if int(a['scan'])==n)} · [local]({path(n)}) · [Yale {r['image_id']}]({r['yale_original_url']}) · `{r['sha256']}`",file=f)
            im.thumbnail((2000,530))
            im.save(f'private/{n}.jpg',quality=90)
