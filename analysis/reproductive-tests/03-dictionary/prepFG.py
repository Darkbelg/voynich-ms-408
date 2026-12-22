"""Rebuild from the two Yale TIFFs with python3 -B prepFG.py."""
import csv
from packets import Image, ImageDraw, packet


def make(name, scan, context, places, masks):
    boxes = list(places.values())
    packet(name, scan, context, boxes, masks)
    path = name + '-key.csv'
    with open(path) as f:
        header, *rows = csv.reader(f)
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header + ['geometry'])
        for row in rows:
            w.writerow(row + [list(places)[int(row[2])-1]])
    sheet = Image.open(name + '-ink.png')
    draw = ImageDraw.Draw(sheet)
    corners = {
        ('F', 'right-arch'): [(115,0),(163,0),(163,36)],
        ('F', 'left-arch'): [(0,0),(17,0),(0,15)],
        ('G', 'left-arch'): [(0,0),(73,0),(0,44)],
        ('G', 'right-arch'): [(168,0),(199,0),(199,18)],
        ('G', 'right-above'): [(0,47),(0,68),(10,68)],
    }
    for i, row in enumerate(rows):
        alias = list(places)[int(row[2])-1]
        if (name, alias) in corners:
            x, y = 30 + 465*(i % 3), 20 + 265*(i // 3)
            draw.polygon([(x+u, y+v) for u, v in corners[name, alias]], '#ddd')
    sheet.save(name + '-ink.png')


F = {
    'left-above': (315, 194, 540, 289),
    'left-arch': (479, 391, 622, 479),
    'right-arch': (1984, 501, 2148, 573),
    'right-above': (2194, 342, 2369, 444),
}
make('F', 139, (150, 185, 2450, 900), F, [
    *F.values(), (2168, 198, 2345, 296),
    (822, 367, 962, 465), (1125, 282, 1290, 379),
    (1440, 295, 1566, 384), (1705, 374, 1852, 459),
    (451, 503, 1960, 670), (1950, 594, 2199, 670),
    (431, 670, 2197, 710), (431, 710, 2180, 735), (406, 735, 2164, 900),
])
G = {
    'left-arch': (493, 2059, 715, 2155),
    'right-above': (1168, 2047, 1341, 2116),
    'right-arch': (882, 2092, 1082, 2169),
}
make('G', 151, (60, 1780, 1580, 2530), G, [
    (60, 1780, 1580, 1880), (1119, 1780, 1580, 2012),
    (1166, 2012, 1580, 2125), (1314, 2125, 1580, 2270),
    (1318, 2270, 1580, 2350), (1270, 2350, 1580, 2530),
    (1220, 2460, 1270, 2530),
    G['left-arch'], G['right-arch'],
    (392, 2210, 1081, 2451), (760, 2451, 860, 2495),
])
