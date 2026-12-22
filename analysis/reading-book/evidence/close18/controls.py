from .extract import *
from ..switch14.predict import leaf
from random import Random
from statistics import mean

def main():
    out=[]
    for mode in ('book','px'):
        data=list(table(O/(mode+'.tsv')))
        for role in ('simwrap','inside','wrap','end','simend'):
            z=[t for t in data if t['kind']==role] if role!='inside' else list({(t['scan'],t['row']):t for t in data if t['kind']=='inner' and t['edge']!='stop'}.values())
            for key in ('len','before','after','last','ends'):
                rng=Random(1701)
                strata=defaultdict(list)
                for i,t in enumerate(z):
                    b=t['B'].split()
                    k={'len':'','before':t['A'].split()[-1],'after':b[0],'last':b[-1],'ends':(b[0],b[-1])}[key]
                    strata[t['scan'],len(b),k].append(i)
                blocks=[q for q in strata.values() if len({z[i]['B'] for i in q})>1]
                mobile=set(sum(blocks,[]))
                prior=defaultdict(list);pairs=[]
                for i,t in enumerate(z):
                    a,b=t['A'],t['B']
                    for j in prior[a,len(b.split())]:
                        u=z[j]
                        if leaf(int(u['scan']))==leaf(int(t['scan'])):continue
                        if i in mobile or j in mobile:pairs.append((i,j,a))
                    prior[a,len(b.split())].append(i)
                values=[t['B'] for t in z]
                def count():
                    v=[(a,values[i]) for i,j,a in pairs if values[i]==values[j] and a!=values[i]]
                    return len(v),len(set(v))
                actual=count()
                results=[]
                for _ in range(500):
                    for block in blocks:
                        a=[values[k] for k in block]
                        rng.shuffle(a)
                        for i,j in zip(block,a):values[i]=j
                    results.append(count())
                for metric,y,draw in zip(('positions','types'),actual,zip(*results)):
                    v=sorted(draw)
                    out.append(dict(mode=mode,role=role,control=key,metric=metric,total=len(z),mobile=len(mobile),repeat=y,expected=mean(v),
                        low=v[12],high=v[487],greaterEqual=sum(k>=y for k in v)))
        train=[t for t in data if t['band']!='0']
        for target in ('199019009','199021025'):
            t=next(t for t in data if t['first']==target)
            print(mode,target,'full',sum(q['B']==t['B'] for q in train),'simend',sum(q['B']==t['B'] and q['kind']=='simend' for q in train), 'exact',sum(q['A']==t['A'] and q['B']==t['B'] for q in train))
    write(O/'controls.tsv',out)
if __name__=='__main__':main()
