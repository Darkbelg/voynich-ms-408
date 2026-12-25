"""One-step carryover rules trained only on f1r. Same row eligibility as test.py."""
from pathlib import Path
import sys
from collections import Counter
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'fourth/full'))
import find as f
c=f.c
# Each of the 5 hypotheses specifies a source, an expected new initial and the first preserved mark.
hyp=[(5,'G75','G87','G64'),(8,'','G75','G64'),(10,'G3','','G5'),(12,'G87','','G64'),(14,'G3','G75','G2')]
rows=[];cases=[];power=[]
def k(g):
    return tuple(m.strict if m.base=='G13' else m.base for m in g)
def ok(g):return all(m.certain for m in g)
def linegroups(s,mode):
    return {l[0].line:list(c.units([l],mode)) for l in f.book[s] if l and not any(m.kind!='line' or m.seg>=900 for m in l)}
for mode in ('index','trial'):
    pages={s:linegroups(s,mode) for s in f.book}
    for line,old,new,start in hyp:
        cnt=Counter()
        for s,lines in pages.items():
            if s==3:continue
            for j,groups in lines.items():
                for a in groups[1:]:
                    if not ok(a):continue
                    seq=k(a)
                    if old and seq[0]!=old:continue
                    tail=seq[bool(old):]
                    if len(tail)<2:continue
                    for lag in (1,2,-1):
                        if j+lag not in lines:continue
                        b=lines[j+lag][0]
                        if not ok(b):continue
                        target=k(b)
                        event='no shared tail'
                        if seq==target:event='same form'
                        elif target==tuple(new.split())+tail:event='predicted'
                        elif target==tail or (target[1:]==tail):event='other change'
                        for sub in ['all']+(['onset'] if start==tail[0] else []):
                            cnt[sub,lag,event]+=1
                        if event!='no shared tail':
                            cases.append(dict(mode=mode,rule=line,onset=int(start==tail[0]),lag=lag,scan=s,row=j,event=event,source=c.addr(a),next=c.addr(b),first=' '.join(seq),second=' '.join(target)))
        for sub in ('all','onset'):
            for lag in (1,2,-1):
                freq=[cnt[sub,lag,v] for v in ['predicted','other change','same form','no shared tail']]
                rows.append(dict(mode=mode,rule=line,subset=sub,lag=lag,hits=freq[0],other=freq[1],same=freq[2],miss=freq[3],total=sum(freq)))
    for s,lines in pages.items():
        for j in lines:
            if not all(j+t in lines for t in range(8)):continue
            eligible=[];trials=[]
            for t in range(0,8,2):
                start=lines[j+t+1][0]
                potential=[r for r in lines[j+t][1:] if ok(r) and len(r)>=2 and ok(start) and len(start)>=2]
                eligible.append(len(potential))
                trials.append(len(lines[j+t])-1)
            power.append(dict(mode=mode,scan=s,row=j,total=sum(eligible),minimum=min(eligible),source_counts=' '.join(map(str,eligible)),positions=sum(trials)))
c.save(d/'recovery.tsv',rows)
c.save(d/'recoveries.tsv',cases)
c.save(d/'eligible.tsv',power)
