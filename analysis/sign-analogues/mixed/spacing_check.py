"""Repeat the previous five-row comparison on Vienna f17v, testing a range of body heights."""
import csv,sys
from pathlib import Path
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent))
import spacing
spacing.rows=spacing.rows[:2]+[('Vienna f17v','numbers/originals/c043.jpg',h,850,1490,620,[(1597,1582),(1713,1705),(1820,1824),(1933,1924),(2042,2038)]) for h in (47,52,57)]
with (out/'density.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow((out.parent/'spacing.tsv').read_text().splitlines()[0].split('\t'))
    for r in spacing.measure():
        r[1]='../'+r[1]
        w.writerow(r)
