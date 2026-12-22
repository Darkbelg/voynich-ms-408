"""Reconcile independently sealed outcomes and physical units, never the pictures."""
from pathlib import Path
import csv,json
from collections import Counter
home=Path(__file__).resolve().parent
def read(name,sep=','):
    with open(home/name,newline='') as f:return list(csv.DictReader(f,delimiter=sep))
root='09/results/'
alt=json.loads((home/'10/independent-score.json').read_text())
outcomes={'right':'NY','left':'YN','both':'YY','neither':'NN','success':'Y','failure':'N','unclear':'U'}
verdict={'support':'supports','contradict':'contradicts','tie':'tie','insufficient':'insufficient'}
n=read(root+'audit.csv')
assert len(n)==len(read('shape/nominations.csv'))
print('all nominations',len(n))
print('selector by call',Counter(r['selector'] for r in n))
print('judge by eligibility', Counter(r['eligible'] for r in n if r['eligible']))
print('retained by selection and context status', Counter((r['selector'],r['eligible']) for r in n if r['eligible']))
print('right yes with left unclear',sum(r['right']=='Y' and r['left']=='U' and r['eligible']!='N' for r in n))
print('tail flags',Counter(r['tail'] for r in n if r['eligible']=='Y'))
for c in ('R','T'):
    units=read(root+c+'-units.csv')
    leaves=read(root+c+'-leaves.csv')
    other=alt[c]
    assert len(units)==len(other['unions'])
    for a,b in zip(units,other['unions']):
        assert a['id']==b['key'] and a['group']==b['group']
        assert set(a['members'].split())==set(b['members'])
        assert outcomes[a['outcome']]==b['status']
    assert len(leaves)==len(other['leaves'])==14
    for row in leaves:
        obj=other['leaves'][row['group']]
        assert int(row['signed'])==obj['primary'] and int(row['adverse'])==obj['adverse']
        for k,v in outcomes.items():
            if k in row:assert int(row[k])==obj['counts'].get(v,0)
    print(c,'all units and membership, counts, signed and adverse totals agree')
    print(c,'raw',Counter(r['raw_'+c] for r in n if r['unit_'+c]))
    print(c,'units',Counter(r['outcome'] for r in units))
    for d in read(root+'decisions.csv'):
        if d['claim']!=c:continue
        other_d=other['result'][d['treatment']]
        assert all(int(d[k])==other_d[k] for k in ('positive','negative','zero'))
        assert verdict[d['verdict']]==other_d['outcome'] and int(d['fragile'])==int(other['reversal'])
        print(c,d['treatment'],other_d)
