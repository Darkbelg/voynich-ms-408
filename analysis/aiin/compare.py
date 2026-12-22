"""Exploratory comparison. From project root run
python3 analysis/aiin/compare.py ZL3b-n.txt IT2a-n.txt
Source files https://www.voynich.nu/data/ (IVTFF, paragraph loci only).
Needs NumPy and analysis/qualities/panels.csv from the previous test.
"""
from pathlib import Path
import csv, re, hashlib, sys
from collections import Counter, defaultdict
import numpy as np

here = Path(__file__).resolve().parent
def read_lines(path, digest):
    data = Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest
    for line in data.decode('latin1').splitlines():
        if re.match(r'^<f\w+>',line):
            meta=dict(re.findall(r'\$(\w)=(\w)',line))
        m=re.match(r'<((f\w+)\.\d+),.P.>\s+(.*)',line)
        if not m: continue
        s=re.sub(r'<!.*?>|<@.*?>|<%>|<\$>','',m[3])
        s=re.sub(r'\[[^]]*\]','?',s).translate(str.maketrans('','','{}\''))
        yield m[1],m[2],meta['I'],s.replace('<->','|').replace('<~>','|')

def write(name,rows):
    with (here/name).open('w',newline='') as fh:
        writer=csv.DictWriter(fh,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def tokenize(s,mode):
    if mode=='join': s=s.replace(',','')
    elif mode=='split': s=s.replace(',','.')
    # Firm mode excludes any whole token containing a comma, and never
    # bridges a drawing. Keep unrecognized groups as placeholders.
    return [[w if re.fullmatch('[a-z]+',w) else '?' for w in block.split('.')] for block in s.split('|')]

counts=[]
gaps=[]
trace=[]
for book,path,digest in [
    ('ZL3b',sys.argv[1],'bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'),
    ('IT2a',sys.argv[2],'7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5')]:
    lines=list(read_lines(path,digest))
    if book=='ZL3b': primary=lines
    for mode in ('firm','join','split'):
        pairs=[]
        for loc,f,sect,s in lines:
            for words in tokenize(s,mode):
                for left,right in zip(words,words[1:]):
                    if '?' in (left,right): continue
                    pairs.append((sect,left,right))
                    if mode=='firm' and right in ('aiin','daiin'):
                        trace.append(dict(transcription=book,locus=loc,section=sect,previous=left,actual=right,
                                          prediction='aiin' if left[-1] in 'rs' else 'daiin'))
        for section in ['herbal','nonherbal','all']:
            group=[(a,b)for i,a,b in pairs if section=='all' or (i=='H')==(section=='herbal')]
            for label,check in [('all',lambda w:True),('other a-initial',lambda w:w.startswith('a') and len(w)>1 and w!='aiin')]+[(w,lambda t,w=w:t==w)for w in ('aiin','daiin','ar','dar','ain','dain','al','dal')]:
                c=Counter(a[-1] for a,b in group if check(b))
                counts.append(dict(text=book,spaces=mode,section=section,target=label,after_r=c['r'],after_s=c['s'],after_rs=c['r']+c['s'],total=c.total() if hasattr(c,'total') else sum(c.values())))
    # Inspect the boundary immediately before line-internal aiin in its
    # final position within a form. Allow internal letters as well as spaces.
    gs=defaultdict(Counter)
    for loc,f,sect,s in lines:
        for m in re.finditer(r'(?<=([a-z]))([.,]?)aiin(?=[.|]|$)',s):
            gs[m[1]][m[2]]+=1
    for k,c in sorted(gs.items()):
        gaps.append(dict(text=book,previous_character=k,clear_space=c['.'],uncertain_space=c[','],no_space=c['']))
write('context_counts.csv',counts)
write('boundaries.csv',gaps)
write('occurrences.csv',trace)
for r in counts:
    if r['section']=='nonherbal' and r['target'] in ['all','aiin','daiin','other a-initial']:print(*r.values())
for r in gaps:
    if r['previous_character'] in 'srdk':print(*r.values())

# Revisit the old heat association only to examine sensitivity to spaces.
# Keep the original heat ratings, evidence weights and text length covariate.
with (here.parent/'qualities'/'panels.csv').open(encoding='utf-8-sig') as file:
    rated=[r for r in csv.DictReader(file) if r['heat'] and r['eligible']=='True']
sensitivity=[]
for mode in ('split','join'):
    present={f for loc,f,sect,s in primary if any('aiin' in words for words in tokenize(s,mode))}
    for part in ('discovery','reserved','transfer'):
        rows=[r for r in rated if r['split']==part]
        x=np.array([r['folio'] in present for r in rows],float)
        if mode=='split':assert all(a==float(r['form aiin']) for a,r in zip(x,rows))
        y=np.array([float(r['heat']) for r in rows])
        q=np.sqrt([float(r['heat support']) for r in rows])
        z=np.array([[1,np.log(int(r['tokens'])),r['currier']=='B'] for r in rows])
        def unit_resid(v):
            beta=np.linalg.lstsq(q[:,None]*z,v*q,rcond=None)[0]
            r=q*(v-np.einsum('ij,j->i',z,beta))
            return r/np.linalg.norm(r)
        sensitivity.append(dict(spaces=mode,sample=part,n=len(rows),with_aiin=int(x.sum()),r=round(float(unit_resid(x)@unit_resid(y)),4)))
write('spacing_and_heat.csv',sensitivity)
