"""Show the editor's hand-entered guides over the entire colour photograph."""
import argparse
import csv
import json
import tempfile
from pathlib import Path
from PIL import ImageDraw
from packet import ROOT, original, ruler
from indexing import VISUAL, read_passage


def packet(scan):
    folder = Path(tempfile.mkdtemp(prefix=f'ms408-extent-{scan:03}-'))
    with (ROOT/'index.csv').open() as f:
        source = next(r for r in csv.DictReader(f) if int(r['order']) == scan)
    w, h = original(scan).size
    atlas = json.loads((VISUAL/'index.json').read_text())
    atlas['scans'] = {str(scan): dict(width=w, height=h)}
    lines, _ = read_passage(VISUAL/'readings'/f'{scan:03}.txt', atlas)
    notes = [f"Scan {scan}, {source['file']}, {source['yale_original_url']}"]
    zoom = .94
    panels = [(l,t,r,b) for t,b in ((0,h//3+112),(h//3-112,2*h//3+112),(2*h//3-112,h))
              for l,r in ((0,w//2+140),(w//2-140,w))]
    for i, (l,t,r,b) in enumerate(panels, 1):
        page = ruler(scan, (l,t,r,b), zoom)
        page.save(folder/f'plain{i}.png')
        canvas = page.crop((48,24,page.width-48,page.height-24))
        pen = ImageDraw.Draw(canvas, 'RGBA')
        for line in lines:
            for _,_,(x,y,a,d),_,_ in line['forms']:
                area = [round((x-l)*zoom), round((y-t)*zoom),
                        round((a-l)*zoom), round((d-t)*zoom)]
                pen.rectangle(area, outline=(0,70,200,192), fill=(0,120,255,37))
        page.paste(canvas, (48,24))
        page.save(folder/f'view{i}.png')
        notes.append(f'view{i}.png and plain{i}.png   {l},{t},{r},{b}')
    (folder/'source.txt').write_text('\n'.join(notes)+'\n')
    print(folder)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scan', type=int)
    packet(parser.parse_args().scan)
