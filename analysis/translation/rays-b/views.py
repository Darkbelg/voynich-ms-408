"""Generate turned inspection crops and continuous rim strips from Yale 1006199."""
from hashlib import sha256
from pathlib import Path
from math import sin, cos, radians

from PIL import Image

here = Path(__file__).resolve().parent
path = here.parents[2] / 'images/126_69v_and_70r_1006199.tif'
x0, y0 = 4067, 1723
angles = [('W', 0), ('NW', 65), ('NE', 135), ('E', 180), ('SE', 247), ('SW', 322)]


def take(im, angle, scale=4):
    a = radians(angle)
    c, s = cos(a), sin(a)
    params = (c/scale, -s/scale, x0-300*c+93*s, s/scale, c/scale, y0-300*s-93*c)
    return im.transform((300*scale, 186*scale), Image.Transform.AFFINE,
                        params, Image.Resampling.BICUBIC)


def strip(im, center_x=4053, center_y=1723, scale=3):
    """Clockwise from north. Outer edge at top. Nearest pixel inspection only."""
    out = Image.new("RGB", (360*4*scale, 164*scale))
    pix = out.load()
    src = im.load()
    for x in range(out.width):
        t = radians(x/(4*scale))
        u, v = sin(t), -cos(t)
        for y in range(out.height):
            r = 340-y/scale
            pix[x,y] = src[round(center_x+r*u), round(center_y+r*v)]
    return out


if __name__ == '__main__':
    digest = (here / 'sources.sha256').read_text().split()[0]
    assert sha256(path.read_bytes()).hexdigest() == digest
    with Image.open(path) as im:
        for name, angle in angles:
            take(im, angle).save(here / (name+'.png'))
        im.crop((3600,1260,4530,2180)).save(here / 'centre.png')
        rim = strip(im)
        for k in range(4):
            rim.crop((1080*k, 0, 1080*(k+1), rim.height)).save(here / f'rim{k}.png')
