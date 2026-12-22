#!/usr/bin/env python3
"""Two comparison figures: our sign photographs above the Cappelli page regions they were paired with."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'figures')
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
def stack(parts, out, width=1400):
    ims = []
    for label, path, box in parts:
        im = Image.open(os.path.join(HERE, path)).convert('RGB').crop(box)
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        ims.append((label, im))
    H = sum(im.height + 44 for _, im in ims) + 8
    canvas = Image.new('RGB', (width + 16, H), (250, 249, 245)); d = ImageDraw.Draw(canvas); y = 6
    for label, im in ims:
        d.text((10, y + 8), label, fill=(30, 30, 30), font=font); y += 40
        canvas.paste(im, (8, y)); y += im.height + 4
    canvas.save(os.path.join(OUT, out)); print(out, canvas.size)
stack([('MS 408, six examples of the sign we call G75 (orange rule = the sign)', 'voynich/signs-6.png', (68, 222, 1602, 436)),
       ('Cappelli 1929, p. XXIV: signs II (con, com, cum, cun) and III (us, os, is, s)', 'tiles/c0028-a.jpg', (190, 350, 1180, 540)),
       ('Cappelli 1929, p. 68: entries beginning with the sign', 'tiles/c0162-a.jpg', (150, 300, 1300, 1060))], 'g75-and-the-9-sign.png')
stack([('MS 408, six examples of G1', 'voynich/signs-1.png', (68, 4, 1602, 218)),
       ('MS 408, six examples of G54', 'voynich/signs-2.png', (68, 222, 1602, 436)),
       ('Cappelli 1929, p. 425: handwritten forms of the numeral 4', 'tiles/c0519-a.jpg', (30, 140, 1180, 1010))], 'g1-g54-and-the-numeral-4.png')
