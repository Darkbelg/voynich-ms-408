from passages import *
rows=table(M/'triples.csv')
chosen=[r for r in rows if r['a']==r['b']==r['c']]+[r for r in rows if r['a']==r['c']!=r['b']][:3]
def spans():
 for r in chosen:
  n=int(r['scan'])
  spans=[boxes[n,r[k]]['b']for k in ('left','mid','right')]
  union=[fn(vals)for fn,vals in zip((min,min,max,max),zip(*spans))]
  yield 'three',(n,r['mid']),union,r['b_id']
build(spans(),53,'triples.csv')
