from cards import *
one,two=[read(T/f'{k}.tsv') for k in ('one','two')]
key=read(T/'key.csv',',')
assert len(key)==len(one)==len(two)==55
seen=set()
for k,x,y in zip(key,one,two):
 assert k['id']==x['id']==y['id']
 k['first']=x['choice'];k['second']=y['choice']
 k['verdict']=x['choice'] if x['choice']==y['choice'] and x['choice'] in ('A','B') else '?'
 k['extent']=x['extent'] if x['extent']==y['extent'] and k['verdict']!='?' else '?'
 k['one']=x['note'];k['two']=y['note']
 pair=frozenset([(k['scan'],k['query']),(k['a_scan'],k[k['rank'].lower()])])
 k['repeat']=int(pair in seen);seen.add(pair)
with open(T/'readers.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=key[0]);w.writeheader();w.writerows(key)
(T/'readers.js').write_text('const trials='+save(key)+';')
for repeat in (0,1):
 rs=[k for k in key if k['repeat']<=repeat and k['verdict']!='?']
 print(len(rs),Counter(r['verdict']for r in rs),Counter(r['extent']for r in rs),[sum(.5 if k[v]=='T' else int(k[v]==k['verdict']) for k in rs)for v in ('rank','width')])
print([r['id']for r in key if r['repeat']])
