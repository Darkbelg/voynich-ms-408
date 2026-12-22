"""Find leads for visual inspection in ordinary Yale TIFFs, from the project root."""
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv

def screen(row):
    with Image.open(row['file']) as im:
        a = im.reduce(16)
    best = {}
    for i, (r,g,b) in enumerate(a.get_flattened_data()):
        x,y = i%a.width*16, i//a.width*16
        if not (160<x<im.width-160 and 160<y<im.height-160):
            continue
        c = max(r,g,b)-min(r,g,b)
        if c<18:
            options = [('dark',255-max(r,g,b)), ('light',min(r,g,b))]
        else:
            if r==max(r,g,b):
                hue = 60*(g-b)/c
            elif g>=b:
                hue = 120+60*(b-r)/c
            else:
                hue = 240+60*(r-g)/c
            label = ('red' if hue<18 else 'orange' if hue<40 else 'yellow' if hue<65 else
                     'green' if hue<165 else 'teal' if hue<195 else 'blue' if hue<245 else 'violet')
            options = [(label,c)]
            if r>=180 and g>=115 and b>=105 and r>g and abs(g-b)<22:
                options.append(('pink',r-max(g,b)))
        for label,metric in options:
            if label not in best or metric > best[label][0]:
                best[label] = (metric, x,y,r,g,b)
    return [[row['order'], row['yale_label'],label,*v] for label,v in sorted(best.items())]

if __name__ == '__main__':
    with open('index.csv') as index, Path(__file__).with_suffix('.tsv').open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','folio','lead','score','x','y','r','g','b'])
        with ThreadPoolExecutor(4) as pool:
            for results in pool.map(screen,csv.DictReader(index)):
                writer.writerows(results)
