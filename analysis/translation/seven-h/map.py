from pathlib import Path
import csv
here=Path(__file__).resolve().parent
book=here.parents[1]/'dictionary/10-review/visual/symbols/current'
def data(name):
 with (book/(name+'.tsv')).open() as f:
  yield from csv.DictReader(f,delimiter='\t')
held={r['ink'] for r in data('held')}
targets={'90':'A','114':'B','115':'C'}
rows=[r for r in data('locations') if r['scan']=='121' and r['segment'].lstrip('0') in targets]
wanted={r['word'] for r in rows}
runs={r['word']:r for r in data('words') if r['word'] in wanted}
with (here/'positions.tsv').open('w') as f:
 w=csv.DictWriter(f,['row',*rows[0],'word_before','word_after','held'],delimiter='\t',lineterminator='\n')
 w.writeheader()
 for r in rows:
  run=runs[r['word']]
  w.writerow(dict(row=targets[r['segment'].lstrip('0')],**r,word_before=run['before'],word_after=run['after'],held=int(r['ink'] in held)))
print(len(rows),len({r['ink'] for r in rows}))
