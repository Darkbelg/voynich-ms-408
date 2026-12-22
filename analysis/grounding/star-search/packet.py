from corpus import *
import random
src={int(x['order']):x for x in read('../sources.tsv')}
guide=list(read('../../dictionary/10-review/visual/reader-guide/examples.tsv'))+list(read('../../parallel/review/late-guide/examples.tsv'))
def overlaps(m,n):
    x,y,a,b=map(int,m[7:11])
    return any(z['scan']==str(n) and int(z['left'])<a and int(z['top'])<b and int(z['right'])>x and int(z['bottom'])>y for z in guide)
def packet(name,ids):
    folder=root/name;folder.mkdir(exist_ok=True)
    locs=[];key=[]
    ids=set(map(str,ids))
    for n in sorted({int(m[0]) for ms in marks.values() for m in ms if m[2] in ids}):
        rows=[r for r in words if r['n']==n and not r['skip']]
        targets=[(r,m) for r in rows for m in marks[r['w']] if m[2] in ids]
        ws={r['w'] for r,m in targets}
        controls=[(r,m) for r in rows for m in marks[r['w']] if r['w'] in ws and m[2] not in ids and m[5]!='?' and m[6]=='0' and not overlaps(m,n) and sum(x[2]==m[2] for x in marks[r['w']])==1]
        rng=random.Random(408+n)
        mix=targets+rng.sample(controls,min(len(controls),max(1,len(ws)//2)))
        rng.shuffle(mix)
        for r,m in mix:
            assert not overlaps(m,n),m
            locs.append(dict(scan=n,panel=r['p'],ink=m[2],left=m[7],top=m[8],right=m[9],bottom=m[10],run_box=r['box'],file=src[n]['file'][6:],view_ccw=r['rotation']))
            key.append(dict(ink=m[2],role='target' if m[2] in ids else 'control',run=r['w'],prior=m[3],source=src[n]['yale_original_url'],sha256=src[n]['sha256']))
    assert ids<={x['ink']for x in locs}
    save(name+'/locations.tsv',locs)
    save(name+'/private.tsv',key)
    print(name,len(ids),len(locs))
if __name__=='__main__':
    initial=[143011001,155020009,158026010,197039043,133035004]
    initial+= [m[2] for tag in ['S29','S31','S55','R107','F31'] for w in sites[tag] for m in marks[w] if m[5]=='?']
    packet('ink-a',initial)
