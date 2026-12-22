from score import *
rows=list(csv.DictReader(open('map.csv')))
a=measure(rows)
pairs=[r for r in a if 'control' in r]
# Inclusive possible intrusion at any flank in either of the matched openings, maps/*audit.jpg
suspect={1,2,3,6,7,9,10,11,12,16,19,22,23,24,26,27,28,30,32,40,43,44,45,46,47,48,49,50,51,53,54,55,56,57,59,61,62,63,64,67,68,69,70,72,73,75,77,78,79,80,81}
out=[['pair','page','row','wide_box','comparison_box','wide_score','comparison_score','wide_density','comparison_density','possible_intrusion','result']]
for i,p in enumerate(pairs,1):
 c=p['control']
 p['intrusion']=i in suspect
 out.append([i,p['id'],p['track'],*[' '.join(t[k] for k in ('x0','y0','x1','y1')) for t in (p,c)],score(p),score(c),p['density'],c['density'],i in suspect,'win' if delta(p)>0 else 'loss' if delta(p)<0 else 'tie'])
emit('audit',out)
for kind,group in [('density',[p for p in pairs if abs(p['density']-p['control']['density'])<=1]),('possible intrusion',[p for p in pairs if p['intrusion']]),('others',[p for p in pairs if not p['intrusion']])]:
 print(kind,summary(group)[-4:])
n=Counter((r['id'],r['track']) for r in a)
o=[['id','track','s0','box','reason']]
for r in rows:
 if r['state']!='clear':continue
 k=r['id'],r['track']
 p=next((x for x in a if (x['id'],x['track'],x['s0'])==(*k,r['s0'])),None)
 reason=r['edge'] if r['edge']!='in' else 'flank' if p is None else 'few' if n[k]<10 else 'below top rank' if p['rank']<.8 else 'unmatched' if 'control' not in p else 'paired'
 o.append([*k,r['s0'],' '.join(r[t] for t in ('x0','y0','x1','y1')),reason])
emit('selection',o)
print(n,Counter(r[-1] for r in o[1:]))
