"""Reproduce the scores, including within-page comparisons. Python standard library."""
from model import *
import sys

def rank(data):
    pos=sum(y for y,_ in data)
    neg=len(data)-pos
    if not pos*neg:return None
    under=score=0
    for _,g in groupby(sorted(data,key=lambda x:x[1]),lambda x:x[1]):
        group=list(g)
        a=sum(y for y,_ in group)
        b=len(group)-a
        score+=a*(under+.5*b)
        under+=b
    return score/(pos*neg)

def report(out,task,f,subset,models,records):
    strata=defaultdict(list)
    for k,y,v in records:strata[k].append((y,v))
    for j,key in enumerate(models.split()):
        auc=[]
        count=pos=0
        for items in strata.values():
            valid=[(y,v[j]) for y,v in items if v[j] is not None]
            sc=rank(valid)
            if sc is None:continue
            auc.append(sc)
            count+=len(valid)
            pos+=sum(y for y,v in valid)
        if auc:out.append(dict(test=task,fold=f,sample=subset,model=key,strata=len(auc),positive=pos,total=count,
                                macro_auc=round(mean(auc),5),won=sum(x>.5 for x in auc)))

def compare(rs,which):
    out=[]
    dist=Counter()
    for f,m in fits(rs,which):
        inside=[];matched=[];rest=[];same=[];mid=[];cuts=[]
        for s,rr in rs.items():
            if fold(s)!=f:continue
            for row in rr:
                if row.kind!='line' or row.bad:continue
                for a,b,role,l,r in row.contexts():
                    if not b:continue
                    d=distance(a,b,role)
                    ratio,pair,outer,label,(wide,n)=m.score(l,r)
                    if role=='line' and ratio!=None:
                        y=training(d)
                        group='wide' if y==1 else 'close' if y==0 else 'mid' if 6<d<20 else 'other'
                        dist[f,a.reason or 'unmarked',group,round(min(4,math.floor(ratio*5)))]+=1
                        if y!=None and outer!=None:
                            vals=(pair,ratio,outer,label)
                            inside.append((s,y,vals))
                            matched.append(((s,a.last,b.first),y,(ratio,)))
                        if group=='mid':
                            mid.append(((s,a.last,b.first),d>=13,(ratio,)))
                    if role=='wrap' and trans(row):
                        left,right=m.restart(l,r)
                        values=(left[0],sum(left),right[0],sum(right[1:]),sum(right),sum(left+right))
                        rest.append((s,int(row.end),values))
                        same.append(((s,b.first),int(row.end),values))
                        cuts.append(dict(scan=s,row=row.n,ink=a.ink,next_ink=b.ink,entry=int(row.end),
                                         end_bits=round(sum(left),3),start_bits=round(sum(right),3)))
        report(out,'spacing',f,'scan','pair context outer detached',inside)
        report(out,'spacing',f,'scan_pair','context',matched)
        report(out,'spacing',f,'mid_scan_pair','context',mid)
        for k,items in [('scan',rest),('scan_first',same)]:
            report(out,'restart',f,k,'last last5 first next4 first5 both',items)
        yield out,dist,cuts

def pattern(l,r):
    if len(l)<3 or len(r)<3 or l[-3].seg!=l[-1].seg or r[2].seg!=r[0].seg:return
    if not all(m.codes for m in l[-3:]+r[:3]):return
    return tuple(m.codes for m in l[-3:]),tuple(m.codes for m in r[:3])

def internal(rs,which):
    counts=defaultdict(Counter)
    matches=[]
    for s,rr in rs.items():
        for row in rr:
            if row.kind!='line' or row.bad:continue
            for a,b,role,l,r in row.contexts():
                pair=pattern(l,r)
                if pair is None:continue
                if role=='wrap' and trans(row):k='break' if row.end else 'wrap'
                elif role=='line' and 20<=distance(a,b,role)<=150:k='gap'
                else: continue
                counts[s][k]+=1
                for side,t in enumerate(pair):counts[s][k,side,t]+=1
                counts[s][k,pair]+=1
                if k=='gap' and fold(s) in which:matches.append((s,row.n,a.ink,b.ink,pair))
    for f in which:
        c=Counter()
        for s,t in counts.items():
            if s not in RESERVE|PARTS and fold(s)!=f and (f or s not in (129,130)):c.update(t)
        stats=Counter()
        for s,n,a,b,pair in matches:
            if fold(s)!=f:continue
            stats['gaps']+=1
            if c['break',pair]:stats['exact']+=1
            both=True
            for side,t in enumerate(pair):
                h,w,g=[c[k,side,t] for k in ['break','wrap','gap']]
                ok=h>=3 and h/c['break']>2*max(w/c['wrap'],g/c['gap'])
                if ok:stats[['closing','opening'][side]]+=1
                both &= ok
            if both:
                stats['both']+=1
                print('internal follow-up',s,n,a,b)
        yield dict(fold=f,**{k:stats[k] for k in ['gaps','closing','opening','both','exact']})

if __name__=='__main__':
    rs=rows(book())
    name='reserve' if '--reserve' in sys.argv else 'development'
    which=[0] if name=='reserve' else range(1,7)
    transitions=[]
    for result,dist,cuts in compare(rs,which):transitions.extend(cuts)
    write(HERE/(name+'.tsv'),result)
    write(HERE/(name+'-transitions.tsv'),transitions)
    write(HERE/(name+'-spacing.tsv'),[dict(fold=f,recorded=h,interval=k,bin=i,n=n) for (f,h,k,i),n in sorted(dist.items())])
    write(HERE/(name+'-internal.tsv'),list(internal(rs,which)))
