# Reconciliation choices keyed by source note line, never by predicted match.
primary={133:2,134:2}
skip={'c1:4'} # same exposed sliver as c2:5, see clipped-arc companion
extra=set()
uncertain={'c2:38'}
edge='Possible neighbouring exposure. Exclude from independent transfer.'
dups={k:edge for k in '''a1:13 a1:16 a1:29 b1:2 b1:18 c2:3 c2:4 c2:5 c2:6 d1:7 d1:8 d1:9 d1:28 d1:29 d1:33 d1:34 d1:35 d1:36 d1:40 d1:41 d1:42 d1:43 d1:44 d1:50 e1:8 e1:18 e1:19 e1:32'''.split()}
repeats={n:'Linked allocation. No independent repetition inferred from the group.' for n in range(167,173)}
skip.add('c1:41') # implied arc in c2:42
dups.update({k:edge for k in '''a1:47 a1:57 a1:58 b1:46 b1:54 b1:55 c2:42 c2:43 d1:54 d1:59 d1:60 d1:66 e1:31 e1:35 e1:36 e1:37 e1:53 e2:61'''.split()})
dups.update({k:edge for k in ('e1:68','e1:69','e1:70')})
for k in ('e1:18','e1:34','e1:67'):
    dups[k]='R1. Same high strokes in progressively covered edge views 168, 170, 172. See repeats.csv.'
uncertain.add('e1:35')
dups['e1:31']='R2. Same ends as 168 right, clipped. See repeats.csv.'
dups['e1:53']='R3. Same ends as 170 left panel at right, clipped. See repeats.csv.'
