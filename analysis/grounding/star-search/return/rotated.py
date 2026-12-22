"""List repeated whole groups in both orders. Count changing direction once per pair."""
from pairs import *
d=defaultdict(list)
for w,v in pairs:
    k,j=index[w]['k'],index[v]['k']
    d[k,j].append((index[w]['p'],w,v))
def render(s):
    return ' | '.join(p+' '+str(a)+' '+str(b) for p,a,b in s)
def collect():
    for (a,b),rows in d.items():
        others=d.get((b,a),[])
        if a>=b or len(rows)<2 or len(others)<2:continue
        both=rows+others
        yield dict(first=a,second=b,length=len(a+b),panels=len({p for p,w,v in both}),scans=len({index[w]['n'] for p,w,v in both}),first_total=len(by[a]),second_total=len(by[b]),forward=len(rows),reverse=len(others),zodiac_bands=sum(w in inband for p,w,v in both),firm=sum(strong(w) and strong(v) for p,w,v in both),firm_middle=sum('possible' not in index[w]['after']+index[v]['before'] for p,w,v in both),places_forward=render(rows),places_reverse=render(others))
rows=list(collect())
save('return/both-orders.tsv',rows)
for size in [4,8,10,11,12]:
    f=[r for r in rows if r['length']>=size and r['scans']>=4]
    print(size,len(f),sum(bool(r['zodiac_bands']) for r in f),sum(min(r['first_total'],r['second_total'])<=27 for r in f))
    if size==11:
        print([r for r in f if r['zodiac_bands']])
        print([(r['first'],r['second'],r['first_total'],r['second_total']) for r in f if min(r['first_total'],r['second_total'])<=27])
X='◆●★✦□'
def count(k):
    return sum(k in (index[w]['k'],index[v]['k']) for w,v in pairs if index[w]['k']==A or index[v]['k']==A)
print('totals',len(by[A]),len(by[B]),len(by[X]))
print('all neighbors',[(k,len(by[k]),count(k))for k in [B,X,'◆●■✦◈']])
print('numerators',[(k,count(k))for k in ['▲■●●★✚','◆●■✦□','◆●★✦□','◆●■✦◈']])
print('substrings',[(k,sum(r['k'].count(k)for r in words if r['use'])) for k in ['◆▼■','◆●■','◆▼','▼■','●■','◆●','◆●■✦','◆●■✦□','◆■✦□','◆▼■✦□']])
