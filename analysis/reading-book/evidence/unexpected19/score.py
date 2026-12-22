from pathlib import Path
import sys
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import table,write
from collections import Counter
import hashlib
scores=[]
def score(name,u,tools=('short','two','near','size','uncut')):
    for k in tools:
        v=[t for t in u if t['long']!=t[k]]
        p=[t for t in v if t['long']==t['form']]
        q=[t for t in v if t[k]==t['form']]
        scores.append(dict(task=name,other=k,n=len(u),long=sum(t['long']==t['form'] for t in u),baseline=sum(t[k]==t['form'] for t in u),changed=len(v),gain=len(p),loss=len(q),both_miss=len(v)-len(p)-len(q),example_win=p[0]['ink'] if p else '',example_loss=q[0]['ink'] if q else ''))
g=list(table(OUT/'controls.tsv'))
score('supported',g)
q=[t for t in g if int(t['total'])>=5 and '3' in (t['left'],t['right'])]
score('third',q)
score('third_label',[t for t in q if t['label']])
score('third_across',[t for t in q if t['across']=='1'])
for n in ('0','1'):
    score('third_tier'+n,[t for t in q if t['tier']==n])
    score('across_tier'+n,[t for t in q if t['across']=='1' and t['tier']==n])
for s in ('0','1'):
    v=list(table(OUT/'specific.tsv'))
    if int(s):v=[t for t in v if int(t['total'])>=5]
    score('fixed'+s,v,['short'])
    v=[t for t in v if (t['left'],t['r1'],t['r2'])==('G87','G296','G296')]
    score('same'+s,v,['short'])
write(OUT/'scores.tsv',scores)
src={t['scan']:t for t in table(OUT/'sources.tsv')}
for s in {t['scan'] for name in ['copies','labels'] for t in table(OUT/(name+'.tsv'))}:
    assert hashlib.sha256(Path(src[s]['local']).read_bytes()).hexdigest()==src[s]['sha256']
print('Source check done')
