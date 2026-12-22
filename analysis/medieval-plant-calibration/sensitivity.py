"""Exploratory. Delete the key after scoring, so neither the panel nor the judges can change scores."""
import csv
rows=list(csv.DictReader(open('ratings.csv')))
for r in csv.DictReader(open('results.csv')):
 k=r['card']
 a,b=[{z['option']:float(z['score']) for z in rows if z['card']==k and z['pair']==pair and z['option']!=r['key']} for pair in ('ab','cd')]
 assert a.keys()<=b.keys()
 u=max(b,key=b.get)
 print(k,r['split'],max(a,key=a.get),max(a.values()),u,b[u], 'retained' if u in a else 'added',max(b[t] for t in a))
