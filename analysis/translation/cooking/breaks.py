"""Exploratory comparison with other same-length repetitions around segment breaks."""
from test import *
from itertools import combinations
# One break per comparison. Material to either side stays in that segment.
report=[]; matches=[]; same_left=[]
for left in range(3,8):
    right=10-left
    for strict in (True,False):
        rows=[]
        for n,ll in p.items():
            if n not in herb:continue
            for line in ll:
                if not line or line[0].kind!='line': continue
                for i in range(left,len(line)-right+1):
                    if line[i-1].seg==line[i].seg:continue
                    a,b=line[i-left:i],line[i:i+right]
                    if a[0].seg!=a[-1].seg or b[0].seg!=b[-1].seg or not all(m.certain for m in a+b):continue
                    rows.append((n,c.seq(a,strict),c.seq(b,strict),a+b))
        counts=Counter()
        for (n,a,b,mm),(n2,a2,b2,mm2) in combinations(rows,2):
            if n==n2:continue
            counts['pairs']+=1
            if a==a2:
                counts['left']+=1
                if strict and left>=6: same_left.append(dict(left=left,scan_a=n,scan_b=n2,ink_a=c.addr(mm),ink_b=c.addr(mm2),box_a=c.boxes(mm),box_b=c.boxes(mm2),codes_a=join(c.seq(mm)),codes_b=join(c.seq(mm2))))
            if b==b2:counts['right']+=1
            if a==a2 and b==b2:
                counts['both']+=1
                matches.append(dict(split=left,strict=int(strict),scan_a=n,scan_b=n2,ink_a=c.addr(mm),ink_b=c.addr(mm2),box_a=c.boxes(mm),box_b=c.boxes(mm2),codes_a=join(c.seq(mm)),codes_b=join(c.seq(mm2))))
        report.append(dict(left=left,right=right,strict=int(strict),sites=len(rows),cross_scan_pairs=counts['pairs'],matching_left=counts['left'],matching_right=counts['right'],matching_both=counts['both']))
save('breaks',report)
save('matched_breaks',matches)
save('same_left',same_left)
