"""Generate numbered contact sheets for the shelf review, outside the archive."""
import csv
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

def main(book, first=1, last=None, columns=10, rows=10, width=120, height=156):
    shelf = Path(__file__).resolve().parents[3] / 'manuscript-shelf'
    with (shelf / 'views.tsv').open() as f:
        entries = [r for r in csv.DictReader(f, delimiter='\t') if r['id'] == book]
    assert entries, book
    pages = entries[first-1:last]
    n = rows * columns
    out = Path(tempfile.mkdtemp(prefix='ms408-' + book + '-'))
    for i in range(0, len(pages), n):
        block = pages[i:i+n]
        image = Image.new('RGB', (columns*width, ((len(block)+columns-1)//columns)*(height+15)), '#eee')
        draw = ImageDraw.Draw(image)
        for j, entry in enumerate(block):
            x, y = j%columns*width, j//columns*(height+15)
            with Image.open(shelf/entry['thumb']) as p:
                p.thumbnail((width-2,height))
                image.paste(p, (x+(width-p.width)//2,y))
            draw.text((x+4, y+height), entry['view'], fill='black')
        dest = out / (block[0]['view'] + '-' + block[-1]['view'] + '.jpg')
        image.save(dest, quality=90)
        print(dest, flush=True)

if __name__ == '__main__':
    main(sys.argv[1], *map(int, sys.argv[2:]))
