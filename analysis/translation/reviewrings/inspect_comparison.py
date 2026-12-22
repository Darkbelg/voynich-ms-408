"""Generate native-orientation crops of five passages from the Yale TIFFs."""
import csv
from hashlib import sha256
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CENTRES = {
    13: [(13005009,920,554,190,4),(13009016,1446,710,382,2)],
    88: [(88012011,1440,1220,190,4),(88008007,1322,990,305,2)],
    164: [(164024039,4910,1300,190,4)]}

def main():
    with (ROOT/'index.csv').open() as index:
        for record in csv.DictReader(index):
            scan = int(record['order'])
            if scan not in CENTRES:
                continue
            src = ROOT / record['file']
            assert sha256(src.read_bytes()).hexdigest() == record['sha256']
            with Image.open(src) as img:
                size = tuple(i//3 for i in img.size)
                img.resize(size,Image.Resampling.LANCZOS).save(HERE/f'{scan}-page.jpg',quality=90)
                for ink,x,y,w,k in CENTRES[scan]:
                    img.crop((x-760,y-465,x+760,y+465)).save(HERE/f'{ink}-context.png')
                    native = img.crop((x-w,y-90,x+w,y+90))
                    native.resize((2*k*w,180*k),Image.Resampling.NEAREST).save(HERE/f'{ink}-detail.png')

if __name__ == '__main__':
    main()
