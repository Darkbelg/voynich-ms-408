"""Re-extract three-boundary groups and score exchanges with integer arithmetic."""
from collections import Counter, defaultdict
from itertools import combinations
from statistics import mean
import csv
import sys
from check import HERE, pages, SKIP, RESERVE, dump
sys.path.insert(0,str(HERE.parents[1]))
from evidence.model import rows, fits
from evidence.decisions import classify


def collect():
    data = rows(pages())
    model = next(fits(data,[0]))[1]
    for scan,rr in data.items():
        if scan in SKIP:
            continue
        for line in rr:
            if line.bad or line.kind!='line':
                continue
            positions = line.sites
            ok,openings = set(),set()
            cuts = defaultdict(list)
            for i,(a,b,kind,l,r) in enumerate(line.contexts(),1):
                if kind!='line':
                    continue
                gap = b.box[0]-a.box[2]
                if not -25<=gap<=150:
                    continue
                ok.add(i)
                decision,grade,_ = classify(line,model,a,b,kind,l,r)
                if grade=='open':
                    openings.add(i)
                if decision=='space':
                    cuts['trial'].append(i)
                    cuts['shift'].append(i+1)
                    cuts['shift_reset'].append(i+1)
                if gap>=15:
                    cuts['width'].append(i)
                if a.reason in ('clear','possible'):
                    cuts['recorded'].append(i)
            for rule,indices in cuts.items():
                for x,y,z in zip(indices,indices[1:],indices[2:]):
                    if not set(range(x,z+1))<=ok:
                        continue
                    if rule=='trial' and openings.intersection(range(x,z+1)):
                        continue
                    if rule=='shift_reset' and openings.intersection(range(x-1,z)):
                        continue
                    a = tuple(m.codes for m in positions[x:y])
                    b = tuple(m.codes for m in positions[y:z])
                    if not all(a+b):
                        continue
                    tip = positions[y].ms[0][2],positions[z-1].ms[-1][2]
                    yield rule,scan,line.n,a,b,tip


def test():
    groups = defaultdict(list)
    previous,following,joint = (defaultdict(Counter) for _ in range(3))
    all_units = Counter()
    for rule,scan,line,a,b,tip in collect():
        all_units[rule,scan in RESERVE]+=1
        if scan in RESERVE:
            groups[rule,scan,b[0][0],b[-1][-1],len(b)].append((line,a,b,tip))
        else:
            previous[rule][a]+=1
            following[rule][b]+=1
            joint[rule][a,b]+=1
    print(all_units)
    votes=defaultdict(lambda:defaultdict(Counter))
    for (rule,scan,*_),items in groups.items():
        freq,prev,nxt=joint[rule],previous[rule],following[rule]
        norm=freq.total()+len(nxt)+1
        def weight(x,y):
            return norm*freq[x,y]+10*(nxt[y]+1)
        for (i,a,b,tip1),(j,c,d,tip2) in combinations(items,2):
            if a==c or b==d or i==j:
                continue
            delta=weight(a,b)*weight(c,d)-weight(a,d)*weight(c,b)
            result=(delta>0)-(delta<0)
            votes[rule,'all'][scan][result]+=1
            if a in (b,d) or c in (b,d):
                continue
            votes[rule,'without_echo'][scan][result]+=1
            common = min(prev[a],prev[c],nxt[b],nxt[d])>=10
            if common:
                votes[rule,'common'][scan][result]+=1
            if tip1==tip2:
                votes[rule,'tips'][scan][result]+=1
            if a[-1][-1]==c[-1][-1]:
                votes[rule,'same_left_end'][scan][result]+=1
                if tip1==tip2:
                    votes[rule,'same_left_end_tips'][scan][result]+=1
    out=[]
    with (HERE.parent/'order.tsv').open() as fp:
        published={(r['rule'],r['subset']):r for r in csv.DictReader(fp,delimiter='\t')}
    for (rule,k),counts in sorted(votes.items()):
        total=sum(counts.values(),Counter())
        prop=[.5+(a[1]-a[-1])/(2*a.total()) for a in counts.values()]
        row=dict(rule=rule,subset=k,wins=total[1],ties=total[0],losses=total[-1],pages=len(prop),
                 above_half=sum(x>.5 for x in prop),below_half=sum(x<.5 for x in prop),mean=round(mean(prop),4))
        out.append(row)
        if (rule,k) in published:
            old=published.pop((rule,k))
            if old!={key:str(val) for key,val in row.items()}:
                print('Changed',old,row)
    if published:
        print('Other tests',list(published))
    dump('exchanges.tsv',out)

if __name__=='__main__':
    test()
