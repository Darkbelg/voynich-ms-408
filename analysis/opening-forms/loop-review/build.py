"""Reproduce the lossless details, display stretches and dictionary shortlist."""
import csv, hashlib, json
from pathlib import Path
from PIL import Image, ImageOps

here = Path(__file__).resolve().parent
root = here.parents[2]
out = here / 'site/dist'
out.mkdir(parents=True, exist_ok=True)

def rows(path, delim=','):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter=delim))

def table(path, data):
    with path.open('w', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=data[0].keys())
        w.writeheader()
        w.writerows(data)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

yale = {int(r['order']): r for r in rows(root / 'index.csv')}
spots = rows(here / 'spots.tsv', '\t')
sources, derived, images = [], [], {}
def source(path, sha, url, credit, version, date='2026-12-18'):
    assert digest(root/path) == sha, path
    sources.append(dict(file=path,sha256=sha,original=url,credit=credit,version=version,retrieved=date))
    return Image.open(root/path)

def original(n):
    if n not in images:
        r = yale[n]
        images[n] = source(r['file'],r['sha256'],r['yale_original_url'],
                           'Yale University Library, Beinecke MS 408',r['image_id'])
    return images[n]

def save(im, name, path, box, processing='Native RGB'):
    im.save(out/name)
    derived.append(dict(file=name,sha256=digest(out/name),original=path,
                        xyxy_exclusive=','.join(map(str,box)),display=processing))

def crop(n, name, box):
    save(original(n).crop(box),name,yale[n]['file'],box)

# The input records describe windows. Their IDs are not character indices.
observations = rows(root/'analysis/dictionary/09-structures/crests/observations.csv')
shortlist = []
for r in observations:
    c = r['first']
    if len(c)!=4 or c[1]!='N' or c[2] not in 'HOF': continue
    idx = int(r['scan'])
    shortlist.append({**{k:r[k] for k in ('id','scan','box','turn','original','first','second')},
                      'file':yale[idx]['file'],'sha256':yale[idx]['sha256'],
                      'url':yale[idx]['yale_original_url']})
table(here/'queue.csv',shortlist)
assert {r['id'] for r in shortlist if r['scan'] in ('15','16')} <= {s['window'] for s in spots}
for s in spots:
    n,x,y = map(int,(s['scan'],s['x'],s['y']))
    s.update(folio='f'+yale[n]['yale_label'],key=f'{n}-{x}-{y}')
    crop(n,s['key']+'.png',(x-105,y-105,x+225,y+75))

# x,y at the upper left, exclusive right and bottom. Include contextual rows.
strips = [
 (135,'bends-row',(320,2490,1920,2930)),(185,'shafts-row',(220,90,2210,670)),
 (159,'tops-row',(340,540,1530,990)),(159,'tops-lower',(340,1330,1530,1780)),
 (185,'turn-left',(850,145,1110,345)),(185,'two-legs',(1722,100,1982,300)),
 (135,'two-bends',(393,2640,683,2810)),(135,'one-bend',(893,2652,1183,2822)),
 (15,'recto',(435,232,1255,581)),(16,'verso',(536,756,1576,1096)),
 (16,'first',(525,284,1265,594)),(17,'left',(310,1030,855,1430)),
 (17,'right',(1620,1120,2165,1520)),(18,'next',(920,380,1680,785)),
 (159,'line',(860,320,1970,625)),(159,'five',(445,675,958,891)),
 (159,'thirteen',(475,1480,988,1696)),(159,'fifteen',(960,1635,1620,1876)),
 (20,'nine',(1340,425,1760,730)),(31,'sixteen',(1130,1100,1490,1380)),
 (101,'fifty',(1080,1320,1510,1665)),(186,'late',(1790,340,2540,639)),
 (160,'lower',(1120,2200,1650,2570)),(161,'inside',(630,1740,1470,2070)),
 (161,'plain',(1080,2560,1640,2880)),(160,'top',(700,335,1320,925))]
for n,name,box in strips:
    crop(n,name+'.png',box)
for r in rows(root/'multispectral/lazarus.csv'):
    if r['folio']!='f8r' or r['capture'] not in ('004','007','017'):continue
    path = 'multispectral/f8r/raw/'+r['file']
    im = source(path,r['sha256'],r['original'],'The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology, Beinecke Rare Book & Manuscript Library MS 408, f8r','2014 '+r['code']+' '+r['capture'])
    for side,box in [('left',(3300,4600,3960,5580)),('right',(3420,2100,4020,3060))]:
        part = im.crop(box).transpose(Image.Transpose.ROTATE_270)
        a,b = part.getextrema()
        part = part.convert('I').point(lambda x:(x-a)*(255/(b-a))).convert('L')
        part = ImageOps.autocontrast(part,cutoff=1)
        save(part,side+r['capture']+'.png',path,box,
             f'90 deg clockwise, 16-bit range {a}–{b} to 8-bit, Pillow autocontrast 1% at each end')
table(here/'sources.csv',sources)
table(here/'crops.csv',derived)
(out/'data.js').write_text('const data = '+json.dumps(dict(spots=spots,sources=sources,crops=derived),ensure_ascii=False)+';\n')
print(len(shortlist),'leads,',len(spots),'review spots,',len(derived),'images')
