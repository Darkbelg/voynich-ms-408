"""Look for combinations of two possible obstacles to finding an otherwise absent form."""
from corpus import *
from search import holes,oldread,basecode
from history import sequence_file,find
possible=defaultdict(list)
for (n,s),ws in segments.items():
    for k,w in enumerate(ws):
        if index[w]['skip']:continue
        for j in range(k,min(k+4,len(ws))):
            if j>k and ('possible' not in index[ws[j-1]]['after'] or index[ws[j]]['skip'] or index[ws[j]]['p']!=index[w]['p']):break
            vs=ws[k:j+1]
            form=sig(vs).replace(' ','')
            if form.count('?')==1:possible[len(form)].append((form,vs))
double=[]
for t,ws in sites.items():
    if not ws:continue
    k=sig(ws).replace(' ','')
    if len(k)<4 or k.count('?')>1:continue
    for form,vs in possible[len(k)]:
        if index[ws[0]]['n']==index[vs[0]]['n'] or ('?' not in k and len(vs)==1):continue
        if sum(a==b and a!='?' for a,b in zip(k,form))<3 or any(a!=b and '?' not in (a,b) for a,b in zip(k,form)):continue
        if '?' in k and k.index('?')==form.index('?'):continue
        needs=[(holes(vs)[0],k[form.index('?')])]
        if '?' in k:needs.append((holes(ws)[0],form[k.index('?')]))
        prior=min(sum(basecode(oldread.get(i,{}).get('reader'+str(j),''))==codes(c) for j in (1,2)) for i,c in needs)
        double.append(dict(site=t,source=sig(ws),target=sig(vs),panel=index[vs[0]]['p'],runs=' '.join(map(str,vs)),needs=' '.join(i+'='+codes(c) for i,c in needs),min_prior=prior))
save('combined.tsv',double)
print(len(double),'across all',Counter(z['min_prior'] for z in double))
print([z for z in double if z['site'].startswith('S')][:20])
# Find all changing runs, including the ones that leave a count unchanged.
old=sequence_file(root/'../frequency/projection.tmp');new=sequence_file(root/'book.tsv.tmp')
a,x=find(old);b,y=find(new)
assert a==b
rows=[]
for t in x:
    for w in sorted(x[t]^y[t]):
        direction='gained' if w in y[t] else 'lost'
        r=index[w]; peers=x[t] if w in y[t] else y[t]
        rows.append(dict(site=t,source=sig(sites[t]),change=direction,panel=r['p'],run=w,ink=ink(w),before=old[w],after=new[w],panel_changed=int(not any(index[j]['p']==r['p'] for j in peers)),box=r['box']))
save('reindexed.tsv',rows)
print('f68r changes',[(z['site'],z['panel'],z['change'],z['panel_changed']) for z in rows if z['site'][0]=='S'])
print('all sites',len({z['site'] for z in rows}),len(rows))
print('book',Counter(r['reason'] for r in words),sum(len(ms) for ms in marks.values()))
print('unknowns',Counter(('tentative' if m[6]=='1' else '?','main' if w in index and not index[w]['skip'] else 'held') for w,ms in marks.items() for m in ms if m[6]=='1' or m[5]=='?'))
