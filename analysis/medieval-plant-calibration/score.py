"""Reproduce the tables from archived responses. Python 3.9+, no network."""
import csv
from collections import Counter, defaultdict
from statistics import mean
from pathlib import Path

def read(p,sep=','):
 with open(p,encoding='utf-8-sig') as f:
  return list(csv.DictReader(f,delimiter=sep))

def save(name,rows):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0])
  w.writeheader()
  w.writerows(rows)

def options(p):
 return {a:b for a,*b in map(str.split,Path(p).read_text().splitlines())}

def responses(p,expected):
 d=defaultdict(dict)
 for r in read('votes/'+p+'.tsv','\t'):
  k,o=r['card'],r['option']
  assert o not in d[k] and 0<=int(r['score'])<=100 and r['observation'] and None not in r
  d[k][o]=r
 assert {k:sorted(v) for k,v in d.items()}=={k:sorted(v) for k,v in expected.items()},p
 return d

keys={r['card']:r for r in read('key.csv')}
decisions=options('decisions.txt')
gold={k:v[0] for k,v in decisions.items() if v[0]!='-'}
assert keys.keys()==decisions.keys()
cal=[k for k in gold if keys[k]['id'].startswith('E')]
test=[k for k in gold if k not in cal]
new=[k for k in test if gold[k] not in {gold[x] for x in cal}]
unknown=['P43','P44','P45']
traits='roots foliage reproductive colour layout'.split()
raw={w:responses('rank_'+w,options('panel_'+w+'.txt')) for w in 'abcd'}
opened={}
for w in 'ab':
 rows=read('votes/open_'+w+'.tsv','\t')
 opened[w]={r['card']:[r[f] for f in ['first','second','third']] for r in rows}
 assert opened[w].keys()==keys.keys() and len(rows)==len(keys)
vocab=[]
for name,field in [('Plant matches','Scientific name'),('Historical plant matches','Taxon')]:
 vocab.append({r[field].split()[0] for r in read('../../'+name+'.csv') if r[field]})

def avg(k,o,field='score',pair='ab'):
 values=[raw[w][k][o][field] for w in pair]
 if field!='score':assert set(values)<=set('x -2 -1 0 1 2'.split())
 return None if set(values)=={'x'} else mean(int(x) for x in values if x!='x')

scores={}
allrows=[]
for pair in ['ab','cd']:
 for k in sorted(raw[pair[0]]):
  assert raw[pair[0]][k].keys()==raw[pair[1]][k].keys()
  if k in gold:assert (gold[k] in raw[pair[0]][k])==(pair=='ab')
  for o in sorted(raw[pair[0]][k]):
   row=dict(card=k,pair=pair,option=o,key=gold.get(k,''),first_score=raw[pair[0]][k][o]['score'],second_score=raw[pair[1]][k][o]['score'])
   row.update({f:avg(k,o,f,pair) for f in ['score']+traits})
   allrows.append(row)
   scores[pair,k,o]=row
save('ratings.csv',allrows)

def order(d):
 return sorted(d,key=lambda o:(-d[o],o))

def lead(d):
 a,b,c=order(d)
 return '/'.join(sorted(o for o in d if d[o]==d[a])),d[a],d[a]-d[b]

def ranking(k,pair='ab'):
 return {o:avg(k,o,pair=pair) for o in raw[pair[0]][k]}

def outcome(k,d):
 a,s,m=lead(d)
 if not m:return 'tie'
 return 'win' if a==gold[k] else 'loss'

def counts(group,fn):
 return dict(Counter(outcome(k,fn(k)) for k in group))

def accept(group,threshold,gap=0):
 a=b=c=0
 for k in group:
  for pair in ['ab','cd']:
   name,value,margin=lead(ranking(k,pair))
   if margin and margin>=gap and value>=threshold:
    if pair=='cd':c+=1
    elif name==gold[k]:a+=1
    else:b+=1
 return a,b,c

cut=None
for t in [40,60,80]:
 a,b,c=accept(cal,t)
 if a>=2 and not b+c:
  cut=t
  break

out=[]
for k in gold:
 a,b=opened['a'][k],opened['b'][k]
 n,s,m=lead(ranking(k))
 u,v,w=lead(ranking(k,'cd'))
 out.append(dict(card=k,split='cal' if k in cal else 'test',key=gold[k],open_a=' '.join(a),open_b=' '.join(b),
  in_old=gold[k] in vocab[0],in_new=gold[k] in vocab[1],lead=n,score=s,margin=m,absent_lead=u,absent_score=v,absent_margin=w))
save('results.csv',out)
print('Calibration cutoff',cut)
for label,group in [('Sloane',cal),('Auslasser',test),('Auslasser no shared key',new)]:
 print('\n',label,len(group))
 print('atlas vocabulary',*[sum(gold[k] in v for k in group) for v in vocab])
 for w in 'ab':
  print('open',w,*[sum(gold[k] in opened[w][k][:n] for k in group) for n in [1,3]])
  print('ranking',w,counts(group,lambda k:ranking(k,w)))
 print('open union',sum(any(gold[k] in opened[w][k] for w in 'ab') for k in group))
 print('mean rank',counts(group,ranking))
 for lo,hi in [(0,40),(40,60),(60,80),(80,101)]:
  freq=Counter()
  for k in group:
   for pair in ['ab','cd']:
    d=ranking(k,pair)
    n,s,m=lead(d)
    if lo<=s<hi:freq['absent_max' if pair=='cd' else outcome(k,d)]+=1
    if pair=='ab':
     for o,z in d.items():
      if lo<=z<hi:freq['target' if o==gold[k] else 'foil']+=1
  print(lo,dict(freq))
 print('correct, wrong, absent accepted',[(t,accept(group,t),accept(group,t,10)) for t in [0,40,60,80]])
 def trait(k,f):
  return {o:avg(k,o,f) for o in ranking(k)}
 def summed(k,omit):
  return {o:sum(avg(k,o,f) or 0 for f in traits if f!=omit) for o in ranking(k)}
 print('equal sum',counts(group,lambda k:summed(k,None)))
 for f in traits:
  avail=[k for k in group if None not in trait(k,f).values()]
  hits=0
  for k in avail:
   d=trait(k,f)
   y=d[gold[k]]
   hits+=sum((y>z)+.5*(y==z) for o,z in d.items() if o!=gold[k])
  print(f,len(avail),hits,counts(avail,lambda k:trait(k,f)),'omit',counts(group,lambda k:summed(k,f)))

parts={}
for w in 'ef':
 ratings=responses('parts_'+w,options('views_'+w+'/options.txt'))
 for r in read('parts.csv'):
  if r['reader']==w:
   d={o:int(s['score']) for o,s in ratings[r['file']].items()}
   assert d.keys()==ranking(r['card']).keys()
   parts[r['card'],r['part']]=d
rows=[]
for k in sorted(set(k for k,f in parts)):
 row=dict(card=k,key=gold.get(k,''))
 for f in ['base','rest']:
  d=parts[k,f]
  row[f]=' '.join(o+'='+str(d[o]) for o in order(d))
  row[f+'_result']=outcome(k,d) if k in gold else ''
 rows.append(row)
save('separated.csv',rows)
for group in [cal,test]:
 for f in ['base','rest']:
  print('part',f,counts([k for k in group if (k,f) in parts],lambda k:parts[k,f]))
for k in unknown:print(k,ranking(k))
