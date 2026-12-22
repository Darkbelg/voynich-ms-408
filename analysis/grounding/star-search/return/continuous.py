"""Find unbroken sequences of >=14 displayed signs without imposing word breaks."""
from trace import *

def pieces():
    for how,ws,wrap in streams():
        if how not in ['ring','segment']:continue
        if not wrap and (ws[0] in inband or index[ws[0]]['sec']=='zodiac'):continue
        for live,g in groupby(ws,key=lambda w:index[w]['use']):
            if live:yield how,tokens(list(g))
        if wrap and all(index[w]['use'] for w in (ws[-1],ws[0])):
            # Additional comparisons crossing the seam. Never take more than one revolution.
            left=list(reversed(list(takewhile(lambda w:index[w]['use'], reversed(ws)))))
            right=list(takewhile(lambda w:index[w]['use'],ws))
            yield how,tokens(left+right)
from itertools import takewhile
def matches():
    start=defaultdict(list)
    rings=[]
    for how,ts in pieces():
        s=''.join(c for w,j,c in ts)
        if how=='ring':rings.append((ts,s));continue
        for i in range(len(ts)-13):start[s[i:i+14]].append((ts,s,i))
    known=set()
    for ts,s in rings:
        for i in range(len(ts)-13):
            for us,t,j in start.get(s[i:i+14],()):
                if i and j and t[j-1]==s[i-1]:continue
                l=14
                while j+l<len(t) and i+l<len(s) and t[j+l]==s[i+l]:l+=1
                a,b=ts[i:i+l],us[j:j+l]
                if len({(w,h) for w,h,c in a})!=l:continue
                key=(tuple(a),tuple(b))
                if key in known:continue
                known.add(key)
                yield dict(length=l,**describe('ring',a),**{'other_'+k:v for k,v in describe('segment',b).items()})
rows=sorted(matches(),key=lambda z:-z['length'])
# Eliminate shorter fragments caused by cutting the ring at the first stored group.
out=[]
for r in rows:
    if any(r['ink'] in s['ink'] and r['other_ink'] in s['other_ink'] and r['length']<s['length'] for s in out):continue
    out.append(r)
save('return/before-continuous.tsv' if before else 'return/continuous.tsv',out)
print(len(out))
for r in out:print(r['length'],r['panel'],r['indexed'],r['other_panel'],r['other_indexed'])
