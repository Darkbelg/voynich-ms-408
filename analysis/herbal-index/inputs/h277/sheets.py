"""Generate numbered screening sheets in a specified directory."""
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageOps, ImageStat


def sheet(dest, start, colour=False):
    width = 226 if colour else 335 if start < 66 else 227
    height = 335 if colour else int(width * 1.48)
    tiles = Image.new("L", (width * 5, height * 4), 240)
    for i in range(20):
        n = start + i
        if n > 334:
            break
        with Image.open(f"analysis/north-italy/origins/originals/h277/{n:03}.jpg") as src:
            if colour:
                # Locate faint yellow marks for follow-up in the original.
                src.thumbnail((222, 320))
                _, g, b = src.split()
                im = ImageChops.subtract(g, b)
                mid = ImageStat.Stat(im).mean[0]
                im = im.point(lambda x: 230 - (x - mid) * 9)
            else:
                im = ImageOps.autocontrast(src.convert("L"), cutoff=(1, 3))
                im.thumbnail((width - 4, height - 16))
        xy = (i % 5 * width, i // 5 * height)
        ImageDraw.Draw(tiles).text(xy, str(n), 0)
        tiles.paste(im, (xy[0], xy[1] + (13 if colour else 14)))
    stem = "c" if colour else ""
    tiles.save(dest / f"{stem}{start}.png")


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    destination.mkdir(exist_ok=True, parents=True)
    for number in range(1, 335, 20):
        sheet(destination, number)
    for number in (8, 28, 48):
        sheet(destination, number, colour=True)
