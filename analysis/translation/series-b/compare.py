"""Align first.tsv to the selected positions after saving the photographic observations."""
from pathlib import Path
import csv
from collections import defaultdict

here=Path(__file__).resolve().parent
book=here.parents[1]/'dictionary/10-review/visual/symbols/current'
def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t')
spans={4:range(912,922),88:range(88001016,88001026),46:[*range(46017010,46017016),*range(46018001,46018005)]}
first=defaultdict(list)
for row in rows(here/'first.tsv'):
    if row['visual_group']!='interruption':
        first[int(row['scan'])].append(row)
pos={(int(r['scan']),int(r['ink'])):r for r in rows(book/'locations.tsv') if int(r['ink']) in spans.get(int(r['scan']),())}
words={r['word']:r for r in rows(book/'words.tsv') if r['word'] in {p['word'] for p in pos.values()}}
with (here/'positions.tsv').open('w') as stream:
    out=csv.writer(stream,delimiter='\t',lineterminator='\n')
    out.writerow(['scan','folio','ink','first_visual','first_x','book_group','book_variant','book_box','segment','word','before_run','after_run','book_tentative'])
    for scan,inks in spans.items():
        assert len(inks)==len(first[scan])
        for ink,r in zip(inks,first[scan]):
            p=pos[scan,ink]
            w=words[p['word']]
            out.writerow([scan,p['folio'],ink,r['visual_group'],r['approx_x'],p['code'],p['variant'],p['box'],p['segment'],p['word'],w['before'],w['after'],p['tentative']])
