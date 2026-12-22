"""Recreate the comparison sheets and local readings using the f115r TIFF."""
from photos import P, crops, crop, read, save, sheet, ms, r, sha
from collections import Counter
from PIL import Image, ImageDraw, ImageFont, features

def panel(ink, label):
    return dict(r[str(ink)], code=label)

def region(label, ids, l, t, right, bottom):
    return dict(scan=203, ink=ids, code=label, left=l, top=t, right=right, bottom=bottom)

def labelled_sheet(items, dst, n, w, h, z):
    # Leave only the left-hand caption blank on the photographic template.
    # The original codes stay in panels.tsv, including the tip modifiers.
    if not features.check('raqm'):
        raise RuntimeError('Pillow needs libraqm to shape upper-tip variants')
    face = ImageFont.truetype(str(P/'../../font/MS408Forms.ttf'), 31)
    caption = ImageFont.truetype('DejaVuSans-Bold.ttf', 15)
    sheet([dict(row, code='') for row in items], dst, n, w, h, z)
    with Image.open(dst) as image:
        draw = ImageDraw.Draw(image)
        # reader-guide/plates.py uses 33px titles and a 6px gap between tiles.
        for i, row in enumerate(items):
            signs, _, label = row['code'].partition('   ')
            x, y = (i % n)*(w+6)+6, (i // n)*(h+33+6)
            draw.text((x, y+26), signs, font=face, anchor='ls', fill='#203f36')
            draw.text((x+face.getlength(signs)+10, y+21), label, font=caption,
                      anchor='ls', fill='#203f36')
        image.save(dst)

def make():
    for part in [
        ("first",90,55,1470,340), ("row19",1150,1170,1250,368),
        ("beside",1689,199,560,345), ("matched",1675,1298,565,178),
        ("earlier",480,1240,475,190), ("whole19",130,1136,2258,436),
        ("row29",725,1815,900,435)
    ]:
        crop(*part)
    save('lines.tsv',crops)
    sheets = []
    def plate(name,items,n,w,h,z,draw=labelled_sheet):
        dst = P/(name+'.png')
        draw(items,dst,n,w,h,z)
        for index,row in enumerate(items,1):
            sheets.append(dict(sheet=dst.name, panel=index, **row, sha256=sha(dst)))
    plate('tips', [
        panel(131001,'△₁   Bare tip'), panel(131026,'△₂   Left loop'),
        panel(203019057,'△₁   Bare tip'), panel(203019043,'△₂   Left loop')
    ], 2, 272, 238, 2.45)
    plate('bars', [
        panel(131222,'◣₁   Bare tip'), panel(203015012,'◣₂   Left loop'),
        region('■ ◆   Side by side','131149–50',1890,309,1980,370),
        panel(203013051,'◤   One shaft')
    ], 2, 306, 218, 2.8)
    plate('positions', [
        region('f115r   ·   row 19','203019016–022',715,1289,925,1401),
        region('f115r   ·   row 19','203019048–054',1765,1344,1979,1455),
        region('f115r   ·   row 19','203019055–061',1997,1330,2192,1454)
    ], 1, 494, 256, 2.0, draw=sheet)
    plate('same-place', [
        region('△₁   Line 19','203019055–061',1997,1330,2192,1454),
        region('△₂   Line 29','203029018–024',937,1965,1157,2103)
    ], 2, 330, 208, 1.49)
    plate('left-ends', [
        panel(131001,'△₁'),panel(131026,'△₂'),
        panel(203019057,'△₁'),panel(203019043,'△₂')
    ], 4, 161, 185, 2)
    save('panels.tsv',sheets)

def compare():
    agents = [read(P/(a+'.tsv')) for a in ('a','b')]
    rows = []
    for m, a, b in zip([m for m in ms if m[2] in r], *agents, strict=True):
        assert m[2]==a['ink']==b['ink']
        assert m[3]==a['code']==b['code']
        family = '◬' if m[4]=='G7b' else 'G7m' if m[4]=='G7m' else m[5]
        suffix = {('N','N'):'₁',('R','R'):'₂'}.get((a['left'],b['left']),'?')
        rows.append(dict(ink=m[2], run=m[1], group=m[4] or m[3],
                         left_a=a['left'], left_b=b['left'], right_a=a['right'], right_b=b['right'],
                         display=family+suffix, **{k:r[m[2]][k] for k in ('left','top','right','bottom')}))
    save('labels.tsv',rows)
    print(Counter(x['display'] for x in rows))

if __name__ == '__main__':
    compare()
    make()
