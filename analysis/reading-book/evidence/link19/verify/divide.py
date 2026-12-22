"""Reproduce the two candidate boundary test from the frozen reading book."""
from collections import Counter, defaultdict
from csv import writer
from math import log2
from pathlib import Path
import sys
import gzip

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from evidence.link19.base import edition, rows, eligible, BAN, panel, full, gap


def neutral(a):
    return '+'.join('G3' if part in {'G3a','G3b','G3u'} else part for part in full(a).split('+'))


def sequences():
    """Cut rows once on disqualifying transitions. Enumerate both lengths from survivors."""
    for p in edition():
        scan = p['scan']
        if not 3 <= scan <= 206 or scan in BAN:
            continue
        band = panel(scan)
        for row in rows([p]).get(scan,[]):
            if not eligible(row,p):
                continue
            run = []
            for a in row.sites:
                if not a.codes or (run and (run[-1].seg!=a.seg or not -25<=gap(run[-1],a)<=150)):
                    if len(run)>=5:
                        yield band,p,row.n,run
                    run = []
                if a.codes:
                    run.append(a)
            if len(run)>=5:
                yield band,p,row.n,run


def data():
    train = defaultdict(list)
    test = defaultdict(list)
    forms = set()
    for b,p,row,run in sequences():
        keys = tuple(map(neutral,run))
        forms.update(keys)
        for k in range(len(run)-4):
            train[b].append(keys[k:k+5])
        for k in range(5,len(run)-5):
            a,x,c = run[k-1:k+2]
            dl,dr = gap(a,x),gap(x,c)
            sl,sr = (p['evidence'][z.idx][0]=='space' for z in (a,x))
            test[b].append((p['scan'],row,x.ink,dl,dr,sl,sr,keys[k-5:k+6]))
    return train,test,len(forms)


def fit(train,band,size,reverse):
    # Store counts of strings in reverse query order, starting with the answer.
    total = 0
    den = Counter()
    num = Counter()
    for b,records in train.items():
        if b and b!=band:
            for keys in records:
                total += 1
                q = keys if reverse else keys[::-1]
                for j in range(1,6):
                    num[q[:j]] += 1
                    if j>1:
                        den[q[1:j]] += 1
    def score(q):
        a,b = 1+num[q[:1]],size+total
        logs = []
        for j in range(2,6):
            a,b = 4*a+b*num[q[:j]],b*(4+den[q[1:j]])
            logs.append(log2(a/b))
        return logs
    return score


def side(l,r,eps=0):
    return 'L' if l>r+eps else 'R' if r>l+eps else '='


def run():
    train,test,size = data()
    print('V',size,'five',sum(map(len,train.values())),'eleven',sum(map(len,test.values())),flush=True)
    stats = defaultdict(Counter)
    with gzip.open(HERE/'division.tsv.gz','wt',compresslevel=5) as f:
        out = writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['scan','row','ink','band','left','right','book','px','geometry',
                      *(k+str(j) for j in range(1,5) for k in ('diff','side'))])
        for band in sorted(test):
            forward = fit(train,band,size,False)
            backward = fit(train,band,size,True)
            for s,row,ink,dl,dr,sl,sr,x in test[band]:
                # For a cut before x[k], score x[k] from the left and x[k-1] from the right.
                # A higher surprise indicates the less predictable crossing.
                def surprise(k):
                    fwd = forward(x[k-4:k+1][::-1])
                    rev = backward(x[k-1:k+4])
                    return [-(a+b)/2 for a,b in zip(fwd,rev)]
                l,r = surprise(5),surprise(6)
                book = side(sl,sr)
                px = side(dl>=15,dr>=15)
                geometry = side(dl,dr)
                choices = [side(a,b,1e-10) for a,b in zip(l,r)]
                out.writerow([s,row,ink,band,dl,dr,book,px,geometry,
                              *(v for i in range(4) for v in (f'{l[i]-r[i]:.12g}',choices[i]))])
                for ref,actual in [('book',book),('px',px),('agree',book if book==px else '=')]:
                    if actual=='=':
                        continue
                    st = stats['reserve' if band==0 else 'development',ref]
                    st['n']+=1
                    for i,pick in enumerate([geometry]+choices):
                        st[i]+=0.5 if pick=='=' else int(pick==actual)
                        st['tie'+str(i)]+=pick=='='
            print('band',band,len(train[band]),len(test[band]),flush=True)
            del forward,backward
    with (HERE/'division-scores.tsv').open('w') as f:
        out = writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['set','ref','n','geometry','depth1','depth2','depth3','depth4',
                      'tieGeometry','tie1','tie2','tie3','tie4'])
        for key,z in sorted(stats.items()):
            result = [*key,z['n'],*[z[j] for j in range(5)],*[z['tie'+str(j)] for j in range(5)]]
            print(*result)
            out.writerow(result)


if __name__ == '__main__':
    run()
