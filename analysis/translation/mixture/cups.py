"""Visible cup runs and a preselected historical count check. No numeral values assumed."""
from variants import contexts
from captions import *
from itertools import permutations
def run():
    pp=pages()
    c=dict(contexts(pp))
    where={id(m):k for k,ll in c.items() for l in ll for m in l}
    occurrences=[];frames=[];observations=[];scores=[];counts=[];mixed=[]
    for mode in ('index','trial'):
        fam=defaultdict(list)
        for scan,ll in pp.items():
            for line in ll:
                if not line or line[0].kind!='line':continue
                uc=list(units([line],mode))
                word={id(m):i for i,u in enumerate(uc) for m in u}
                for i,m in enumerate(line):
                    if m.base!='G296' or not i or line[i-1].base=='G296':continue
                    j=i
                    while j<len(line) and line[j].base=='G296':j+=1
                    if j+1>=len(line):continue
                    centre=line[i-1:j+2]
                    if not all(x.certain for x in centre):continue
                    k=where.get(id(line[i-1]),'')
                    if k!=where.get(id(line[j+1]),''):k=''
                    area='stars' if '-' in k else 'plant' if k.startswith('H') else 'other'
                    n=j-i;z=seq(centre,False)
                    frame=(z[0],z[-2],z[-1])
                    if frame[0]!='G3' and frame[1:]!=('G64','G75'):continue
                    a=word[id(line[i-1])]
                    start=uc[a]
                    body=i>=2 and line[i-2].base=='G54' and line[i-2].certain
                    closed=id(centre[-1])==id(start[-1])
                    complete=id(centre[0])==id(start[0]) and closed
                    attached=body and closed and id(line[i-2])==id(start[0])
                    detached=body and complete and a>0 and len(uc[a-1])==1
                    q=dict(mode=mode,frame=' '.join(frame),area=area,context=k,scan=scan,line=m.line,
                           ink=addr(centre),box=boxes(centre),tip=centre[0].strict,cups=n,cross=int(body),
                           bare=int(complete),attached=int(attached),separate=int(detached),
                           left=addr([line[i-2]]) if body else '',unit=addr(start),detail=' '.join(seq(centre)))
                    occurrences.append(q)
                    fam[frame].append(q)
                for i,m in enumerate(line):
                    if m.base!='G3':continue
                    j=i+1
                    while j<len(line) and line[j].base in ('G2','G296'):j+=1
                    if j==i+1 or j+1>=len(line) or seq(line[j:j+2],False)!=('G64','G75'):continue
                    inside=line[i+1:j]
                    if not all(x.certain for x in line[i:j+2]) or all(x.base=='G296' for x in inside):continue
                    if mode=='index':mixed.append(dict(scan=scan,context=where.get(id(m),''),line=m.line,ink=addr(line[i:j+2]),box=boxes(line[i:j+2]),
                                      shapes=' '.join(seq(inside)),feet=sum(2 if x.base=='G2' else 1 for x in inside)))

        for frame,items in sorted(fam.items()):
            for rule in ('window','cross','bare','attached','separate','either'):
                def eligible(r):
                    if rule=='window':return True
                    if rule=='either':return r['attached'] or r['separate']
                    return r[rule]
                chosen=[r for r in items if eligible(r)]
                if not chosen:continue
                params=dict(mode=mode,frame=' '.join(frame),rule=rule)
                def freq(sub):return ' '.join(str(v)+'='+str(n) for v,n in sorted(Counter(r['cups'] for r in sub).items()))
                for area in ('stars','plant','other'):
                    subset=[r for r in chosen if r['area']==area]
                    if not subset:continue
                    frames.append(dict(**params,area=area,total=len(subset),distribution=freq(subset)))
                    for key in ('row','passage','late_start'):
                        if key=='passage' and area=='other':continue
                        if key=='late_start' and area!='stars':continue
                        d=defaultdict(list)
                        for r in subset:
                            # The short sixth row on f112v may end the previous entry.
                            if key=='late_start' and r['context']=='198-6' and r['line']==6:continue
                            t=str(r['scan'])+'#'+str(r['line']) if key=='row' else r['context']
                            d[t].append(r)
                        actual=Counter();ref=Counter();kept=0;free=0
                        for t,rr in d.items():
                            ns=[x['cups'] for x in rr]
                            if len(ns)<3:continue
                            kept+=1;amount=Counter(ns);n=len(ns)
                            if all(i in ns for i in [3,2,1]):free+=1
                            # Expected count of each oriented triplet after within-group reassignment.
                            for p in permutations((1,2,3)):ref[p]+=amount[1]*amount[2]*amount[3]/(n*(n-1))
                            for i in range(n-2):actual[tuple(ns[i:i+3])]+=1
                            observations.append(dict(**params,area=area,unit=key,address=t,values=' '.join(map(str,ns)),
                              distinct=len(set(ns)),has321=int(all(i in ns for i in [3,2,1])),ink=' / '.join(r['ink'] for r in rr)))
                        scores.append(dict(**params,area=area,unit=key,eligible=kept,all_three=free,
                                     repeated=sum(v for p,v in actual.items() if len(set(p))<3),expected_each=round(ref[3,2,1],6),
                                     **{''.join(map(str,p)):actual[p] for p in permutations((1,2,3))}))
                if frame==('G3','G64','G75'):
                    for k in ('H004','H040','H047','195-36'):
                        vals=[r for r in chosen if r['context']==k]
                        counts.append(dict(**params,context=k,distribution=freq(vals),ink=' / '.join(r['ink'] for r in vals)))
    for tag,obj in [('ink',occurrences),('counts',counts),('frames',frames),('series',observations),('tests',scores)]:
        output('cups-'+tag,obj)
    output('cups-bar',mixed,'scan context line ink box shapes feet'.split())
if __name__=='__main__':run()

