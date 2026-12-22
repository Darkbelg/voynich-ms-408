"""Find the assigned areas. Return outer rectangles only, without signs or internal divisions."""
import csv
from pathlib import Path
HERE=Path(__file__).resolve().parent
REG=HERE.parents[1]/'dictionary/10-review/visual/symbols/current/locations.tsv'
selection=[(138019017,138019022),(138019025,138019029),(138019036,138019039),(138019049,138019053),
           (155005001,155005006),(155005018,155005022),(155005040,155005043)]
with REG.open() as f:
    geometry=[(int(r['ink']),list(map(int,r['box'].split()))) for r in csv.DictReader(f,delimiter='\t')]
for a,b in selection:
    boxes=[box for n,box in geometry if a<=n<=b]
    print(a,b,tuple((min if i<2 else max)(x) for i,x in enumerate(zip(*boxes))))
