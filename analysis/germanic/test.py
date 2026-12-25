"""Paired historical spellings and visual book runs. Pass --write to replace tables."""
import csv, io, sys, unicodedata as ud
from pathlib import Path
from collections import Counter, defaultdict
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT.parent/'handmer'),str(ROOT.parent/'translation')]
import book, corpus
MODES=['index','expanded','trial','pooled','joined']
SECTIONS={'plants':(4,113),'pools':(135,154),'stars':(183,205)}

def save(name,rows):
    s=io.StringIO()
    writer=csv.DictWriter(s,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    dest=ROOT/(name+'.tsv')
    if '--write' in sys.argv: dest.write_text(s.getvalue())
    assert dest.read_text()==s.getvalue(), dest

def sources():
    for folder in ['ref','west','north','english','controls']:
        for r in corpus.rows(ROOT/folder/'works.tsv'):
            yield dict(r,folder=folder)

def real_words(r):
    text=(ROOT/r['folder']/r['source']).read_text()
    for w in text.split():
        # Keep attached combining marks with their bases, including macrons.
        seq=[]
        for c in ud.normalize('NFC',w.lower()):
            cat=ud.category(c)
            if cat[0] in 'LN' or cat=='Co' or c=='&': seq.append(c)
            elif seq and cat[0]=='M': seq[-1]+=c
        if seq: yield tuple(seq)

def edits(ws,kind):
    for w in ws:
        if kind=='ge' and w[:2]==('g','e') and len(w)>2: w=w[:1]+w[2:]
        if kind=='vowels':
            w=tuple(c for i,c in enumerate(w) if not 0<i<len(w)-1 or ud.normalize('NFD',c)[0] not in 'aeiouyäöüæø')
        if kind=='final' or (kind=='s' and w[-1]=='s'): w=w[:-1]+('final_'+w[-1],)
        yield w

def checked_book():
    words,runs,_=book.collect()
    pages=corpus.pages()
    n=0
    for lines in pages.values():
        for line in lines:
            if not line or line[0].kind!='line': continue
            for u in corpus.units([line]):
                w=u[0].word
                if w not in runs: continue
                assert [m.ink for m in u]==[m['id'] for m in runs[w]]
                n+=1
    print('ordinary runs',n,flush=True)
    return words,runs,pages

def ms_signs(m,mode):
    if m.base!='G13': return [m.base if mode=='pooled' else m.strict]
    if mode=='expanded': return [var or code for code,var,*rest in m.components]
    return ['G13.'+str(len(m.components)-2) if mode=='pooled' else m.strict]

def manuscript(checked,mode):
    words,runs,pages=checked
    out=[]
    for scan,lines in pages.items():
        for j,line in enumerate(lines):
            if not line or line[0].kind!='line': continue
            units=[]
            for u in corpus.units([line], 'trial' if mode=='trial' else 'index'):
                if mode=='joined' and units and units[-1][-1].seg==u[0].seg and words[u[0].word]['before'].startswith('possible'):
                    units[-1].extend(u)
                else: units.append(u)
            for i,u in enumerate(units):
                if not all(m.word in runs and m.seg==u[0].seg for m in u): continue
                if mode=='clear' and not (words[u[0].word]['before'].startswith('clear') and words[u[-1].word]['after'].startswith('clear')): continue
                out.append((tuple(c for m in u for c in ms_signs(m,mode)),(scan,j,u[0].seg),i,u))
    return out

def position(train,test):
    def counts(sample):
        d=defaultdict(lambda:[0.,0.,0.])
        for w,*_ in sample:
            if not 3<=len(w)<=8: continue
            d[w[0]][0]+=1
            d[w[-1]][2]+=1
            for c in w[1:-1]: d[c][1]+=1/(len(w)-2)
        return d
    a,b=counts(train),counts(test)
    hits=total=0
    for c,v in b.items():
        choices=[j for j,t in enumerate(a[c]) if abs(t-max(a[c]))<1e-8]
        hits+=sum(v[j] for j in choices)/len(choices)
        total+=sum(v)
    return hits,round(total)

def kind(a,b):
    if a==b: return 'same'
    if min(len(a),len(b))<3 or abs(len(a)-len(b))>1: return 'other'
    if len(a)==len(b): return 'swap' if sum(x!=y for x,y in zip(a,b))==1 else 'other'
    s,l=sorted((a,b),key=len)
    if l[1:]==s: return 'plus' if a==s else 'minus'
    if l[:-1]==s: return 'tail'
    if any(l[:i]+l[i+1:]==s for i in range(1,len(l)-1)): return 'middle'
    return 'other'

def stats(name,mode,items,details=None):
    size=min(2000,len(items)//2)
    parts=[items[:size],items[-size:]]
    h,n=map(sum,zip(position(*parts),position(*parts[::-1])))
    row=dict(id=name,mode=mode,available=len(items),per_end=size,pos_n=n//3,position=round(h/n,5))
    for lag in (1,2):
        c,heads=Counter(),Counter()
        for part in parts:
            for i in range(len(part)-lag):
                a,seg,j,u=part[i]
                b,seg2,k,v=part[i+lag]
                if seg!=seg2 or k-j!=lag: continue
                t=kind(a,b)
                c[t]+=1
                if t in ('plus','minus'):
                    g=(a if t=='minus' else b)[0]
                    heads[g]+=1
                    if lag==1 and details is not None:
                        details.append(dict(section=name,mode=mode,scan=seg[0],line=u[0].line,
                            first=u[0].word,last=v[-1].word,change=t,group=g,box=corpus.boxes(u+v),ink=corpus.addr(u+v)))
        p='lag2_' if lag==2 else ''
        head=heads.most_common(1) or [('',0)]
        row.update({p+k:v for k,v in dict(pairs=c.total(),same=c['same'],near=c.total()-c['same']-c['other'],
            opening=c['plus']+c['minus'],add=c['plus'],lose=c['minus'],final=c['tail'],top=head[0][0],count=head[0][1]).items()})
    return row

def main():
    checked=checked_book()
    ms,details=[],[]
    for mode in MODES+['clear']:
        units=manuscript(checked,mode)
        for name,(lo,hi) in SECTIONS.items():
            items=[u for u in units if lo<=u[1][0]<=hi]
            ms.append(stats(name,mode,items,details))
    save('ms',ms)
    save('opening',details)
    hist=[]
    for r in sources():
        ws=list(real_words(r))
        for mode in ['plain','ge','vowels','s','final']:
            hist.append(stats(r['id'],mode,[(w,None,i,None) for i,w in enumerate(edits(ws,mode))]))
    save('history',hist)
    print(len(hist),'comparisons',len(details),'opening differences')

if __name__=='__main__': main()
