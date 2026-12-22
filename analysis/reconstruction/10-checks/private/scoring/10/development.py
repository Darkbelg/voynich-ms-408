"""Role 10. Run with python3 development.py here, after the handoff checksum gates."""
import csv, json, math, hashlib, re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, mean

import numpy as np

root = Path(__file__).resolve().parents[4]
ctx, pic = root/'08-context', root/'09-pictures'
assert __debug__
def rows(file):
    with file.open(newline='') as f:
        return list(csv.DictReader(f))

def keyed(file, *fields):
    records = rows(file)
    out = {tuple(r[k] for k in fields):r for r in records}
    assert len(out) == len(records), file
    return out

def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

split = keyed(root/'10-checks/split.csv','scan')
coverage = keyed(root/'10-checks/coverage-v1/scans.csv','scan')
assert split.keys() == coverage.keys()
for key, status in split.items():
    assert status.items() <= coverage[key].items()
    if status['split']=='test':
        assert coverage[key]['coverage']=='excluded'
        assert not any(coverage[key][c] for c in ('assignment_a','assignment_b','spans_a','spans_b'))
assert Counter(x['group'] for x in split.values() if x['split']=='test').most_common() and [
    2 for _ in range(14)] == list(Counter(x['group'] for x in split.values() if x['split']=='test').values())
print('Context coverage: 14 groups with both views excluded from the survey. No eligible passages.')

index = keyed(root/'../../index.csv','order')
for folder in (ctx,pic):
    refs = (folder/'sources.md').read_text()
    links = re.findall(r'\]\(([^)]+)\)', refs)
    for link in links:
        if not link.startswith('https://'):
            assert (folder/link).is_file(), link
    originals = [l for l in links if l.endswith('.tif')]
    for original in originals:
        scan = str(int(Path(original).name.split('_')[0]))
        assert split[scan,]['split']=='development'
        rec = index[scan,]
        assert original=='../../../'+rec['file'] and rec['yale_original_url'] in links
        assert digest(folder/original)==rec['sha256']
        assert rec['sha256']+'  '+original in (folder/'inputs.sha256').read_text().splitlines()
    print(folder.name, len(originals),'indexed development TIFFs verified and all local source links resolve')

# Compute the position-only graph without looking at any content calls.
geom = rows(pic/'packets/geometry.csv')
candidates = keyed(pic/'roles/08.csv','map','t')
primary = {r['map']:r for r in rows(pic/'comparisons.csv') if r['method']=='primary'}
hist = Counter()
for m in sorted(set(r['map'] for r in geom)):
    def points(kind):
        return {r['id']:(int(r['x']),int(r['y']),int(r['width_band']))
                for r in geom if r['map']==m and r['type']==kind}
    T,P = points('T'),points('P')
    ds = {(i,j):math.dist(T[i][:2],P[j][:2]) for i in T for j in P}
    near_t = {i:min(ds[i,j] for j in P) for i in T}
    near_p = {j:min(ds[i,j] for i in T) for j in P}
    radius = 2*median(near_t.values())
    graph = {i:[j for j in P if ds[i,j]<=radius and (3*ds[i,j]<=4*max(near_t[i],near_p[j])
            or abs(T[i][0]-P[j][0])<50*(2+T[i][2]+P[j][2]))] for i in T}
    incidence = Counter(j for choices in graph.values() for j in choices)
    for i,choices in graph.items():
        rec = candidates.pop((m,i))
        assert sorted(choices, key=lambda j:P[j][0]) == rec['candidates'].split()
        assert len(choices)!=1 or incidence[choices[0]]>1
        assert not rec['unique']
        hist[len(choices)] += 1
    rec = primary.pop(m)
    assert split[rec['scan'],]['group']==rec['group'] and split[rec['scan'],]['split']=='development'
    assert [int(rec[k]) for k in ('T','P','edges','matched_pairs')]==[len(T),len(P),0,0]
assert not candidates and not primary and not rows(pic/'eligible.csv')
print('Picture geometry: T candidate counts', dict(sorted(hist.items())), 'zero reciprocal singletons, no eligible prediction.')

# Independent leave-one-group-out ridge fits by augmented weighted least squares.
F = {v['id']:v for v in json.loads((ctx/'features.json').read_text())}
L = {r['id']:r for r in rows(ctx/'labels.csv')}
assert len(F)==len(rows(ctx/'labels.csv')) and F.keys()==L.keys()
bygroup = defaultdict(list)
Y = {}
for i,site in F.items():
    r = L[i]
    assert site['group']==r['group']
    bygroup[r['group']].append(i)
    assert r['target']=={'YY':'1','NN':'0'}.get(r['upper'],'')
    if r['target']:
        Y[i] = int(r['target'])
sources = keyed(ctx/'sources.csv','scan')
maps = keyed(ctx/'map.csv','id')
assert len(maps)==len(F)
for (i,),r in maps.items():
    scan = r['scan']
    assert sources[scan,]['group']==F[i]['group']==r['group']==split[scan,]['group']
    assert split[scan,]['split']=='development'
    l,t,h,b = json.loads(sources[scan,]['boxes'])[int(r['box'])]
    x,w = int(r['x']),int(r['w'])
    assert l<=x-7*w and x+7*w<=h and t<=int(r['y'])<b

D = ('inc','dec')
M = ('Base','Local','Layout','Distant','Copy','Shuffle')
vecs = {i: [n for d in D for part in ('local','far') for n in v['main'][d][part]] for i,v in F.items()}
closest = sorted((min((math.dist(vecs[i],vecs[j]),j) for j in F if F[j]['group']!=v['group']),i)
                 for i,v in F.items())
removed = {i for _,i in closest[:len(F)//10]}
distances = keyed(ctx/'distances.csv','id')
for (dist,ref),i in closest:
    row = distances.pop((i,))
    assert row['ref']==ref and math.isclose(dist,float(row['dist'])) and int(row['remove'])==(i in removed)
assert not distances

def logistic(x):
    return 1/(1+np.exp(-x))

def ridge(X,y):
    B = np.zeros(X.shape[1])
    for step in range(50):
        eta = X@B
        p = logistic(eta)
        scale = np.sqrt(p*(1-p))
        z = scale*eta+(y-p)/scale
        updated = np.linalg.lstsq(np.vstack([scale[:,None]*X,np.eye(len(B))]),
                                  np.concatenate([z,np.zeros(len(B))]),rcond=None)[0]
        if max(abs(updated-B))<1e-12:
            return updated
        B = updated
    raise ValueError('fit failed')

maximum = defaultdict(float)
def check(name,a,b):
    err = abs(float(a)-float(b))
    assert err<1e-8, (name,a,b)
    maximum[name] = max(maximum[name],err)

predictions = keyed(ctx/'held-out.csv','id','variant','direction','model','donor')
fit = json.loads((ctx/'fit.json').read_text())
probs = defaultdict(list)
for variant in ('main','shift'):
    for d in D:
        side = {i:v[variant][d] for i,v in F.items()}
        design = {i:[1]+s['local']+s['layout']+s['far'] for i,s in side.items()}
        for omitted in [None]+list(bygroup):
            train = [i for i in Y if F[i]['group']!=omitted]
            X = np.array([design[i] for i in train])
            y = np.array([Y[i] for i in train])
            coefs = {m:ridge(X[:,:k],y) for m,k in zip(M,[1,13,19,31])}
            flags = np.array([side[i]['copy'] for i in train])
            coefs['Copy'] = [(1+y[flags==k].sum())/(2+(flags==k).sum()) for k in (0,1)]
            if omitted is None:
                for m,vector in coefs.items():
                    expected = fit[variant][d][m]
                    assert len(expected)==len(vector)
                    for a,b in zip(vector,expected):
                        check('fit',a,b)
                continue
            for i in bygroup[omitted]:
                def record(m,j,p):
                    r = predictions.pop((i,variant,d,m,j))
                    assert 0<=p<=1 and 0<=float(r['prob'])<=1
                    check('probability',p,r['prob'])
                    probs[i,variant,d,m].append(float(p))
                for m in M[:4]:
                    b = coefs[m]
                    record(m,'-',logistic(design[i][:len(b)]@b))
                flag = side[i]['copy']
                record('Copy','-',coefs['Copy'][flag])
                for j in bygroup[omitted]:
                    if i!=j and side[j]['copy']==flag:
                        record('Shuffle',j,logistic((design[i][:19]+side[j]['far'])@coefs['Distant']))
assert not predictions
print('Context:',len(F),'sites across',len(bygroup),'development groups, all held-out probabilities and full fit matched.')

losses = keyed(ctx/'losses.csv','check','direction','id','group','model')
groups = keyed(ctx/'groups.csv','check','direction','group')
summary = keyed(ctx/'summary.csv','check','direction','model')
output = []
for test in ('main','shift','body','distinct'):
    variant = 'shift' if test=='shift' else 'main'
    for d in D:
        runs = []
        sites = 0
        for g,ids in bygroup.items():
            paired = [i for i in ids if all(probs[i,variant,a,'Shuffle'] for a in D)]
            valid = [i for i in paired if i in Y and (test!='distinct' or i not in removed)
                     and (test!='body' or L[i]['body']=='YY')]
            counts = dict(total=len(ids), paired=len(paired), missing_donors=sum(not probs[i,variant,d,'Shuffle'] for i in ids),
                          unresolved=sum(i not in Y for i in ids),disagree=sum(L[i]['upper'] in ('NY','YN') for i in ids),
                          body_yes=sum(L[i]['body']=='YY' for i in ids),scored=len(valid),yes=sum(Y[i] for i in valid))
            r = groups.pop((test,d,g))
            assert all(int(r[k])==n for k,n in counts.items())
            if not valid:
                continue
            sites += len(valid)
            run = {}
            for m in M:
                values = []
                for i in valid:
                    loss = mean((Y[i]-p)**2 for p in probs[i,variant,d,m])
                    check('loss',loss,losses.pop((test,d,i,g,m))['loss'])
                    values.append(loss)
                run[m]=mean(values)
                check('group loss',run[m],r[m])
            for m in M:
                check('group delta',run[m]-run['Distant'],r['delta_'+m])
            runs.append(run)
        for m in M:
            delta = [g[m]-g['Distant'] for g in runs]
            wins,loss = sum(a>0 for a in delta),sum(a<0 for a in delta)
            n = wins+loss
            p = sum(math.comb(n,k) for k in range(loss+1))/2**n
            result = dict(check=test,direction=d,model=m,sites=sites,groups=len(runs),wins=wins,
                          ties=len(runs)-n,losses=loss,p=p,delta=mean(delta),loss=mean(g[m] for g in runs))
            frozen = summary.pop((test,d,m))
            for field in ('sites','groups','wins','ties','losses','p','delta','loss'):
                check('summary '+field,result[field],frozen[field])
            output.append(result)
assert not losses and not groups and not summary
with open('context-recomputed.csv','w',newline='') as f:
    writer = csv.DictWriter(f,fieldnames=output[0].keys())
    writer.writeheader()
    writer.writerows(output)
print('All site, group and summary rows matched. Maximum absolute differences:',dict(maximum))
