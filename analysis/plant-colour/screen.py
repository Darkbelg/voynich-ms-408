"""Run from the project root. Find possible purple areas in ordinary Yale scans."""
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops

def measure(row):
    with Image.open(row['file']) as image:
        r,g,b = image.reduce(8).split()
    score = ImageChops.darker(ImageChops.subtract(r,g),ImageChops.subtract(b,g))
    bright = ImageChops.lighter(r,b).point(lambda i: 255 if i >= 40 else 0)
    score = ImageChops.multiply(score, bright)
    hist = score.histogram()
    return row['order'], row['yale_label'], sum(hist[5:]), sum(hist[10:]), score.getextrema()[1]

if __name__ == '__main__':
    with open('index.csv') as index, Path(__file__).with_name('screen.tsv').open('w') as stream:
        writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','folio','at_least_5','at_least_10','max_score'])
        with ThreadPoolExecutor(5) as pool:
            writer.writerows(pool.map(measure,csv.DictReader(index)))
