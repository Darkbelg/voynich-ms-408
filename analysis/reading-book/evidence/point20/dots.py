"""Find small isolated dark spots in original colour photographs."""
from pathlib import Path
import csv
import hashlib
import json
import re
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOOK = HERE.parents[1] / "readings.js"
PAGES = json.loads(BOOK.read_text().split("=", 1)[1].strip().rstrip(";"))["pages"]


def spots(photo, level=120):
    width, height = photo.size
    green = photo.getchannel("G").tobytes()
    # Ignore 150 px at edges, but retain margins and space below the text.
    border = 150
    offsets = [dy * width + dx for dy in (-1, 0, 1) for dx in (-1, 0, 1)]
    dark = re.compile(b"[\x00-" + bytes([level]) + b"]")
    active = {m.start() for m in dark.finditer(green, border*width, (height-border)*width)
              if border <= m.start() % width < width-border}
    while active:
        stack = [active.pop()]
        group = []
        while stack:
            pos = stack.pop()
            group.append(pos)
            for offset in offsets:
                if pos + offset in active:
                    active.remove(pos + offset)
                    stack.append(pos + offset)
        if not 5 <= len(group) <= 28:
            continue
        ys, xs = zip(*(divmod(i, width) for i in group))
        w, h = max(xs)-min(xs)+1, max(ys)-min(ys)+1
        if min(w,h) < 2 or max(w,h)>7 or 2*len(group)<w*h:
            continue
        centre = min(group, key=lambda p: (green[p], p))
        y, x = divmod(centre, width)
        if green[centre] > 70 or min(x,y,width-x,height-y)<border+10:
            continue
        # Reject any second component within 4 px of this rectangle.
        region = [j*width+i for j in range(min(ys)-4,max(ys)+5)
                  for i in range(min(xs)-4,max(xs)+5)]
        if sum(green[i] <= level for i in region) != len(group):
            continue
        yield x,y,w,h,len(group),*photo.getpixel((x,y))


def gaps(page):
    """Estimate the local body height from the three nearest low forms."""
    from statistics import median
    offset = 0
    for line, kind, runs in page["lines"]:
        small = []
        for run in runs:
            for sign in run[5]:
                l, t, r, b = sign[5]
                if b-t <= 30:
                    small.append(((l+r)/2, (t+b)/2))
        for a, b in zip(runs, runs[1:]):
            offset += len(a[5])
            left = max(z[5][2] for z in a[5])
            right = min(z[5][0] for z in b[5])
            mid = (left+right)/2
            if left >= right or not small:
                continue
            near = sorted(small, key=lambda p: abs(mid-p[0]))[:3]
            y = round(median(p[1] for p in near))
            yield line, a[5][-1][0], b[5][0][0], left, right, y, " ".join(page["evidence"][offset-1][:2])
        offset += len(runs[-1][5])


def matches(x, y, rectangles, shift=0):
    return [r for r in rectangles if r[3] <= x < r[4] and abs(y-r[5]-shift) <= 12]


if __name__ == "__main__":
    index = list(csv.DictReader((ROOT / "index.csv").open()))
    with (HERE/"spots.tsv").open("w") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow("scan x y w h pixels red green blue line left_ink right_ink x0 x1 centre_y division".split())
        for scan in (203,204,205):
            page = PAGES[scan-1]
            path = ROOT / page["source"]
            assert hashlib.sha256(path.read_bytes()).hexdigest() == index[scan-1]["sha256"]
            photo = Image.open(path)
            coords = sorted(spots(photo),key=lambda p:p[1])
            rectangles = list(gaps(page))
            for spot in coords:
                match = matches(*spot[:2], rectangles)
                writer.writerow([scan,*spot,*(match[0] if match else [""]*7)])
            print(scan, len(coords), "spots", len(rectangles), "gaps")
            if scan == 205:
                signs = {z[0]: z for _, _, runs in page["lines"] for run in runs for z in run[5]}
                print("G54 to G87", [r for r in rectangles
                                     if signs[r[1]][1]=="G54" and signs[r[2]][1]=="G87"])
                for ink in (205021033, 205021034, 205022032):
                    left, top, right, bottom = signs[ink][5]
                    for level in (95, 120, 145):
                        square, x, y = min(((x-1380)**2 + (y-1310)**2, x, y)
                                           for x in range(left, right) for y in range(top, bottom)
                                           if photo.getpixel((x, y))[1] <= level)
                        print(ink, level, x, y, round(square**0.5, 1))
            for shift in (-30,0,30):
                print("shift",shift,[s[:2] for s in coords if matches(*s[:2],rectangles,shift)])
