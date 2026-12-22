"""Supply the full colour image, fixed overlapping views and visual proofs to a reviewer."""
from pathlib import Path
import argparse
import shutil
import csv
import tempfile
from packet import HERE, ROOT, original, ruler
from show_ink import draft

def prepare(scan, refs):
    folder=Path(tempfile.mkdtemp(prefix=f'ms408-verify-{scan:03}-'))
    shutil.copyfile(HERE/'VERIFY.md',folder/'VERIFY.md')
    with (ROOT/'index.csv').open() as f:
        source=next(r for r in csv.DictReader(f) if int(r['order'])==scan)
    w,h=original(scan).size
    ruler(scan,(0,0,w,h),min(1100/w,1260/h)).save(folder/'page.png')
    notes=[f"Scan {scan}, {source['file']}, {source['yale_original_url']}",'Original pixel bounds, right and lower limits exclusive']
    for i,(l,t,r,b) in enumerate(((l,t,r,b) for t,b in ((0,h//3+112),(h//3-112,2*h//3+112),(2*h//3-112,h)) for l,r in ((0,w//2+140),(w//2-140,w))),1):
        ruler(scan,(l,t,r,b),.94).save(folder/f'view{i}.png')
        notes.append(f'view{i}.png   {l},{t},{r},{b}')
    for name in ['signs.png']+[p.name for p in sorted(refs.glob('words*.png'))]:
        shutil.copyfile(refs/name,folder/name)
        notes.append(name)
    draft(scan, folder, guides=True)
    proofs=sorted(folder.glob('ink-*.png'),key=lambda p:int(p.stem.split('-')[-1]))
    for i,file in enumerate(proofs,1):
        name=f'proof{i}.png'
        file.rename(folder/name)
        notes.append(name)
    shutil.copyfile(HERE.parent/'visual'/'readings'/f'{scan:03d}.txt',folder/'draft.txt')
    (folder/'source.txt').write_text('\n'.join(notes)+'\n')
    print(folder)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('references',type=Path)
    p.add_argument('scans',nargs='+',type=int)
    args=p.parse_args()
    for n in args.scans:
        prepare(n,args.references)
