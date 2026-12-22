from sites import *
from collections import Counter

def select(records,bad):
    kept=[]
    status=[]
    for v in records:
        g=[u for u in kept if u['group']==v['group']]
        if len(g)>=16:reason='cap'
        elif v['n'] in bad:reason='unclear flanks'
        elif any(v['scan']==u['scan'] and v['block']==u['block'] and abs(v['y']-u['y'])<3*v['w'] for u in g):reason='overlap'
        else:
            reason='keep'
            kept.append(v)
        status.append(dict(n=v['n'],decision=reason))
    return kept,status

def readnum(f):
    return [{k:int(v) if k not in ('rank','group','id') else v for k,v in r.items()} for r in rows(f)]
if __name__=='__main__':
    kept,status=select(readnum('candidates.csv'),set(map(int,Path('reject.txt').read_text().split())))
    print(Counter(r['decision'] for r in status))
    for g in sorted(set(r['group'] for r in kept)):
        print(g,[r['n'] for r in kept if r['group']==g][-2:])
    save('decisions.csv',status)
    kept.sort(key=lambda r:sha(('blind08|'+r['rank']).encode()))
    save('map.csv',[dict(id=f'{i:03d}',**r) for i,r in enumerate(kept)])
