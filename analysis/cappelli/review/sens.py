import csv, collections, re
exec(open('recount.py').read().split("rows=list(")[0])  # reuse parse() and code map only
rows=list(csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t'))
for st in ['comparable','unresolved sign','held run','high link','variant']:
    sel=[parse(r['ascii']) for r in rows if r['status']==st]
    c=collections.Counter(); last=collections.Counter(); nxt=collections.Counter()
    for t in sel:
        for i,g in enumerate(t):
            c[g]+=1
            if i==len(t)-1: last[g]+=1
            if g=='G8': nxt[t[i+1] if i<len(t)-1 else '$']+=1
    print(st,'runs',len(sel),'| G8',c['G8'],'run-final',last['G8'],'| G9',c['G9'],'final',last['G9'],'| G13',c['G13'],'final',last['G13'],'| G75',c['G75'],'final',last['G75'])
    if st!='comparable': print('   after G8:',nxt.most_common(6))
# all runs pooled: share of runs ending in G75 among runs whose last token is resolved
allr=[parse(r['ascii']) for r in rows if r['ascii'].strip() and r['status']!='diagram mark']
res=[t for t in allr if t[-1]!='?']
print('all runs',len(allr),'last token resolved',len(res),'ending G75',sum(t[-1]=='G75' for t in res), f"{100*sum(t[-1]=='G75' for t in res)/len(res):.1f}%")
# G8 including all statuses: final when the last token is resolved
g8=sum(1 for t in allr for i,g in enumerate(t) if g=='G8'); g8f=sum(1 for t in allr if t[-1]=='G8'); g8q=sum(1 for t in allr for i,g in enumerate(t) if g=='G8' and i<len(t)-1 and t[i+1]=='?')
print('G8 all statuses',g8,'run-final',g8f,'followed by ?',g8q)
g9=sum(1 for t in allr for g in t if g=='G9'); g9f=sum(1 for t in allr if t[-1]=='G9'); print('G9 all statuses',g9,'final',g9f)
