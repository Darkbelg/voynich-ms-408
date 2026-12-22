"""Side-by-side pictures for REPORT.md, cut from the originals into register/report/."""
import csv
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parents[1]; P = A.parents[1]; O = A / 'register/report'; O.mkdir(exist_ok=True)
SC = {int(r['order']): r['file'] for r in csv.DictReader(open(P / 'index.csv'))}
def cut(src, box):
    f = (P / SC[src] if (P / SC[src]).exists() else P / 'images' / SC[src]) if isinstance(src, int) else P / src
    return Image.open(f).convert('RGB').crop(box) if box else Image.open(f).convert('RGB')
def sheet(name, parts, h=620, gap=14):
    ims = [cut(*p) for p in parts]; ims = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in ims]
    s = Image.new('RGB', (sum(i.width for i in ims) + gap * (len(ims) - 1), h), 'white'); x = 0
    for i in ims: s.paste(i, (x, 0)); x += i.width + gap
    s.save(O / name, quality=88); print(name, s.size)
sheet('f54v-comfrey.jpg', [(108, (1200, 1000, 2750, 2800)), (108, (1950, 1080, 2250, 1320)), ('analysis/north-italy/us/originals/m873/m873.032v.jpg', (73, 204, 373, 582))])
sheet('f2v-water-lily.jpg', [(6, (0, 0, 2800, 3769)), (6, (1700, 60, 2600, 960)), ('analysis/herbal-index/inputs/well336/pages/scan-024.jpg', (75, 323, 531, 818)), ('analysis/herbal-index/inputs/rome/pages/r-355.jpg', (0, 0, 1178, 759))])
t = Image.open(O / 'f2v-water-lily.jpg'); r = cut(6, (200, 3250, 2650, 3700)); r = r.resize((t.width, round(r.height * t.width / r.width)), Image.LANCZOS)
s = Image.new('RGB', (t.width, t.height + 14 + r.height), 'white'); s.paste(t, (0, 0)); s.paste(r, (0, t.height + 14)); s.save(O / 'f2v-water-lily.jpg', quality=90)
sheet('pairs.jpg', [(180, (6445, 310, 7995, 1276)), (64, (0, 0, 2849, 3769)), (180, (2878, 2202, 3985, 3538)), (74, (0, 0, 2882, 3769))])
sheet('f78v-f81r.jpg', [(142, (1620, 1500, 2730, 2600)), (147, (100, 1540, 1210, 2640))], h=700, gap=4)
sheet('f76v-strip.jpg', [(s, (300, 500, 760, 2600)) for s in (156, 154, 150, 146)] + [(138, (330, 500, 900, 2600))], h=900)
