from pathlib import Path
import csv,collections
h=Path(__file__).resolve().parent
def read(n):
    with (h/n).open() as f: return list(csv.DictReader(f,delimiter='\t'))
obs={r['ink']:r for r in read('counts.tsv')}
scans=collections.defaultdict(dict)
sheets=collections.defaultdict(list)
scores=collections.Counter()
with (h/'scores.tsv').open('w') as f:
    t=csv.writer(f,delimiter='\t',lineterminator='\n')
    t.writerow('ink sheet folio condition predicted seen rule constant3 constant2'.split())
    for s in read('sites.tsv'):
        r=obs[s['disputed']]
        val=r['a'] if r['a']==r['b'] else '?'
        k=s['same_follower']
        pred=s['prediction']
        result=[int(x==val) for x in [pred,'3','2']]
        t.writerow([s['disputed'],s['sheet'],s['folio'],k,pred,val,*result])
        if val!='?':
            scores.update(dict(zip(('rule','three','two'),result)))
        scans[s['scan']][k]=val
        if len(scans[s['scan']])==2:
            pair=scans[s['scan']]
            if '?' not in pair.values():
                sheets[s['sheet']].append(pair=={'1':'2','0':'3'})
print('site predictions',dict(scores))
print('paired scans by sheet',dict(sheets))
print('sheets passing',sum(bool(v) and all(v) for v in sheets.values()))
