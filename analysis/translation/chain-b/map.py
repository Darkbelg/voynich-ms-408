from pathlib import Path
import csv
here=Path(__file__).resolve().parent
book=here.parents[1]/'dictionary/10-review/visual/symbols/current'
def data(name):
 with (book/(name+'.tsv')).open() as f:
  yield from csv.DictReader(f,delimiter='\t')
held={r['ink'] for r in data('held')}
keys={r['code']:r for r in data('key')}
ranges=[(12002005,12002013),(12003001,12003013),(12004001,12004019),(100006013,100006032),(100007010,100007022),(100008014,100008030),(100009012,100009021)]
targets={str(i) for a,b in ranges for i in range(a,b+1)}
rows=[r for r in data('locations') if r['ink'] in targets]
wanted={r['word'] for r in rows}
runs={r['word']:r for r in data('words') if r['word'] in wanted}
with (here/'positions.tsv').open('w') as f:
 w=csv.DictWriter(f,[*rows[0],'word_before','word_after','held','key_kind'],delimiter='\t',lineterminator='\n')
 w.writeheader()
 for r in rows:
  run=runs[r['word']]
  w.writerow(dict(**r,word_before=run['before'],word_after=run['after'],held=int(r['ink'] in held),key_kind=keys.get(r['code'],{}).get('kind','')))
print('total',len(rows),'missing',targets-{r['ink'] for r in rows},'keys missing',{r['code'] for r in rows if r['code'] not in keys})
for word,r in runs.items(): print(word,r['before'],r['after'],r['status'])
