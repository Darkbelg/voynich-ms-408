"""Diagnostic after noticing that one comparator spans a seam. Use only scan 130."""
from itertools import combinations
import re
for ed,nums in [('ZL3b',[3593,3622,3661,3702]),('IT2a',[2250,2269,2293,2321])]:
    lines={}
    with open('../../../handoff/sources/'+ed+'-n.txt') as f:
        for i,s in enumerate(f,1):
            if i>max(nums): break
            if i in nums:
                t=s.split('>',1)[1].strip()
                lines[i]=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|[^a-z.,]','#',t)
    def spans(s):
        return {r[k:k+n] for r in re.findall('[a-z]+',s.replace('.','').replace(',','')) for k in range(len(r)) for n in range(1,len(r)+1-k)}
    for a,b in combinations(lines,2):
        common=spans(lines[a]) & spans(lines[b])
        m=max(map(len,common))
        print(ed,a,b,m,sorted(w for w in common if len(w)==m))
