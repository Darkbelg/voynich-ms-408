import csv
from statistics import mean
from collections import Counter
def read(p,sep=','):return list(csv.DictReader(open(p),delimiter=sep))
def table(file,rows):
    with open(file,'w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
K={x['card']:x for x in read('key.csv')}
ids={int(x['set']):k for k,x in K.items()}
strict=set(open('corroborated.txt').readline().split())
traits='direction number colour root foliage structure'.split()
opens=[]
for i in [1,2]:
    data=read('votes/open%d.tsv'%i,'\t')
    assert len(data)==26 and {x['card'] for x in data}==set(K)
    opens.append({x['card']:x for x in data})
pairs=[]
for t in traits[:-1]:
    for l,r in [(1,216),(20,438),(25,194),(43,429),(167,168),(221,222),(262,359)]:
        a,b=ids[l],ids[r]
        votes=[(o[a][t],o[b][t]) for o in opens]
        states=['missing' if 'x' in v else 'same' if v[0]==v[1] else 'change' for v in votes]
        pairs.append(dict(trait=t,genus=K[a]['genus'],first=a,second=b,reader1='/'.join(votes[0]),reader2='/'.join(votes[1]),result='missing' if 'missing' in states else states[0] if states[0]==states[1] else 'split'))
    print(t,Counter(x['result'] for x in pairs if x['trait']==t))
table('pairs.csv',pairs)
V={k:{} for k in K}
for a in 'ABCD':
    panel=[line.split() for line in open(a+'.txt')]
    v=read('votes/'+a+'.tsv','\t')
    assert [(x['card'],x['option']) for x in v]==[(k,o) for k,*opts in panel for o in opts],a
    for k,*opts in panel:
        group={x['option']:x for x in v if x['card']==k}
        assert len(group)==3 and len(set(x['decision'] for x in group.values()))==1
        for o,x in group.items():
            assert x['decision'] in opts+['NONE'] and 0<=int(x['score'])<=100
            assert all(x[t] in ('-2','-1','0','1','2','x') for t in traits)
        V[k][a]=group
def leader(d):
    top=[o for o in d if d[o]==max(d.values())]
    return top[0] if len(top)==1 else 'NONE'
def avg(v):
    nums=[int(x) for x in v if x!='x']
    return mean(nums) if nums else None
def outcome(o,g):return 'abstain' if o=='NONE' else 'hit' if o==g else 'wrong'
results=[]
ratings=[]
T={}
for k,row in K.items():
    i=int(row['set'])
    g=row['genus']
    assert len(V[k])==4
    for condition in (['in','out'] if i>0 else ['Yale']):
        readers=[a for a,d in V[k].items() if condition=='Yale' or (g in d)==(condition=='in')]
        assert len(readers)==(4 if i<=0 else 2)
        options=sorted(V[k][readers[0]])
        assert all(sorted(V[k][a])==options for a in readers)
        picks=[next(iter(V[k][a].values()))['decision'] for a in readers]
        selected=picks[0] if len(set(picks))==1 else 'NONE'
        means={o:{t:avg(V[k][a][o][t] for a in readers) for t in ['score']+traits} for o in options}
        for o in options:ratings.append(dict(card=k,condition=condition,option=o,**means[o]))
        if condition=='in':T[k]=means
        scores={o:m['score'] for o,m in means.items()}
        hi,mid,lo=sorted(scores.values(),reverse=True)
        top=leader(scores)
        gate=selected if selected==top and hi>=80 and hi-mid>=10 else 'NONE'
        state=lambda o: outcome(o,g) if i>0 else 'unkeyed'
        results.append(dict(card=k,set=i,genus=g,condition=condition,readers=''.join(readers),picks='/'.join(picks),agreement=selected,primary=state(selected),leader=top,forced=state(top),score=hi,gap=hi-mid,strict=state(gate),scores=' '.join(f'{o}={scores[o]:g}' for o in options),open1=opens[0][k]['genus'],open2=opens[1][k]['genus']))
table('results.csv',results)
table('means.csv',ratings)
data=[r for r in results if r['condition']!='Yale']
for label,subset in [('all',set(T)),('Greek',strict),('targeted',{ids[i] for i in [7,8,340,17,230,85,116,173,262,359,402,404]}),('six pairs',{ids[i] for i in [1,216,20,438,25,194,43,429,167,168,221,222]})]:
    print(label)
    for o in opens:print('open',Counter(outcome(o[k]['genus'],K[k]['genus']) for k in subset))
    for cond in ['in','out']:
        z=[r for r in data if r['card'] in subset and r['condition']==cond]
        print(cond,*(Counter(r[t] for r in z) for t in ['primary','forced','strict']),'both NONE',sum(r['picks']=='NONE/NONE' for r in z))
        if label!='all':continue
        for a in 'ABCD':
            print(a,Counter(outcome(r['picks'].split('/')[r['readers'].index(a)],r['genus']) for r in z if a in r['readers']))
        for low,high in [(0,40),(40,60),(60,80),(80,101)]:
            s=[r for r in z if low<=r['score']<high]
            print(low,'forced',Counter(r['forced'] for r in s),'agreement',Counter(r['primary'] for r in s))
deltas=[]
for k in T:
    u,v=[{r['option']:r['score'] for r in ratings if r['card']==k and r['condition']==c} for c in ['in','out']]
    shared=u.keys()&v.keys()
    assert len(shared)==2
    deltas.append(max(v[o] for o in shared)-max(u[o] for o in shared))
print('shared max out minus in',mean(deltas),Counter((d>0)-(d<0) for d in deltas))
for t in traits:
    c=Counter()
    for k,m in T.items():
        g=K[k]['genus']
        if any(v[t] is None for v in m.values()):continue
        target=m[g][t]
        rivals=[v[t] for o,v in m.items() if o!=g]
        c['usable']+=1
        c['negative']+=target<0
        c['win' if target>max(rivals) else 'tie' if target==max(rivals) else 'loss']+=1
        c['points']+=sum((target>r)+.5*(target==r) for r in rivals)
    print(t,c)
for drop in ['nothing']+traits:
    choices={k:leader({o:sum(v[t] or 0 for t in traits if t!=drop) for o,v in m.items()}) for k,m in T.items()}
    print('omit',drop,Counter(outcome(o,K[k]['genus']) for k,o in choices.items()),'hits',*[k for k,o in choices.items() if o==K[k]['genus']])
