from pathlib import Path
import csv,re,unicodedata
from collections import Counter
h=Path(__file__).resolve().parent
def read(n):
    with (h/(n+'.tsv')).open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
        assert len(rows)==len({r['id'] for r in rows})==24
        return {r['id']:r for r in rows}
def norm(s):
    return ' '.join(unicodedata.normalize('NFC',s).lower().replace('<','').replace('>','').strip(' \t.,:;!?').split())
key=read('truth')
r={s:read(s) for s in ['first','second']}
with (h/'scored.tsv').open('w') as f:
    t=csv.writer(f,delimiter='\t',lineterminator='\n')
    t.writerow('set id source line role wording first_role first_guess role1 words1 second_role second_guess role2 words2'.split())
    totals=Counter()
    for i,k in key.items():
        subset='worked' if i.startswith('W') else 'related' if i in ('C','D') else 'primary'
        line=[subset,i,k['source'],k['start'],k['role'],k['wording']]
        for who,v in r.items():
            a=v[i]
            assert a['rival'] and a['reason'] and a['role'] in ['material','amount','prepare','use','abstain','tie']
            role=a['role'] if a['role'] in ('abstain','tie') else 'hit' if a['role']==k['role'] else 'miss'
            wording='abstain' if a['wording']=='-' else 'hit' if norm(a['wording'])==norm(k['wording']) else 'miss'
            line.extend([a['role'],a['wording'],role,wording])
            totals[subset,who,'role',role]+=1
            totals[subset,who,'wording',wording]+=1
        t.writerow(line)
for k,n in sorted(totals.items()):print(*k,n)
