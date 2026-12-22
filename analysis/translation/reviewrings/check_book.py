"""Audit the recorded sites against the current shared visual inventory.
This script reads no alternate transcription and writes no book data.
"""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CURRENT = ROOT/'analysis/dictionary/10-review/visual/symbols/current'

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save_rows(path,data):
    with path.open('w') as f:
        table = csv.DictWriter(f, fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        table.writeheader()
        table.writerows(data)

def make_grid(forms, words, src):
    # All G54 and G63 positions on the same outer band, including the disputed site.
    picked = [r for r in forms if r['scan']=='127' and 1<=int(r['segment'])<=13 and r['code'] in ('G54','G63')]
    width = 280
    height = 265
    grid = Image.new("RGB", (width*4,height*((len(picked)+3)//4)), '#f5f2e9')
    draw = ImageDraw.Draw(grid)
    font = ImageFont.load_default(size=17)
    grid_rows = []
    with Image.open(src) as img:
        for i,row in enumerate(picked):
            x0,y0,x1,y1 = map(int,row['box'].split())
            x,y = (x0+x1)//2, (y0+y1)//2
            angle = int(words[row['word']]['rotation'])
            region = img.crop((x-84,y-84,x+84,y+84))
            detail = region.rotate(angle, resample=Image.Resampling.BICUBIC).crop((39,46,129,122))
            X,Y = (i%4)*width, (i//4)*height
            grid.paste(detail.resize((270,228), Image.Resampling.NEAREST), (X+5,Y+32))
            draw.text((X+8,Y+5),row['ink'],font=font,fill='#36271b')
            grid_rows.append(dict(ink=row['ink'],box=row['box'],book_code=row['code'],rotation=angle))
    grid.save(HERE/'127-comparison.png')
    save_rows(HERE/'127-comparison.tsv',grid_rows)

def main():
    first = [r for name in ('first-pass','plant','comparison') for r in rows(HERE/f'{name}.tsv')]
    assert len({r['ink'] for r in first}) == len(first) == 44
    selected = {r['scan'] for r in first}
    forms = [r for r in rows(CURRENT/'locations.tsv') if r['scan'] in selected]
    words = {r['word']:r for r in rows(CURRENT/'words.tsv') if r['scan'] in selected}
    key = {r['code'] for r in rows(CURRENT/'key.tsv')}
    held = {r['ink'] for r in rows(CURRENT/'held.tsv')}
    checked = []
    for r in first:
        matches = [f for f in forms if f['ink'] == r['ink']]
        assert len(matches) == 1
        f = matches[0]
        w = words[f['word']]
        assert f['box']==r['original_box_xyxy']
        assert f['ink'] in w['ink'].split() and f['code'] in key and f['ink'] not in held
        checked.append(dict(ink=f['ink'],first_fit=r['guide_fit'],book_code=f['code'],aliases=f['aliases'],
            part=f['part'],variant=f['variant'],slants=f['slants'],return_variant=f['return_variant'],
            contact=f['contact'],tentative=f['tentative'],book_note=f['note'],word=f['word'],
            whole_run_ink=w['ink'],before_run=w['before'],after_run=w['after'],run_status=w['status']))
    assert {'130145010','134009007','13009015'} <= held
    save_rows(HERE/'book-check.tsv',checked)
    with (ROOT/'index.csv').open() as index:
        sources = [r for r in csv.DictReader(index) if r['order'] in selected]
    save_rows(HERE/'sources.tsv',sources)
    make_grid(forms, words, ROOT / next(r['file'] for r in sources if r['order']=='127'))

if __name__ == '__main__':
    main()
