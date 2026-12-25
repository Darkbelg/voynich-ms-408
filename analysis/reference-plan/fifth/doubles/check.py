"""Look for G75 versus a longer ending shared across two paired pictures."""
from pathlib import Path
import ast,sys,csv,hashlib
from itertools import combinations
from collections import defaultdict, Counter
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'handmer'))
from book import collect,table
def save(name,fields,rows):
    with open(d/(name+'.tsv'),'w',newline='') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(fields.split());out.writerows(rows)
words,runs,segments=collect()
panels=ast.literal_eval(next(x.value for x in ast.parse((a/'grounding/centres/rings.py').read_text()).body if isinstance(x,ast.Assign) and x.targets[0].id=='panels'))
F=[p[1] for p in panels]
P=[(F[1],F[2]),(F[3],F[4])]
units=defaultdict(list)
for s,f,sign,*_,bounds in panels:
    for band,(l,r) in enumerate(bounds,1):
        for w,q in words.items():
            if int(q['scan'])==s and l<=int(q['segment'])<=r:
                for kind in ['bands']+(['inner'] if band==len(bounds) else []):
                    units[kind,f].append((str(band),[w]))
for row in table(a/'grounding/lunar-actions/label_test.tsv'):
    if row['kind']=='figure':
        units['figures',row['wheel']].append(('-',list(map(int,row['runs'].split()))))
def record(ids):
    return [m for i in ids for m in runs.get(i,())] if ids and all(i in runs for i in ids) else []
def encode(ms,mode):
    g=[]
    for m in ms:
        q=m['variant'] or m['code'] if mode!='broad' else m['code']
        if q=='G13':
            if mode=='parts':
                g+=['G57']+['G8']*m['slants']+[m.get('returnVariant') or 'G9'];continue
            q+='.'+str(m['slants'])+(m.get('returnVariant') or '' if mode!='broad' else '')
        g.append(q)
    return tuple(g)
def detail(ids):
    ms=record(ids);xs,ys,us,vs=zip(*(m['box'] for m in ms))
    return [' '.join(map(str,ids)),' '.join(str(m['id'])+('.'+str(m['part']) if m['part'] else '') for m in ms),
            f'{min(xs)} {min(ys)} {max(us)} {max(vs)}',' '.join(words[i]['rotation'] for i in ids),
            words[ids[0]]['before'],words[ids[-1]]['after']]
answers=[];results=[];sizes=[]
for kind in ['inner','bands','figures']:
    for mode in ['strict','broad','parts']:
        for minimum in [2,3]:
            matches={}
            for f,g in combinations(F,2):
                keys=set();shorter=0
                for l,r in [(f,g),(g,f)]:
                    for b,i in units[kind,l]:
                        z=encode(record(i),mode)
                        if len(z)<=minimum or z[-1]!='G75':continue
                        shorter+=1
                        for c,j in units[kind,r]:
                            y=encode(record(j),mode)
                            if len(y)<=len(z) or y[-1]=='G75' or y[:len(z)-1]!=z[:-1]:continue
                            ending=y[len(z)-1:]
                            direction='first' if l==f else 'second'
                            keys.add((direction,ending,z[:-1]))
                            if minimum==2 and (f,g) in P:
                                answers.append([kind,mode,f,g,direction,' '.join(z[:-1]),' '.join(ending),l,b,*detail(i),r,c,*detail(j)])
                matches[f,g]=keys
                if minimum==2 and mode=='strict' and (f,g) in P:
                    sizes.append([kind,f,g,*[val for h in (f,g) for val in (len(units[kind,h]),sum(bool(record(z)) for _,z in units[kind,h]))],shorter,len(keys)])
            def compare(pair,other):
                return set((i,x) for i,x,y in matches[pair] for j,u,v in matches[other] if i==j and x==u and y!=v)
            same=compare(*P)
            comp=[compare(i,j) for i,j in combinations(matches,2) if not set(i)&set(j)]
            rev=[(i,x) for i,x,y in matches[P[0]] for j,u,v in matches[P[1]] if i!=j and x==u and y!=v]
            results.append([kind,mode,minimum,len(matches[P[0]]),len(matches[P[1]]),len(same),len(set(rev)),len(comp),sum(bool(q) for q in comp),sum(len(q)>=len(same) for q in comp)])
save('pairs','sample mode first second shorter beginning ending '+' '.join(k+'_'+x for k in ('short','long') for x in 'wheel band runs ink box rotation before after'.split()),answers)
save('sizes','sample first second positions_1 eligible_1 positions_2 eligible_2 short_sites distinct_pairs',sizes)
save('counts','sample mode base_min ram bull transferred reverse disjoint at_least_one at_least_observed',results)
for x in results:print(*x)
# After observing the innermost-band matches, measure ambiguity and frequency.
sites=[]
for z in answers:
    if z[0]=='inner' and z[1]=='strict' and len(z[5].split())==4:
        pre=tuple(z[5].split());end=tuple(z[6].split())
        for (f1,f2) in [(z[7],z[15])]:
            for kind in ['inner','bands','figures']:
                for f in F:
                    for b,ids in units[kind,f]:
                        q=encode(record(ids),'strict')
                        if q[:len(pre)]==pre and len(q)>len(pre):
                            u=[z[5],kind,f,b,' '.join(q[len(pre):]),*detail(ids)]
                            if u not in sites:sites.append(u)
save('variants','opening sample wheel band ending runs ink box rotation before after',sites)
half=defaultdict(list)
for f in F:
    for b,ids in units['inner',f]:
        q=encode(record(ids),'strict')
        if len(q)>=5:half[f].append((ids,q))
duo=[]
for f,g in combinations(F,2):
    for l,r in [(f,g),(g,f)]:
        for i,z in half[l]:
            if z[-1]!='G75':continue
            for j,y in half[r]:
                if len(y)<=len(z) or y[-1]=='G75' or y[:len(z)-1]!=z[:-1]:continue
                duo.append([l,r,' '.join(z[:-1]),' '.join(y[len(z)-1:]),*detail(i),*detail(j)])
save('all-four','short long beginning ending '+' '.join(k+'_'+x for k in ('short','long') for x in 'runs ink box rotation before after'.split()),duo)
ledger=[]
for r in table(a/'dictionary/10-review/corpus/sources.csv',','):
    if int(r['order']) not in range(127,135):continue
    with open(a.parent/r['file'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    ledger.append([r['order'],r['yale_label'],'../../../../'+r['file'],r['yale_original_url'],r['institution'],r['image_id'],r['retrieved'],r['sha256']])
save('sources','scan label local original author version retrieved sha256',ledger)
