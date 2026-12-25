"""Exploratory longer stretches after inspecting six-position hits. No reading assignment."""
from check import *
def streams(t):
    for (q,row),ws in line.items():
        if q!=t:continue
        tail=[]
        for w in ws:
            if w not in words:
                if tail:yield tail
                tail=[]
                continue
            for r in local[w]:
                if tail and int(r['box'].split()[0])-int(tail[-1]['box'].split()[2])>150:
                    yield tail
                    tail=[]
                tail.append(r)
        if tail:yield tail
def mark(r,mode):
    if mode=='base':return r['code']
    return detail([r])[0]
lengths=[]; ranks=[]; scores=[]; locations=[]
for mode in ('base','detail'):
    sig=defaultdict(list)
    for n in sorted(large):
        for x in streams(n):
            key=tuple(mark(r,mode) for r in x)
            for i in range(len(x)-2):
                sig[key[i:i+3]].append((n,x,key,i))
    longest=defaultdict(int)
    loc=defaultdict(list)
    for v in sorted(vs):
        for y in streams(v):
            k=tuple(mark(r,mode) for r in y)
            for j in range(len(y)-2):
                for n,x,key,i in sig[k[j:j+3]]:
                    if i and j and key[i-1]==k[j-1]:continue
                    a=3
                    while i+a<len(key) and j+a<len(k) and key[i+a]==k[j+a]:a+=1
                    if a>=longest[v,n]:
                        if a>longest[v,n]:loc[v,n]=[]
                        longest[v,n]=a
                        loc[v,n].append((y[j:j+a],x[i:i+a]))
        for n in sorted(large):
            lengths.append([mode,v,n,longest[v,n]])
    for v,group in pairs.items():
        for f,n in group:
            y=longest[v,n]
            same_v=[longest[v,i] for i in large]
            same_n=[longest[i,n] for i in vs]
            ranks.append([mode,v,f,n,y,sum(i>y for i in same_v),same_v.count(y),max(same_v),sum(i>y for i in same_n),same_n.count(y),max(same_n)])
            for j,k in loc[v,n]:
                locations.append([mode,v,f,n,y,*span(j),*span(k)])
    for same in (False,True):
        for omit in ('none','F212','F094','F212 F094'):
            perm=[[longest[v,n] for v,u in zip(pairs,us) for f,n in pairs[u] if f not in omit] for us in itertools.permutations(pairs)
                   if not same or all(vs[v]==vs[u] for v,u in zip(pairs,us))]
            for i in (0,7,8,9,10,11):
                y=[sum(x) if not i else sum(z>=i for z in x) for x in perm]
                scores.append([mode,int(same),omit,i or 'total',y[0],round(sum(y)/len(y),4),max(y),sum(q>=y[0] for q in y),len(y)])
save('longest','mode vessel scan length',lengths)
save('ranks','mode vessel small scan length longer_plants tied_plants max_plant longer_blocks tied_blocks max_block',ranks)
save('maxima','mode vessel small scan length block_ink block_box containing_block_runs_firm plant_ink plant_box containing_plant_runs_firm',locations)
save('controls','mode within_scan omit metric observed mean maximum at_least_observed permutations',scores)
