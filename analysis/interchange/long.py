"""Exploratory search for the full repeated passage on f77r and related arrangements."""
from test import words, marks, layout, pages, exclude, pairs, show, save, Counter, defaultdict
from itertools import groupby
L='◉●★✚'
X='◇▲■●●★✚'
Y='◇▲■✦▼▼▷'
Z='◇▲■●★✚'
T=L+X+Z
N=len(T)
windows=defaultdict(list)
shorts=Counter()
records=[]
for n in range(3,206):
    for row,order in layout[str(n)]['rows'].items():
        for seg,ws in groupby(order,lambda w:words[w]['segment']):
            if int(seg)>=900 or (n,seg)==(130,'79'):continue
            ms=[z for w in ws for z in (marks[w] or [None])]
            text=''.join('?' if z is None or z[6]=='1' or z[11]=='1' else z[5] for z in ms)
            for i in range(len(text)):
                v=text[i:i+N]
                if len(v)==N and '?' not in v:
                    windows[v].append((n,int(row),ms[i][2],ms[i+N-1][2],int(not any(z[2] in exclude for z in ms[i:i+N]))))
                for label in [X+Z,Z+X,X+X,Z+Z,L+X,L+Y,L+Z,L+Z+X,L+X+X,L+Z+Z,L+Y+Z,L+Y+X]:
                    if v.startswith(label):shorts[label]+=1
                if v in (T,L+Z+X):
                    j2=11 if v==T else 10
                    k=ms[i:i+N]
                    records.append(dict(order="XZ" if v==T else "ZX",scan=n,row=row,start=k[0][2],stop=k[-1][2],left=text[max(0,i-8):i],right=text[i+N:i+N+8],
                        gap1=int(k[4][7])-int(k[3][9]),gap2=int(k[j2][7])-int(k[j2-1][9]),largest_other_gap=max(int(b[7])-int(a[9]) for j,(a,b) in enumerate(zip(k,k[1:])) if j not in (3,j2-1)),
                        run_count=len(set(z[1] for z in k)),same_edges=int(k[0]==marks[int(k[0][1])][0] and k[-1]==marks[int(k[-1][1])][-1]),strict=windows[v][-1][-1]))
save('long-sites.tsv',records)
out=[]
for v,sites in windows.items():
    leaves=len(set(pages[n]['component'] for n,r,a,b,h in sites))
    if len(sites)>=2:
        out.append(dict(sequence=v,sites=len(sites),rows=len(set((n,r) for n,r,a,b,h in sites)),scans=len(set(n for n,r,a,b,h in sites)),leaves=leaves,
                        strict=sum(h for n,r,a,b,h in sites),locations=' '.join(f'{n}/{r}/{a}-{b}' for n,r,a,b,h in sites)))
save('long-repeats.tsv',sorted(out,key=lambda a:-a['sites']))
print('total windows',sum(map(len,windows.values())), 'types',len(windows),'repeated on >=2 leaves',Counter(a['sites'] for a in out if a['leaves']>=2))
print('target, reversed, other continuations, ignoring gaps',len(windows[T]),shorts)
options=[]
for mode in ('book','strict','clear','join'):
    p=Counter();t=Counter()
    last=None
    for f,n,row,end,x,y,a,d in pairs(mode):
        s,r=show(x),show(y)
        p[s,r]+=1
        if last:
            pn,pr,pred,target,pa,pd=last
            if (n,row,s)==(pn,pr,target) and pa<a<=pd:
                t[pred,s,r]+=1
        last=n,row,s,r,a,d
    for s in (X,Y,Z):
        cnt=Counter({c:v for (a,b,c),v in t.items() if a==L and b==s})
        for r in (X,Y,Z):
            options.append(dict(mode=mode,second=s,third=r,pair=p[s,r],left_second=p[L,s],left_second_with_next=cnt.total(),
                                triple=t[L,s,r],next_distinct=len(cnt),other_lefts=sum(b==s and c==r and a!=L for a,b,c in t)))
save('long.tsv',options)
