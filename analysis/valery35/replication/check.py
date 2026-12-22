"""Look for copied openings across distinct marked paragraphs. Python 3, stdlib."""
from pathlib import Path
from collections import defaultdict
import re,csv,hashlib,sys
base=Path(__file__).resolve().parent
def read(path,split):
    blocks=[]
    current=None
    for line in path.read_text().splitlines():
        if re.match(r'<f\w+>',line):
            current=None
            continue
        m=re.match(r'<(f(\d+)\w*)\.(\d+),.P.>\s*(.*)',line)
        if not m:continue
        page,num,loc,raw=m.groups()
        if '<%>' in raw:
            current=(page+'.'+loc,num,[])
            blocks.append(current)
        if current is None or current[0].split('.')[0]!=page:continue
        clean=re.sub('<[^>]*>','',raw.replace('<->','.'))
        if split:clean=clean.replace(',','.')
        current[2].extend(w if re.fullmatch('[a-z]+',w) else None for w in clean.strip('. ').split('.'))
        if '<$>' in raw:current=None
    return blocks
def test(blocks,skip,n,miss):
    index=defaultdict(list)
    for addr,num,words in blocks:
        for i in range(len(words)-n+1):
            seq=tuple(words[i:i+n])
            if None in seq:continue
            for j in range(miss+1):index[seq[j::miss+1]].append((addr,num,i,seq))
    hits=set()
    eligible=0
    for addr,num,words in blocks:
        seq=tuple(words[skip:skip+n])
        if len(seq)!=n or None in seq:continue
        eligible+=1
        for j in range(miss+1):
            for other,f,k,b in index[seq[j::miss+1]]:
                if other!=addr and sum(x!=y for x,y in zip(seq,b))<=miss:
                    hits.add((addr,' '.join(seq),other,k+1,' '.join(b)))
    return eligible,sorted(hits)
with (base/'counts.tsv').open('w') as c,(base/'hits.tsv').open('w') as d:
    rows=csv.writer(c,delimiter='\t',lineterminator='\n')
    hits=csv.writer(d,delimiter='\t',lineterminator='\n')
    rows.writerow('text split_commas skip n max_diff starts eligible matched_starts'.split())
    hits.writerow('text split_commas skip n max_diff source opening target target_position target_words'.split())
    for name in ['IT2a','ZL3b']:
        path=(Path(sys.argv[1]) if len(sys.argv)>1 else base.parents[1]/"data")/(name+'-n.txt')
        print(name,hashlib.sha256(path.read_bytes()).hexdigest())
        for split in [0,1]:
            blocks=read(path,split)
            for length in (3,4,6):
                groups=defaultdict(set)
                for addr,num,words in blocks:
                    for pos in range(1,len(words)-length+1):
                        seq=tuple(words[pos:pos+length])
                        if None not in seq:groups[seq].add(addr)
                print(name,split,length,"internal sequences in multiple blocks",sum(len(v)>1 for v in groups.values()))
                if length==3:
                    probs=[]
                    for addr,num,words in blocks:
                        if len(words)<length or None in words[:length]:continue
                        windows=[tuple(words[i:i+length]) for i in range(1,len(words)-length+1) if None not in words[i:i+length]]
                        if windows:probs.append(sum(len(groups[w])>1 for w in windows)/len(windows))
                    from math import prod
                    print("matched paragraphs with eligible internal window",len(probs),"expected hits",round(sum(probs),3),"P(zero)",round(prod(1-p for p in probs),6))
            for skip in [0,1]:
                for n,miss in [(3,0),(4,0),(6,0),(6,1),(8,1)]:
                    key=[name,split,skip,n,miss]
                    eligible,pairs=test(blocks,skip,n,miss)
                    rows.writerow(key+[len(blocks),eligible,len({p[0] for p in pairs})])
                    hits.writerows(key+list(p) for p in pairs)
