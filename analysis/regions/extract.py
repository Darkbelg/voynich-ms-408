from pathlib import Path
import collections,csv,json,sys
D=Path(__file__).parent
T=Path(sys.argv[1])
items=list(csv.DictReader(open(D.parents[1]/'Historical plant matches.csv',encoding='utf-8-sig')))
wanted=set(r['Taxon'] for r in items if len(r['Taxon'].split())==2)
fix={'Atropa bella-donna':'Atropa belladonna','Iris × germanica':'Iris germanica'}
genera=set(r['Taxon'] for r in items if len(r['Taxon'].split())==1)
gs={}
opts=collections.defaultdict(list)
def names():
 with open(T/'wcvp_names.csv') as f:
  for line in f:
   a=line.rstrip('\r\n').split('|')
   yield a
for a in names():
 if a[2]=='Species' and a[3]=='Accepted' and a[6] in genera:gs[a[0]]=a[6]
 if a[2]=='Species' and fix.get(a[21],a[21]) in wanted:opts[fix.get(a[21],a[21])].append([a[i] for i in [3,23,22,4]])
res={}
for t in sorted(wanted):
 choices=opts[t]
 ids={c[1] for c in choices if c[0]=='Accepted'} or {c[1] for c in choices if c[1] and c[0]=='Synonym'}
 if len(ids)!=1: print(t,choices[:10]);continue
 res[t]=ids.pop()
selected=set(res.values())
taxa={a[0]:dict(name=a[21],authority=a[22],status=a[3],family=a[4],range=a[18],powo=a[28],native=[],introduced=[],extinct=[],doubtful=[]) for a in names() if a[0] in selected}
areas={}
gn=collections.defaultdict(set)
with open(T/'wcvp_distribution.csv') as f:
 next(f)
 for line in f:
  a=line.rstrip('\r\n').split('|')
  areas[a[6]]=[a[7],a[5],a[3].title()]
  if a[1] in gs and a[8:11]==['0','0','0']:gn[gs[a[1]]].add(a[6])
  if a[1] in taxa:
   flag='doubtful' if a[10]!='0' else 'extinct' if a[9]!='0' else 'introduced' if a[8]!='0' else 'native'
   taxa[a[1]][flag].append(a[6])
print(len(taxa),len(res),len(areas))
print('missing or empty',[(t,taxa.get(i,{}).get('range')) for t,i in res.items() if not taxa.get(i,{}).get('native')])
print('aliased',[(t,taxa[i]['name']) for t,i in res.items() if t!=taxa[i]['name']])
(D/'wcvp.json').write_text(json.dumps(dict(areas=areas,taxa=taxa,lookup=res,genera={g:sorted(s) for g,s in gn.items()}),ensure_ascii=False))
