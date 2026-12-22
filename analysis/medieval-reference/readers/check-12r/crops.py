"""Reproduce the lossless inspection crops and enlargements in this folder."""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'cases/ghent/originals/014.jpg'
# name, original x, original y, width, height, display scale
CROPS = [
    ('context', 3260, 920, 3100, 2050, .54),
    ('upper', 3410, 1056, 1980, 415, 1),
    ('durations', 3410, 1340, 1980, 473, 1),
    ('method', 3410, 1720, 1980, 493, 1),
    ('lower', 3410, 2120, 1980, 665, 1),
    ('ptol', 3870, 1060, 640, 105, 2.4),
    ('medium', 4960, 1330, 385, 83, 3),
    ('minor', 3420, 1460, 535, 102, 3),
    ('major', 3420, 1650, 545, 154, 3),
    ('minims', 4110, 1600, 370, 103, 4),
    ('quomodo', 4030, 1734, 750, 95, 2),
    ('aspice', 4560, 1720, 790, 114, 2),
    ('divisorclose', 5010, 1870, 295, 110, 4),
    ('divisordigits', 5140, 1900, 85, 58, 8),
    ('mediumdigits', 5050, 1340, 90, 78, 6),
    ('minordigits', 3736, 1480, 123, 72, 6),
    ('c2start', 3390, 2200, 400, 106, 3),
    ('name', 4240, 2400, 1120, 98, 1.8),
    ('last', 3390, 2680, 420, 102, 3),
]

if __name__ == '__main__':
    with Image.open(SOURCE) as page:
        assert page.size == (6523, 4542)
        for name, x, y, w, h, scale in CROPS:
            piece = page.crop((x, y, x + w, y + h))
            size = (int(w * scale + .5), int(h * scale + .5))
            piece.resize(size).save(HERE / (name + '.png'))
