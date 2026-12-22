"""Rescore the held intervals without using reader consensus in training or selection."""
from check import HERE, SLOT, BOOK, TEST, SKIP, load, segments
from fractions import Fraction
from itertools import product
from functools import cache
from statistics import mean
from collections import Counter
import csv, sys
sys.path.insert(0,str(BOOK))
from evidence.slot16.base import edition

VISUAL = '8d41f7efe6e73750a90f8b01a2e8081dd03ae760f48edde218359070ce88527e'

def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        out=csv.DictWriter(f,delimiter='\t',fieldnames=rows[0].keys(),lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def train(data,k,minimum=-25,maxlen=8):
    words, seen, prior, inner, usable = (Counter() for _ in range(5))
    for _,_,z,gaps,_ in data:
        prev=None
        for i,g in enumerate(gaps):
            if None not in z[i:i+2]:
                v=z[i:i+2]
                seen[v]+=1
                prior[v]+=int(g<k)
                inner[v]+=int(minimum<=g<k)
            if g<k:
                continue
            if (prev is not None and i-prev<=maxlen and None not in z[prev:i+2]
                and min(gaps[prev:i+1])>=minimum and max(gaps[prev:i+1])<=150):
                words[z[prev+1:i+1]]+=1
                for j in range(prev+1,i):usable[z[j:j+2]]+=1
            prev=i
    return words,seen,prior,inner,usable

def assess(train_rows,test,labels,k,tag,minimum=-25,maxlen=8,fallback=False):
    words,seen,prior,inner,usable=train(train_rows,k,minimum,maxlen)
    if fallback:
        for x in usable:
            if words[x]==0: words[x]=Fraction(fallback,4)
    D=int(4*words.total())
    @cache
    def mass(z):
        if not z:return 1
        return sum((4*words[z[:j]] or (j==1))*D**(j-1)*mass(z[j:]) for j in range(1,min(maxlen,len(z))+1))
    records=[]
    for n,inks,z,gaps,marks in test:
        assert None not in z
        m=mass(z)
        for i,ink in enumerate(inks[:-1],1):
            t=labels[ink]
            assert inks[i]==int(t['following']) and marks[i-1]==t['trial']
            prob=Fraction(mass(z[:i])*mass(z[i:]),m)
            if not fallback and (tag,k,minimum,maxlen)==('exact',15,-25,8):
                assert round(float(prob),6)==float(t['whole'])
            crossing=sum(words[z[a:b]] for a in range(max(0,i-maxlen+1),i)
                         for b in range(i+1,min(len(z),a+maxlen)+1))
            assert (crossing==0)==(prob==1)
            v=z[i-1:i+1]
            reason=('unseen pair' if not seen[v] else 'never close' if not prior[v]
                    else 'deep overlap' if not inner[v] else 'no retained group' if not usable[v]
                    else 'different context' if not crossing else 'alternative')
            records.append(dict(tags=tag,cut=k,min_gap=minimum,max_group=maxlen,fallback=int(fallback),scan=t['scan'],area=t['area'],
                ink=ink,following=inks[i],left='+'.join(v[0]),right='+'.join(v[1]),trial=t['trial'],
                consensus=t['consensus'],book_px=t['px'],lo=t['lo'],hi=t['hi'],
                pair_n=seen[v],below_cut=prior[v],within_range=inner[v],in_group=usable[v],
                compatible=crossing,reason=reason,forced=int(prob==1),
                whole=round(float(prob),6),vote=(int(prob>0.5)+int(prob>=0.5))/2))
    assert len(records)==444
    out=[]
    for scan in ['all','15','18','55']:
        g=[r for r in records if scan=='all' or scan==r['scan']]
        clear=[r for r in g if r['consensus']=='clear']
        close=[r for r in g if r['consensus']=='close']
        pairs=[(u,v) for u,v in product(clear,close) if u['area']==v['area']]
        hits=sum(r['vote'] for r in clear)
        false=sum(r['vote'] for r in close)
        force=lambda t:sum(r['forced'] for r in t)
        out.append(dict(tags=tag,cut=k,min_gap=minimum,max_group=maxlen,fallback=int(fallback),scan=scan,types=len(words),tokens=float(words.total()),
                forced=force(g),forced_clear=force(clear),forced_close=force(close),
                unscored_force=force(g)-force(clear)-force(close),hits=hits,false=false,clear=len(clear),close=len(close),
                common_inside_clear=sum(r['forced'] and r['below_cut']*2>r['pair_n'] for r in clear),
                common_inside_close=sum(r['forced'] and r['below_cut']*2>r['pair_n'] for r in close),
                balanced=round((hits/len(clear)+1-false/len(close))/2,5),
                rank=round(mean((int(u['whole']>v['whole'])+int(u['whole']>=v['whole']))/2 for u,v in pairs),5),
                n_missed=sum(r['trial']=='none' for r in clear),
                recovered=sum(r['vote'] for r in clear if r['trial']=='none')))
    return records,out

def main():
    visual=load(SLOT/'visual.tsv',VISUAL)
    labels={int(t['ink']):t for t in visual}
    starts={int(t['segment']) for t in visual}
    ps=edition()
    summary=[]
    all_recs=[]
    for tag in ('exact','pooled'):
        if tag=='pooled':
            for p in ps:
                for _,_,runs in p['lines']:
                    for run in runs:
                        for m in run[5]:m[2]=''
        data=[]
        test=[]
        for p in ps:
            s=p['scan']
            if s in TEST:
                test.extend(t for t in segments(p) if t[1][0] in starts)
            elif 3<=s<=206 and s not in SKIP:
                data.extend(segments(p))
        assert len(test)==28 and len(data)==3628
        for k,low,maxlen,fallback in [(15,-25,8,False),(10,-25,8,False),(20,-25,8,False),(15,-999,8,False),(15,-25,64,False),(15,-25,8,1),(15,-25,8,4)]:
            records,out=assess(data,test,labels,k,tag,low,maxlen,fallback)
            all_recs.extend(records)
            summary.extend(out)
    save('sensitivity.tsv',summary)
    save('details.tsv',all_recs)
    save('misses.tsv',[r for r in all_recs if r['consensus']=='clear' and r['trial']=='none'])
    base=all_recs[:444]
    print('Forced by consensus',Counter((t['consensus'],t['reason']) for t in base if t['forced']))
    print('Close false by reason',Counter(t['reason'] for t in base if t['consensus']=='close' and t['vote']))
    print('Clear misses in book by reason',Counter(t['reason'] for t in base if t['consensus']=='clear' and t['trial']=='none'))
    save('false.tsv',[r for r in base if r['consensus']=='close' and r['vote']])
if __name__=='__main__':main()
