"""Count all 3–9 code sequences without crossing missing ink, row edges or sign edges."""
from corpus import *
import gzip
def units(ms,pooled):
    seq=codes(ms)
    if not pooled:return seq,None
    tokens=[];boundaries={}
    for i,c in enumerate(seq):
        boundaries[len(tokens)]=i
        tokens.extend(collapse((c,)))
    boundaries[len(tokens)]=len(ms)
    return tuple(tokens),boundaries
def occurrences(src,width,runs):
    for (n,i),(seq,bounds,marks) in src.items():
        if runs and len(seq)!=width:continue
        for j in range(len(seq)-width+1):
            if bounds is not None and (j not in bounds or j+width not in bounds):continue
            y=seq[j:j+width]
            if '?' in y:continue
            a,b=(j,j+width) if bounds is None else (bounds[j],bounds[j+width])
            yield y,n,i,marks[a],marks[b-1]
def count(src,width,runs):
    counts=Counter()
    bits=defaultdict(int)
    for y,n,i,a,b in occurrences(src,width,runs):
        counts[y]+=1
        bits[y]|=1<<folds[n]
    return counts,{y:x.bit_count() for y,x in bits.items()}
def main():
    subprocess.run(['sha256sum','-c','--quiet','design/tests.sha256'],check=True)
    data={};summary=[];changes=[];examples=[]
    for ed in ['pre','guided','live','strict','collapsed']:
        data[ed]=[{k:(*units(v,ed=='collapsed'),v) for k,v in d.items()} for d in corpus(ed)]
    with gzip.open('results/repeats.tsv.gz','wt') as f:
        print('unit','length','sequence','signs',*(ed+suffix for ed in data for suffix in ('_hits','_leaves')),sep='\t',file=f)
        for k,kind in enumerate(('run','row')):
            for length in range(3,10):
                scores={}
                for ed in data:
                    hits,leaves=count(data[ed][k],length,k==0)
                    scores[ed]=(hits,leaves)
                    summary.append(dict(unit=kind,length=length,edition=ed,windows=sum(hits.values()),types=len(hits),
                        repeated=sum(v>=2 for v in hits.values()),independent=sum(v>=2 for v in leaves.values()),
                        recurrent_windows=sum(hits[y] for y,v in leaves.items() if v>=2)))
                keys={y for _,leaves in scores.values() for y,v in leaves.items() if v>=2}
                altered=set()
                for y in sorted(keys):
                    values=[t.get(y,0) for hit_leaf in scores.values() for t in hit_leaf]
                    print(kind,length,' '.join(y),shown(y),*values,sep='\t',file=f)
                    if values[:2]!=values[4:6] or values[2:4]!=values[4:6]:altered.add(y)
                old=scores['pre'][0];new=scores['live'][0]
                seen=set()
                for direction in (1,-1):
                    head=sorted((y for y in altered if (new[y]-old[y])*direction>0),key=lambda y:(-direction*(new[y]-old[y]),y))[:10]
                    seen.update(head)
                    for y in head:
                        changes.append(dict(unit=kind,length=length,sequence=' '.join(y),signs=shown(y),pre=old[y],guided=scores['guided'][0][y],live=new[y],
                            live_leaves=scores['live'][1].get(y,0),strict=scores['strict'][0][y],delta=new[y]-old[y]))
                for ed in ['pre','live']:
                    for y,n,i,a,b in occurrences(data[ed][k],length,k==0):
                        if y in seen:examples.append(dict(unit=kind,length=length,sequence=' '.join(y),edition=ed,scan=n,locator=i,first=a.ref,last=b.ref,x=a.l,y=a.y))
                print(kind,length,len(keys),len(altered),flush=True)
    save('results/repeat-summary.tsv',summary)
    save('results/largest-changes.tsv',changes)
    save('results/change-locations.tsv',examples)
if __name__=='__main__':main()
