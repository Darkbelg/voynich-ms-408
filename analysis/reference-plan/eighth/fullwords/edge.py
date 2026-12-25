"""Audit the post-hoc lead on f75 and effect of local paragraph endings."""
from test import *
prefix=('G64','G57','G63')
short=prefix+('G75',)
long=prefix+('G87','G799')
pool=set(range(135,155))
training=large|{'stars'}
allforms=training|pool
contexts=defaultdict(list)
focus=[];broad=[];wide=[];exact=Counter()
for (d,s,line,seg),words in lines.items():
    if d not in allforms: continue
    for w,g in words.items():
        f=mode_seq(g)
        prev=words.get(w-1,[])
        before=mode_seq(prev)
        after=word[w]['after']=='end'
        study='pool' if d in pool else 'training'
        base=dict(study=study,scan=s,line=line,segment=seg,word=w,actual=addr(g),prior=addr(prev) if prev else '',edge=edge(g),run_end=int(after))
        if f in (long,short) or f[:3]==prefix and len(f)>4:
            rec=dict(form='short' if f==short else 'long' if f==long else 'other',**base)
            focus.append(rec)
        window=before+f
        if after and before and len(before)>=3 and before[-3:]==('G296','G64','G75') and f[:3]==prefix:
            wide.append(base)
        for group,yes in dict(whole_long=f==long,whole_short=f==short,any_799=f[-1]=='G799',any_75=f[-1]=='G75',ring799=f[-2:]==long[-2:],same_three=f[:3]==prefix,other_after_three=f[:3]==prefix and f not in (short,long),any=True).items():
            if yes:
                exact[study,group,after]+=1
        if before and f in (long,short):
            contexts[study,f].append(before)
out('focus',focus);out('wide',wide)
out('edges',[dict(study=study,kind=name,edge=exact[study,name,True],internal=exact[study,name,False]) for study,name in sorted({(a,b) for a,b,o in exact})])
out('controls',[dict(sample=k,left_long=len(contexts[k,long]),left_short=len(contexts[k,short]),shared_whole=len(set(contexts[k,long])&set(contexts[k,short])),shared_tails=' '.join(str(sum(a[-n:]==b[-n:] for a in contexts[k,long] for b in contexts[k,short] if min(len(a),len(b))>=n)) for n in range(1,6))) for k in ('training','pool')])
