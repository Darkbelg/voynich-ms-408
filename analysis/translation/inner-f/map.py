from pathlib import Path
import csv
here=Path(__file__).resolve().parent
book=here.parents[1]/'dictionary/10-review/visual/symbols/current'
def data(name):
 with (book/(name+'.tsv')).open() as f:
  yield from csv.DictReader(f,delimiter='\t')
held={r['ink'] for r in data('held')}
keys={r['code']:r for r in data('key')}
segments={'127':'A','131':'B','85':'C','89':'D'}
first={'A':['G1','G87','G3b','G87','G296','G57','G63'],'B':['G64','G2','G87','G64','G57','G63'],'C':['G75','G63','G57','G54','G64','G57','G54'],'D':['G75','G3b','G87','G64','G57','G54']}
rows=[r for r in data('locations') if r['scan']=='121' and r['segment'].lstrip('0') in segments]
wanted={r['word'] for r in rows}
runs={r['word']:r for r in data('words') if r['word'] in wanted}
with (here/'positions.tsv').open('w') as f:
 w=csv.DictWriter(f,['label','first',*rows[0],'word_before','word_after','held','key_kind'],delimiter='\t',lineterminator='\n')
 w.writeheader()
 for r in sorted(rows,key=lambda r: (segments[r['segment'].lstrip('0')],r['ink'])):
  run=runs[r['word']]
  label=segments[r['segment'].lstrip('0')]
  w.writerow(dict(label=label,first=first[label][int(r['ink'][-3:])-1],**r,word_before=run['before'],word_after=run['after'],held=int(r['ink'] in held),key_kind=keys.get(r['code'],{}).get('kind','')))
print('total',len(rows),'keys missing',{r['code'] for r in rows if r['code'] not in keys})
for word,r in runs.items(): print(word,r['before'],r['after'],r['status'])
