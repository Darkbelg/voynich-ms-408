"""Exploratory controls after scoring. Rank identical candidate inventories in all conditions."""
from .test import *
def simple(cut,data,common,pooltips):
    import re
    def tag(w):return re.sub(r'(G[0-9]+)[a-z]',r'\1',w) if pooltips else w
    train=[]
    test=[]
    for a in data:
        if a['k']!=cut:continue
        row=dict(a)
        for k in ('left','right','initial','rest'):row[k]=tag(row[k])
        (train if row['band'] else test).append(row)
    freq=defaultdict(Counter)
    widths=defaultdict(set)
    for t in train:
        y=t['rest']
        freq[t['head']][y]+=1
        freq[t['head'],t['left'],t['right']][y]+=1
        widths[t['sites'],t['initial']].add((t['px'],y))
    out=[]
    for t in test:
        if t['head']!=2:continue
        y=t['rest']
        v={w for px,w in widths[t['sites'],t['initial']] if abs(px-t['px'])<=15}
        if common:v={w for w in v if all(freq[h][w] for h in range(3))}
        if len(v)<2:continue
        scores=[]
        for h in range(3):
            bg=freq[h]
            fg=freq[h,t['left'],t['right']]
            denom=sum(bg[w] for w in v) or 1
            q={w:fg[w]*denom+5*bg[w] for w in v}
            scores.append(credit(Counter(q),y))
        out.append(dict(first=t['first'],scan=t['scan'],initial=t['initial'],n=t['sites'],inpool=int(y in v),bare=scores[0],ring=scores[1],double=scores[2]))
    return out
if __name__=='__main__':
    data=prepare()
    z=[]
    for cut in ['15','10','20','book']:
        for common,tips in product(range(2),repeat=2):
            rows=simple(cut,data,common,tips)
            for name,g in [('all',rows),('G3',[t for t in rows if t['initial']=='G3']),('G3_4',[t for t in rows if t['initial']=='G3' and t['n']==4]),('scans1_120',[t for t in rows if t['scan']<=120])]:
                z.append(dict(cut=cut,common=common,pooltips=tips,sample=name,trials=len(g),**{k:round(sum(t[k] for t in g),3) for k in ['inpool','bare','ring','double']}))
    write(D/'controls.tsv',z)
