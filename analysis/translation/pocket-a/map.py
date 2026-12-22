"""Preserve current book assignments separately from the photographic reading."""
from pathlib import Path
import csv
here = Path(__file__).resolve().parent
book = here.parents[1] / 'dictionary/10-review/visual/symbols/current'
windows = [
 ('A',115004016,115004029), ('B',115028012,115028029),
 ('C',130024010,130024019), ('C',130025001,130025005),
 ('D',130120003,130120006), ('D',130121001,130121012),
 ('E',191021016,191021031), ('F',191022014,191022027)]
targets = {str(i):letter for letter,a,b in windows for i in range(a,b+1)}
def rows(name):
    with (book / (name+'.tsv')).open() as stream:
        yield from csv.DictReader(stream,delimiter='\t')
held = {r['ink'] for r in rows('held')}
locs = [r for r in rows('locations') if r['ink'] in targets]
wanted = {r['word'] for r in locs}
words = {r['word']:r for r in rows('words') if r['word'] in wanted}
with (here/'positions.tsv').open('w') as stream:
    writer = csv.DictWriter(stream,['window',*locs[0],'word_before','word_after','held'],delimiter='\t',lineterminator='\n')
    writer.writeheader()
    for r in locs:
        w=words[r['word']]
        writer.writerow(dict(window=targets[r['ink']],**r,word_before=w['before'],word_after=w['after'],held=int(r['ink'] in held)))
print('Missing',targets.keys()-{r['ink'] for r in locs})
