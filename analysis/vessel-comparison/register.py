"""Look for complete labels in any of the eight text blocks on the two sides of folio 99."""
from pathlib import Path
import re,csv
groups=[('r',1,14,15,18),('r',19,27,28,31),('r',32,40,41,44),('r',45,46,47,52),('v',1,9,10,13),('v',14,20,21,24),('v',25,31,32,35),('v',36,36,37,43)]
def place(face,n):
    for i,(side,a,b,c,d) in enumerate(groups,1):
        if face!=side:continue
        if a<=n<=b or (face=='v' and n==44 and i==8):return i,'vessel' if n==a else 'plant'
        if c<=n<=d:return i,'paragraph'
    raise ValueError((face,n))
def windows(s):
    # No crossing illegible text, a drawing or a line. Preserve end and start boundaries.
    for block in re.split(r'<->|<!gap>',s):
        tokens=re.split('[.,]',block)
        for i in range(len(tokens)):
            for j in range(i+1,len(tokens)+1):
                if not re.fullmatch('[a-z]+',tokens[j-1]):break
                yield ''.join(tokens[i:j]),j-i
with open('register.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['edition','source_line','locus','role','group','original','complete_letters','matches_same_division','matches_any_internal_gap'])
    for ed in ['ZL3b','IT2a']:
        labels=[];prose=[]
        for i,line in enumerate(Path('../../handoff/sources/'+ed+'-n.txt').read_text().splitlines(),1):
            m=re.match(r'^<(f99([rv])\.(\d+)),.\w\w>\s*(.*)',line)
            if not m:continue
            key,face,n,raw=m.groups()
            g,role=place(face,int(n))
            s=re.sub(r'^<!\d+[a-z]?>|<%>|<\$>','',raw)
            if role=='paragraph':
                prose.append((key,g,set(windows(s))))
            else:
                letters=re.sub('[.,]','',s) if re.fullmatch('[a-z]+(?:[.,][a-z]+)*',s) else ''
                labels.append((i,key,role,g,raw,letters,1+len(re.findall('[.,]',s))))
        for i,key,role,g,raw,x,n in labels:
            same=[k for k,t,ww in prose if (x,n) in ww]
            anygap=[k for k,t,ww in prose if any(y==x for y,count in ww)]
            w.writerow([ed,i,key,role,g,raw,x,' '.join(same),' '.join(anygap)])
            if anygap:print(ed,key,g,x,same,anygap)
