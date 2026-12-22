"""Whole caption searches, independent of the picture choices. Python 3 standard library."""
from pathlib import Path
import csv,re,os
from collections import defaultdict, Counter
from functools import lru_cache
os.chdir(Path(__file__).resolve().parent)
def read(name,sep=','):
    with open(name,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def save(name,rows):
    with open(name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys());out.writeheader();out.writerows(rows)
herbal={r['folio'] for r in read('herbal.csv')}
fragments={r['folio'] for r in read('fragment.csv')}
reserved=set(('f73r','f73v'))
def parse(ed):
    labels={}; prose=defaultdict(list)
    with open('../../handoff/sources/'+ed+'-n.txt') as f:
        for i,s in enumerate(f,1):
            m=re.match(r'^<((f\w+)\.\d+),.(\w\w)>\s*(.*)',s)
            if not m or m[2] not in herbal|fragments:continue
            key,face,kind,raw=m.groups()
            if kind=='Lf':
                label=re.sub(r'^((?:<![^>]*>)*)','',raw)
                status='clean' if re.fullmatch('[a-z]+(?:[.,][a-z]+)*',label) else 'interrupted' if '<->' in label else 'unresolved'
                labels[key]=dict(edition=ed,loc=key,line=i,raw=raw,printed=label,status=status)
            elif kind in ('P0','Pc','Pt','Pr','P1'):
                # Preserve raw markup. A break separates bounded groups but can never join them.
                body=raw.replace('<%>','').replace('<$>','').replace('<->','.|.')
                body=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',body)
                runs=[]
                for b in re.split('[.,]',body):
                    if not re.fullmatch('[a-z]+',b):
                        runs.append([])
                    else:
                        if not runs:runs.append([])
                        runs[-1].append(b)
                prose[face].append((key,i,raw,list(filter(bool,runs))))
    return labels,prose
def clean(s):return s.replace('.','').replace(',','')
def spaced(s):return s.replace(',','.')
def prep(q):
    # Myers bit-vector edit distance. q is always nonempty.
    masks=defaultdict(int)
    for i,c in enumerate(q):masks[c]|=1<<i
    top=1<<(len(q)-1)
    def distance(t):
        score=len(q);p=-1;n=0
        for c in t:
            eq=masks[c]; x=eq|n
            h=(((eq&p)+p)^p)|eq
            a=n|~(h|p);b=p&h
            if a&top:score+=1
            if b&top:score-=1
            a=(a<<1)|1;b<<=1
            p=b|~(x|a);n=a&x
        return score
    return distance
@lru_cache(maxsize=500000)
def windows(run,n):
    return [('.'.join(run[j:j+n]),''.join(run[j:j+n])) for j in range(len(run)+1-n)]
def query(l,prose):
    word=spaced(l['printed']);w=clean(word);num=word.count('.')+1
    dist=lru_cache(None)(prep(w))
    out=[]
    for page,records in prose.items():
        exact=[];flex=[];near=[];best=999;winner=None
        for loc,i,raw,runs in records:
            for run in runs:
                for s,t in windows(tuple(run),num):
                    if s==word:exact.append(loc)
                    if abs(len(t)-len(w))>max(1,best):continue
                    d=dist(t)
                    if d<best:best=d;winner=(s,loc,i,raw)
                    if d==1 and len(w)>=4:near.append(loc)
                for j in range(len(run)):
                    s=''
                    for b in run[j:]:
                        s+=b
                        if len(s)>=len(w):break
                    if s==w:flex.append(loc)
        typ='exact' if exact else 'gaps' if flex else 'near' if near else 'distant' if winner else 'no window'
        s,loc,i,raw=winner or ('','','','')
        out.append(dict(edition=l['edition'],label=l['loc'],query=word,page=page,pool='herbal' if page in herbal else 'fragment',kind=typ,
            exact=' '.join(dict.fromkeys(exact)),gaps=' '.join(dict.fromkeys(flex)),near=' '.join(dict.fromkeys(near)),
            nearest=s,distance=best if winner else '',locus=loc,line=i,raw=raw))
    return out
if __name__=='__main__':
    labels=[];lines=[];matrix=[]
    for ed in ['ZL3b','IT2a']:
        lab,prose=parse(ed)
        assert len(herbal.intersection(prose))==128
        labels+=list(lab.values())
        for page,recs in prose.items():
            for loc,i,raw,_ in recs:lines.append(dict(edition=ed,page=page,loc=loc,line=i,raw=raw))
        for l in lab.values():
            if l['status']=='clean':matrix.extend(query(l,prose))
        print(ed,len(lab),Counter(l['status'] for l in lab.values()),len(prose),flush=True)
    save('labels.csv',labels);save('passages.csv',lines);save('comparisons.csv',matrix)
