import csv, hashlib
from pathlib import Path
from PIL import Image
root=Path('../../..')
def read(p,sep=','):
    with open(p) as f: return list(csv.DictReader(f,delimiter=sep))
dev={int(r['scan']):r['group'] for r in read('../10-checks/split.csv') if r['split']=='development'}
nav={int(r['scan']):r for r in read('../coordination/development-navigation.csv')}
paths=[Path('..')/s.split()[1] for s in open('../coordination/development-v1.sha256').readlines()[:6]]
tables=[read(p.parent/'spans.tsv','\t') for p in paths]
assert all(int(r['scan']) in dev for t in tables for r in t)
# Run envelope with extra surrounding context to inspect competing attachments.
windows=[(3,350,240,2650,850),(61,120,240,1840,840),(105,160,2040,1100,2580),(128,1050,220,2230,1090),(135,1370,160,2700,840),(159,150,180,1230,850),(183,100,10,2500,570)]
index={int(r['order']):r for r in read(root/'index.csv') if int(r['order']) in dev}
if __name__=='__main__':
    with open('sources.md','w') as f,open('windows.csv','w') as g:
        w=csv.writer(g);w.writerow('view scan group panel left top right bottom'.split())
        print('# Source register · 2026-12-17\n\nYale University Library, Beinecke MS 408. Indexed TIFFs, accessed locally on this date. Original download dates unknown. The TIFF identifier is the version available. Views are unscaled crops with exclusive right and bottom bounds.\n',file=f)
        for i,(s,*box) in enumerate(windows,1):
            r=index[s]; p=root/r['file']; n=nav[s]; assert s in dev and box[0]>=int(n['left']) and box[2]<=int(n['right'])
            assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
            Image.open(p).crop(box).save(f'views/{i}.png')
            w.writerow([i,s,dev[s],n['panel'],*box])
            print(f"- [{i}](views/{i}.png) · [{s} f{n['panel']}]({p}) {box} · [Yale {r['image_id']}]({r['yale_original_url']}) · SHA-256 `{r['sha256']}`",file=f)
    for p,t in zip(paths,tables):print(p,len(t),sum(r['gap_px']!='' for r in t))
