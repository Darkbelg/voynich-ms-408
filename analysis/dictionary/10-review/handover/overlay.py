"""Show a submitted reading over an original without touching the dictionary."""
import argparse
import json
from pathlib import Path
import sys
import tempfile
from PIL import ImageDraw
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from indexing import VISUAL, read_passage
from show_ink import original

def display(scan, draft, region, output):
    atlas = json.loads((VISUAL/'index.json').read_text())
    source = original(scan)
    atlas['scans'] = {str(scan):dict(width=source.width,height=source.height)}
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder)/f'{scan:03}.txt'
        copy.write_text(draft.read_text())
        lines, words = read_passage(copy,atlas)
    print(len(words), 'runs,', sum(len(line['forms']) for line in lines), 'locations')
    x,y,r,b = region
    sheet = source.crop(region).resize((2*(r-x),2*(b-y)))
    pen = ImageDraw.Draw(sheet, 'RGBA')
    def guide(box, color):
        a,t,c,d = box
        pen.rectangle((2*(a-x),2*(t-y),2*(c-x),2*(d-y)), outline=color)
    for line in lines:
        for location, _, box, _, _ in line['forms']:
            guide(box,(28,92,145,230))
            for part in line['parts'].get(str(location),[]):
                guide(part,(154,39,30,190))
        for box, _ in line['other']:
            guide(box,(66,97,35,210))
    with output.open('xb') as f:
        sheet.save(f,'PNG')

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scan',type=int)
    p.add_argument('draft', type=Path)
    p.add_argument('region',nargs=4,type=int)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    display(a.scan,a.draft,a.region,a.output)
