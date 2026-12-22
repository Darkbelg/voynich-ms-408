"""Reproduce the two unscaled details linked from zodiac.md."""
import csv
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
with (ROOT / 'index.csv').open() as source:
    scans = {int(row['order']): ROOT / row['file'] for row in csv.DictReader(source)}

for scan, box, name in [(127, (1620, 1203, 2430, 2160), 'fish'),
                        (129, (705, 965, 1680, 1530), 'ram')]:
    with Image.open(scans[scan]) as photo:
        photo.crop(box).save(HERE / f'{name}.jpg', quality=95)
