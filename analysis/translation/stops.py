"""Check the possible ending on lines before another star vs within entries."""
from corpus import *
from math import comb
from properties import prob
def main():
    pp=pages()
    groups=defaultdict(list)
    result=[]
    examples=[]
    for r in rows(HERE.parent/'sentences/intervals.tsv'):
        if r['rule']!='excess' or int(r['scan'])==186 or int(r['lines'])<2:continue
        s=int(r['scan'])
        lines=[l for l in pp[s] if l and l[0].kind=='line' and int(r['start'])<=l[0].line<=int(r['end'])]
        assert len(lines)==int(r['lines'])
        groups[s,r['sample']].append(lines)
    def mark(u):
        if not all(m.certain for m in u):return ''
        q=seq(u)
        if q[-1:] in [('G75',),('G799',)]:
            if len(q)>1 and q[-2] in ('G63','G54'):return 'both' if q[-1]=='G75' else 'eye'
            return 'different'
        if q[-1] in ('G63','G54'):return 'short'
        return 'other'
    counts=[]
    for mode in ('index','trial'):
        for (s,sample),items in groups.items():
            for ll in items:
                for line in ll:
                    ww=list(units([line],mode))
                    if len(ww)<2:continue
                    for j,u in enumerate(ww):
                        role='inside' if j<len(ww)-1 else ('end' if line is ll[-1] else 'continue')
                        form=mark(u)
                        if not form:continue
                        counts.append((mode,s,sample,role,form,seq(u)[:-1] if form in ('both','eye') else seq(u)))
                        if role!='inside' and form in ('both','short','eye'):
                            examples.append(dict(mode=mode,scan=s,sample=sample,line=line[0].line,end=ll[-1][0].line,
                                role=role,shape=form,ink=addr(u),codes=' '.join(seq(u)),box=boxes(u)))
        for sample in ['fit','check','pilot','all']:
            by=defaultdict(Counter)
            for m,s,f,r,k,q in counts:
                if m==mode and (f==sample or sample=='all'):
                    by[r][k]+=1
            for role,c in sorted(by.items()):
                result.append(dict(mode=mode,sample=sample,placement=role,short=c['short'],with_tail=c['both'],with_eye=c['eye'],
                    other=sum(c.values())-c['short']-c['both']-c['eye'],all=sum(c.values())))
    save('stops.tsv',result)
    save('stop-ink.tsv',examples)
    test=[]
    for mode in ('index','trial'):
        for left,right in [('end','continue'),('end','inside'),('continue','inside')]:
            for key in ('scan','base','both'):
                cells=defaultdict(Counter)
                for m,s,f,r,k,q in counts:
                    if m!=mode or r not in (left,right) or k not in ('both','short'):continue
                    cells[{'scan':s,'base':q,'both':(s,q)}[key]][r,k]+=1
                params=[];hits=0
                for c in cells.values():
                    n=sum(c.values());a=c[left,'both']+c[right,'both'];b=c[left,'both']+c[left,'short']
                    if a*b and a<n and b<n:
                        params.append((n,a,b));hits+=c[left,'both']
                expected=sum(a*b/n for n,a,b in params)
                p=prob(tuple(params),hits)
                test.append(dict(mode=mode,left=left,right=right,control=key,strata=len(params),hits=hits,expected=expected,
                                 p=p,adjusted=min(1.,18*p)))
    save('stop-tests.tsv',test)
if __name__=='__main__':main()
