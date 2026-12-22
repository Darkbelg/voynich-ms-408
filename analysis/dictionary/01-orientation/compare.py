"""Cross-reference independent notes, never treat proposals as independent ink."""
import math
from collections import defaultdict

def proximity(a,b):
    if (a[1]=='ring')!=(b[1]=='ring'):return 0
    x,y,r,t=a[2]
    u,v,s,z=b[2]
    if a[1]=='ring':
        return max(0,1-(math.hypot(x-u,y-v)+abs(r-s))/(2*(t+z)))
    area=max(0,min(r,s)-max(x,u))*max(0,min(t,z)-max(y,v))
    one,two=(r-x)*(t-y),(s-u)*(z-v)
    return 0.6*area/min(one,two)+0.4*area/(one+two-area)

def compare(items,other):
    matches=[]
    references=defaultdict(list)
    for n,more in sorted(other.items()):
        first=items[n][:]
        for item in more:
            key,kind,coords,ccw,basis=item
            score,num=max(((proximity(a,item),i) for i,a in enumerate(first,1)),default=(0,None))
            # Different local circle fits can pass through the same short arc.
            # Correspondences by shared arm endpoints on 124, not circle centres.
            if n==124 and key.startswith('second/lead.txt:') and kind=='ring':
                arm={35:8,36:9,37:10,38:11,39:12,40:13,41:14,42:7}.get(int(key.split(':')[-1]))
                if arm:
                    num=arm
                    score=proximity(first[num-1],item)
            nearest=f's{n:03}-{num:03}' if num and (score or (n==124 and kind=='ring' and 'lead' in key)) else ''
            angle=first[num-1][3] if nearest else ''
            delta=abs((ccw-angle+180)%360-180) if angle!='' and ccw!='' else ''
            # A broad enclosing block can hide a tiny isolated mark.
            add=score<.62 or (delta!='' and delta>25) or (ccw!='' and angle=='')
            if kind=='ring' and n in (121,123,124,125,126) and 'lead' in key: add=False
            if key=='second/c.txt:109' and n==158:add=True
            if add:
                items[n].append(item)
                identifier=f's{n:03}-{len(items[n]):03}'
            else:identifier=''
            if nearest and (score>=.5 or (n==124 and kind=='ring' and 'lead' in key)):references[nearest].append((key,ccw,delta,identifier))
            matches.append(dict(scan=n,second=key,kind=kind,coordinates=' '.join(map(str,coords)),ccw=ccw,
                nearest=nearest,proximity=round(score,3),delta=delta,supplement=identifier,basis=basis))
    return matches,references
