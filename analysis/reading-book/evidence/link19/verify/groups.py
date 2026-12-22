"""Cross-check aggregate output and resample leaves jointly for the difference in gains."""
from collections import defaultdict
import csv
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def refkey(t):
    return (t['mask'],t['direction'],t['set'],t['basis'],t['kind'],t.get('leaf','all'))


def localkey(t,mask):
    return (mask,t['direction'],t['set'],{'book':'book','box':'px','all':'any'}[t['definition']],
            t['group'],t.get('leaf','all'))


def net(t):
    return int(t['right4'])-int(t['right2'])


def check():
    totals = {}
    matches = {}
    for mask,prefix in [('0',''),('1','neutral-')]:
        for t in read(HERE/(prefix+'totals.tsv')):
            totals[localkey(t,mask)]=t
        for t in read(HERE/(prefix+'matched.tsv')):
            if t['weight']=='uniform':
                matches[localkey(t,mask)]=t
    seen = set()
    for ref in read(HERE.parent/'scores.tsv'):
        key = refkey(ref)
        t = totals[key]
        seen.add(key)
        assert int(ref['delta'])==net(t)
        for a,b in [('n','n'),('better','gain4over2'),('worse','loss4over2')]+[
                ('hit'+s,'right'+s) for s in '1234']:
            assert ref[a]==t[b], (key,a)
        assert abs(float(ref['average'])-float(t['bits4over2']))<=5.05e-7
        assert abs(float(ref['bits'])/int(t['n'])-float(t['bits4over2']))<=1.01e-8
    print(len(seen),'aggregate rows')
    for ref in read(HERE.parent/'leaves.tsv'):
        key = refkey(ref)
        assert key not in seen
        seen.add(key)
        assert int(ref['net'])==net(totals[key])
    assert seen==set(totals)
    print(len(seen),'rows including leaves')
    for ref in read(HERE.parent/'matched.tsv'):
        key = refkey(ref)
        t = matches.pop(key)
        assert t['contexts']==ref['contexts'] and t['n']==ref['n']
        for a,b in [('gain','deltaAccuracy'),('bits','deltaBits')]:
            assert abs(float(ref[a])-float(t[b]))<=5.05e-7
    assert not matches
    print('All matched rows verified')
    return totals


def contrast(leaf_rows):
    # The same sampled leaves contribute to both rates. If one side has no
    # examples on a leaf, that side contributes zero to both sums for that leaf.
    def delta(rows):
        w,n,s,m=map(sum,zip(*rows))
        if n and m:
            return w/n-s/m
    leaves = sorted(leaf_rows, key=int)
    samples = [leaf_rows[l].get('whole',(0,0))+leaf_rows[l].get('split',(0,0)) for l in leaves]
    rng = Random(20261221)
    boot = sorted(x for _ in range(10000) if
                  (x:=delta(rng.choices(samples,k=len(samples)))) is not None)
    leave_out = [delta(samples[:i]+samples[i+1:]) for i in range(len(samples))]
    return [len(samples),delta(samples),len(boot),boot[len(boot)//40],
            boot[-1-len(boot)//40],min(leave_out),max(leave_out)]


if __name__ == '__main__':
    totals=check()
    sample = defaultdict(lambda:defaultdict(dict))
    for (mask,d,split,basis,kind,leaf),t in totals.items():
        if kind in ('whole','split') and leaf!='all':
            sample[mask,d,split,basis][leaf][kind] = (net(t),int(t['n']))
    with (HERE/'contrast.tsv').open('w') as f:
        out = csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(['mask','direction','set','basis','leaves','wholeMinusSplit',
                      'resamples','low','high','deleteOneMin','deleteOneMax'])
        for key in sorted(sample):
            out.writerow([*key,*contrast(sample[key])])
