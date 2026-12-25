"""Look for unsegmented frames and local repetitions on late starred scans."""
import csv,sys
from itertools import groupby
from pathlib import Path
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
words={int(z['word']):z for z in c.rows(c.VIS/'words.tsv')}
entries={}
for r in c.rows(a/'sentences/intervals.tsv'):
    if r['rule']=='excess':
        for y in range(int(r['start']),int(r['end'])+1):
            entries[int(r['scan']),y]=int(r['start'])
A=tuple('G1 G87 G3 G2 G64 G75'.split())
P=A[:3]
B=P+('G57','G63')
S=P+('G75',)
C=tuple('G5 G296 G64 G75'.split())
def seq(line):
    return tuple(m.strict if m.certain else '?' for m in line)
def cuts(line):
    return ' '.join(str(i+1) for i,m in enumerate(line) if m.after)
def rec(line,i,j):
    t=line[i:j]
    return dict(scan=t[0].scan,row=t[0].line,entry=entries.get((t[0].scan,t[0].line),''),start=t[0].ink,end=t[-1].ink,
        left=' '.join(seq(line[max(0,i-6):i])),middle=' '.join(seq(t)),right=' '.join(seq(line[j:j+6])),
        cuts=cuts(t),gap_before=(t[0].box[0]-line[i-1].box[2] if i else ''),gap_after=(line[j].box[0]-t[-1].box[2] if j<len(line) else ''),
        first_edge=words[t[0].word]['before'] if t[0].before else 'inside',last_edge=words[t[-1].word]['after'] if t[-1].after else 'inside',
        x0=min(m.box[0] for m in t),y0=min(m.box[1] for m in t),x1=max(m.box[2] for m in t),y1=max(m.box[3] for m in t))
frames=[];neighbors=[];allruns=[];doubles=[]
for s,lines in book.items():
    for line in lines:
        if not line:continue
        q=seq(line)
        for i in range(len(q)-5):
            if q[i:i+6]!=A:continue
            for j in range(i+6,min(i+27,len(q)-3)):
                if q[j:j+4]!=C:continue
                t=line[i:j+4]
                frames.append(dict(**rec(line,i,j+4),open_length=j-i-6,intervening=' '.join(q[i+6:j]),gaps=' '.join(str(r.box[0]-l.box[2]) for l,r in zip(t,t[1:]))))
        if not 183<=s<=205:continue
        rs=[list(items) for _,items in groupby(line,key=lambda m:m.word)]
        keys=[seq(r) for r in rs]
        for k,r in enumerate(rs):
            key=keys[k]
            if key[:3]!=P or '?' in key:continue
            i=line.index(r[0])
            u=dict(**rec(line,i,i+len(r)),prev_word=rs[k-1][0].word if k else '',word=r[0].word,next_word=rs[k+1][0].word if k+1<len(rs) else '',prev_A=int(k>0 and keys[k-1]==A),next_C=int(keys[k+1:k+2]==[C]),next2_B=int(keys[k+2:k+3]==[B]),end_of_row=int(k+1==len(rs)))
            allruns.append(u)
            if s==190 and line[0].line in range(11,18) or s==204 and line[0].line in range(34,37):neighbors.append(u)
        for k in range(len(rs)-2):
            t=keys[k:k+3]
            if '?' in sum(t,()) or sum(map(len,t))<12:continue
            doubles.append((s,rs[k][0].line,entries.get((s,rs[k][0].line)),rs[k][0].ink,tuple(t)))
def save(name,vals):
    c.save(d/(name+'.tsv'),vals)
save('frames',frames)
save('local',neighbors)
save('runs',allruns)
counts=[]
for cond in ['all','not190or204']:
    for cat in ['all','after_A','before_C','both','before_C_B']:
        valid=[x for x in allruns if (cond=='all' or x['scan'] not in (190,204)) and {'all':1,'after_A':x['prev_A'],'before_C':x['next_C'],'both':x['prev_A']*x['next_C'],'before_C_B':x['next_C']*x['next2_B']}[cat]]
        n=Counter(x['middle'] for x in valid)
        counts.append(dict(pages=cond,context=cat,n=len(valid),different=len(n),long=n[' '.join(B)],short=n[' '.join(S)],other=len(valid)-n[' '.join(B)]-n[' '.join(S)],mode=' / '.join(k for k in n if n[k]==max(n.values()))))
save('counts',counts)
by=defaultdict(list)
for s,y,e,i,t in doubles:by[t].append((s,y,e,i))
rows=[]
for t,sites in by.items():
    if len(sites)<2:continue
    for s,y,e,i in sites:
        rows.append(dict(start=i,scan=s,row=y,entry=e,signs=sum(map(len,t)),runs=' | '.join(' '.join(r) for r in t),same_row=sum(a==s and b==y and v!=i for a,b,h,v in sites),same_entry=sum(a==s and e is not None and h==e and b!=y for a,b,h,v in sites),other_entry=sum(a==s and h is not None and e is not None and h!=e for a,b,h,v in sites),other_scan=sum(a!=s for a,b,h,v in sites)))
save('repeated',rows)
print(len(doubles),len(by),len(rows))
# Keep the first three middle positions and both entire neighbours, and vary only what follows in the middle.
matches=defaultdict(list)
for s,y,e,i,(left,middle,right) in doubles:
    if len(middle)>=4:
        matches[(left,middle[:3],right)].append((s,y,e,i,middle[3:]))
from itertools import combinations
alternatives=[]
for (left,opening,right),sites in matches.items():
    for (s,y,e,i,u),(t,z,f,j,v) in combinations(sites,2):
        level='different_scan' if s!=t else 'same_row' if y==z else 'entry_unknown' if e is None or f is None else 'same_entry' if e==f else 'different_entry'
        alternatives.append(dict(first=i,second=j,region=level,left=' '.join(left),opening=' '.join(opening),right=' '.join(right),first_tail=' '.join(u),second_tail=' '.join(v),changed=int(u!=v)))
save('controls',alternatives)
print(Counter((z['region'],z['changed']) for z in alternatives))
save('sources',(r for r in c.rows(a/'dictionary/10-review/corpus/sources.csv') if int(r['order']) in {z['scan'] for z in frames}))
for threshold in [0,10]:
    control=defaultdict(list)
    for r in alternatives:
        if r['region']!='different_scan' or {r['first']//1000000,r['second']//1000000} & {190,204}:continue
        if len(r['left'].split())+len(r['right'].split())>=threshold:
            control[r['left'],r['opening'],r['right']].append(r['changed'])
    print('min flank positions / frames / varying / pairs / varying',threshold,len(control),sum(map(any,control.values())),sum(map(len,control.values())),sum(map(sum,control.values())))
