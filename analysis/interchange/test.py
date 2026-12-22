"""Cross-leaf completion test. Only use the existing ordinary-colour visual edition."""
from pathlib import Path
import csv, subprocess, hashlib, random, json, statistics
from collections import Counter, defaultdict
from functools import lru_cache

here=Path(__file__).resolve().parent
def read(p):
    with open(here/p) as f: yield from csv.DictReader(f,delimiter='\t')
def save(p,ds):
    with open(here/p,'w') as f:
        out=csv.DictWriter(f,fieldnames=ds[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(ds)
display=subprocess.check_output(['node',here/'../grounding/display.cjs',*map(str,range(1,214))])
print('visual book',hashlib.sha256(display).hexdigest(),flush=True)
marks=defaultdict(list)
for m in csv.reader(display.decode().splitlines(),delimiter='\t'):
    marks[int(m[1])].append(m)
pages={int(d['scan']):d for d in read('../cup-audit/design/folds.tsv')}
words={int(d['word']):d for d in read('../dictionary/10-review/visual/symbols/words.tsv')}
ok={d['site'] for d in read('../cup-audit/results/observations.tsv') if d['case']=='support'}
ok.update(d['site'] for d in read('../cup-audit/results/verdicts.tsv') if d['outcome']=='revised')
exclude={i for d in read('../cup-audit/design/sites.tsv') if d['site'] not in ok for i in d['ids'].split()}
exclude.update(i for d in read('../alternation/cups/recheck/results/verdicts.tsv') if d['action']=='open' for i in d['ids'].split())
layout=json.loads((here/'../parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
popular={'◇▲■●●★✚','◇▲■✦▼▼▷'}
def pairs(mode):
    for n,page in pages.items():
        if n>205:continue  # final mixed-script notes outside the main register
        for row,ws in layout[str(n)]['rows'].items():
            seg=[]
            for w in ws:
                r=words[w]; ms=marks[w]
                good=ms and not r['features'] and not r['span'] and int(r['segment'])<900 and (n,r['segment'])!=(130,'79')
                good=good and all(m[5]!='?' and m[6]==m[11]=='0' for m in ms)
                if mode=='strict' and any(m[2] in exclude for m in ms): good=False
                if mode=='clear' and ('possible' in r['before']+r['after'] or '^' in r['before']+r['after']):good=False
                text=tuple((m[5],m[4] if mode=='variants' else '') for m in ms) if good else ()
                if mode=='join' and seg and seg[-1][1]+1==w and r['before'].startswith('possible') and words[seg[-1][1]]['segment']==r['segment']:
                    first,_,before=seg.pop()
                    text=before+text if text and before else ()
                    seg.append((first,w,text))
                else:seg.append((w,w,text))
            for i,((a,b,x),(c,d,y)) in enumerate(zip(seg,seg[1:])):
                if not x or not y or b+1!=c or words[b]['segment']!=words[c]['segment']:continue
                if mode=='omit' and show(y) in popular:continue
                if mode=='5+7' and (len(x),len(y))!=(5,7):continue
                end=words[d]['after']=='end'
                yield int(page['fold']),n,row,end,x,y,a,d
def show(item):return ''.join(s for s,v in item)
def test(mode,data,folds,control='length',trials=499):
    left=defaultdict(set); right=defaultdict(set)
    testset=[]
    for f,n,i,end,x,y,a,d in data:
        if f in folds:testset.append((n,i,end,x,y,a,d))
        else:
            left[x].add(y);right[y].add(x)
    eligible=[r for r in testset if r[3] in left and r[4] in right]
    @lru_cache(None)
    def partners(x):
        return set().union(*(right[z] for z in left[x]))
    @lru_cache(None)
    def score(x,y):
        if y in left[x]: return 3
        return min(2,len(partners(x)&right[y]))
    def counts(values):
        freq=Counter(values)
        direct=freq[3];new=len(values)-direct
        return (direct, (freq[1]+freq[2])/new if new else 0,freq[2]/new if new else 0)
    bins=defaultdict(list)
    sites=[]
    real=[]
    for n,i,end,x,y,a,d in eligible:
        k=(n,end,len(y),len(x) if control=='both' else 0)
        if control=='first':k+=(y[0],)
        if control=='boundary':k+=(x[-1],y[0])
        if control=='bothlengths+boundary':k+=(len(x),x[-1],y[0])
        if control=='ends':k+=(y[0],y[-1])
        if control=='gap':k+=(y[0],words[a]['after'])

        bins[k].append((x,y))
        val=score(x,y)
        real.append(val)
        if mode=='book' and folds=={3,4} and control=='length':
            sites.append(dict(scan=n,row=i,first=a,last=d,left=show(x),right=show(y),classification=['no path','one','multiple','direct'][val],
                start=marks[a][0][2],stop=marks[d][-1][2],leaf=pages[n]['component']))
    if sites:save('test-sites.tsv',sites)
    obs=counts(real)
    rand=random.Random(4082026)
    parts=[]
    mobile=0
    for bucket in bins.values():
        u,v=zip(*bucket)
        if len(set(v))>1 and len(set(u))>1:mobile+=len(bucket)
        parts.append((list(range(len(u))),[[score(a,b) for b in v] for a in u]))
    null=[]
    for j in range(trials):
        sample=[]
        for perm,matrix in parts:
            if len(perm)>1: rand.shuffle(perm)
            sample.extend(r[k] for r,k in zip(matrix,perm))
        null.append(counts(sample))
    row=dict(mode=mode,holdout=''.join(map(str,sorted(folds))),control=control,train_pairs=len(data)-len(testset),
        test_pairs=len(testset),eligible=len(eligible),movable=mobile,seen=real.count(3),novel=len(real)-real.count(3),
        bridges=real.count(1)+real.count(2),multiple=real.count(2),trials=trials)
    for k,name in enumerate(('direct','rate','multi_rate')):
        v=sorted(a[k] for a in null)
        for label,x in (('observed',obs[k]),('mean',statistics.mean(v)),('low',v[int(.025*trials)]),('high',v[int(.975*trials)]),
                        ('ge',sum(t>=obs[k] for t in v))):
            row[name+'_'+label]=round(x,6)
    print(mode,folds,control,len(eligible),obs,tuple(round(row[f+'_mean'],5) for f in ['direct','rate','multi_rate']),flush=True)
    score.cache_clear();partners.cache_clear()
    return row
if __name__=='__main__':
    data=list(pairs('book'))
    out=[test('book',data,{3,4},trials=1999),test('book',data,{3,4},'both',999)]
    for m in ['5+7','strict','clear','join','variants','omit']:
        out.append(test(m,list(pairs(m)),{3,4}))
    for f in range(5):out.append(test('book',data,{f}))
    save('test.tsv',out)
