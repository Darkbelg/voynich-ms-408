"""Drawing 140. Read-only tests on published reading-book rows, G13 expanded."""
from pathlib import Path
import csv, json, hashlib, random
from collections import Counter, defaultdict
from itertools import product
from math import log2
D=Path(__file__).resolve().parent
A=D.parents[3]
def table(path):
    with open(path) as f: yield from csv.DictReader(f,delimiter='\t')
def save(file,rows):
    with open(D/file,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)

bookfile=A/'reading-book/readings.js'
pages=json.loads(bookfile.read_text().split('=',1)[1].strip().rstrip(';'))['pages']
print('source',hashlib.sha256(bookfile.read_bytes()).hexdigest())
leaf={int(r['scan']):int(r['component']) for r in table(A/'cup-audit/design/folds.tsv')}
prior={int(r['ink'].split()[0]):r for r in table(D.parent/'hits.tsv') if r['position']=='0' or (r['position']=='3' and r['substitute']=='G296')}
readings={int(r['first']):r for packet in 'ABCDEF' for r in table(D/'readers'/f'{packet}.tsv')}
sample=list(table(D/'sample.tsv'))
assert len(readings)==96 and list(readings)==[int(r['first']) for r in sample]
def codes(ms):return tuple(m[1] for m in ms)
def clean(ms):return all(m[1] not in ('?','!') and not m[4] for m in ms)
def box(ms):return ' '.join(str(f(m[5][i] for m in ms)) for i,f in enumerate((min,min,max,max)))
def plain(s):return ' '.join(s)
shape={(): 'zero',('G296',):'one',('G296','G296'):'two free',('G2',):'two barred',('G2','G296'):'three barred',('G296',)*3:'three free',('G5',):'two marked'}
forms=['three barred','two free']
skip={167,181}
sampled={}; family=[]; wider=[]; contexts={}
def neighbors(rs,i):
    l,r=rs[i-1] if i>0 else None,rs[i+1] if i+1<len(rs) else None
    def safe(run):
        return run and run[1]==rs[i][1] and clean(run[5])
    before=plain(codes(l[5])) if safe(l) else ''
    after=plain(codes(r[5])) if safe(r) else ''
    return dict(prev=before,nex=after,previous=before.split()[-1] if before else ('edge' if not l else '?'),
                following=after.split()[0] if after else ('edge' if not r else '?'),
                penult=int(i==len(rs)-2))
for p in pages:
    scan=p['scan']
    for n,kind,rs in p['lines']:
        starts=[];a=[];index=[]
        for i,r in enumerate(rs):
            starts.append(len(a));a+=r[5];index+=[i]*len(r[5])
            if kind!='line' or not clean(r[5]) or scan in skip:continue
            s=codes(r[5])
            offset=0 if s[:2]==('G87','G3') else (1 if s[:3]==('G1','G87','G3') else None)
            if offset is None:continue
            j=offset+2
            while j<len(s) and s[j] in ('G296','G2','G5'):j+=1
            g=s[offset+2:j]
            wider.append(dict(scan=scan,leaf=leaf[scan],row=n,run=r[0],first=r[5][0][0],last=r[5][-1][0],box=box(r[5]),
                 prefix=offset,ending=plain(s[j:]),form=shape.get(g,'other'),middle=plain(g),firm=int('possible' not in r[2:4]),
                 **neighbors(rs,i)))
        s=codes(a)
        for i in range(len(s)-3):
            if s[i:i+2]!=('G87','G3'):continue
            j=i+2
            while j<len(s) and s[j] in ('G296','G2','G5'):j+=1
            if s[j:j+2]!=('G87','G63') or not clean(a[i:j+2]):continue
            g=s[i+2:j];form=shape.get(g,'other');j+=2
            first=a[i][0];k=index[i];r=rs[k]
            whole=(i==starts[k] and j==i+len(r[5]))
            obs=readings.get(first,{})
            typ='discovery' if scan in skip else 'original' if first==178110001 else 'test'
            fields=dict(scan=scan,leaf=leaf[scan],kind=kind,row=n,first=first,last=a[j-1][0],box=box(a[i:j]),form=form,
                   middle=plain(g),group=typ,whole=int(whole),firm=int(whole and 'possible' not in r[2:4]),
                   across=int(index[i]!=index[j-1]),run=r[0],**neighbors(rs,k))
            fields.update({key:obs.get(key,'') for key in ('feet','bar','tip','strength')})
            if obs:sampled[first]=fields
            family.append(fields)
            if form in forms:
                assert prior[first]['ink']==' '.join(str(m[0])+('/'+str(m[3]) if m[3] else '') for m in a[i:j])
                assert prior[first]['boxes']==box(a[i:j]) and (prior[first]['layout']=='whole')==whole
                contexts[first]=(a[:i][::-1],a[j:])
assert set(contexts)==set(prior) and set(sampled)==set(readings)
save('family.tsv',family);save('broader.tsv',wider)
def agree(a,b):
    if b['feet']=='?' or b['bar']=='?':return 'open'
    return 'yes' if a=={('2','12'):'two barred',('2','none'):'two free',('3','none'):'three free',('3','12'):'three barred',('1','none'):'one'}.get((b['feet'],b['bar'])) else 'no'
review=[]
for r in sample:
    id=int(r['first']);f=sampled[id];y=readings[id]
    assert f['box']==r['coordinates']
    review.append({**r,**y,'book':f['form'],'agreement':agree(f['form'],y),'group':f['group']})
save('review.tsv',review)
print('inspection',Counter((r['book'],r['agreement'],r['strength']) for r in review))
test=[r for r in family if r['group']=='test']
for name,rows in [('all',family),('test',test),('separate leaves',[r for r in test if r['leaf'] not in (167,177)])]:
    for k in ('all','whole','firm'):
        sub=[r for r in rows if k=='all' or r[k]]
        print(name,k,len(sub),Counter(r['form'] for r in sub))
focus=[r for r in test if r['form'] in forms]
for f in forms:
    sub=[r for r in focus if r['form']==f]
    print(f,Counter((r['kind'],r['whole']) for r in sub))
    print('whole line',[(r['first'],r['previous'],r['nex'],r['firm']) for r in sub if r['whole'] and r['kind']=='line'])
def shared(a,b):
    for i,(x,y) in enumerate(zip(a,b)):
        if x[1]!=y[1] or not clean([x,y]):return i
    return min(len(a),len(b))
pairs=[]
for x,y in product(*[[r for r in focus if r['form']==f] for f in forms]):
    l,r=[shared(a,b) for a,b in zip(contexts[x['first']],contexts[y['first']])]
    pairs.append(dict(first3=x['first'],first2=y['first'],left=l,right=r,width=6+l+r,whole=x['whole']*y['whole'],
                 bothfirm=x['firm']*y['firm'],same_tip=int(x['tip']==y['tip'] and x['tip']!='u'),
                 supported=int(agree(x['form'],x)=='yes' and agree(y['form'],y)=='yes')))
pairs.sort(key=lambda t:-t['width'])
save('pairs.tsv',pairs)
for name,part in [('all',pairs),('whole',[r for r in pairs if r['whole']]),('both firm',[r for r in pairs if r['bothfirm']]),('tip',[r for r in pairs if r['same_tip'] and r['supported']])]:
    print(name,len(part), 'extended both',sum(r['left']>0 and r['right']>0 for r in part),'longest',part[:1])
print('max with both',next(r for r in pairs if r['left'] and r['right']))
# The preceding and following groups must lie in the same indexed fragment.
def frame(r):return r['previous']=='G75' and r['nex'].endswith('G8 G9')
def describe(tag,data):
    print(tag)
    for f in forms:
        a=[r for r in data if r['form']==f and r['prev'] and r['nex']]
        print(f,sum(map(frame,a)),len(a),'firm',sum(frame(r) for r in a if r['firm']),sum(r['firm'] for r in a))
describe('Specific', [r for r in focus if r['whole'] and r['kind']=='line'])
ordinary=[r for r in wider if r['ending'] in ('G75','G64 G75')]
describe('Other endings',ordinary)
describe('Other endings without G1',[r for r in ordinary if r['prefix']==0])
# In each matched set condition on totals and compute the exact distribution
# of assignments with both properties. These are exploratory randomizations.
from math import comb
from functools import lru_cache
def conditional(data,controls,prop,first):
    strata=defaultdict(list)
    for r in data:strata[tuple(r[key] for key in controls)].append(r)
    probs=[1.0];obs=0;expected=0.;n=0;groups=0;leaves=set()
    for group in strata.values():
        a=sum(r['form']==first for r in group);b=sum(prop(r) for r in group);m=len(group)
        if a==0 or a==m or b==0 or b==m:continue
        obs+=sum(r['form']==first and prop(r) for r in group)
        expected+=a*b/m;n+=m;groups+=1;leaves.add(group[0]['leaf'])
        nxt=[0.]*(len(probs)+min(a,b))
        for i in range(max(0,b+a-m),min(a,b)+1):
            q=comb(a,i)*comb(m-a,b-i)/comb(m,b)
            for j,u in enumerate(probs):nxt[i+j]+=q*u
        probs=nxt
    tail=sum(v for j,v in enumerate(probs) if abs(j-expected)>=abs(obs-expected)-1e-8)
    return dict(informative_cells=groups,leaves=len(leaves),tokens=n,observed=obs,expected=round(expected,3),two_sided=round(tail,6))
cases=[]
for f in ['three barred','two barred','three free','one']:
    for edges in (0,1):
        pool=[r for r in ordinary if r['form'] in (f,'two free') and (not edges or r['firm'])]
        for label,controls,prop in [
            ('short ending',('scan','prefix'),lambda r:r['ending']=='G75'),
            ('prefix',('scan','ending'),lambda r:r['prefix']==1),
            ('neighbor frame',('scan','prefix','ending'),frame),
            ('previous G75',('scan','prefix','ending'),lambda r:r['previous']=='G75'),
            ('next ends G8 G9',('scan','prefix','ending'),lambda r:r['nex'].endswith('G8 G9'))]:
            p=pool if label in ('short ending','prefix') else [r for r in pool if r['prev'] and r['nex']]
            a=[r for r in p if r['form']==f];b=[r for r in p if r['form']!=f]
            cases.append(dict(form=f,firm=edges,property=label,yes=sum(map(prop,a)),n=len(a),two_free_yes=sum(map(prop,b)),
                two_free_n=len(b),**conditional(p,controls,prop,f)))
save('controls.tsv',cases)
# Use one ending on a page to predict the choice with a different ending.
# Stratify by presence of G1. Compare scans sharing the same final section.
def transfer(rows):
    by=defaultdict(lambda:[0,0])
    for r in rows:
        k=r['scan'],r['prefix'],int(r['ending']=='G75')
        by[k][0]+=int(r['form']==forms[0]);by[k][1]+=1
    out=[]
    for (scan,p,e),(a,n) in sorted(by.items()):
        if (scan,p,1-e) not in by:continue
        t,m=by[scan,p,1-e]
        out.append(dict(scan=scan,prefix=p,training_ending='G75' if e else 'G64 G75',train_bar=a,train_total=n,test_bar=t,test_total=m))
    return out
for tag,pool in [('all',ordinary),('stars',[r for r in ordinary if 183<=r['scan']<=205])]:
    pool=[r for r in pool if r['form'] in forms]
    res=transfer(pool);save('transfer-'+tag+'.tsv',res)
    for a in [True,False]:
        part=[r for r in res if bool(r['train_bar'])==a]
        print('transfer',tag,'bar in train',a,len(set(p['scan'] for p in part)),sum(p['test_bar'] for p in part),sum(p['test_total'] for p in part))
    # Compare proportions by taking G75 as evidence, G64 G75 as test.
    # Require at least 3 training observations, to avoid singletons.
    for a in [True,False]:
        part=[r for r in res if bool(r['train_bar'])==a and r['training_ending']=='G75' and r['train_total']>=3]
        print('one way',tag,a,len(part),sum(p['test_bar'] for p in part),sum(p['test_total'] for p in part))
    for f in forms:
        print(tag,f,Counter((r['prefix'],r['ending']) for r in pool if r['form']==f))
    both=defaultdict(set)
    for r in pool:both[r['scan'],r['row'],r['prefix'],r['ending']].add(r['form'])
    print('same row',sum(len(s)==2 for s in both.values()))
for edges in (0,1):
    for form in ('three barred','two free'):
        s=[r for r in ordinary if r['form'] in (form,'three free') and (r['firm'] or not edges)]
        print('3 free vs',form,edges,conditional(s,('scan','prefix'),lambda r:r['ending']=='G75','three free'))
# Sensitivity to minimum count, edges and direction of transfer.
trans=[]
for dataset,subset in [('all',ordinary),('stars',[r for r in ordinary if 183<=r['scan']<=205])]:
    for firm in (0,1):
        pool=[r for r in subset if r['form'] in forms and (r['firm'] or not firm)]
        for ending in ('G75','G64 G75'):
            for minimum in [1,3,5]:
                eligible={(r['scan'],r['prefix']):r for r in transfer(pool) if r['training_ending']==ending and r['train_total']>=minimum}
                evaluate=[r for r in pool if r['ending']!=ending and (r['scan'],r['prefix']) in eligible]
                def seen(r):return eligible[r['scan'],r['prefix']]['train_bar']>0
                a=[r for r in evaluate if seen(r)]
                b=[r for r in evaluate if not seen(r)]
                out=dict(dataset=dataset,firm=firm,train=ending,minimum=minimum,scans=len(set(r['scan'] for r in evaluate)),
                    seen_yes=sum(r['form']==forms[0] for r in a),seen_n=len(a),absent_yes=sum(r['form']==forms[0] for r in b),absent_n=len(b))
                trans.append(out)
save('transfer.tsv',trans)
