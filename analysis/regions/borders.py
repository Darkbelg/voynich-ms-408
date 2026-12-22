"""Extract 1420 polities from a local Cliopatria archive into the atlas SVG grid.

python3 analysis/regions/borders.py cliopatria.geojson.zip
https://github.com/Seshat-Global-History-Databank/cliopatria
Archive SHA-256 20d8e38baf8ea958d149883bc9b8e10f72c703bfdc79cb655b4fe16534c2f003
"""
import json
from pathlib import Path
import sys
from zipfile import ZipFile


def outline(geometry):
    polygons = geometry['coordinates']
    if geometry['type'] == 'Polygon':
        polygons = [polygons]
    else:
        assert geometry['type'] == 'MultiPolygon'
    for polygon in polygons:
        for ring in polygon:
            points = []
            for lon, lat in ring:
                point = f'{(180+lon)*10:.1f},{(90-lat)*10:.1f}'
                if not points or point != points[-1]:
                    points.append(point)
            if len(points) >= 4:
                yield 'M' + ' '.join(points[:-1]) + 'Z'


# Read the line-formatted features individually to avoid loading all eras.
states = []
with ZipFile(sys.argv[1]) as archive, archive.open('cliopatria.geojson') as rows:
    for row in rows:
        if b'"FromYear"' not in row:
            continue
        feature = json.loads(row.strip().rstrip(b','))
        p = feature['properties']
        if not p['FromYear'] <= 1420 <= p['ToYear']:
            continue
        # Compound territories and relations would cover their member states.
        if p['Type'] != 'POLITY' or p['Components']:
            continue
        path = ''.join(outline(feature['geometry']))
        if path:
            states.append((p['Area'], p['Name'], path))
assert {'Duchy of Milan', 'Republic of Venice', 'Republic of Florence'} <= {s[1] for s in states}
borders = [[name, path] for _, name, path in sorted(states, reverse=True)]
Path(__file__).with_name('borders1420.json').write_text(json.dumps(borders, separators=(',', ':')))
