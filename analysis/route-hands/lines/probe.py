"""Exploratory local continuity check. Counts pale steps, never signs."""
import csv
from heapq import heappush, heappop
from pathlib import Path
from PIL import Image

base = Path(__file__).resolve().parent
def read(name):
    with (base/name).open() as f:
        return {r['id']:r for r in csv.DictReader(f)}

def pale_steps(g, a, b, cutoff, diagonal):
    # Cost 1 to enter a pale pixel, 0 to enter a dark one.
    queue, visited = [(0,a)], set()
    while queue:
        cost, pos = heappop(queue)
        if pos in visited: continue
        if pos == b: return cost
        visited.add(pos)
        x,y = pos
        for u in (-1,0,1):
            for v in (-1,0,1):
                dest = (x+u,y+v)
                if (diagonal or not u*v) and dest in g and dest not in visited:
                    heappush(queue, (cost+(g[dest]>cutoff),dest))
    raise RuntimeError('No path')

def probe(site, loc, s, img):
    def green(pos):
        return img.getpixel(pos)[1]
    def seed(tag):
        cx = int(loc['detail_left']) + int(s[tag+'x'])//3
        cy = int(loc['detail_top']) + int(s[tag+'y'])//3
        return min(((x,y) for x in range(cx-2,cx+3) for y in range(cy-2,cy+3)),key=green)
    a,b = seed('a'),seed('b')
    x0,x1 = sorted([a[0],b[0]])
    y0,y1 = sorted([a[1],b[1]])
    g = {(x,y):green((x,y)) for x in range(x0-8,x1+9) for y in range(y0-4,y1+5)}
    light = sorted(g.values())[int(.90*len(g))]
    dark = max(g[a],g[b])
    assert light>dark
    loose = (3*light+dark)//4
    strict = (light+dark)//2
    return [site,*a,*b,g[a],g[b],light,loose,strict]+[pale_steps(g,a,b,t,d) for t in (loose,strict) for d in (True,False)]

if __name__ == '__main__':
    locs, probes = read('locations.csv'),read('probes.csv')
    rows = []
    with (base/'sources.csv').open() as f:
        for rec in csv.DictReader(f):
            with Image.open(base/rec['file']) as image:
                for i,s in probes.items():
                    if locs[i]['panel']==rec['panel']:
                        rows.append(probe(i,locs[i],s,image))
    assert len(rows)==len(probes)==24
    with (base/'pale-steps.csv').open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow('id ax ay bx by a_green b_green light loose strict loose8 loose4 strict8 strict4'.split())
        out.writerows(sorted(rows))
