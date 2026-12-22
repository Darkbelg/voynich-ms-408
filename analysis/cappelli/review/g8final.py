import csv, collections, re, random
exec(open('recount.py').read().split("rows=list(")[0])
rows=[r for r in csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t') if r['status']=='comparable']
f8=[r for r in rows if parse(r['ascii'])[-1]=='G8' and len(parse(r['ascii']))>1]
print('run-final G8 cases',len(f8))
for r in f8: print('G8F',r['word'],r['scan'],r['folio'],r['segment'],r['rotation'],r['after'],r['box'],' '.join(parse(r['ascii'])),'|ink',r['ink'])
g9=[r for r in rows if 'G9' in parse(r['ascii'])]
random.Random(20261220).shuffle(g9)
for r in g9[:14]: print('G9',r['word'],r['scan'],r['folio'],r['segment'],r['rotation'],r['after'],r['box'],' '.join(parse(r['ascii'])),'|ink',r['ink'])
