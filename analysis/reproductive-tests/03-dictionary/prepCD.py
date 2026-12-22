"""Rebuild from the two Yale TIFFs, running python3 -B prepCD.py here."""
import csv
from packets import Image, ImageDraw, packet, page

C = (45, 120, 2470, 1100)
D = (940, 1170, 2710, 2410)
places = [
    (60, 480, 155, 540),
    (433, 381, 490, 443), (490, 365, 630, 443),
    (607, 531, 672, 603),
    (715, 385, 845, 469), (845, 418, 942, 493),
    (1002, 396, 1108, 466), (1108, 407, 1220, 482),
    (1278, 393, 1405, 499), (1405, 412, 1517, 495),
    (1668, 401, 1810, 487),
    (1896, 412, 2034, 491),
    (2291, 392, 2422, 467),
]
# Keep the edge by place 4 narrowly fitted on the picture.
mask = places[:3] + [(608, 551, 671, 596), (628, 531, 651, 552),
                      (639, 596, 658, 602)] + places[4:] + [
    (2030, 158, 2185, 252), (45, 825, 2470, 1100),
    (252, 801, 327, 825),
]
packet('C', 153, C, places, mask)
# Limit incidental picture fragments along the edges of the lower card.
cards = Image.open('C-ink.png')
draw = ImageDraw.Draw(cards)
with open('C-key.csv') as f:
    i = next(i for i, row in enumerate(csv.DictReader(f)) if row['place']=='4')
dx, dy = i % 3 * 465 + 30, i // 3 * 265 + 20
for points in [[(0,0), (12,0), (0,20)], [(0,55), (24,59), (36,71), (0,71)],
               [(39,71), (47,70), (64,67), (64,71)]]:
    draw.polygon([(x+dx,y+dy) for x,y in points], '#ddd')
cards.save('C-ink.png')
page(153).crop((230, 790, 2350, 1030)).save('C-lines.png')

p = page(142)
p.crop(D).save('D-context.png')
pic = p.crop((940, 1488, 2710, 2085))
draw = ImageDraw.Draw(pic)
for left, right in [(940, 1240), (1550, 2710)]:
    draw.rectangle((left-940, 0, right-941, 22), '#aaaaaa')
pic.save('D-picture.png')

box = (1010, 1350, 2590, 1511)
ink = p.crop(box)
ImageDraw.Draw(ink).rectangle((230, 138, 539, 160), '#aaaaaa')
out = Image.new('RGB', (ink.width, ink.height+30), '#ddd')
out.paste(ink, (0, 30))
draw = ImageDraw.Draw(out)
for x in range(1050, 2590, 50):
    dx = x - box[0]
    draw.line((dx, 20, dx, 29), 'black')
    draw.text((dx-12, 4), str(x), 'black')
out.save('D-ink.png')
