"""Location-level pocket test. No gap or line-end labels enter the comparisons."""
from .select import events,OUT
from ..model import rows,book,RESERVE,training,write
from collections import Counter,defaultdict

def record(e):
    def single(code):
        return code[0] if len(code)==1 else 'other'
    pre=single(e.L[0]) if e.L else '-'
    next1=single(e.R[0]) if e.R else '-'
    next2=single(e.R[1]) if len(e.R)>1 else '-'
    x,y=training(e.a),training(e.b)
    side={(0,1):'after',(1,0):'before',(1,1):'alone',(0,0):'close'}.get((x,y),'other')
    return dict(scan=e.s,row=e.row.n,ink=e.ink,part=e.site.part,
                sample='reserve' if e.s in RESERVE else 'dev',
                prior=pre,prev=single(e.left.codes),following=single(e.right.codes),next1=next1,next2=next2,
                a=e.a,b=e.b,leftwide=x,rightwide=y,side=side,box=' '.join(map(str,e.site.box)),
                prev_ink=e.left.ink,next_ink=e.right.ink,review=int(e.focus))
def summarize(key,records):
    side=Counter(t['side'] for t in records)
    return dict(group=key,total=len(records),scans=len(set(t['scan'] for t in records)),
                **{k:side[k] for k in ('after','before','close','alone','other')},
                big_left=sum(t['leftwide']==1 for t in records),
                big_right=sum(t['rightwide']==1 for t in records),
                larger_left=sum(t['a']>t['b'] for t in records),
                very_large=sum(max(t['a'],t['b'])>150 for t in records))

def match(data,label,yes,cond,outcome):
    d=defaultdict(lambda:[[],[]])
    for t in data:d[cond(t)][int(yes(t))].append(int(outcome(t)))
    tot=diff=m=n=k=0
    for a,b in d.values():
        u,v=len(a),len(b)
        if not u*v:continue
        k+=1
        tot+=u*v/(u+v)
        diff+=(u*sum(b)-v*sum(a))/(u+v)
        m+=v;n+=u
    return dict(comparison=label,groups=k,selected=m,other=n,delta=round(diff/tot,5) if tot else '')

def main():
    data=list(map(record,events(rows(book()))))
    write(OUT/'events.tsv',data)
    summary=[]
    matched=[]
    for sample in ['dev','reserve']:
        sampledata=[t for t in data if t['sample']==sample]
        base=[t for t in sampledata if t['prev']==64]
        g3=[t for t in sampledata if t['following']==3 and t['prev']!='other']
        for k,sub in [('all',base),('G3',[t for t in base if t['following']==3]),
                    ('except3',[t for t in base if t['following']!=3]),
                    ('G7',[t for t in base if t['following']==7]),
                    ('G4,6',[t for t in base if t['following'] in (4,6)]),
                    ('G3 or G7',[t for t in base if t['following'] in (3,7)]),
                    ('ring first',[t for t in base if t['prior']==87]),
                    ('other left G3',[t for t in g3 if t['prev']!=64]),
                    ('other left G3 cup',[t for t in g3 if t['prev']!=64 and t['next1']==296]),
                    ('G3 cup',[t for t in base if t['following']==3 and t['next1']==296])]:
            summary.append(dict(sample=sample,**summarize(k,sub)))
        for lab,sel,positive,cond in [
                ('G3 vs other',base,lambda t:t['following']==3,lambda t:(t['scan'],t['prior'])),
                ('G3 vs G4,6,7',[t for t in base if t['following'] in (3,4,6,7)],lambda t:t['following']==3,lambda t:t['scan']),
                ('G64 vs other',g3,lambda t:t['prev']==64,lambda t:t['scan']),
                ('G64 vs other by cup',[t for t in g3 if isinstance(t['next1'],int)],lambda t:t['prev']==64,lambda t:(t['scan'],t['next1']==296)),
                ('G87 before G64',[t for t in base if isinstance(t['prior'],int)],lambda t:t['prior']==87,lambda t:(t['scan'],t['following']))]:
            for target in ['before','leftwide','rightwide','cup']:
                if target=='cup':
                    if lab!='G64 vs other':continue
                    f=lambda t:t['next1']==296
                elif target=='before':f=lambda t:t['side']=='before'
                else:f=lambda t:t[target]==1
                eligible=[t for t in sel if max(t['a'],t['b'])<=150 and (target!='cup' or isinstance(t['next1'],int))]
                matched.append(dict(sample=sample,test=target,**match(eligible,lab,positive,cond,f)))
    write(OUT/'summary.tsv',summary)
    write(OUT/'matched.tsv',matched)
if __name__=='__main__':main()

