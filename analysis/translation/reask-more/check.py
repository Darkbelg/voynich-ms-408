"""Reproduce the two directional comparisons. No calls to the network."""
from collections import Counter
import hashlib
from pathlib import Path
import sys
import os

D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent))
from corpus import pages, units, seq, addr, boxes, rows, save, VIS, HERE, ROOT

ledger = HERE.parent / 'grounding/sources.tsv'
sources = {int(r['order']): r for r in rows(ledger)}
inputs = {ledger, HERE / 'corpus.py', HERE.parent / 'reading-book/readings.js',
          VIS / 'locations.tsv', VIS / 'key.tsv', VIS / 'held.tsv', VIS / 'words.tsv'}
used = set()
tips = {'G3a': 'free', 'G3b': 'loop', 'G3': 'unspecified', 'G3u': 'unclear'}
forms = {('G87', k, 'G13.2'): v for k,v in tips.items()}


def load(name):
    inputs.add(HERE / name)
    return list(rows(HERE / name))


def relative(path):
    assert path.is_file()
    return os.path.relpath(path, D)


def reference(mm):
    used.add(mm[0].scan)
    return dict(scan=mm[0].scan, folio=sources[mm[0].scan]['yale_label'],
                row=mm[0].line, segment=mm[0].seg, ink=addr(mm), box=boxes(mm),
                words=' '.join(map(str,dict.fromkeys(m.word for m in mm))),
                aliases=' '.join(f'{m.ink}={m.aliases}' for m in mm if m.aliases),
                doubtful=addr([m for m in mm if not m.certain]))


def counter(w):
    # Only one bridge and at least one sign after the contiguous cup series.
    at=[i for i,g in enumerate(w) if g in ('G2','G5')]
    if len(at)!=1:
        return None
    i=at[0]+1
    j=i
    while j<len(w) and w[j]=='G296':
        j+=1
    if j<len(w):
        return w[:i],w[j:],2+j-i


def test_rows(pp):
    checks=[]
    rejected=[]
    for scan,ll in pp.items():
        if scan in (196,199):
            continue
        for line in ll:
            if not line or line[0].kind!='line':
                continue
            for mode in ('index','trial'):
                us=list(units([line],mode))
                z=[seq(u) if all(m.certain for m in u) else () for u in us]
                counts=list(map(counter,z))
                for i,w in enumerate(z):
                    if not w:
                        continue
                    tip=forms.get(w,'other')
                    def seek(step):
                        for j in range(i+step,len(us) if step>0 else -1,step):
                            if not z[j] or any(m.seg!=us[i][0].seg for m in us[j]):
                                return
                            if counts[j]:
                                return j
                    a=seek(-1)
                    b=seek(1)
                    if a is None or b is None or counts[a][:2]==counts[b][:2]:
                        if tip!='other':
                            reason='no pair' if a is None or b is None else 'identical frame'
                            rejected.append(dict(mode=mode,tip=tip,reason=reason,**reference(us[i])))
                        continue
                    h1,e1,n1=counts[a]
                    h2,e2,n2=counts[b]
                    # Unknowns between the endpoints were vetoed in seek().
                    checks.append(dict(mode=mode,tip=tip,adjacent=int(i-a==b-i==1),
                          same_start=int(h1==h2),left=n1,right=n2,delta=n2-n1,
                          middle=addr(us[i]),left_box=boxes(us[a]),right_box=boxes(us[b]),
                          left_ink=addr(us[a]),right_ink=addr(us[b]),**reference(sum(us[a:b+1],[]))))
    # Keep full addresses for all reported controls and all tested tall tips.
    pool_scans={r['scan'] for r in checks if r['tip']=='free'}
    save(D/'pairs.tsv',[r for r in checks if r['tip']!='other' or r['scan'] in pool_scans])
    save(D/'focal.tsv',[r for r in checks if r['tip']=='free' and r['adjacent'] and r['mode']=='index'])
    save(D/'outside-test.tsv',rejected)
    summary=[]
    for mode in ('index','trial'):
        for scope in ('adjacent','nearest'):
            for start in ('all','same'):
                pool=[r for r in checks if r['mode']==mode and (scope=='nearest' or r['adjacent'])
                      and (start=='all' or r['same_start'])]
                scans={r['scan'] for r in pool if r['tip']=='free'}
                for tip in [*tips.values(),'others on free scans']:
                    subset=[r for r in pool if (r['tip']==tip if tip in tips.values() else
                            r['scan'] in scans and r['tip']!='free')]
                    d=Counter(r['delta'] for r in subset)
                    summary.append(dict(mode=mode,scope=scope,start=start,tip=tip,n=len(subset),
                        scans=len(set(r['scan'] for r in subset)),plus=d[1],same=d[0],minus=d[-1],
                        other=len(subset)-d[1]-d[0]-d[-1],
                        plus_scans=len(set(r['scan'] for r in subset if r['delta']==1))))
    save(D/'summary.tsv',summary)


def wheel_counts():
    a=load('sets-a/rays122.tsv')
    b=load('sets-b/radials122.tsv')
    assert len(a)==len(b)==17
    for seg,r,t in zip([35,36,37,38,*range(22,35)],a,b):
        left,right=r['stars_anticlockwise'],r['stars_clockwise']
        assert (left,right)==(t['ccw_n'],t['cw_n'])
        yield 122,seg,t['text'],int(left),int(right)
    a=load('sets-a/wedges124.tsv')
    b=load('sets-b/radials/sectors124.tsv')
    assert len(a)==len(b)==16
    assert [r['large_count'] for r in a]==[r['large_stars'] for r in b]
    for i,seg in enumerate(range(55,63)):
        assert a[2*i+1]['outer']=='writing'
        yield 124,seg,b[2*i+1]['sector'],int(a[2*i]['large_count']),int(a[(2*i+2)%16]['large_count'])
    a=load('sets-a/arcs125.tsv')
    b=load('sets-b/arcs125.tsv')
    assert len(a)==len(b)==16
    count=[int(t['n']) if r['min_count']==r['max_count']==t['n'] and not t['adjacent_doubt']
           else None for r,t in zip(a,b)]
    for i,seg in enumerate(range(5,21)):
        yield 125,seg,b[i]['set'],count[i-1],count[i]


def test_wheels(pp):
    wheel=[]
    for scan,seg,slot,left,right in wheel_counts():
        mm=[m for l in pp[scan] for m in l if m.seg==seg]
        assert mm[0].before and mm[-1].after
        hits=[]
        possible=[]
        for i in range(len(mm)-2):
            window=mm[i:i+3]
            for w,tip in forms.items():
                if all(m.strict==v or not m.certain for m,v in zip(window,w)):
                    whole=window[0].before and window[-1].after and not any(m.after for m in window[:-1])
                    label=f"{tip}/{('whole' if whole else 'window')}/{addr(window)}"
                    (hits if all(m.certain for m in window) else possible).append(label)
        wheel.append(dict(slot=slot,left=left,right=right,
                      delta=right-left if left is not None and right is not None else '',
                      confirmed=' | '.join(hits),possible=' | '.join(possible),**reference(mm)))
    save(D/'wheels.tsv',wheel)


if __name__=='__main__':
    pp=pages()
    test_rows(pp)
    test_wheels(pp)
    photos=[]
    for s in sorted(used|{196,199}):
        r=sources[s]
        photos.append(dict(scan=s,folio=r['yale_label'],local=relative(ledger.parent / r['file']),
                url=r['yale_original_url'],institution=r['institution'],retrieved=r['retrieved'],
                version=r['image_id'],sha256=r['sha256']))
    save(D/'sources.tsv',photos)
    save(D/'inputs.tsv',[dict(local=relative(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest())
                        for f in sorted(inputs)])
