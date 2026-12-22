"""Make an isolated display packet. The editor supplies every crop by hand."""
import argparse
import csv
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from show_ink import ruler, references, ROOT, original
from PIL import Image

def packet(scan, boxes, check=False, edge=False):
    out = Path(tempfile.mkdtemp(prefix=f'ms408-{scan:03}-'))
    instructions = 'EDGE.md' if edge else 'CHECK.md' if check else 'READER.md'
    shutil.copyfile(HERE/instructions, out/instructions)
    with (ROOT/'index.csv').open() as f:
        source = next(r for r in csv.DictReader(f) if int(r['order']) == scan)
    w, h = original(scan).size
    ruler(scan, (0, 0, w, h), min(1100/w, 1200/h)).save(out/'page.png')
    notes = [f"Scan {scan}, {source['file']}, {source['yale_original_url']}"]
    for i,box in enumerate(boxes,1):
        a,b,c,d,z = box.split(',')
        l,t,r,y = map(int,(a,b,c,d))
        if not (0 <= l < r <= w and 0 <= t < y <= h and 0 < float(z) <= 6):
            raise ValueError(f'Outside image or display limits: {box}')
        ruler(scan,(l,t,r,y),float(z)).save(out/f'view{i}.png')
        notes.append(f'view{i}.png   {box} (left,top,right,bottom,zoom)')
    if not (check or edge):
        references(out)
        for i in range(1,5):
            (out/f'ink-words{i}.png').rename(out/f'words{i}.png')
        with Image.open(out/'ink-ref.png') as im:
            im.crop((0,0,880,1155)).save(out/'signs.png')
    (out/'source.txt').write_text('\n'.join(notes)+'\n')
    print(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--edge',action='store_true',help='Supply a margin for independent inspection')
    p.add_argument('--check',action='store_true',help='Supply only the photograph and independent inspection instructions')
    p.add_argument('scan',type=int)
    p.add_argument('box',nargs='+',help='left,top,right,bottom,zoom in original pixels')
    args=p.parse_args()
    packet(args.scan,args.box,args.check,args.edge)
