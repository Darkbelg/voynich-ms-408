"""Predict a masked first run without its length. Run from anywhere with Python 3."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
import hashlib, math, random, re, sys

OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent))
import model

SHA = '441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4'
SIDES = ['prior','prev1','prev4','next1','next4','both']


def pages():
    if hashlib.sha256((OUT.parents[1]/'readings.js').read_bytes()).hexdigest()==SHA:
        return model.book()
    sys.path.insert(0,str(OUT.parents[1]))
    from evidence.carry.previous import pages as previous
    return previous('edition12')


def cluster(folio):
    # Same grouping of faces as chainbreak/contrast.py
    f = int(re.match(r'\d+',folio)[0])
    for block in ({85,86},{88,89},{94,95},{100,101,102}):
        if f in block:
            return min(block)
    return f


def bounds(sites,evidence,trial):
    for i,a in enumerate(sites[:-1],1):
        if a.seg != sites[i].seg:
            break
        if trial:
            mark,grade = evidence[a.idx][:2]
            if grade=='open' or mark=='stop':
                break
            if mark=='space':
                return i
        elif a.reason:
            if a.reason in ('clear','possible'):
                return i
            break


def keys(sites,tags):
    if tags:
        return tuple(tuple((m[1],m[2]) for m in a.ms) for a in sites)
    return tuple(a.codes for a in sites)


def box(z):
    return ' '.join(str(f(x.box[i] for x in z)) for i,f in enumerate((min,min,max,max)))


def events(ps,rows,mode):
    for p in ps:
        s = p['scan']
        if s in model.PARTS | {129,130}:
            continue
        detached = p.get('detachedRows',[])
        e = p['evidence']
        for r in rows.get(s,[]):
            if not model.trans(r) or r.n in detached or r.next.n in detached:
                continue
            mark = e[r.sites[-1].idx][0]
            seq = r.next.sites
            cut = bounds(seq,e,mode=='trial')
            if not cut:
                continue
            left,y,right = r.sites[-4:],seq[:cut],seq[cut:cut+4]
            if len(left)!=4 or len(right)!=4 or left[0].seg!=left[-1].seg or y[0].seg!=right[-1].seg:
                continue
            if not all(a.codes for a in left+y+right):
                continue
            a,b,c = (keys(z,mode=='tags') for z in (left,y,right))
            repeat = any(k[i:i+len(b)]==b for k in (a,c) for i in range(len(k)))
            info = dict(mode=mode,split='reserve' if s in model.RESERVE else 'development',
                        fold=model.fold(s),kind='stop' if mark=='stop' else 'turn',mark=mark,
                        scan=s,folio=p['label'],row=r.next.n,repeat=int(repeat))
            for name,z in [('prev',left),('answer',y),('next',right)]:
                info[name]=' '.join(str(x.ink) for x in z)
                info[name+'_box']=box(z)
            info.update(local=str(OUT.parents[3]/p['source']),yale=p['yale'])
            yield info,b,a[::-1],c


class Fit:
    def __init__(self,train):
        self.counts = defaultdict(Counter)
        self.example = {}
        for t,y,a,c in train:
            self.example.setdefault(y,t['answer'])
            self.counts[()][y] += 1
            for side,z in [('prev',a),('next',c)]:
                for i in range(1,5):
                    self.counts[side,z[:i]][y] += 1
        counts = self.counts[()]
        n = sum(counts.values())+1
        self.prior = {k:v/n for k,v in counts.items()}
        self.prior[None] = 1/n

    def predict(self,prev,nxt):
        probs = dict(prior=self.prior)
        for side,z in [('prev',prev),('next',nxt)]:
            p = self.prior
            for i in range(1,5):
                counts = self.counts[side,z[:i]]
                n = sum(counts.values())+16
                if counts:
                    p = {k:(counts[k]+16*v)/n for k,v in p.items()}
                probs[side+str(i)] = p
        probs['both'] = {k:(v+probs['next4'][k])/2 for k,v in probs['prev4'].items()}
        out = {}
        for m in SIDES:
            p = probs[m]
            assert abs(sum(p.values())-1)<1e-10
            out[m] = max(self.example,key=p.get),p
        return out


def evaluate(events,fold,kind,cases):
    train = [r for r in events if r[0]['fold'] not in {fold,0} and r[0]['kind']==kind]
    test = defaultdict(list)
    for t,y,a,c in events:
        if t['fold']==fold and t['kind']==kind:
            test[t['scan']].append((t,y,a,c))
    fit = Fit(train)
    assert not set(test).intersection(t[0]['scan'] for t in train)
    for s,rows in test.items():
        pred = [fit.predict(a,c) for t,y,a,c in rows]
        for i,(t,y,a,c) in enumerate(rows):
            ds = [j for j,(u,*_) in enumerate(rows) if abs(u['row']-t['row'])>=2]
            case = dict(t,known=int(y in fit.example),controls=len(ds))
            for m in SIDES:
                guess,p = pred[i][m]
                ok = guess==y
                case[m+'_guess'] = fit.example[guess]
                case[m+'_ok'] = int(ok)
                case[m+'_prob'] = round(p[guess],8)
                case[m+'_true'] = round(p.get(y,p[None]),8)
                assert ok <= case['known']
                for check in ('all','matched','unique'):
                    if check=='matched':
                        if m not in ('next4','prev4'):
                            continue
                        q = 2 if m=='prev4' else 3
                        donors = [j for j in ds if rows[j][q][0]==rows[i][q][0]]
                    elif check=='unique':
                        # Keep only non-repeated answers and controls where the
                        # tested answer is absent from both flanks as well.
                        donors = [] if t['repeat'] else [j for j in ds if all(
                            z[k:k+len(y)]!=y for z in rows[j][2:] for k in range(len(z)))]
                    else:
                        donors = ds
                    if check!='all':
                        case[m+'_'+check+'_n']=len(donors)
                    other = [pred[j][m] for j in donors]
                    score = math.log2(p.get(y,p[None]))
                    exp = sum(g==y for g,d in other)/len(other) if other else None
                    bits = score - sum(math.log2(d.get(y,d[None])) for g,d in other)/len(other) if other else None
                    if check=='all':
                        case[m+'_control']=round(exp,8) if other else ''
                        case[m+'_gain']=round(bits,8) if other else ''
                    if check=='all' or other:
                        yield dict(mode=t['mode'],split=t['split'],fold=fold,kind=kind,
                                   scan=s,leaf=cluster(t['folio']),method=m,check=check,
                                   known=case['known'],hit=int(ok),exp=exp,bits=bits)
            cases.append(case)


def summarise(records,contrasts):
    groups = defaultdict(list)
    for t in records:
        groups[t['mode'],t['split'],t['method'],t['check']].append(t)
    for (mode,split,method,check),rs in groups.items():
        label = dict(mode=mode,split=split,method=method,check=check)
        data = defaultdict(list)
        for t in rs:
            if t['bits'] is not None:
                data[t['kind'],t['scan']].append(t)
        common = set.intersection(*({s for k,s in data if k==kind} for kind in ('turn','stop')))
        for kind in ('turn','stop'):
            whole = [t for t in rs if t['kind']==kind]
            matched = [t for t in whole if t['bits'] is not None]
            for subset,z in [('eligible',whole),('controlled',matched),
                             ('common',[t for t in matched if t['scan'] in common])]:
                if not z:
                    continue
                scans = {t['scan'] for t in z}
                control = subset!='eligible'
                yield dict(**label,kind=kind,subset=subset,scans=len(scans),n=len(z),
                           known=sum(t['known'] for t in z),correct=sum(t['hit'] for t in z),
                           expected=round(sum(t['exp'] for t in z),4) if control else '',
                           bits=round(mean(t['bits'] for t in z),6) if control else '',
                           equal_scan_bits=round(mean(mean(t['bits'] for t in data[kind,s]) for s in scans),6) if control else '')
        if not common or method=='prior':
            continue
        blocks = defaultdict(list)
        for s in sorted(common):
            z = data['turn',s]
            delta = mean(t['bits'] for t in z)-mean(t['bits'] for t in data['stop',s])
            blocks[z[0]['leaf']].append(delta)
        items = list(blocks.values())
        rng = random.Random(408)
        def avg(xs):
            return sum(sum(x) for x in xs)/sum(map(len,xs))
        draws = sorted(avg(rng.choices(items,k=len(items))) for _ in range(10000))
        contrasts.append(dict(**label,scans=len(common),leaves=len(items),
                              turn_minus_stop=round(avg(items),6),low=round(draws[249],6),high=round(draws[9749],6)))


def main():
    ps = pages()
    rows = model.rows(ps)
    records,cases,contrasts = [],[],[]
    for mode in ('base','tags','trial'):
        ev = list(events(ps,rows,mode))
        for fold in [1,2,3,4,5,6,0]:
            for kind in ('turn','stop'):
                records.extend(evaluate(ev,fold,kind,cases))
    model.write(OUT/'cases.tsv',cases)
    model.write(OUT/'scores.tsv',list(summarise(records,contrasts)))
    model.write(OUT/'contrast.tsv',contrasts)
    for name in set(t['local'] for t in cases):
        assert Path(name).is_file()
    for doc in OUT.glob('*.md'):
        for path in re.findall(r'\]\((/[^)#]+)',doc.read_text()):
            assert Path(path).exists(), path


if __name__ == '__main__':
    main()
