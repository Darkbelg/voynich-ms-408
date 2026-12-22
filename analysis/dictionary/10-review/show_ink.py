"""Display a manually specified rectangle or reference sheet from ordinary Yale scans."""
import argparse
import csv
import json
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
with (ROOT / 'index.csv').open() as f:
    files = {int(r['order']): ROOT/r['file'] for r in csv.DictReader(f)}

@lru_cache(maxsize=3)
def original(n):
    return Image.open(files[int(n)])

def font():
    return ImageFont.truetype('DejaVuSans.ttf', 13)

def ruler(scan, box, zoom=1):
    left, top, right, bottom = box
    crop = original(scan).crop(box)
    w, h = round(crop.width * zoom), round(crop.height * zoom)
    out = Image.new('RGB', (w+96, h+48), 'white')
    out.paste(crop.resize((w, h)), (48, 24))
    draw = ImageDraw.Draw(out)
    step = 10 if zoom >= 1 else 20
    for i in range(-(-left//step)*step, right, step):
        x = 48+round((i-left)*zoom)
        for y, d in ((24, -1), (24+h, 1)):
            draw.line((x,y,x,y+5*d),fill='grey')
            if i%(5*step) == 0:
                draw.text((x,y+14*d),str(i),font=font(),anchor='mm',fill='black')
    for i in range(-(-top//step)*step, bottom, step):
        y = 24+round((i-top)*zoom)
        for x, d in ((48,-1), (48+w,1)):
            draw.line((x,y,x+5*d,y),fill='grey')
            if i%(5*step) == 0:
                draw.text((x+25*d,y),str(i),font=font(),anchor='mm',fill='black')
    return out

def sheet(rows, columns, width, height):
    out = Image.new('RGB', (columns*width, height*((len(rows)+columns-1)//columns)), 'white')
    draw = ImageDraw.Draw(out)
    for i,(label,n,(l,t,r,b),*angle) in enumerate(rows):
        x, y = i%columns*width, i//columns*height
        spot = original(n).crop((l-6,t-6,r+6,b+6))
        if angle and angle[0]:
            spot = spot.rotate(angle[0],resample=Image.Resampling.BICUBIC,
                               expand=True,fillcolor='white')
        s = min((width-6)/spot.width,(height-24)/spot.height,2)
        spot = spot.resize((round(spot.width*s),round(spot.height*s)))
        out.paste(spot,(x+(width-spot.width)//2,y+20+(height-22-spot.height)//2))
        # Retain the whole annotation even when the reader gave a long run.
        face = font()
        while face.getlength(label) > width-6 and face.size > 7:
            face = face.font_variant(size=face.size-1)
        draw.text((x+4,y+1),label,font=face,fill='black')
    return out

def draft(scan, folder, guides=False):
    """Word crops in the exact order drawn, without comparison or sorting."""
    from indexing import read_passage, VISUAL
    metadata = json.loads((VISUAL/'index.json').read_text())
    w,h = original(scan).size
    metadata['scans'] = {str(scan):dict(width=w,height=h)}
    lines, runs = read_passage(VISUAL/'readings'/f'{scan:03d}.txt',metadata)
    boxes = {f[0]:f[2] for line in lines for f in line['forms']}
    orders = {int(k):v for line in lines for k,v in line.get('memberOrder',{}).items()}
    rotations = {int(k):a for line in lines for k,a in line.get('rotations',{}).items()}
    if guides:
        # Reprint the reader's choices over the crops in the same order. No
        # measurements or comparisons of the images are made here.
        labels = []
        for raw in (VISUAL/'readings'/f'{scan:03d}.txt').read_text().splitlines():
            fields = raw.partition('|')[0].split()
            if not fields or fields[0].startswith(('#','!','@')) or fields[0] in ('near','parts'):
                continue
            if ':' not in fields[2]:
                labels.append('ink '+fields[2])
                continue
            tags = []
            for item in fields[2:]:
                code, points = item.split(':')
                code = code.partition('#')[0]
                if code == '+13':
                    code += '(' + str(points.count('/')) + ')'
                tags.append(code)
            labels.append(' '.join(tags))
        assert len(labels) == len(runs)
    rows = []
    for k,a,b,*_,family in runs:
        x,y,r,d = zip(*(boxes[j] for j in orders.get(k,range(a,b+1))))
        tag = f'{k//100%1000}.{k%100}'
        if k in rotations:
            tag += f' {rotations[k]}°'
        if family != f'Word {k}':
            tag += ' · ' + family.removeprefix('Word ')
        if guides:
            tag += '  ' + labels[len(rows)]
        rows.append((tag,scan,[min(x),min(y),max(r),max(d)],rotations.get(k)))
    for i in range(0,len(rows),54):
        width = 242 if guides else 197
        sheet(rows[i:i+54],6,width,98).save(folder/f'ink-{scan:03d}-{i//54+1}.png')

def references(folder):
    from indexing import read_passage
    visual = HERE/'visual'
    data = json.loads((visual/'index.json').read_text())
    forms = {}
    for name in data['lines']:
        line = json.loads((visual/name).read_text())
        for n,_,a,g,t in line['forms']:
            forms[n] = (line['scan'],a)
    for scan in sorted({n//1000000 for n in data['covers'].values() if n not in forms}):
        w,h = original(scan).size
        data['scans'] = {str(scan):dict(width=w,height=h)}
        lines,_ = read_passage(visual/'readings'/f'{scan:03d}.txt',data)
        for line in lines:
            for n,_,a,g,t in line['forms']:
                forms[n] = (scan,a)
    covers = [(g+' · '+str(n),*forms[n]) for g,n in data['covers'].items()]
    covers.append(('Crossed return · 303',3,[854,1394,974,1535]))
    sheet(covers,4,220,165).save(folder/'ink-ref.png')
    words = []
    for k,a,b,*rest in json.loads((visual/'words.json').read_text()):
        x,y,r,d = zip(*(forms[j][1] for j in range(a,b+1)))
        words.append((str(k)+' '+(rest[3] if len(rest)>3 else ''),forms[a][0],[min(x),min(y),max(r),max(d)]))
    for i in range(0,len(words),25):
        sheet(words[i:i+25],5,290,127).save(folder/f'ink-words{i//25+1}.png')

def details(scan, points, zoom):
    """Unmarked colour crops centred on manually supplied coordinates, in order."""
    w,h = 200,120
    columns = min(3,len(points))
    out = Image.new('RGB', (columns*(round(w*zoom)+96),
                           ((len(points)+columns-1)//columns)*(round(h*zoom)+48)), 'white')
    for index, pair in enumerate(points):
        x,y = map(int,pair.split(','))
        box = [x-w//2,y-h//2,x+w//2,y+h//2]
        frame = ruler(scan,box,zoom)
        out.paste(frame, (index%columns * frame.width, index//columns * frame.height))
    return out

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path,help='PNG path, or existing folder for --references')
    parser.add_argument('coords',type=int,nargs='*',help='scan left top right bottom')
    parser.add_argument('--zoom',type=float,default=1)
    parser.add_argument('--references',action='store_true')
    parser.add_argument('--draft',type=int,nargs='+',help='show hand-boxed runs in reading order')
    parser.add_argument('--guides',action='store_true',help='include handwritten group choices over each draft crop')
    parser.add_argument('--details',nargs='+',help='display specified x,y centres with rulers')
    args = parser.parse_args()
    if args.details and len(args.coords)==1:
        details(args.coords[0],args.details,args.zoom).save(args.out)
    elif args.draft:
        for n in args.draft:
            draft(n, args.out, args.guides)
    elif args.references:
        references(args.out)
    elif len(args.coords) == 5:
        ruler(args.coords[0],args.coords[1:],args.zoom).save(args.out)
    else:
        parser.error('specify a scan and four original coordinates')
