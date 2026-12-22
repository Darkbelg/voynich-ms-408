from sample import *
from collections import Counter
import itertools
assert not Path('readings.sha256').exists(), 'Do not replace sealed votes'
for line in Path('before-reading.sha256').read_text().splitlines():
    digest,file=line.split('  ')
    assert sha(file)==digest,file
key=read('keys/pages.csv')
files=[]
for person,code in [('alpha','picture'),('beta','writing')]:
    p=Path('packets')/person
    notes=read(p/'cards.csv');scores=read(p/'ratings.csv')
    ids=[r['id'] for r in notes]
    assert ids==[r['id'] for r in read(p/'card_template.csv')]
    assert len(set(ids))==len(ids)==28 and set(ids)=={r[code] for r in key}
    assert all(r['flag'] in ['ok','uncertain','recognized','leak','unusable'] and r['features'].strip() and None not in r for r in notes)
    order=lambda rows:[(r['left'],r['right']) for r in rows]
    assert order(scores)==order(read(p/'pair_template.csv'))
    expected={frozenset([x[code],y[code]]) for x,y in itertools.combinations(key,2) if x['panel']==y['panel']}
    assert len(scores)==len(expected)==118 and {frozenset(pair) for pair in order(scores)}==expected
    assert all(r['score'] in list('0123456') and r['reason'].strip() and None not in r for r in scores)
    print(code,Counter(r['flag'] for r in notes),Counter(r['score'] for r in scores))
    files.extend([p/'cards.csv',p/'ratings.csv'])
Path('readings.sha256').write_text(''.join(f'{sha(f)}  {f}\n' for f in files))
