"""Count local alignments per section and complete two-run matches over scans 149 and 181."""
from scan import *
from itertools import product
def get(mode):
    rows=[]
    for s,ll in book.items():
        for line in ll:
            if line[0].kind!='line': continue
            units=list(c.units([line],mode))
            for u,v in zip(units,units[1:]):
                if not all(m.certain for m in u+v):continue
                q=c.seq(u,False)
                r=c.seq(v,False)
                firm=mode=='index' and all('possible' not in (words[m.word]['before'],words[m.word]['after']) for m in (u[0],v[0]))
                rows.append((s,u,v,q,r,int(firm),c.seq(u),c.seq(v)))
    return rows
def section(s):
    if 135<=s<=154:return 'pools'
    if 161<=s<=164 or 175<=s<=182:return 'ingredient_scans'
    return 'other'
out=[];shared=[]
for mode in ('index','trial'):
    rows=get(mode)
    for firm in range(2 if mode=='index' else 1):
        for name in ('pools','ingredient_scans','other','all'):
            occ=[x for x in rows if (name=='all' or section(x[0])==name) and x[5]>=firm]
            out.append((mode,firm,name,len(occ),sum(t[3]==opening+long for t in occ),sum(t[4]==follow for t in occ),sum(t[3]==opening+long and t[4]==follow for t in occ),sum(t[3]==opening+short for t in occ),sum(t[3]==opening+short and t[4]==follow for t in occ)))
    pairs=defaultdict(list)
    for row in rows:
        s,u,v,q,r,f,qs,rs=row
        if s==149:pairs[q,r].append(row)
        if s==181:
            for a in pairs[q,r]:
                shared.append((mode,a[1][0].ink,u[0].ink,len(q)+len(r),len(q),a[5],f,int((qs,rs)==a[6:]),c.boxes(a[1]+a[2]),c.boxes(u+v)))
table('pair','mode require_firm sample all_pairs first_six second_four both first_five short_then_four',out)
table('shared','mode s149 s181 length left_length s149firm s181firm same_details box149 box181',sorted(shared,key=lambda x:-x[3]))
def windows():
    for order,spelling in [('forward6',opening+long+follow),('forward5',opening+short+follow),('reverse6',follow+opening+long),('reverse5',follow+opening+short)]:
        found=0
        for s,ll in book.items():
            for line in ll:
                if line[0].kind!='line': continue
                seq=c.seq(line,False)
                for i in range(len(seq)-len(spelling)+1):
                    mm=line[i:i+len(spelling)]
                    if seq[i:i+len(spelling)]!=spelling or not all(m.certain for m in mm):continue
                    found+=1
                    yield (order,mm[0].ink,mm[-1].ink,c.boxes(mm),int(mm[0].before),int(i==0 or line[i-1].trial!='none'),pair(j+1 for j,m in enumerate(mm) if m.after),pair(j+1 for j,m in enumerate(mm) if m.trial!='none'),pair(c.seq(mm)))
        if not found:yield (order,'none','','','','','','','')
table('windows','order first last box index_left trial_left index_after trial_after details',windows())
