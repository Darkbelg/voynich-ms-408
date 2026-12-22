"""Reproduce the crops without rotation from the ordinary Yale TIFFs."""
import csv
from hashlib import sha256
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CENTRES = {'50003020': (2140,592), '50005014': (1481,715), '86004001': (898,594)}

def main():
    with (ROOT/'index.csv').open() as index:
        for record in csv.DictReader(index):
            scan = int(record['order'])
            if scan not in (50,86):
                continue
            src = ROOT / record['file']
            assert sha256(src.read_bytes()).hexdigest() == record['sha256']
            with Image.open(src) as img:
                for ink,(x,y) in CENTRES.items():
                    if int(ink[:2]) != scan:
                        continue
                    img.crop((x-640,y-320,x+640,y+320)).save(HERE/f'{ink}-context.png')
                    native = img.crop((x-175,y-85,x+175,y+85))
                    native.resize((1400,680),Image.Resampling.NEAREST).save(HERE/f'{ink}-detail.png')
                    dx,dy = {"50003020": (96,11), "50005014": (87,7), "86004001": (103,30)}[ink]
                    zoom = native.crop((dx,dy,dx+164,dy+103))
                    zoom.resize((1312,824),Image.Resampling.NEAREST).save(HERE/f"{ink}-zoom.png")
if __name__ == '__main__':
    main()
