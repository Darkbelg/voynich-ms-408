"""Price insertion in F007 and a search for a comparable pattern."""
from pathlib import Path
from collections import Counter,defaultdict
from extract import HERE, table, witnesses
import sys
sys.path.insert(0,str(HERE.parents[2]/'translation'))
import corpus as c
def norm(w): return w.lower().replace("ſ","s")
def score(seq):
    # seq = (line number, token, flag, position), () for unknown.
    n=sum(bool(x) for x in seq); m=sum(bool(x and x[2]) for x in seq)
    marked=Counter(x[1] for x in seq if x and x[2])
    out=[n,m,len(marked),max(marked.values(),default=0)]
    for k in (2,3):
        slots=hits=distinct=0
        for i in range(len(seq)-k+1):
            b=seq[i:i+k]
            if not all(b) or b[0][0]!=b[-1][0]:continue
            slots+=1
            if not all(u[2] for u in b):continue
            hits+=1
            distinct+=len({u[1] for u in b})==k
        out.extend([slots,hits,distinct])
    return out
def search(tag,seq):
    seen=defaultdict(list)
    for i in range(len(seq)):
        if not (seq[i] and seq[i][2]): continue
        for k in range(5):
            j=i+2+k
            if j>=len(seq) or not all(seq[i:j+1]) or not seq[i+1][2] or not seq[j][2]:continue
            if abs(seq[j][0]-seq[i][0])>1:continue
            h=tuple(seq[a][1] for a in (i,i+1,j))
            if len(set(h))==3:seen[h].append((i,j))
    triples=sum(j==i+2 for v in seen.values() for i,j in v)
    extended=sum(j>i+2 for v in seen.values() for i,j in v)
    matches=[]; available=0
    for h,v in seen.items():
        for i,j in v:
            if j!=i+2: continue
            for k,l in v:
                if l==k+2 or (i<=l and j>=k):continue
                available+=bool(i>0 and k>0 and max(j,l)+1<len(seq) and all((seq[i-1],seq[k-1],seq[j+1],seq[l+1])))
                L=i>0 and k>0 and all((seq[i-1],seq[k-1])) and seq[i-1][1]==seq[k-1][1]
                R=max(j,l)+1<len(seq) and all((seq[j+1],seq[l+1])) and seq[j+1][1]==seq[l+1][1]
                matches.append([tag,seq[i][3],seq[k][3],seq[l][3],l-k-2,int(L),int(R),'/'.join(' '.join(t) for t in h) if tag!='F007' else ' '.join(h)])
    comparisons.append([tag,triples,extended,len(matches),sum(bool(r[5] or r[6]) for r in matches),sum(r[5]*r[6] for r in matches),available])
    return matches
comparisons=[];counts=[];pairs=[]
for sig,ws in witnesses():
    if sig=='F007': f=ws
    seq=[(int(w[5][1:]),norm(w[0]),w[0].endswith('③') and len(w[0])>1,w[6]) if w else () for w in ws]
    counts.append([sig]+score(seq))
    if sig=='F007':pairs+=search(sig,seq)
    if sig=='F007':
        lit=[(int(w[5][1:]),w[0],w[0].endswith('③') and len(w[0])>1,w[6]) if w else () for w in ws]
        assert not search('F007-literal',lit)
short=[v for v in f if v and v[0].endswith('③')]
assert len(short)==576
def unique(C):
    a=C.most_common(2)
    return a[0][0] if a and (len(a)==1 or a[0][1]>a[1][1]) else ''
known=[]
for v in short:
    other=[z for z in short if v[3][:-1]!=z[3][:-1] and v[0]==z[0] and z[2]]
    pred=unique(Counter(z[2] for z in other))
    known.append([*v,pred,int(pred==v[2]) if v[2] else ''])
table('suspensions.tsv','form ascii lemma page location row token trans pos morph prediction agrees',known)
print('known, guesses, hits',sum(bool(v[2]) for v in known),sum(bool(v[2] and v[-2]) for v in known),sum(v[-1]==1 for v in known))
xx=[v for v in f if v and (11793<=int(v[6][1:])<=11805 or 12018<=int(v[6][1:])<=12036)]
table('passages.tsv','form ascii lemma page location row token trans pos morph',xx)
forms={'f':'florin','flor':'florin','g':'groschen','k':'kauft','pf':'pferd','reg':'regensburg','spr':'sprich spricht','kar':'karg karch','c':'zentner centenarius','duc':'dukaten'}
entries=[]
for p,ans in forms.items():
    token=[x for x in short if norm(x[0][:-1])==p]
    full=[x for x in f if x and norm(x[0]) in ans.split()]
    donors=Counter(norm(x[0]) for x in f if x and norm(x[0]).isascii() and x[0].isalpha() and norm(x[0]).startswith(p) and len(x[0])>len(p))
    entries.append([p,ans,len(token),len(full),' '.join(x[6] for x in full),unique(donors),len(donors)])
table('header.tsv','prefix candidates short full full_tokens common_longer distinct_longer',entries)
book=c.pages()
for division,strict in [('index',True),('index',False),('trial',True)]:
    seq=[];tag=division+('-strict' if strict else '-pooled')
    for s,ll in book.items():
        seq.append(())
        for line in ll:
            if not line or line[0].kind!='line':
                seq.append(()); continue
            prev=None
            for u in c.units([line],division):
                if prev!=None and prev!=u[0].seg:seq.append(())
                prev=u[-1].seg
                if len({m.seg for m in u})!=1 or not all(m.certain for m in u):seq.append(());continue
                seq.append((u[0].line,c.seq(u,strict),len(u)>1 and u[-1].base=='G75',u[0].ink))
    counts.append([tag]+score(seq))
    pairs+=search(tag,seq)
table('runs.tsv','set all marked types largest windows2 pairs unlike_pairs windows3 triples unlike_triples',counts)
table('comparison.tsv','set consecutive gapped matches either_flank both_flanks both_available',comparisons)
table('matches.tsv','set first second resume gap left right sequence',pairs)
print(comparisons)
