"""Exploratory fever and boundary checks. See followup.md."""
from test import *

def variant_rows():
    for k,ll in h.items():
        if k in ['H087']:continue
        for line in ll:
            for i,z in enumerate(line):
                mm=line[i:i+4]
                if len(mm)<4 or not all(a.certain for a in mm):continue
                differences=[j+1 for j,(u,v) in enumerate(zip(D,c.seq(mm,False))) if u!=v]
                if len(differences)>1:continue
                yield dict(id=k,changed=join(differences) or 'exact',prefix=join(c.seq(line[max(i-5,0):i])),suffix=join(c.seq(line[i+4:i+7])),**loc(mm))
vr=list(variant_rows())
save('substitutions',vr)
vrids={v['id'] for v in vr}
save('repeatability',[dict(id=k,**{name:sum(v['id']==k and v['changed']==name for v in vr) for name in ['exact','1','2','3','4']}) for k in sorted(vrids)])
def placement():
    for n,ll in p.items():
        flat=list(chain.from_iterable(ll))
        for i,z in enumerate(flat[:-1]):
            r=flat[i+1]
            if z.kind!='line' or r.kind!='line':continue
            if z.line!=r.line:category='line'
            elif z.seg!=r.seg:category='fragment'
            elif z.after:category='index'
            else:category='within'
            yield category,n,flat[max(0,i-1):i+1],flat[i+1:i+3]

def keep(mm,q):return c.seq(mm,False)==q and all(m.certain for m in mm) and mm[0].line==mm[-1].line
bins=defaultdict(list)
for category,n,left,right in placement():
    if len(left)!=2 or len(right)!=2 or left[0].line!=left[1].line or right[0].line!=right[1].line:continue
    bins[category,n].append((int(keep(left,A)),int(keep(right,B))))
results=[]
for scope in ['all','herbal','starred']:
    for cat in ['line','fragment','index','within']:
        xs=[];met=0
        for (categ,n),lst in bins.items():
            if categ!=cat or scope=='herbal' and n not in herb or scope=='starred' and not 183<=n<=205:continue
            xs.append((len(lst),sum(a for a,b in lst),sum(b for a,b in lst)))
            met+=sum(a*b for a,b in lst)
        if not xs:continue
        results.append(dict(scope=scope,category=cat,total=sum(t for t,a,b in xs),left=sum(a for t,a,b in xs),right=sum(b for t,a,b in xs),met=met,expected_within_scan=sum(a*b/t for t,a,b in xs),upper=prob(tuple((t,a,b) for t,a,b in xs if a*b),met)))
save('placement',results)
save('prefix',[dict(then=join(c.seq(l[i+5:i+10])),next_ink=c.addr(l[i+5:i+10]),**loc(mm)) for l,i,mm in windows(all_lines,X[:5])])
