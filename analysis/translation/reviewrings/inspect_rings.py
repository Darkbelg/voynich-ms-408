"""Reproduce three views of each site from Yale's unaltered colour TIFF."""
import csv
from hashlib import sha256
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# central position x,y, CCW rotation in degrees to make the ring readable left to right
VIEWS = {127:(2825,696,44), 130:(8091,1674,97),
         131:(4631,2573,177), 134:(735,1483,-75)}

def main():
    with (ROOT/'index.csv').open() as index:
        for record in csv.DictReader(index):
            scan = int(record['order'])
            if scan not in VIEWS:
                continue
            src = ROOT / record['file']
            assert sha256(src.read_bytes()).hexdigest() == record['sha256']
            x,y,a = VIEWS[scan]
            with Image.open(src) as img:
                region = img.crop((x-640,y-640,x+640,y+640))
                w,h = (156,116) if scan in (127,131) else (80,160)
                native = img.crop((x-w,y-h,x+w,y+h))
                native.resize((8*w,8*h),Image.Resampling.NEAREST).save(HERE/f"{scan}-native.png")
            rotated = region.rotate(a, resample=Image.Resampling.BICUBIC)
            rotated.crop((120,320,1160,960)).save(HERE/f'{scan}-context.png')
            rotated.crop((472,536,808,744)).resize((1344,832),Image.Resampling.NEAREST).save(HERE/f'{scan}-detail.png')
if __name__ == '__main__':
    main()
