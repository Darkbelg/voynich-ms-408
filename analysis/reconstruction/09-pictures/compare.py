from source import *
from collections import Counter,defaultdict
from itertools import combinations
from math import hypot
from statistics import median
import subprocess
subprocess.run(['shasum','-a','256','-c','before-read.sha256','-c','blind.sha256'],check=True,stdout=subprocess.DEVNULL)
def output(file,head,data):
    with open(file,'w') as f:
        w=csv.writer(f);w.writerow(head.split());w.writerows(data)
key=json.load(open('private/key.json'))
by={k['slot']:k for k in key if 'slot' in k}
obs={};summ=Counter();details=[]
for i in range(1,7):
    calls=rows('roles/0%d.csv'%i)
    expected=sorted(k[str(i)] for k in key if str(i) in k)
    if i==5:
        # Printed E read as F at the only mismatched ID. Both report and visual key retained.
        assert calls[7]['id']=='2C7FDA' and expected[7]=='2C7EDA' and calls[7]['value']=='?'
        calls[7]['id']=expected[7]
    assert sorted(c['id'] for c in calls)==expected
    obs[i]={r['id']:r for r in calls}
state={};forms={}
for k in key:
    r=k['role'];l=k['loc']
    if k['held']:continue
    if r<5:
        a,b=obs[r][k[str(r)]],obs[5][k['5']]
        assert a['feature']=='ABCD'[r-1]
        s=a['value'] if (a['feature'],a['value'])==(b['feature'],b['value']) else '?'
        state[l]=s;summ[(a['feature'],s)]+=1
        details.append([l,k[str(r)],a['feature'],a['value'],k['5'],b['feature'],b['value'],s])
    elif r==6:forms[l]=''.join(obs[6][k['6']][z] for z in 'TOX')
output('picture-calls.csv','loc primary feature value mixed feature2 value2 agreed',details)
print('picture calls',summ,'forms',Counter(forms.values()))
print('T O X',*[Counter(t[j] for t in forms.values()) for j in range(3)])
g=rows('packets/geometry.csv');xy={r['id']:tuple(int(r[c]) for c in ['x','y','width_band']) for r in g}
assert set(xy)==set(by)
def dist(a,b):return hypot(xy[a][0]-xy[b][0],xy[a][1]-xy[b][1])
def side(x):return -1 if x< -50 else 1 if x>50 else 0
links=rows('roles/08.csv')
frozen={r['t']:r['candidates'].split() for r in links}
out=[];counts=[];pairs=[]
for m in sorted(set(r['map'] for r in g)):
    P,T=[sorted([r['id'] for r in g if r['type']==v and r['map']==m],key=xy.get) for v in 'PT']
    a={t:min(dist(t,p) for p in P) for t in T};b={p:min(dist(t,p) for t in T) for p in P}
    def graph(ratio):
        return {t:[p for p in P if dist(t,p)<=2*median(a.values()) and (dist(t,p)<=ratio*max(a[t],b[p]) or abs(xy[t][0]-xy[p][0])<50*(xy[t][2]+xy[p][2]+2))] for t in T}
    def single(D):
        return [(t,p) for t in T for p in D[t] if len(D[t])==1 and sum(p in v for v in D.values())==1]
    D=graph(4/3)
    assert all(D[t]==frozen[t] for t in T)
    assert single(D)==[(r['t'],r['unique']) for r in links if r['map']==m and r['unique']]
    def band(t,p):
        x,y,w=xy[t];u,v,_=xy[p]
        return (side(x-u),side(y-v),int(min(dist(p,q) for q in P if q!=p)//200),sum(dist(t,q)<=250 for q in T if q!=t),w,p in (P[0],P[-1]),t in (T[0],T[-1]))
    def avail(t,p):
        return '?' not in forms.get(by[t]['loc'],'?') and state.get(by[p]['loc'],'?')!='?'
    all_edges=[(t,p) for t in T for p in D[t]]
    for t,p in all_edges:
        l=by[t]['loc'];j=by[p]['loc']
        out.append([m,l,j,t,p,round(dist(t,p),2),xy[t][0]-xy[p][0],T.index(t)+1,P.index(p)+1,dist(t,p)==a[t],(t,p) in single(graph(1.25)),(t,p) in single(D),str(band(t,p)),forms.get(l,''),state.get(j,'')])
    methods={'primary':single(D),'narrow':single(graph(1.25)),'nearest':[(t,p) for t,p in all_edges if dist(t,p)==a[t]==b[p]],'equal rank':[(t,p) for t,p in all_edges if T.index(t)==P.index(p)],'all possible':all_edges}
    for method,edges in methods.items():
        usable=[(t,p) for t,p in edges if avail(t,p)]
        choices=[(t,p,u,q) for (t,p),(u,q) in combinations(usable,2) if t!=u and p!=q and band(t,p)==band(u,q)]
        contrast=[c for c in choices if state[by[c[1]]['loc']]!=state[by[c[3]]['loc']]]
        counts.append([m,by[P[0]]['scan'],by[P[0]]['group'],method,len(T),len(P),len(edges),len(usable),len(choices),len(contrast)])
        if method=='primary':assert not edges
output('edges.csv','map writing picture t p distance dx rank_t rank_p nearest narrow_unique unique bands TOX picture_call',out)
output('comparisons.csv','map scan group method T P edges clear_both matched_pairs opposite_states',counts)
for method in methods:print(method,[sum(c[i] for c in counts if c[3]==method) for i in range(6,10)])
output('eligible.csv','group state_a full_a layout_a common_a rare_a state_b full_b layout_b common_b rare_b',pairs)
