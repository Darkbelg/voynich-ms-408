"""Exploratory paired endings, identified after seeing the candidate overlap."""
from check import *
targets=((('G75','G75'),'two_pockets'),(('G87','G799'),'ring_upper_eye'))
def spans(k):
    found=defaultdict(list)
    for (t,row),ws in line.items():
        tail=[]
        for w in ws:
            if w not in words:
                tail=[]
                continue
            for r in local[w]:
                if tail and int(r['box'].split()[0])-int(tail[-1]['box'].split()[2])>150:tail=[]
                tail=(tail+[r])[-(k+2):]
                if len(tail)==k+2:
                    first,last=tail[0],tail[-1]
                    whole=first==local[first['word']][0] and last==local[last['word']][-1]
                    tip=(first['code'],last['code'])
                    body=tuple(b['code'] for b in tail[1:-1])
                    if tip in (targets[0][0],targets[1][0]):
                        found[tip,body].append((t,tail,int(whole)))
    return found
checks=[]
locations=[]
for k in range(4,10):
    q=spans(k)
    for whole in (0,1):
        for family in ('all','plant_to_vessel'):
            unique=[]
            for i,(tip,label) in enumerate(targets):
                g={(body,t) for (a,body),occ in q.items() for t,tail,w in occ if a==tip and w>=whole and (family=='all' or (i==0)==(t in large))}
                unique.append({b for b,t in g})
            common=unique[0]&unique[1]
            checks.append([k,whole,family,len(unique[0]),len(unique[1]),len(common)])
            if family=='all' and not whole:
                for j,body in enumerate(sorted(common)):
                    for tip,label in targets:
                        for t,x,w in q[tip,body]:
                            locations.append([k,j,label,t,w,*span(x)])
save('edges','inside complete_runs family first_types second_types shared',checks)
save('edge_hits','inside id setting source complete_runs ink box containing_runs_firm',locations)
