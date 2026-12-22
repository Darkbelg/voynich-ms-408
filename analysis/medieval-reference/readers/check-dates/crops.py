"""Reproduce the unscaled reading strips from Ghent scan 217."""
from pathlib import Path
from PIL import Image

base = Path(__file__).resolve().parent
with Image.open(base.parents[1] / 'cases/ghent/originals/217.jpg') as source:
    for name, box in {
        'left': (895, 3180, 3220, 4200),
        'right': (3740, 3230, 6080, 4090),
        'digits': (800, 440, 1740, 1960),
        'folio': (5920, 411, 6310, 612),
    }.items():
        source.crop(box).save(base / f'{name}.png')
