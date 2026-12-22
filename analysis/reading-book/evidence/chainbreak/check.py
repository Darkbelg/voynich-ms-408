"""Adjacent trial-group repeats and four-site echoes at mid-line dots and line turns."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from statistics import mean
import re, sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
sys.path.insert(0, str(OUT.parent))
import model


@lru_cache(maxsize=200000)
def compare(a, b):
    """0 exact, 1 substitution, 2 insertion/deletion, 3 more than one edit."""
    if a == b:
        return 0
    if len(a) == len(b):
        return 1 if sum(x != y for x,y in zip(a,b)) == 1 else 3
    if len(a) > len(b):
        a,b = b,a
    if len(a)+1 == len(b) and any(a == b[:i]+b[i+1:] for i in range(len(b))):
        return 2
    return 3


def trial(seq, evidence, before):
    # Take the group immediately touching the cut. Require a second dot in
    # the same fragment, avoiding artificial outer limits at a row edge.
    if before:
        seq = seq[::-1]
    for i in range(1,len(seq)):
        if seq[i].seg != seq[0].seg:
            return []
        mark,strength = evidence[seq[i if before else i-1].idx][:2]
        if strength == 'open':
            return []
        if mark == 'space':
            return seq[:i][::-1] if before else seq[:i]
    return []


def events(p, rr, unit):
    e = p['evidence']
    detached = p.get('detachedRows',[])
    for r in rr:
        if r.kind != 'line' or r.bad or r.n in detached:
            continue
        for i,a in enumerate(r.sites,1):
            mark,strength = e[a.idx][:2]
            if i == len(r.sites):
                if not model.trans(r) or r.next.n in detached:
                    continue
                other = r.next
                kind = {'stop':'stop','space':'wrap','none':'unmarked'}[mark]
                if unit=='group' and kind=='unmarked':
                    continue
                right = other.sites
            else:
                if mark != 'space' or r.sites[i].seg != a.seg:
                    continue
                other = r
                kind = 'inside'
                right = r.sites[i:]
            left = r.sites[:i]
            if unit == 'group':
                left = trial(left,e,True)
                right = trial(right,e,False)
                if min(len(left),len(right)) < 3:
                    continue
            else:
                left,right = left[-4:],right[:4]
                if any(len(z)<4 or z[0].seg != z[-1].seg for z in (left,right)):
                    continue
            if not all(x.codes for x in left+right):
                continue
            yield dict(kind=kind, strength=strength, row=r.n, endrow=other.n,
                       nl=len(r.sites), nr=len(other.sites), left=left,right=right)


def box(z):
    return ' '.join(str(f(x.box[i] for x in z)) for i,f in enumerate((min,min,max,max)))


def record(p,unit,d,base,tagged):
    item = dict(scan=p['scan'],folio=p['label'],row=d['row'],endrow=d['endrow'],
                kind=d['kind'],strength=d['strength'],unit=unit,base=base,tagged=tagged)
    for k in ('left','right'):
        z = d[k]
        item[k+'_ink'] = ' '.join(str(a.ink) for a in z)
        item[k+'_box'] = box(z)
        item[k+'_tags'] = ' '.join('+'.join(m[2] or '-' for m in a.ms) for a in z)
    return dict(item,local=str(ROOT/p['source']),yale=p['yale'])


def keys(z,mode):
    if mode=='base':
        return tuple(a.codes for a in z)
    return tuple(tuple((m[1],m[2]) for m in a.ms) for a in z)


def evaluate(p,unit,kind,ds,mode):
    for d in ds:
        d['x'],d['y'] = (keys(d[k],mode) for k in ('left','right'))
    for tol in (None,10):
        n = exact = near = 0
        exp_exact = exp_near = 0.
        for d in ds:
            # Give each observed left side unit weight, averaging over
            # all off-row right sides in its own boundary class.
            controls = [compare(d['x'],t['y']) for t in ds
                        if (t['row'] > d['endrow'] or t['endrow'] < d['row'])
                        and (tol is None or (abs(d['nl']-t['nl'])<=tol and abs(d['nr']-t['nr'])<=tol))]
            if controls:
                n += 1
                score = compare(d['x'],d['y'])
                exact += score==0
                near += score<3
                exp_exact += controls.count(0)/len(controls)
                exp_near += 1-controls.count(3)/len(controls)
        yield dict(scan=p['scan'],unit=unit,kind=kind,mode=mode,tolerance=tol or 'any',
                   all_n=len(ds),all_exact=sum(compare(d['x'],d['y'])==0 for d in ds),
                   all_near=sum(compare(d['x'],d['y'])<3 for d in ds),n=n,exact=exact,
                   expected_exact=round(exp_exact,8),near=near,expected_near=round(exp_near,8))


def summarise(results):
    groups = defaultdict(list)
    for t in results:
        groups[t['unit'],t['mode'],t['tolerance']].append(t)
    for (unit,mode,tol),ts in groups.items():
        bykind = defaultdict(list)
        for t in ts:
            bykind[t['kind']].append(t)
        common = set.intersection(*({t['scan'] for t in bykind[k] if t['n']}
                                  for k in ('inside','wrap','stop')))
        for subset in ('all','common','reserve_common','development_common'):
            for kind,allts in bykind.items():
                group = [t for t in allts if subset=='all' or (t['scan'] in common and
                         (subset=='common' or (t['scan'] in model.RESERVE)==(subset=='reserve_common')))]
                if not group:
                    continue
                matched = [t for t in group if t['n']]
                counts = {k:round(sum(t[k] for t in group),4) for k in
                          ('all_n','all_exact','all_near','n','exact','expected_exact','near','expected_near')}
                equal = mean((t['near']-t['expected_near'])/t['n'] for t in matched) if matched else None
                yield dict(unit=unit,mode=mode,tolerance=tol,sample=subset,kind=kind,
                           scans=len(group),matched_scans=len(matched),**counts,
                           equal_scan_excess_pp=round(100*equal,4) if equal is not None else '')


def main():
    sys.path.insert(0,str(OUT.parents[1]))
    from evidence.carry.previous import pages as previous
    pages = previous('edition11')
    rows = model.rows(pages)
    results,examples = [],[]
    for p in pages:
        s = p['scan']
        if s in model.PARTS | {129,130} or s not in rows:
            continue
        for unit in ('group','four'):
            bykind = defaultdict(list)
            for d in events(p,rows[s],unit):
                bykind[d['kind']].append(d)
                base,tagged = [compare(keys(d['left'],mode),keys(d['right'],mode)) for mode in ('base','tags')]
                assert (tagged==0) <= (base==0) and (tagged<3) <= (base<3)
                if base<3 and (unit=='group' or d['kind']!='inside'):
                    examples.append(record(p,unit,d,base,tagged))
            for kind,ds in bykind.items():
                for mode in ('base','tags'):
                    results.extend(evaluate(p,unit,kind,ds,mode))
    model.write(OUT/'scans.tsv',results)
    model.write(OUT/'summary.tsv',list(summarise(results)))
    model.write(OUT/'matches.tsv',examples)
    print('Reconstructed edition 11 and checked its SHA-256.')
    for name in set(t['local'] for t in examples):
        assert Path(name).is_file()
    if (OUT/'README.md').exists():
        for path in re.findall(r'\]\((/[^)#]+)',(OUT/'README.md').read_text()):
            assert Path(path).exists(), path


if __name__ == '__main__':
    main()
